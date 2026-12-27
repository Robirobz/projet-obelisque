"""T600 (docs/lieux/moteur.md, « Gate annexes ») : le paquet annexe d'un passage, et la découpe du bout fermé du paquet principal.

  python3 tools/lieux/lieu.py <nom> --annexes      # sur le paquet principal déjà construit, en quelques secondes

Deux choses, depuis le paquet principal tel qu'il est : ses triangles au-delà de la porte sont rangés à la fin de leurs indices
(`coupes`, que le moteur ne dessine plus quand l'annexe les remplace : même image, pas un appel de plus) ; puis l'annexe
`<nom>-<voisin>-v<n>.txt` est écrite : barrière, vue lointaine du voisin tirée de son paquet, et les seules textures que le paquet
principal n'a pas déjà. Relancer refait la même découpe. Le paquet du voisin doit être construit."""
import base64, json, math, os, struct, sys, zlib

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI, os.path.join(ICI, '..', '..', 'map')]
import numpy as np

import fiches
import raccord as RA
import voisin as VS
import zones as Z
from repere import Repere, RepereLieu
from zones_outils import Ombres, ReliefRenvoi
from facades import RENVOI

OCTETS, TEXTURES = 400_000, 4 * 1024 * 1024                                       # plafonds d'une fiche, toutes annexes comprises
SOL = ('z-sol', 'z-bordure', 'z-peinture')                                        # coupés au plan de la porte ; le reste part triangle par triangle


def cle(a): return a['voisin'] + ('-' + a['porte'] if a.get('porte') else '')


def passage(nom, a, F):
    """La porte (x, y, nx, ny), direction de `nom` vers le voisin."""
    c, v, p = F[nom]['catalogue'], F[a['voisin']]['catalogue'], a.get('porte')
    if not p and v.get('parent') == nom: return v['x'], v['y'], v['nx'], v['ny']
    if not p and c.get('parent') == a['voisin']: return c['x'], c['y'], -c['nx'], -c['ny']
    for l in v.get('liens', []):
        if l['avec'] == nom and l.get('nom') == p: return l['x'], l['y'], l['nx'], l['ny']
    for l in c.get('liens', []):
        if l['avec'] == a['voisin'] and l.get('nom') == p: return l['x'], l['y'], -l['nx'], -l['ny']
    raise SystemExit('%s : aucune porte vers %s' % (nom, cle(a)))


# ---------------------------------------------------------------- le paquet principal

def lire(chemin):
    brut = zlib.decompress(base64.b64decode(open(chemin, 'rb').read())[4:]); n = struct.unpack('<I', brut[4:8])[0]
    return json.loads(brut[8:8 + n]), brut[8 + n:]


def tableau(binaire, o, n, fmt, plans):
    """Un tableau du paquet ; `plans` : octets rangés en autant de plans (`zones.paquet`)."""
    v = np.frombuffer(binaire, np.uint8, n * np.dtype(fmt).itemsize, o)
    return (v.reshape(plans, -1).T.reshape(-1) if plans else v).copy().view(fmt)


def ecrire(doc, ancien, neufs, chemin):
    """Réécrit le paquet : les tableaux des maillages de `neufs` {nom: (attributs, indices)}, les autres octets tels quels."""
    out = bytearray()
    def poser(data):
        o = len(out); out.extend(data); out.extend(b'\0' * (-len(data) % 4)); return o
    def plans(v, c): b = v.tobytes(); return b''.join(b[k::c] for k in range(c)) if c else b
    for m in doc['mailles']:
        pl, large = bool(m.get('plans')), 4 if m['u32'] else 2
        if m['nom'] in neufs:
            A, idx = neufs[m['nom']]; nv = len(next(iter(A.values()))); m['u32'] = nv >= 65536; m['tri'] = len(idx)
            for k, v in A.items():
                c = v.shape[1]; m['att'][k] = [poser(plans(v.astype('<f4').reshape(-1), 4 * c if pl else 0)), v.size, c]
            v = idx.reshape(-1).astype('<u4' if m['u32'] else '<u2'); m['idx'] = [poser(plans(v, (4 if m['u32'] else 2) if pl else 0)), v.size]
        else:
            for k, (o, n, c) in m['att'].items(): m['att'][k] = [poser(ancien[o:o + 4 * n]), n, c]
            o, n = m['idx']; m['idx'] = [poser(ancien[o:o + large * n]), n]
    for t in doc['tex']: o, n = t['o']; t['o'] = [poser(ancien[o:o + n]), n]
    for i in doc.get('inst', []): o, n = i['poses']; i['poses'] = [poser(ancien[o:o + 4 * n]), n]
    j = json.dumps(doc, separators=(',', ':'), ensure_ascii=False).encode('utf-8'); j += b' ' * (-len(j) % 4)
    brut = b'ZON1' + struct.pack('<I', len(j)) + j + bytes(out)
    b64 = base64.b64encode(struct.pack('<I', len(brut)) + zlib.compress(brut, 9)); open(chemin, 'wb').write(b64); return len(b64)


def couper_plan(A, tris, d):
    """Les triangles `tris` à cheval sur le plan d = 0 sont partagés (attributs interpolés) : même image. Rend (attributs, triangles)."""
    V = {k: list(v) for k, v in A.items()}; d = list(d); neufs, T = {}, []
    def entre(i, j):
        k = (min(i, j), max(i, j))
        if k not in neufs:
            a, b = k; t = d[a] / (d[a] - d[b]); neufs[k] = len(d); d.append(0.0)
            for n, v in V.items(): v.append(v[a] + (v[b] - v[a]) * t)
        return neufs[k]
    for t in tris:
        s = [d[i] for i in t]
        if max(s) <= 1e-3 or min(s) >= -1e-3: T.append(tuple(t)); continue
        for signe in (1, -1):
            P = []
            for k in range(3):
                i, j = t[k], t[(k + 1) % 3]
                if signe * d[i] >= 0: P.append(i)
                if d[i] * d[j] < 0: P.append(entre(i, j))
            T += [(P[0], P[k], P[k + 1]) for k in range(1, len(P) - 1)]
    return {k: np.array(v, 'f4').reshape(len(d), -1) for k, v in V.items()}, np.array(T, int).reshape(-1, 3)


def decouper(nom, fiche, F, chemin):
    """Range à la fin de chaque maillage ce que chaque annexe remplace. Rend le document écrit."""
    doc, binaire = lire(chemin); neufs = {}
    portes = [(cle(a), passage(nom, a, F), {'depuis': a.get('sol', (0, 0))[1], **a.get('coupe', {})}, a.get('retirer', [])) for a in fiche['paquet']['annexes']]
    def dedans(q, porte):
        _, (gx, gy, nx, ny), c, boites = porte; d = (q[..., 0] - gx) * nx + (q[..., 1] - gy) * ny; l = (q[..., 1] - gy) * nx - (q[..., 0] - gx) * ny
        r = (d > c['depuis']) & (d < c.get('long', 150.0)) & (np.abs(l) < c.get('large', 16.0))
        for x0, y0, x1, y1 in boites: r |= (q[..., 0] >= x0) & (q[..., 0] <= x1) & (q[..., 1] >= y0) & (q[..., 1] <= y1)
        return r
    for m in doc['mailles']:
        m.pop('coupes', None)
        if m.get('modele') or m['nom'].startswith(('porte', 'repli-', 'loin-')): continue
        pl = bool(m.get('plans')); size = 4 if m['u32'] else 2
        A = {k: tableau(binaire, o, n, '<f4', 4 * c if pl else 0).reshape(-1, c) for k, (o, n, c) in m['att'].items()}
        idx = tableau(binaire, *m['idx'], '<u%d' % size, size if pl else 0).astype(int).reshape(-1, 3)
        jeu = lambda P: np.stack([P[:, 0], -P[:, 2]], 1)
        segments, reste, change = [], idx, False
        for porte in portes:
            q = jeu(A['position']); gx, gy, nx, ny = porte[1]; gx, gy = gx + nx * porte[2]['depuis'], gy + ny * porte[2]['depuis']
            if m['mat'].startswith(SOL):
                d = (q[:, 0] - gx) * nx + (q[:, 1] - gy) * ny; pres = dedans(q[reste].mean(1), porte) | dedans(q, porte)[reste].any(1)
                if pres.any():
                    n0 = len(A['position']); A, coupes = couper_plan(A, reste[pres], d); reste = np.concatenate([reste[~pres], coupes]); change |= len(A['position']) > n0; q = jeu(A['position'])
            ici = dedans(q[reste].mean(1), porte)
            if ici.any(): segments.append((porte[0], reste[ici])); reste = reste[~ici]; change = True
        if change:
            neufs[m['nom']] = (A, np.concatenate([reste, *(s for _, s in segments)]))
            if segments: m['coupes'] = [[k, len(s)] for k, s in segments]
    # les solides au-delà de la porte et hors de l'aire : personne ne les atteint aujourd'hui, et le voisin ouvert dessine autre chose là
    aire = doc['sim']['aire']
    marge = min(p[2].get('marge', 0.5) for p in portes)                              # T601 : `coupe.marge` 0 ôte aussi ce qui borde l'aire sans y être (des chaînes en travers du passage)
    def marche(s):
        for x, y, a, b, *t in aire:
            c, si = math.cos(math.radians(t[0] if t else 0)), math.sin(math.radians(t[0] if t else 0)); u, v = (s['x'] - x) * c + (s['y'] - y) * si, -(s['x'] - x) * si + (s['y'] - y) * c
            if abs(u) <= a + marge and abs(v) <= b + marge: return True
        return False
    avant = len(doc['sim']['solides'])
    doc['sim']['solides'] = [s for s in doc['sim']['solides'] if marche(s) or not any(dedans(np.array([s['x'], s['y']]), p) for p in portes)]
    doc['version'] = fiche['paquet']['version']
    octets = ecrire(doc, binaire, neufs, os.path.join(fiches.SORTIE, fiches.nom_paquet(nom, fiche)))
    print('%s : %d octets ; triangles coupés %s ; %d solides ôtés au-delà d\'une porte' % (nom, octets, {p[0]: sum(n for m in doc['mailles'] for k, n in m.get('coupes', []) if k == p[0]) for p in portes}, avant - len(doc['sim']['solides'])))
    return doc, lire(os.path.join(fiches.SORTIE, fiches.nom_paquet(nom, fiche)))[1]


# ---------------------------------------------------------------- l'annexe

class _Porte(VS.Porte):
    """La porte d'une annexe, lien compris : origine à la porte, y vers le voisin."""
    def __init__(self, x, y, nx, ny): RepereLieu.__init__(self, x, y, math.degrees(math.atan2(ny, nx))); self.retour = RepereLieu(*self.lieu(0, 0), 90.0 - math.degrees(self.a))


class _Lieu:
    """Ce que `voisin.raccorder` lit d'un lieu en construction, repris de la fiche : repère du jeu, aire, façades connues, ombres."""
    def __init__(self, nom, fiche):
        self.rl = type('R', (), {'jeu': staticmethod(lambda x, y: (x, y))})(); self.O = Ombres()
        self.aire = [[x - a, y - b, x + a, y + b, *t] for x, y, a, b, *t in fiche['catalogue']['aire']]
        self.murs_sol = [r[:4] for r in RA.avant(nom)['rangees']]


def empreinte_tex(doc, binaire, t): o, n = t['o']; return (t['l'], t['h'], t['c'], t.get('plans', 0), bytes(binaire[o:o + n]))


def annexe(nom, fiche, F, a, principal):
    doc, binaire = principal; k = cle(a); q = _Porte(*passage(nom, a, F)); pre = 'loin-' + k
    enfant = F[a['voisin']]['catalogue'].get('parent') == nom or any(l['avec'] == nom for l in F[a['voisin']]['catalogue'].get('liens', []))
    mailles, textures, mats = [], [], []
    if 'zone' in a:
        VS.raccorder(_Lieu(nom, fiche), mailles, textures, mats, a['voisin'], q, pre, 1 if enfant else -1, a)
        mailles = [e for e in mailles if e['nom'][len(pre) + 1:] not in a.get('sans', [])]           # pièces laissées pour tenir les appels et les triangles
    P = ReliefRenvoi(Ombres(), (1, 1, 1), RENVOI, 0.4); RA.barriere(Repere(P, q.x, q.y, q.a), *a['barriere']); mailles.append(dict(nom='porte-' + k, mat='vcFlat', m=P))
    mailles = [e for e in mailles if e['m'].tri()]
    for e in mailles:                                                             # mêmes paliers qu'un paquet : il se comprime d'autant mieux
        e['plans'] = 1; f = e['mat'] in ('z-ajoure', 'z-feuilles'); pas = {'position': 64 if f else 512, 'normal': 128, 'uv': 2048 if f else 8192, 'color': 64 if f else 256}
        for n, v in e['m'].a.items():
            if n in pas and not e['nom'].endswith('-sol'): e['m'].a[n] = (np.round(np.asarray(v) * pas[n]) / pas[n]).tolist()
    # textures partagées par leur contenu avec le paquet principal : l'annexe les nomme comme lui et ne les porte pas
    la = {empreinte_tex(doc, binaire, t): t['nom'] for t in doc['tex']}; nom_de, gardees = {}, []
    for t in textures:
        data = b''.join(t['data'][i::t['c']] for i in range(t['c'])) if t.get('plans') else bytes(t['data'])
        deja = la.get((t['l'], t['h'], t['c'], t.get('plans', 0), data))
        if deja: nom_de[t['nom']] = deja
        else: gardees.append(t)
    mats = [{**m, 'tex': {u: nom_de.get(v, v) for u, v in m['tex'].items()}} for m in mats if any(e['mat'] == m['nom'] for e in mailles)]
    utiles = {v for m in mats for v in m['tex'].values()}; gardees = [t for t in gardees if t['nom'] in utiles]
    mats = [m for m in mats if m not in doc['mats']]
    zone = '%s-%s' % (nom, k)
    b64, _ = Z.paquet(zone, a['version'], {'aire': [], 'solides': [], 'trottoirs': []}, {'gens': [], 'garees': [], 'mobilier': []}, mailles, gardees, mats)
    dest = os.path.join(fiches.SORTIE, '%s-v%d.txt' % (zone, a['version'])); open(dest, 'wb').write(b64)
    gpu = sum(t['l'] * t['h'] * (t['c'] or 4) * 4 / 3 for t in gardees)
    print('%s : %d octets, textures %.2f Mio (%d partagées), %d triangles : %s' % (os.path.basename(dest), len(b64), gpu / 1048576, len(nom_de), sum(e['m'].tri() for e in mailles), ', '.join('%s %d' % (e['nom'], e['m'].tri()) for e in mailles)))
    return len(b64), gpu


def construire(nom):
    F = fiches.fiches(); fiche = F[nom]; chemin = os.path.join(fiches.SORTIE, fiches.nom_paquet(nom, fiche))
    if not os.path.exists(chemin):                                                # nouvelle version : découpe du dernier paquet construit
        v = next((v for v in range(fiche['paquet']['version'] - 1, 0, -1) if os.path.exists(os.path.join(fiches.SORTIE, '%s-v%d.txt' % (nom, v)))), None)
        if v is None: raise SystemExit('%s : paquet principal absent, le construire d\'abord' % nom)
        os.rename(os.path.join(fiches.SORTIE, '%s-v%d.txt' % (nom, v)), chemin)
    principal = decouper(nom, fiche, F, chemin)
    totaux = [annexe(nom, fiche, F, a, principal) for a in fiche['paquet']['annexes']]
    fiches.empreinte(nom, fiche)
    octets, gpu = sum(o for o, _ in totaux), sum(g for _, g in totaux)
    if octets > OCTETS or gpu > TEXTURES: raise SystemExit('%s : annexes AU-DESSUS DU PLAFOND (%d octets sur %d, %.2f Mio sur 4)' % (nom, octets, OCTETS, gpu / 1048576))


if __name__ == '__main__':
    construire(sys.argv[1])
