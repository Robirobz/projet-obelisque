"""T570 : les triangles bâtis qu'on ne voit de nulle part dans un lieu (dos d'un monument, noyau d'immeuble, bord d'un objet caché par son voisin de vitrine).

    python3 tools/lieux/commun/caches.py <lieu>        à refaire quand le bâti du lieu change ; puis les deux constructions d'usage

Bâtit le lieu entier (au-dessus du plafond peut-être : l'échec de `lieu.py` ne compte pas ici), dessine ses maillages de tous les endroits où peut être la caméra (toute l'aire et 4 m autour, un œil tous les 3 m à quatre hauteurs jusqu'à
7,5 m, et `YEUX_PLUS`, la rue du voisin), et note dans `<lieu>/caches.txt` la clef de chaque triangle jamais vu. `retirer` les ôte à la construction. Une clef est
celle des neuf coordonnées : une pièce déplacée ne correspond plus et reste dessinée, donc un fichier périmé coûte des triangles, jamais un trou. Demande `cc`."""
import base64, math, os, subprocess, sys, tempfile, zlib

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__)); GRAIN = 128
BATI = ('vcFlat', 'z-mur', 'z-monument', 'z-boutique')
YEUX_PLUS = {'augustin': (-25, -120, 25, 0), 'champs': (-104, -70, -40, 60)}


def fichier(nom): return os.path.join(ICI, '..', nom, 'caches.txt')


def bati(e): return e['mat'].startswith(BATI) and not e.get('modele') and not e['nom'].startswith(('repli', 'loin', 'porte'))


def clefs(p, idx):
    q = np.round(np.asarray(p, float).reshape(-1, 3) * GRAIN).astype('<i4')[np.asarray(idx, int)].reshape(-1, 9); return np.array([zlib.crc32(t.tobytes()) for t in q], '<u4')


def retirer(nom, mailles):
    if not os.path.exists(fichier(nom)): return mailles
    K = np.frombuffer(base64.b64decode(open(fichier(nom)).read()), '<u4')
    for e in mailles:
        if not bati(e): continue
        m = e['m']; idx = np.array(m.idx).reshape(-1, 3); g = idx[~np.isin(clefs(m.a['position'], idx.reshape(-1)), K)]; s, inv = np.unique(g, return_inverse=True); n = m.n()
        m.idx = [int(i) for i in inv.reshape(-1)]; m.a = {k: np.asarray(v, float).reshape(n, -1)[s].reshape(-1).tolist() for k, v in m.a.items()}
    return [e for e in mailles if e['m'].tri()]


def yeux(aire, plus, pas=3.0):
    E = set()
    for a, b, c, d, *r in aire:
        r = math.radians(r[0]) if r else 0.0; x, y = (a + c) / 2, (b + d) / 2; u, v = (c - a) / 2 + 4, (d - b) / 2 + 4
        E |= {(round((x + s * math.cos(r) - t * math.sin(r)) / pas), round((y + s * math.sin(r) + t * math.cos(r)) / pas)) for s in np.arange(-u, u + 0.1, pas) for t in np.arange(-v, v + 0.1, pas)}
    if plus: E |= {(round(x / pas), round(y / pas)) for x in np.arange(plus[0], plus[2] + 0.1, pas) for y in np.arange(plus[1], plus[3], 2 * pas)}
    return np.array([(x * pas, y * pas, z) for x, y in sorted(E) for z in (1.3, 3.0, 5.2, 7.5)], '<f4')


def main(nom):
    sys.path[:0] = [ICI, os.path.join(ICI, '..'), os.path.join(ICI, '..', '..', 'map')]
    import fiches, voisin
    from repere import RepereLieu
    if os.path.exists(fichier(nom)): os.remove(fichier(nom))
    subprocess.run([sys.executable, os.path.join(ICI, '..', 'lieu.py'), nom], stdout=subprocess.DEVNULL)
    F = fiches.fiches()[nom]; st = F['paquet']['style']; P = voisin.Paquet(nom); R = RepereLieu(*st.get('repere', (0, 0, 90))); T, K = [], []      # T575 : un lieu droit, dans le repère du jeu
    aire = st.get('aire') or [[x - u, y - v, x + u, y + v, *r] for x, y, u, v, *r in F['catalogue']['aire']]
    for e in P.doc['mailles']:
        if e.get('modele') or e['mat'] in ('z-feuilles', 'z-vitrine', 'z-verre'): continue      # ce qui laisse voir au travers ne cache rien
        A, i = P.maille(e['nom']); p = A['position'][i]; x, y = R.lieu(p[:, 0].astype(float), -p[:, 2].astype(float)); T.append(np.stack([x, y, p[:, 1]], 1).reshape(-1, 9)); K.append(clefs(A['position'], i) if bati(e) else np.zeros(len(T[-1]), '<u4'))
    T, K, E = np.concatenate(T).astype('<f4'), np.concatenate(K), yeux(aire, YEUX_PLUS.get(nom)); n = os.cpu_count() or 1
    with tempfile.TemporaryDirectory() as d:
        f = lambda q: os.path.join(d, q); subprocess.run(['cc', '-O3', '-o', f('caches'), os.path.join(ICI, 'caches.c'), '-lm'], check=True)
        for q, v in (('t', T), ('e', E)): open(f(q), 'wb').write(np.int32(len(v)).tobytes() + v.tobytes())
        L = [subprocess.Popen([f('caches'), f('t'), f('e'), str(k), str(n), f('v%d' % k)]) for k in range(n)]
        if any([q.wait() for q in L]): raise SystemExit('caches : échec du dessin')
        vu = sum(np.fromfile(f('v%d' % k), '<i4') for k in range(n)) > 0
    r = np.setdiff1d(K[~vu], np.append(K[vu], 0)).astype('<u4'); open(fichier(nom), 'w').write(base64.b64encode(r.tobytes()).decode() + '\n'); print('%s : %d triangles jamais vus sur %d, de %d yeux' % (nom, len(r), len(T), len(E)))


if __name__ == '__main__': main(sys.argv[1])
