"""Le voisin vu de loin quand il n'est pas là, pour un lieu en biais (T389, suite de `raccord.py` ; contrat : docs/lieux/moteur.md, « Chained zones »).

- `au_loin` : dans le paquet du parent, ce qu'on voit de l'enfant depuis la rue, tiré du paquet même de l'enfant (façades, tour d'angle,
  arbres) : à l'ouverture de la porte rien ne change de forme ni de couleur. Construire l'enfant d'abord.
- `raccorder` (T402) : la même chose à une porte en biais, dans les deux sens (le parent vu de l'enfant sort lui aussi du paquet du parent),
  sol compris : un morceau de la feuille du voisin.
- `rue_derriere` : dans le paquet de l'enfant, la rue du parent (façades de son `rangees.json`, sans relief) et le chevet de l'église au fond."""
import base64, io, json, math, os, struct, zlib

import numpy as np
from PIL import Image

import fiches
import raccord as RA
import zones_royale_eglise as G
import zones_royale_platanes as PL
import atlas_serre as AS
from facades import RENVOI, Facades
from plan_lieu import dans_boite
from repere import Repere, RepereLieu
from zones_outils import SLAB_H, Maille, ReliefRenvoi, trancher

ECRAN = (1100, 520, 700.0)                                                       # image d'essai : largeur, hauteur, focale en pixels


class Paquet:
    """Un paquet `ZON1` relu : maillages, copies."""
    def __init__(self, nom):
        f = fiches.fiches()[nom]; self.vide = f['paquet'].get('style', {}).get('atlas_vide'); brut = zlib.decompress(base64.b64decode(open(os.path.join(fiches.SORTIE, fiches.nom_paquet(nom, f))).read())[4:])
        n = struct.unpack('<I', brut[4:8])[0]; self.doc, self.bin = json.loads(brut[8:8 + n]), brut[8 + n:]

    def lire(self, o, n, fmt, plans):
        v = np.frombuffer(self.bin, np.uint8, n * np.dtype(fmt).itemsize, o); return (v.reshape(plans, -1).T.reshape(-1) if plans else v).copy().view(fmt)

    def octets(self, t):
        """Les octets d'une texture, canaux remis côte à côte (`paquet` les range à nouveau)."""
        o, n = t['o']; v = np.frombuffer(self.bin, np.uint8, n, o); return (v.reshape(t['c'], -1).T if t.get('plans') else v).tobytes()

    def image(self, t): return np.frombuffer(self.octets(t), np.uint8).reshape(t['h'], t['l'], t['c'])

    def maille(self, nom):
        m = next(q for q in self.doc['mailles'] if q['nom'] == nom); pl = m.get('plans'); t = 4 if m['u32'] else 2
        A = {k: self.lire(o, n, '<f4', 4 * c if pl else 0).reshape(-1, c) for k, (o, n, c) in m['att'].items()}
        if self.vide and AS.mur(m['mat']): A['uv'] = AS.rendre(A['uv'], self.vide)      # T570
        return A, self.lire(*m['idx'], '<u%d' % t, t if pl else 0).astype(int)


def _voir(T, yeux, n0, vise=False):
    """Pixels de chaque triangle (T : [n, 3, 3], repère du jeu) vus des `yeux`, qui regardent vers +y, ou vers le point
    de l'axe à 40 m derrière la porte (`vise`) ; les `n0` premiers ne font que cacher."""
    L, H, f = ECRAN; vus = np.zeros(len(T), int); N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    for o in yeux:
        V = T - np.array(o); face = (N * V[:, 0]).sum(1) < 0; face[:n0] = True
        if vise: a = math.atan2(-o[0], 40 - o[1]); V = np.stack([V[:, :, 0] * math.cos(a) - V[:, :, 1] * math.sin(a), V[:, :, 0] * math.sin(a) + V[:, :, 1] * math.cos(a), V[:, :, 2]], 2)
        d = V[:, :, 1]; ok = face & (d.min(1) > 0.8)
        X = L / 2 + f * V[:, :, 0] / np.maximum(d, 0.8); Y = H * 0.72 - f * V[:, :, 2] / np.maximum(d, 0.8); Z = np.full((H, L), 0.0); qui = np.full((H, L), -1)
        ok &= (X.max(1) > 0) & (X.min(1) < L) & (Y.max(1) > 0) & (Y.min(1) < H)
        for i in np.flatnonzero(ok):
            x, y, w = X[i], Y[i], 1 / d[i]; a, b = max(0, int(x.min() - 0.5)), min(L - 1, int(x.max() + 0.5)); c, e = max(0, int(y.min() - 0.5)), min(H - 1, int(y.max() + 0.5))
            q = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
            if abs(q) < 1e-9 or b < a or e < c: continue
            px, py = np.arange(a, b + 1)[None, :] + 0.5, np.arange(c, e + 1)[:, None] + 0.5
            u = ((y[1] - y[2]) * (px - x[2]) + (x[2] - x[1]) * (py - y[2])) / q; v = ((y[2] - y[0]) * (px - x[2]) + (x[0] - x[2]) * (py - y[2])) / q; z = u * w[0] + v * w[1] + (1 - u - v) * w[2]
            m = (np.minimum(np.minimum(u, v), 1 - u - v) >= -1e-6) & (z > Z[c:e + 1, a:b + 1]); Z[c:e + 1, a:b + 1][m] = z[m]; qui[c:e + 1, a:b + 1][m] = i
        k = qui[qui >= 0]; vus += np.bincount(k, minlength=len(T))
    return vus


def elaguer(nom, mailles, genres=('vcFlat', 'z-mur', 'z-magasin', 'z-eglise', 'z-monument'), aussi=()):
    """T442 : retire des volumes bâtis (repère du jeu) les triangles qui tournent le dos à tout endroit où peut être la caméra, d'ici et des lieux
    voisins dans la chaîne : dessus des corniches, dos des souches. On ne vole pas dans une zone ; la caméra reste sous 8 m et à 9 m de l'aire.
    `aussi` : les lieux qui le voient par une autre porte (T504)."""
    F = fiches.fiches(); soi = [nom, *(k for k, f in F.items() if f['paquet'].get('releve_de') == nom)]      # T559 : les deux bouts d'un lieu partagé
    V = F[nom]['paquet'].get('style', {}).get('voisin', []); lies = {v.get('nom') for v in (V if isinstance(V, list) else [V])}                 # T653 : un enfant encore hors jeu mais déjà raccordé regarde ce lieu
    parent, enfants = F[nom]['catalogue'].get('parent'), [k for k, f in F.items() if f['catalogue'].get('parent') in soi and k not in soi and (not f.get('horsJeu') or k in lies)]      # T625 : les enfants de l'autre bout aussi (le tour de l'Opéra voit le dos de la banque)
    def yeux_de(lieux):
        r = []
        for x, y, a, b, *t in (q for k in lieux if k in F for q in F[k]['catalogue']['aire']):
            co, si = math.cos(math.radians(t[0] if t else 0)), math.sin(math.radians(t[0] if t else 0)); U, V = (np.linspace(-d - 9, d + 9, max(2, int(d / 4))) for d in (a, b))
            r += [(x + u * co - v * si, y + u * si + v * co, z) for u in U for v in V for z in (0.3, 8.0)]
        return np.array(r)
    # une vue de retour ne se voit pas du parent (il est alors là, et elle cachée), ni une vue lointaine de l'enfant
    Y = {'repli-': yeux_de([nom, *enfants]), 'loin-': yeux_de([*soi, parent]), '': yeux_de({nom, parent, *enfants, *aussi})}
    for e in mailles:
        if e.get('modele') or not e['mat'].startswith(genres) or e['nom'].startswith('porte'): continue
        yeux = next(v for k, v in Y.items() if e['nom'].startswith(k)); m = e['m']; p = np.array(m.a['position']).reshape(-1, 3); idx = np.array(m.idx).reshape(-1, 3); T = p[idx]; T = np.stack([T[..., 0], -T[..., 2], T[..., 1]], 2); n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        vu = np.zeros(len(T), bool)
        for k in range(0, len(yeux), 256): vu |= (n @ yeux[k:k + 256].T).max(1) > (n * T[:, 0]).sum(1) + 1e-6
        g = idx[vu]; s, inv = np.unique(g, return_inverse=True); m.idx = [int(i) for i in inv.reshape(-1)]; m.a = {k: np.asarray(m.a[k], float).reshape(len(p), -1)[s].reshape(-1).tolist() for k in m.a}


def au_loin(nom, zone, yeux, murs, pixels, coupe, q=None, fin=None, avec_repli=False, avec_loin=False, boutiques=False):
    """[(nom de maillage de l'enfant, matériau, Maille)] : les triangles du paquet de l'enfant `nom`, dans `zone` (x0, y0, x1, y1), qu'on voit
    d'au moins un des `yeux` (`pixels` au moins, tous yeux compris), `murs` [(x0, y0, x1, y1, haut)] du parent cachant le reste. Avant `coupe` (y), les façades seules : un objet y serait sans solide.
    `q` : tout cela dans le repère de cette porte ; `fin` (x, y, hauteur, rayon) : là, tout ce qui se voit est gardé (un cadran) ; `avec_repli` : ce que l'autre
    dessine de son propre parent en est (T402) ; `avec_loin` : ce qu'il montre de son propre enfant aussi (T442) ; `boutiques` : ses devantures aussi (T651, vue cuite)."""
    P = Paquet(nom); fiche = fiches.fiches()[nom]; repli = fiche['catalogue'].get('repli', []); L, T = [], []
    suite = tuple('loin-%s-' % k for k, f in fiches.fiches().items() if f['paquet'].get('releve_de') == nom) or ('-',)          # T559 : l'autre bout d'un lieu partagé se voit comme s'il était d'un seul tenant
    for x0, y0, x1, y1, h in murs: a, b, c, d = (x0, y0, 0), (x1, y1, 0), (x1, y1, h), (x0, y0, h); T += [(a, b, c), (a, c, d)]
    n0 = len(T); T = [np.array(T, float).reshape(-1, 3, 3)]
    for m in P.doc['mailles']:
        if m.get('modele') and not m['nom'].startswith('du-voisin-') or m['nom'].endswith('-verre') or ('-boutiques-' in m['nom'] and not boutiques) or avec_repli < (m['nom'] in repli) or m['nom'].startswith('porte') or (m['nom'].startswith('loin-') and not m['nom'].startswith(suite)) > avec_loin or 'bordures' in m['nom'] or 'peinture' in m['nom'] or m['nom'].endswith('-sol'): continue
        A, idx = P.maille(m['nom']); p = A['position']; X, Y = q.lieu(p[:, 0].astype(float), -p[:, 2].astype(float)) if q else (p[:, 0], -p[:, 2]); t = np.stack([X, Y, p[:, 1]], 1)[idx].reshape(-1, 3, 3).astype(float); c = t.mean(1)
        g = np.flatnonzero((c[:, 0] > zone[0]) & (c[:, 0] < zone[2]) & (c[:, 1] > zone[1]) & (c[:, 1] < zone[3]) & ((c[:, 1] > coupe) | (np.abs(c[:, 0]) > 13.6)))
        if len(g): L.append((m, A, idx.reshape(-1, 3)[g])); T.append(t[g])
    T = np.concatenate(T); vus = _voir(T, yeux, n0, bool(q)); r = []; o = n0
    for m, A, idx in L:
        seuil = np.full(len(idx), pixels)
        if fin: seuil[np.linalg.norm(T[o:o + len(idx)].mean(1) - fin[:3], axis=1) < fin[3]] = 1
        g = idx[vus[o:o + len(idx)] >= seuil]; o += len(idx)
        if not len(g): continue
        s, inv = np.unique(g.reshape(-1), return_inverse=True); q = Maille({k: v.shape[1] for k, v in A.items()}); q.idx = [int(v) for v in inv.reshape(-1)]; q.a = {k: v[s].reshape(-1).tolist() for k, v in A.items()}; r.append((m['nom'], m['mat'], q))
    return r


def copies(nom, lot):
    """Poses [x, y, rotation, échelle] du lot de copies `lot` de l'enfant."""
    P = Paquet(nom); i = next(q for q in P.doc['inst'] if q['nom'] == lot); v = P.lire(*i['poses'], '<f4', 0).reshape(-1, 5); return [(float(a), -float(c), float(d), float(e)) for a, _, c, d, e in v]


def trottoirs(nom): return Paquet(nom).doc['sim']['trottoirs']


def joindre(q, m, dos=False):
    """Verse `m` dans `q`. `dos` (T455) : un mur à l'ombre portée passe au ton des murs dos au soleil ; il en prend la normale, sinon le soleil l'éclairerait."""
    n = q.n(); q.idx += [i + n for i in m.idx]; nor = q.a['normal'][:3] if dos else None; k_ = m.n(); [q.a[k].extend(nor * k_ if nor and k == 'normal' else v) for k, v in m.a.items()]


def chevet(F):
    """Le nord de l'église de la Madeleine vu de 300 m et plus : socle, huit colonnes, fronton, toit ; vraies cotes, sans sculpture ni texture."""
    y1 = G.CY + G.D / 2; he = G.SOCLE + G.COL; w = G.W / 2; nu, clair, noir, plomb = (188, 178, 158), (212, 203, 184), (92, 88, 84), (128, 134, 138)
    F.bloc(-G.PODIUM_X, 590, G.PODIUM_X, G.PODIUM_Y1, 0, G.SOCLE, nu, 'hnoe'); F.bloc(-G.CELLA_X, 590, G.CELLA_X, G.CELLA_Y1, G.SOCLE, he, noir, 'noe')
    for k in range(G.NF): F.prisme(-w + G.EC + k * (G.W - 2 * G.EC) / (G.NF - 1), y1 - G.EC, 1.0, 0.86, G.SOCLE, he, 6, clair)
    F.bloc(-w, 590, w, y1, he, G.H_CORNICHE, clair, 'hnoeb'); F.plan([(-w, y1, G.H_CORNICHE), (w, y1, G.H_CORNICHE), (0, y1, G.H_FAITE)], nu, (0, 1, 0))
    for s in (-1, 1): F.plan([(s * w, 590, G.H_CORNICHE), (s * w, y1, G.H_CORNICHE), (0, y1, G.H_FAITE), (0, 590, G.H_FAITE)], plomb, (s * 0.4, 0, 1))


def rue_derriere(nom, O, Fe, rl, porte, rebond, arbres_depuis):
    """La rue du parent `nom` vue de l'enfant, dessinée dans le repère `rl` de celui-ci. `porte` : (x, y) du jeu ; la rue file vers le sud."""
    f = fiches.fiches()[nom]; st, R = f['paquet']['style'], RA.lire(nom); px, py = porte; sud = f['catalogue']['y']
    V = lambda nx, ny: (nx * rl.c + ny * rl.s, ny * rl.c - nx * rl.s)
    M = [(*rl.lieu(*r[:2]), *rl.lieu(*r[2:4]), *V(*r[4:6]), *r[6:]) for r in R['rangees'] if abs(r[0] + r[2]) < 82 and max(r[1], r[3]) < py + 3 and any((px + a - (r[0] + r[2]) / 2) * r[4] + (py + b - (r[1] + r[3]) / 2) * r[5] > 0 for a, b in ((0, 40), (-30, 80), (30, 80)))]     # vue de face, ou de biais du carrefour (T402)
    Q = ReliefRenvoi(O, (1, 1, 1), RENVOI, rebond); FA = Facades(O, Q, rebond)
    for x0, y0, x1, y1, nx, ny, g, m, toit in M:
        L = math.dist((x0, y0), (x1, y1)); at = lambda s: (x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L)
        for sa, sb, h, _ in m or []: FA.occulter(*at(sa), *at(sb), nx, ny, h * st.get('ombre_fronts', 1.0), h * st.get('ombre_fronts', 1.0) + 1.0, 2.0)
    for x0, y0, x1, y1, nx, ny, g, m, toit in M: FA.rangee(x0, y0, x1, y1, nx, ny, 'N', 0, g, maisons=[(*q[:3], int(q[3])) for q in m] if m else None, toit=toit)
    # sol lu dans la feuille de l'enfant, juste derrière la porte : chaussée sur chaussée, trottoir sur trottoir
    sol = Maille({'position': 3, 'normal': 3, 'uv': 2}); xk = st['chaussee']; bas = py - 0.05
    for ya in np.arange(sud, py, 60.0):
        yb = min(py, ya + 60.0)
        for x0, x1, z, u0, u1 in ((-xk, xk, 0.0, -5.0, 5.0), (-14.4, -xk, SLAB_H, -12.5, -9.5), (xk, 14.4, SLAB_H, 9.5, 12.5)):
            sol.face([(*rl.lieu(x, y), z) for x, y in ((x0, ya), (x1, ya), (x1, yb), (x0, yb))], (0, 0, 1), uv=[Fe.uv(*rl.lieu(x, py + y)) for x, y in ((u0, 3), (u1, 3), (u1, 9), (u0, 9))])
    uv = [Fe.uv(*rl.lieu(7.6, py + 4))] * 4
    sol.face([(*rl.lieu(x, y), -0.15) for x, y in ((-42, sud), (42, sud), (42, py - 14), (-42, py - 14))], (0, 0, 1), uv=uv)        # T402 : les rues de côté
    for s in (-1, 1): sol.face([(*rl.lieu(s * xk, y), z) for y, z in ((sud, 0), (py, 0), (py, SLAB_H), (sud, SLAB_H))], (*V(-s, 0), 0), uv=uv)
    H, garde = PL.Houppiers(O), PL.Houppiers(O); W = ReliefRenvoi(O, (1, 1, 1), RENVOI, rebond)
    for x, y, rot, ech in R['arbres']:                                           # tous tirés, dans l'ordre du parent : les mêmes houppiers que les siens
        n0 = len(H.idx); H.arbre(*rl.lieu(x, y), rot - rl.a, ech)
        if y < arbres_depuis: continue
        for i in H.idx[n0:]: garde.idx.append(garde.n()); [garde.a[k].extend(H.a[k][i * t:(i + 1) * t]) for k, t in H.attrs.items()]
        W.prisme(*rl.lieu(x, y), 0.24 * ech, 0.16 * ech, 0, 5.6 * ech, 4, (158, 150, 130))
    chevet(Repere(W, *rl.lieu(0, 0), -rl.a))
    return [dict(nom='repli-' + n, mat=mat, m=m, **k) for n, mat, m, k in [(n, mat, getattr(FA, k), {}) for n, mat, k in RA.VOLETS] + [('arbres', 'z-feuilles', garde, {}), ('eglise', 'vcFlat', W, {}), ('sol', 'z-sol', sol, dict(ombre=1))] if m.tri()]


class Porte(RepereLieu):
    """Repère de la porte du lieu `nom` : origine à la porte, y vers le dedans, x à sa droite ; `sens` -1 : vue du dedans, y vers le dehors."""
    def __init__(self, nom, sens=1):
        c = fiches.fiches()[nom]['catalogue']; super().__init__(c['x'], c['y'], math.degrees(math.atan2(c['ny'] * sens, c['nx'] * sens))); self.retour = RepereLieu(*self.lieu(0, 0), 90.0 - math.degrees(self.a))

    def percer(self, m, large=None, y=0.0, entiers=False):
        """Le maillage (repère du jeu) sans ce qui passe la porte (de `y` m), ou seulement ce qui la passe à moins de `large` m de l'axe.
        `entiers` (T653, `style.traits_entiers`) : seules les pièces d'un seul tenant que la coupe traverse sont retaillées ; les autres gardent
        leurs sommets dans l'ordre (un trait de peinture reste quatre sommets de suite, ce que lisent les essais des profils de rue)."""
        if entiers and m.n():
            n = m.n(); p = np.array(m.a['position'], float).reshape(-1, 3); X, Y = self.lieu(p[:, 0], -p[:, 2]); hors = (Y > y) & ((np.abs(X) < large) if large else True)
            idx = np.array(m.idx, int).reshape(-1, 3); chef = list(range(n))
            def racine(i):
                while chef[i] != i: chef[i] = chef[chef[i]]; i = chef[i]
                return i
            for u, v, w in idx.tolist():
                ru = racine(u)
                for k in (v, w):
                    rk = racine(k)
                    if rk != ru: chef[rk] = ru
            c = np.array([racine(i) for i in range(n)]); ch = np.zeros(n, bool); cd = np.zeros(n, bool); np.logical_or.at(ch, c, hors); np.logical_or.at(cd, c, ~hors); t = c[idx[:, 0]]
            # T654 : une grande pièce du sol passe la coupe sans y avoir de sommet (bande de `large` m entre ses coins) : la boîte de chaque triangle compte
            np.logical_or.at(ch, t, (Y[idx].max(1) > y) & (((X[idx].min(1) < large) & (X[idx].max(1) > -large)) if large else True))
            def sous(g): s, inv = np.unique(idx[g], return_inverse=True); q = Maille(m.attrs); q.idx = [int(i) for i in inv.reshape(-1)]; q.a = {k: np.asarray(m.a[k], float).reshape(n, -1)[s].reshape(-1).tolist() for k in m.a}; return q
            r = sous(~ch[t]); coupe = ch[t] & cd[t]
            if coupe.any(): joindre(r, self.percer(sous(coupe), large, y))
            return r
        self.retour.maille(m); a, b = trancher(m, 'y', y)
        if large:
            for x, k in ((-large, 0), (large, 1)): c = trancher(b, 'x', x); joindre(a, c[k]); b = c[1 - k]
        self.maille(a); return a


def _feuille(P, q, zone, fond, pre):
    """Le sol du voisin dans `zone` (x0, y0, x1, y1 du repère `q`), trottoirs et leur tranche, avec le morceau de sa feuille qu'il lit : maillage, textures, matériau."""
    nom = P.doc['nom']; sol = Maille({'position': 3, 'normal': 3, 'uv': 2})
    A, idx = P.maille(nom + '-sol'); sol.a = {k: v.reshape(-1).tolist() for k, v in A.items()}; sol.idx = idx.tolist(); q.retour.maille(sol)
    for axe, v, k in (('x', zone[0], 1), ('x', zone[2], 0), ('y', zone[1], 1), ('y', zone[3], 0)): sol = trancher(sol, axe, v)[k]
    p = np.array(sol.a['position']).reshape(-1, 3); uv = np.array(sol.a['uv']).reshape(-1, 2); bas = p[:, 1] < 1; M, *_ = np.linalg.lstsq(np.c_[p[bas][:, [0, 2]], np.ones(bas.sum())], uv[bas], rcond=None)
    for m in P.doc['mailles']:                                                   # la tranche des trottoirs, à la couleur du sol qu'elle borde
        if 'bordures' not in m['nom'] or m['nom'].startswith('loin-'): continue      # T651 : pas celles qu'il ne dessine que porte fermée
        B, k = P.maille(m['nom']); t = Maille({'position': 3, 'normal': 3}); t.a = {n: B[n].reshape(-1).tolist() for n in t.attrs}; t.idx = k.tolist(); q.retour.maille(t); b = np.array(t.a['position']).reshape(-1, 3); c = b[k.reshape(-1, 3)].mean(1)
        g = k.reshape(-1, 3)[(c[:, 0] > zone[0]) & (c[:, 0] < zone[2]) & (-c[:, 2] > zone[1]) & (-c[:, 2] < zone[3])]
        if len(g): s, inv = np.unique(g, return_inverse=True); n0 = sol.n(); sol.idx += [n0 + int(i) for i in inv.reshape(-1)]; sol.a['position'] += b[s].reshape(-1).tolist(); sol.a['normal'] += np.array(t.a['normal']).reshape(-1, 3)[s].reshape(-1).tolist(); sol.a['uv'] += (np.c_[b[s][:, [0, 2]], np.ones(len(s))] @ M).reshape(-1).tolist()
    x0, y0, x1, y1 = fond; sol.face([(x0, y0, -0.15), (x1, y0, -0.15), (x1, y1, -0.15), (x0, y1, -0.15)], (0, 0, 1), uv=[tuple((np.array([0.0, -25.0, 1.0]) @ M).tolist())] * 4)     # dessous, la chaussée jusqu'au bout de la vue : pas de vide au pied des façades du fond
    T = {t['nom']: t for t in P.doc['tex']}; W, H = T['sol']['l'], T['sol']['h']; uv = np.array(sol.a['uv']).reshape(-1, 2); a = np.maximum(0, np.floor((uv.min(0) * (W, H) - 2) / 4) * 4).astype(int); z = np.minimum((W, H), np.ceil((uv.max(0) * (W, H) + 2) / 4) * 4).astype(int)
    sol.a['uv'] = ((uv * (W, H) - a) / (z - a)).reshape(-1).tolist(); tex = []
    for n in ('sol', 'sol-c', 'sol-m'):
        t = T[n]; r = W // t['l']; v = P.image(t)[a[1] // r:z[1] // r, a[0] // r:z[0] // r]; tex.append({**{k: w for k, w in t.items() if k != 'o'}, 'nom': pre + n, 'l': v.shape[1], 'h': v.shape[0], 'data': v.tobytes()})
    m = next(m for m in P.doc['mats'] if m['nom'] == 'z-sol'); q.maille(sol); return sol, tex, {**m, 'nom': 'z-' + pre + 'sol', 'tex': {k: pre + v for k, v in m['tex'].items()}}


def _demi(P, t):
    """Une texture du voisin à demi-taille : de sa rue, on ne la voit qu'à plus de 60 m."""
    r = {**{k: v for k, v in t.items() if k != 'o'}, 'l': t['l'] // 2, 'h': t['h'] // 2}
    if t['c']: v = P.image(t).astype(float); r['data'] = np.round((v[::2, ::2] + v[1::2, ::2] + v[::2, 1::2] + v[1::2, 1::2]) / 4).astype(np.uint8).tobytes(); return r
    s = io.BytesIO(); Image.open(io.BytesIO(P.octets(t))).resize((r['l'], r['h']), Image.BOX).save(s, 'WEBP', quality=88, method=6); r['data'] = s.getvalue(); return r


K7 = np.array([(0.8, 0.1, 0.1), (0.1, 0.8, 0.1), (0.1, 0.1, 0.8), (0.34, 0.33, 0.33), (0.45, 0.45, 0.1), (0.1, 0.45, 0.45), (0.45, 0.1, 0.45)])


def cuire(B, F, P, mat, m, q, pas=2.0):
    """T651 : une pièce du voisin sans sa feuille, versée dans `F` en couleurs de sommet. Chaque triangle est recoupé en morceaux de `pas` m (plus grands
    au loin : un quarante-cinquième de la distance à la porte), chacun à la teinte moyenne de ce qu'il montrait de la feuille, à l'éclat du matériau au
    soleil ; l'ombre vient du relief, comme pour le reste du lieu, sauf l'ombre portée d'un mur (`z-mur-ombre`), reprise de son matériau."""
    N = {n['nom']: n for n in P.doc['mats']}; t = next(t for t in P.doc['tex'] if t['nom'] == N[mat]['tex']['map'])
    im = (P.image(t)[..., :3] if t['c'] else np.asarray(Image.open(io.BytesIO(P.octets(t))).convert('RGB'))).astype(float) / 255; im = np.where(im <= 0.04045, im / 12.92, ((im + 0.055) / 1.055) ** 2.4); H, W, _ = im.shape
    soleil = mat.replace('-ombre', '').replace('-dos', ''); soleil = soleil if soleil in N else soleil + '-soleil'; gain = np.array(N.get(soleil, N[mat]).get('coul') or [1, 1, 1], float)
    if mat.startswith('z-mur-ombre'): gain = np.array(N[mat]['coul'], float)
    p, uv, nor = (np.array(m.a[k], float).reshape(-1, c) for k, c in (('position', 3), ('uv', 2), ('normal', 3))); lieu = B.rl.lieu if B.rl else lambda x, y: (x, y); o = lieu(0, 0); C = ReliefRenvoi(B.O, (1, 1, 1), RENVOI, 0.4)
    for tr in np.array(m.idx).reshape(-1, 3):
        g = np.stack([p[tr][:, 0], -p[tr][:, 2], p[tr][:, 1]], 1); d = abs(q.lieu(*g[:, :2].mean(0))[1]); n = int(min(8, max(1, math.ceil(max(np.linalg.norm(g[i] - g[i - 1]) for i in range(3)) / max(pas, d / 45)))))
        L = np.array([(*lieu(x, y), z) for x, y, z in g]); v = nor[tr[0]]; e = lieu(v[0], -v[2]); vers = (e[0] - o[0], e[1] - o[1], v[1])
        for i in range(n):
            for j in range(n - i):
                for w in ([(i, j), (i + 1, j), (i, j + 1)], [(i + 1, j), (i + 1, j + 1), (i, j + 1)]) if i + j < n - 1 else ([(i, j), (i + 1, j), (i, j + 1)],):
                    b = np.array([(1 - (a + c) / n, a / n, c / n) for a, c in w]); s = np.mod(K7 @ (b @ uv[tr]), 1.0)
                    C.plan([tuple(r) for r in (b @ L).tolist()], (im[np.minimum((s[:, 1] * H).astype(int), H - 1), np.minimum((s[:, 0] * W).astype(int), W - 1)].mean(0) * gain).tolist(), vers)
    if B.rl: B.rl.maille(C)
    joindre(F, C)


class Ligne(Porte):
    """T651 : la ligne où le sol change de paquet quand la rue de l'enfant `nom` part en biais de sa porte : en travers de cette rue, dans le repère de
    son dessin (`style.repere`), y le long de la rue ; `sens` -1 : retourné, comme `Porte`."""
    def __init__(self, nom, sens=1):
        x, y, cap = fiches.fiches()[nom]['paquet']['style']['repere']; RepereLieu.__init__(self, x, y, cap + (0 if sens > 0 else 180)); self.retour = RepereLieu(*self.lieu(0, 0), 90.0 - math.degrees(self.a))


def fendre(q, m, y, large=None):
    """T651 : le maillage (repère du jeu) en deux, avant et après `y` m dans le repère `q` (`Porte` ou `Ligne`) ; `large` [x0, x1] : après, seulement
    entre ces abscisses (le cadre de l'enfant, dont la feuille ne va pas plus loin), le reste revient à l'avant."""
    q.retour.maille(m); a, b = trancher(m, 'y', y)
    for x, k in ((large[0], 0), (large[1], 1)) if large else (): c = trancher(b, 'x', x); joindre(a, c[k]); b = c[1 - k]
    q.maille(a); q.maille(b); return a, b


def rubans(q, m, y):
    """T651 : la peinture avant `y` m dans le repère `q`, ruban par ruban (quatre sommets chacun, gardés entiers et dans leur ordre : `percer`
    retaille et renumérote tout le maillage)."""
    p = np.array(m.a['position'], float).reshape(-1, 3); idx = np.array(m.idx).reshape(-1, 3); n = len(p) // 4 * 4
    if n != len(p) or (idx // 4 != idx[:, :1] // 4).any(): return q.percer(m, y=y)
    g = np.repeat(q.lieu(p[:, 0], -p[:, 2])[1].reshape(-1, 4).mean(1) < y, 4); s = np.cumsum(g) - 1; r = Maille(m.attrs)
    r.a = {k: np.asarray(v, float).reshape(len(p), -1)[g].reshape(-1).tolist() for k, v in m.a.items()}; r.idx = [int(i) for i in s[idx[g[idx[:, 0]]]].reshape(-1)]; return r


def murs_du_voisin(nom, rl, pas=0.5):
    """T651 : où le lieu `nom` dessine déjà une façade (ses murs à feuille, hors vues lointaines), en cases de `pas` m du jeu. Rend le test d'un point du
    repère `rl`, à une case près : le lieu d'ici n'y dessine pas de front, celui du voisin reste seul, que sa porte soit ouverte ou non."""
    P = Paquet(nom); pris = set()
    for m in P.doc['mailles']:
        if m.get('modele') or not m['nom'].startswith(nom + '-') or not m['mat'].startswith(('z-mur', 'z-est', 'z-magasin')): continue
        A, idx = P.maille(m['nom']); t = A['position'][idx.reshape(-1, 3)][:, :, :3].astype(float); t = t[np.ptp(t[:, :, 1], axis=1) > 0.5]
        for i, j in ((0, 1), (1, 2), (2, 0)):
            u, v = t[:, i], t[:, j]; n = np.maximum(1, np.ceil(np.hypot(u[:, 0] - v[:, 0], u[:, 2] - v[:, 2]) / (pas / 2)).astype(int))
            for k in range(int(n.max()) + 1 if len(n) else 0):
                f = np.minimum(1.0, k / n)[:, None]; w = u + (v - u) * f; pris.update(zip(np.floor(w[:, 0] / pas).astype(int).tolist(), np.floor(-w[:, 2] / pas).astype(int).tolist()))
    def la(x, y): X, Y = rl.jeu(x, y); i, j = int(X // pas), int(Y // pas); return any((i + a, j + b) in pris for a in (-1, 0, 1) for b in (-1, 0, 1))
    return la


def raccorder(B, mailles, textures, mats, nom, porte, pre, sens, r):
    """Dans le lieu `B` (déjà dans le repère du jeu), son voisin `nom` vu à travers la porte de `porte`, tiré du paquet du voisin. `sens` 1 : l'enfant
    vu du parent. `r` : { zone, sol [x0, y0, x1, y1] dans le repère de la porte, y vers le voisin ; `pixels` ; `yeux` [près, loin, écart] : le
    joueur est partout dans l'aire, à cette distance de la porte et à moins de `écart` m de l'axe ; `fin` (`au_loin`) ; `facades` : prendre son atlas ;
    `fondre` { matériau : matériau } : les verser dans un autre lot, un appel de moins ; `demi` : ses textures absentes d'ici à demi-taille (T455) ;
    `cuit` (T651) : true, tout en couleurs de sommet, devantures comprises, sans aucune feuille du voisin ; ou la liste des matériaux à cuire ;
    `fond` (T652) : où commence le dessous couleur de chaussée (0 : à la porte) ; `sol_ici` : le sol au-delà de la porte reste celui d'ici (`brouillon`), aucune feuille de sol n'est prise ; `ligne` : il change de paquet en travers de
    la rue de l'enfant, à tant de mètres de l'origine de son dessin (`Ligne`), et non le long de la porte ; `pas` : taille des morceaux cuits }."""
    q, P = Porte(porte, sens), Paquet(nom); j = B.rl.jeu; V = lambda x, y: q.lieu(*j(x, y)); N = {n['nom']: n for n in P.doc['mats']}; T = {t['nom']: t for t in P.doc['tex']}
    murs = [(*V(*m[:2]), *V(*m[2:4]), 22.0) for m in B.murs_sol]; murs = [m for m in murs if (m[1] + m[3]) / 2 < 0.5]
    pres, loin, ecart = r['yeux']; X = [b[k] for b in B.aire for k in (0, 2)]; Y = [b[k] for b in B.aire for k in (1, 3)]; pts = [(x, y) for x in np.arange(min(X) - 9, max(X) + 9, 6.0) for y in np.arange(min(Y) - 9, max(Y) + 9, 6.0) if any(dans_boite(b, x, y) for b in B.aire)]
    yeux = [(x, y, z) for x, y in (V(*p) for p in pts) for z in (2.2, 3.4) if -loin < y < -pres and abs(x) < ecart]
    F = ReliefRenvoi(B.O, (1, 1, 1), RENVOI, 0.4); lots = {}
    cuit = r.get('cuit', [])
    for n, mat, m in au_loin(nom, r['zone'], yeux, murs, r['pixels'], r['zone'][1], q, r.get('fin'), sens < 0, boutiques=cuit is True):
        if mat in ('vcFlat', 'vcFlatP'): joindre(F, m)
        elif mat != 'z-feuilles' and (cuit is True or mat in cuit): cuire(B, F, P, mat, m, q, r.get('pas', 2.0))      # les feuilles ajourées gardent leur lot : cuites, ce seraient des plaques opaques
        else: vers = r.get('fondre', {}).get(mat, mat); joindre(lots.setdefault(vers, Maille(m.attrs)), m, 'ombre' in mat and vers.endswith('-dos') and lots[vers].n() > 0)
    for i in P.doc.get('inst', []):                                               # troncs des arbres du voisin, sans leur modèle
        for a, b, _, ech in copies(nom, i['nom']):
            x, y = q.lieu(a, b)
            if r['zone'][0] < x < r['zone'][2] and r['zone'][1] < y < r['zone'][3]: F.prisme(a, b, 0.24 * ech, 0.16 * ech, 0, 5.6 * ech, 4, (158, 150, 130))
    if r.get('sol_ici'): mailles.append(dict(nom=pre + '-volumes', mat='vcFlat', m=F))
    else: sol, tex, mat = _feuille(P, q, r['sol'], [r['zone'][0], r.get('fond', 0.0), *r['zone'][2:]], pre + '-'); textures += tex; mats.append(mat); mailles += [dict(nom=pre + '-sol', mat=mat['nom'], m=sol, ombre=1), dict(nom=pre + '-volumes', mat='vcFlat', m=F)]
    if r.get('facades'):                                                          # l'atlas du voisin, quand il contient les pièces de celui d'ici
        for t in textures:
            if t['nom'] in ('facade', 'facade-m'): t.update({k: v for k, v in T[t['nom']].items() if k != 'o'}, data=P.octets(T[t['nom']]))
    la = {t['nom'] for t in textures}
    for n, m in lots.items():
        mailles.append(dict(nom='%s-%s' % (pre, n[2:]), mat=n, m=m))
        if all(k['nom'] != n for k in mats): mats.append(N[n])
        for t in N[n]['tex'].values():
            if t not in la: la.add(t); textures.append(_demi(P, T[t]) if r.get('demi') else {**{k: v for k, v in T[t].items() if k != 'o'}, 'data': P.octets(T[t])})


def couper(mailles, y, garder, noms):
    """Taille au plan y du jeu les maillages dont le nom contient un des `noms`, et ne garde que leur côté `garder` (0 : sud, 1 : nord)."""
    r = []
    for e in mailles:
        if any(n in e['nom'] for n in noms): e = dict(e, m=trancher(e['m'], 'y', y)[garder])
        if e['m'].tri(): r.append(e)
    return r


PRES = 34.0                                                                      # au-delà, le modèle d'un tronc est lui-même un prisme


def troncs_proches(v):
    """T442 : les arbres du voisin à moins de `PRES` m derrière la porte, en vraies copies du modèle d'ici (des prismes à quatre pans se voyaient de
    tout près). Porte ouverte, le voisin pose les mêmes au même endroit."""
    y = fiches.fiches()[v['nom']]['catalogue']['y']; return [round(q, 4) for a, b, r, e in copies(v['nom'], 'platanes') if v['zone'][0] < a < v['zone'][2] and b - y <= PRES for q in (a, 0.0, -b, r, e)]


def poser_au_loin(B, mailles, v):
    """Coupe le lieu `B` à la porte de son enfant (`style.voisin` = { nom, zone, pixels }) et ajoute ce qu'on voit de lui derrière."""
    nom = v['nom']; c = fiches.fiches()[nom]['catalogue']; y = c['y']; loin = 'loin-%s-' % nom
    sol = trancher(next(e['m'] for e in mailles if e['nom'] == B.nom + '-sol'), 'y', y)[1]
    mailles = couper(couper(mailles, y, 0, [B.nom + '-' + k for k in ('sol', 'bordures', 'peinture')]), y + 1.2, 0, [B.nom + '-mobilier'])   # une pièce à cheval sur la porte reste entière
    uv = B.Fe.uv(0.0, y + 45.0)
    for x0, y0, x1, y1 in v['dehors']: sol.face([(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)], (0, 0, 1), uv=[uv] * 4)     # la chaussée hors du cadre
    for x0, y0, x1, y1, nx, ny in B.aretes:                                       # la tranche des trottoirs : sans elle, un trait de vide
        if (y0 + y1) / 2 > y: sol.face([(x0, y0, 0), (x1, y1, 0), (x1, y1, SLAB_H), (x0, y0, SLAB_H)], (nx, ny, 0), uv=[uv] * 4)
    murs = [(*r[:4], min(q[2] for q in r[7]) if r[7] else 20.0) for r in B.rangees]
    yeux = [(x, y - d, z) for d, z, X in ((5, 2.2, (-12, -6, 0, 6, 12)), (22, 2.6, (-12, -4, 4, 12)), (45, 2.6, (-11, 0, 11)), (90, 3.0, (-10, 0, 10)), (180, 3.0, (0,))) for x in X]
    F = ReliefRenvoi(B.O, (1, 1, 1), RENVOI, 0.4); lots = {}
    for n, mat, m in au_loin(nom, v['zone'], yeux, murs, v.get('pixels', 20), v['coupe'], avec_loin=True):
        if mat in ('vcFlat', 'vcFlatP'): joindre(F, m)
        else: joindre(lots.setdefault('z-mur-dos' if mat == 'z-mur-dos-b' else mat, Maille(m.attrs)), m)      # T442 : 18 triangles d'un ton voisin ne valent pas un appel
    for a, b, _, ech in copies(nom, 'platanes'):
        if b - y > PRES and v['zone'][0] < a < v['zone'][2] and b < v['zone'][3] and abs(a) < 16 + (b - y) * 0.6: F.prisme(a, b, 0.24 * ech, 0.16 * ech, 0, 5.6 * ech, 4, (158, 150, 130))
    for x0, y0, x1, y1, h in v.get('fonds', []): F.plan([(x0, y0, 0), (x1, y1, 0), (x1, y1, h), (x0, y0, h)], (74, 68, 60), (y1 - y0, x0 - x1, 0))     # T442 : derrière des boutiques trop petites pour être gardées, pas de ciel
    P = ReliefRenvoi(B.O, (1, 1, 1), RENVOI, 0.4); RA.barriere(P, -14.2, 14.1, y + 0.45)
    return mailles + [dict(nom=loin + 'sol', mat='z-sol', m=sol, ombre=1), dict(nom=loin + 'volumes', mat='vcFlat', m=F)] + [dict(nom=loin + mat[2:], mat=mat, m=m) for mat, m in lots.items()] + [dict(nom='porte-' + nom, mat='vcFlat', m=P)]
