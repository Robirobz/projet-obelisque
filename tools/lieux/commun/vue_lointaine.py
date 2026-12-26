"""Le voisin vu de loin quand il n'est pas là, pour une chaîne sans murs (T499, contrat : docs/lieux/moteur.md, « Chained zones »).

Les triangles sortent du paquet même du voisin, à leur place et avec leurs matériaux : à l'ouverture de la porte rien ne change de forme ni de
teinte. Seuls ceux qu'on voit d'une des `poses` y sont, et ses images sont réduites `k` fois (de loin, un point d'image par pixel d'écran).
Construire le voisin d'abord ; `loin-*`, `repli-*` et `porte*` du voisin ne sont jamais repris : deux constructions croisées se posent en un tour."""
import io, json, math, os

import numpy as np
from PIL import Image

import voisin as V
from zones_tuileries_feuil import BANDES
from zones_outils import Maille, trancher


FE_BANDES = dict(BANDES)                                                             # celles du jardin : `carrousel` pose les siennes dans le module


def _reduite(P, t, k, nom):
    """La texture `t` du paquet `P`, `k` fois plus petite."""
    l, h = max(2, t['l'] // k), max(2, t['h'] // k); r = {**{a: b for a, b in t.items() if a != 'o'}, 'nom': nom, 'l': l, 'h': h}
    if t['type']:
        im = Image.open(io.BytesIO(P.octets(t))); s = io.BytesIO(); im.resize((l, h), Image.LANCZOS).save(s, 'WEBP', quality=72, method=6, exact=im.mode == 'RGBA'); return {**r, 'data': s.getvalue()}
    a = P.image(t); C = [np.asarray(Image.fromarray(a[..., i]).resize((l, h), Image.BOX)) for i in range(a.shape[2])]; return {**r, 'data': np.stack(C, 2).tobytes()}


def vus(T, poses, murs=()):
    """Pour chaque triangle, ses pixels à la pose qui le montre le mieux, rapportés à ce qu'elle demande : gardé à 1 ou plus. `poses` :
    [(x, y, cap en degrés, pixels)] ; `murs` : quadrilatères (quatre points) d'ici, qui cachent."""
    M = np.array([t for a, b, c, d in murs for t in ((a, b, c), (a, c, d))], float).reshape(-1, 3, 3); n0 = len(M); Q = np.concatenate([M, T]); part = np.zeros(len(T))
    for x, y, cap, px in poses:
        c, s = math.cos(math.radians(cap)), math.sin(math.radians(cap)); D = Q - np.array([x, y, 2.9])
        part = np.maximum(part, V._voir(np.stack([D[..., 0] * s - D[..., 1] * c, D[..., 0] * c + D[..., 1] * s, D[..., 2]], 2), [(0, 0, 0)], n0)[n0:] / px)
    return part


def poser(mailles, textures, mats, nom, pre, poses, k=4, murs=(), sans=(), zone=None, sol=None, k_sol=4, modeles=(), plus=None, en='', uni=None, entiers=()):
    """Ajoute aux listes du paquet d'ici la vue du voisin `nom`, en maillages `<pre>-*`. `sans` : débuts des noms de maillages laissés ; `zone` :
    (x0, y0, x1, y1) à prendre ; `sol` : (x0, x1), le sol du voisin entre ces deux plans ; `modeles` : [(modèle, copies)] cuits à leur place, sans
    leur matériau ; `en` : un matériau qui prend aussi les faces des siens de même image (un appel au lieu de trois), chacune à la clarté qui domine, et avec `uni` (u, v) les volumes, à la teinte de ce point ; `plus` : volumes joints ;
    `entiers` : maillages gardés tels quels (deux verres au même plan se cachent l'un l'autre). Rend le nombre de triangles."""
    P = V.Paquet(nom); L, T = [], []; ici = {m['nom']: m for m in P.doc['mats']}; tex = {t['nom']: t for t in P.doc['tex']}; lots = {}; total = 0
    for m in P.doc['mailles']:
        n = m['nom']
        if m.get('modele') or n.endswith('-sol') or 'bordures' in n or n.startswith(('loin-', 'repli', 'porte', *sans)): continue
        A, idx = P.maille(n); p = A['position'].astype(float); t = np.stack([p[:, 0], -p[:, 2], p[:, 1]], 1)[idx].reshape(-1, 3, 3); g = np.arange(len(t))
        if zone: c = t.mean(1); g = np.flatnonzero((c[:, 0] > zone[0]) & (c[:, 0] < zone[2]) & (c[:, 1] > zone[1]) & (c[:, 1] < zone[3]))
        if len(g): L.append((m, A, idx.reshape(-1, 3)[g])); T.append(t[g])
    for n, lot in modeles:
        i = next(q for q in P.doc['inst'] if q['nom'] == lot); A, idx = P.maille(n)
        for a, z, b, rot, e in P.lire(*i['poses'], '<f4', 0).reshape(-1, 5).astype(float):
            c, s = math.cos(rot), math.sin(rot); R = np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]]); B = {**A, 'position': A['position'] @ R * e + (a, z, b), 'normal': A['normal'] @ R}; p = B['position']
            L.append(({'nom': n, 'mat': 'vcFlat', 'ordre': 0}, B, idx.reshape(-1, 3))); T.append(np.stack([p[:, 0], -p[:, 2], p[:, 1]], 1)[idx].reshape(-1, 3, 3))
    if plus: lots['vcFlat'] = [plus, 0]
    v = vus(np.concatenate(T), poses, murs); o = 0
    def verser(mat, A, idx, ordre):
        s, inv = np.unique(idx.reshape(-1), return_inverse=True); q = Maille({a: b.shape[1] for a, b in A.items()}); q.a = {a: b[s].reshape(-1).tolist() for a, b in A.items()}; q.idx = [int(i) for i in inv.reshape(-1)]
        V.joindre(lots.setdefault(mat, [Maille(q.attrs), ordre])[0], q)
    for m, A, idx in L:
        if uni and m['mat'] in ('vcFlat', 'vcFlatP'): n = len(A['position']); A, m = {'position': A['position'], 'normal': A['normal'], 'uv': np.full((n, 2), uni, 'f4'), 'aFen': np.zeros((n, 4), 'f4')}, {**m, 'mat': en}
        g = idx if m['nom'] in entiers else idx[v[o:o + len(idx)] >= 1]; o += len(idx); total += len(g)
        if len(g): verser('vcFlat' if m['mat'] == 'vcFlatP' else en if en and ici.get(m['mat'], {}).get('tex') == ici[en]['tex'] else m['mat'], A, g, m['ordre'])
    if sol:
        A, idx = P.maille(nom + '-sol'); m = Maille({a: b.shape[1] for a, b in A.items()}); m.a = {a: b.reshape(-1).tolist() for a, b in A.items()}; m.idx = idx.tolist()
        lots['z-sol'] = [trancher(trancher(m, 'x', sol[0])[1], 'x', sol[1])[0], 0]
    la = {t['nom'] for t in textures}
    for mat, (m, ordre) in lots.items():
        if mat not in ici: mailles.append(dict(nom=pre + '-volumes', mat=mat, m=m, plans=1)); continue
        d, court = ici[mat], mat[2:]; noms = {}
        for u, t in d['tex'].items():
            noms[u] = '%s-%s' % (pre, t)
            if noms[u] not in la: la.add(noms[u]); textures.append(_reduite(P, tex[t], (k_sol if mat == 'z-sol' else k) if tex[t]['l'] > 64 else 1, noms[u]))
        mats.append({**d, 'nom': 'z-%s-%s' % (pre, court), 'tex': noms}); mailles.append(dict(nom='%s-%s' % (pre, court), mat='z-%s-%s' % (pre, court), m=m, plans=1, ordre=ordre, **({'ombre': 1} if mat == 'z-sol' else {})))
    return total


def obelisque():
    """L'obélisque de la place aux cotes de `decor/monuments.ts`, sans gravure : l'axe se ferme dessus à 700 m et plus."""
    from jardin import Volumes
    m = Volumes(); m.bloc(-4.6, -4.6, 4.6, 4.6, 0, 1.0, (190, 186, 175), 'hsnoe'); m.bloc(-2.1, -2.1, 2.1, 2.1, 1.0, 5.7, (158, 153, 146), 'hsnoe')
    m.prisme(0, 0, 1.78, 1.08, 5.7, 27.7, 4, (196, 160, 134)); m.prisme(0, 0, 1.08, 0.02, 27.7, 29.6, 4, (222, 178, 78)); return m


def foire(m):
    """La grande roue et le haut du grand huit du jardin (`foire_loin.json`, relevé du jeu par `t505-foire-loin.test.mjs`), à deux faces, versés dans `m` : à 350 m et
    plus, seul dépasse des bosquets ce qui est à plus de 5 m."""
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foire_loin.json'))); q = d['roue']; X, Y, Z, R, n = q['x'], q['y'], q['z'], q['r'], q['n']; creme, rouge, or_ = (245, 236, 214), (217, 36, 60), (240, 180, 41)
    def lame(a, b, e, c, n_):
        for s in (-1, 1): m.plan([tuple(p[i] + k * e[i] for i in range(3)) for p, k in ((a, -1), (b, -1), (b, 1), (a, 1))], c, tuple(s * v for v in n_))
    P = lambda k, r: (X + r * math.sin(2 * math.pi * k / n), Y, Z - r * math.cos(2 * math.pi * k / n))
    for k in range(n):
        a, b = P(k, R), P(k + 1, R); lame(a, b, (0, 1.35, 0), creme, ((a[0] + b[0]) / 2 - X, 0, (a[2] + b[2]) / 2 - Z)); a, b = P(k, R - 1), P(k + 1, R - 1); u = ((a[0] + b[0]) / 2 - X, 0, (a[2] + b[2]) / 2 - Z); h = math.hypot(u[0], u[2]); lame(a, b, (u[0] / h * 0.9, 0, u[2] / h * 0.9), rouge, (0, 1, 0))
        if k % 2 == 0: a = P(k, R - 1); w = ((a[2] - Z) / (R - 1) * 0.13, 0, -(a[0] - X) / (R - 1) * 0.13); lame((X, Y, Z), a, w, creme, (0, 1, 0))
        a = P(k, R); m.bloc(a[0] - 0.95, Y - 0.75, a[0] + 0.95, Y + 0.75, a[2] - q['pend'], a[2] - q['pend'] + 0.85, creme, 'snoeb'); m.bloc(a[0] - 1.1, Y - 0.9, a[0] + 1.1, Y + 0.9, a[2] - 0.35, a[2], or_ if k % 2 else rouge, 'hsnoe')
    for s in (-1, 1): [lame((X + c * 9, Y + s * 3, 0), (X, Y + s * 2.1, Z), (0.38, 0, 0), creme, (0, 1, 0)) for c in (-1, 1)]
    for a, b in zip(d['voie'], d['voie'][1:] + d['voie'][:1]):
        if max(a[2], b[2]) > 5: h = math.dist(a[:2], b[:2]) or 1.0; nx, ny = (b[1] - a[1]) / h, (a[0] - b[0]) / h; lame(a, b, (0, 0, 0.28), rouge, (nx, ny, 0)); lame(a, b, (nx * 0.6, ny * 0.6, 0), creme, (0, 0, 1))
    for x, y, z in d['pieds']:
        if z > 6: lame((x, y, 4), (x, y, z), (0.2, 0, 0), creme, (0, 1, 0)); lame((x, y, 4), (x, y, z), (0, 0.2, 0), creme, (1, 0, 0))
    return m


def jardin(poses, bandes, haut, m):
    """Les bosquets taillés du jardin vus du Carrousel : leurs triangles mêmes, posés sur l'atlas d'ici (`bandes`, `haut` : ses rangs et sa hauteur ; mêmes images que là-bas) ;
    murets et mobilier versés dans `m`. Rend la maille des feuillages."""
    P = V.Paquet('tuileries'); L, T = [], []
    for n in ('tuileries-feuillage', 'tuileries-feuillage-est', 'tuileries-pierre', 'tuileries-pierre-est', 'tuileries-mobilier-est'):
        A, idx = P.maille(n); p = A['position'].astype(float); idx = idx.reshape(-1, 3); L.append((n, A, idx)); T.append(np.stack([p[:, 0], -p[:, 2], p[:, 1]], 1)[idx])
    v = vus(np.concatenate(T), poses); o = 0; G = None; H0 = next(t['h'] for t in P.doc['tex'] if t['nom'] == 'atlas')
    for n, A, idx in L:
        g = idx[v[o:o + len(idx)] >= 1]; o += len(idx); feuille = 'feuillage' in n
        if feuille:
            y = A['uv'][g].mean(1)[:, 1] * H0; ici = np.zeros(len(g), int) - 1; noms = list(FE_BANDES)
            for k, b in enumerate(noms): ici[(y >= FE_BANDES[b][0]) & (y < FE_BANDES[b][0] + FE_BANDES[b][1])] = k
            garde = np.array([k >= 0 and noms[k] in bandes for k in ici]); g, ici = g[garde], ici[garde]
        q = Maille({a: b.shape[1] for a, b in A.items()}); q.a = {a: b[g.reshape(-1)].reshape(-1).tolist() for a, b in A.items()}
        if feuille:
            uv = A['uv'][g].astype(float)
            for k, b in enumerate(noms):
                w = ici == k
                if w.any(): y0, h, _ = FE_BANDES[b]; y1, h1, _ = bandes[b]; uv[w, :, 1] = (y1 + 1.5 + np.clip((uv[w, :, 1] * H0 - y0 - 1.5) / (h - 3), 0, 1) * (h1 - 3)) / haut
            uv[..., 0] -= np.floor(uv[..., 0].min(1))[:, None]; q.a['uv'] = uv.reshape(-1).tolist()
        # sommets communs réunis
        M = np.concatenate([np.round(np.array(q.a[a]).reshape(-1, q.attrs[a]) * 2048) for a in q.a], 1); _, i, inv = np.unique(M, axis=0, return_index=True, return_inverse=True); q.a = {a: np.array(b).reshape(-1, q.attrs[a])[i].reshape(-1).tolist() for a, b in q.a.items()}; q.idx = [int(k) for k in inv.reshape(-1)]
        if feuille: G = q if G is None else (V.joindre(G, q), G)[1]
        else: V.joindre(m, q)
    return G


def porche(x, y, nx, ny, demi, haut):
    """Quatre écrans autour d'une ouverture de `demi` m de part et d'autre de (x, y) et de `haut` m : ce qu'on voit au travers seulement."""
    P = lambda a, z: (x - ny * a, y + nx * a, z); Q = lambda a, b, z0, z1: [P(a, z0), P(b, z0), P(b, z1), P(a, z1)]
    # par bandes de 3 m : un écran dont un coin est derrière l'œil n'est pas dessiné
    return [Q(-demi, demi, haut + z, haut + z + 3) for z in range(0, 42, 3)] + [Q(k * demi + min(0, k) * 3 + k * a, k * demi + max(0, k) * 3 + k * a, z, z + 3) for k in (-1, 1) for a in range(0, 90, 3) for z in range(0, 48, 3)]


def arbres_loin(nom, lot, pre):
    """Les arbres du voisin en images entières (`arbre-loin`), à leur place."""
    P = V.Paquet(nom); i = next(q for q in P.doc['inst'] if q['nom'] == lot); return dict(nom=pre, modele='arbre-loin', poses=[round(float(v), 4) for v in P.lire(*i['poses'], '<f4', 0)])
