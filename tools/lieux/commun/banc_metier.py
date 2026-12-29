"""T776 (docs/lieux/devantures-hd.md, « Un métier sans adresse ») : les boutiques de démonstration d'un métier, derrière une devanture neutre.

  python3 tools/lieux/commun/banc_metier.py [<métier>...] [--json]     # sans navigateur ni adresse : mesures et défauts, code 1 s'il y en a
  python3 tools/lieux/commun/banc_metier.py --sonde [<métier>...]      # quelques secondes : pièces qui se traversent, sièges dos à leur table (`DEMOS` et `MODELE`)

Le module du métier (`metier_<nom>.py`) les déclare dans `DEMOS` : {'etroite': …, 'large': …}, chacune avec `largeur` (m), `salle` (les arguments
de sa `salle`), `pieces` (comme `MODELE`), et au besoin `porte` (s0, s1) et `lampes`. Le banc photo (`client/test/banc-metier.mjs`) les pose sur
une adresse dans une copie temporaire du dépôt ; rien d'ici n'entre dans le paquet d'un lieu."""
import itertools, json, math, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI, os.path.join(ICI, '..', '..', 'map')]

import numpy as np

import etalages_pres as E
import fiches
import pres_paquets as PP
from devanture_pres import Atelier
from etalages_pres import SOL

ADRESSE = ('malesherbes', 'paulino')                                              # l'adresse HD que le banc habille : 11 m de façade, à l'ombre
LARGEURS = {'etroite': (4.0, 5.0), 'large': (9.0, 11.0)}
DEDANS = 4500                                                                     # triangles du dedans : le dehors d'une vraie adresse en demande 1 500 environ
DEHORS_TEXTURES = 1_468_006                                                       # 1,4 Mio : ce que l'atlas et les reflets d'une vraie devanture prennent des 4 Mio
MATIERES = {'cadre': ((58, 60, 64), 'peint', 0.1, 0.4, 0.0, 0), 'pierre': ((196, 186, 168), 'pierre', 0.14, 0.9, 0.0, 1), 'laiton': ((196, 150, 84), 'brosse', 0.12, 0.36, 0.65, 3), 'seuil': ((150, 144, 136), 'pierre', 0.16, 0.9, 0.0, 8)}


def adresse():
    lieu, cle = ADRESSE
    return next(p for p in fiches.fiches()[lieu]['paquet']['pres'] if p['cle'] == cle)


def devanture(A, porte, marge, haut):
    """La devanture neutre : glaces dans un châssis gris, porte s'il y en a une, bandeau nu ; de la pierre sur `marge` m de chaque côté."""
    L = A.L; A.part = 'menuiserie'
    bords = [(0.15, L - 0.15)] if not porte else [(0.15, porte[0] - 0.1), (porte[1] + 0.1, L - 0.15)]
    for a, b in bords:
        if b - a < 0.4: continue
        E.soubassement(A, a, b, 0.42, 'cadre', 0.08); E.cadre(A, a, b, 0.42, 2.66, 'cadre', max(1, round((b - a) / 1.9))); E.glace(A, a, b, 0.42, 2.66, 0.0)
    coupures = [0.0, L - 0.15] if not porte else [0.0, porte[0] - 0.1, porte[1], L - 0.15]
    for x in coupures: A.bloc(x, x + (0.15 if x in (0.0, L - 0.15) else 0.1), -0.07, 0.09, SOL, 2.66, 'cadre', 'fgd', 0.9)
    if porte: E.porte(A, porte[0], porte[1], 2.66, 'cadre', 'laiton', horaires=False)
    A.bloc(0, L, -0.07, 0.11, 2.66, haut, 'cadre', 'fb', 1.4)
    if marge > 0.05:
        for a, b in ((-marge, 0.0), (L, L + marge)): A.bloc(a, b, -0.07, 0.12, SOL, haut, 'pierre', 'fgd', 1.2)


def recette(M, demo, haut):
    """Comme une recette d'adresse : des bouts `a`, `b` de la façade à l'atelier, à cuire. La boutique tient au milieu, à sa largeur."""
    def f(a, b):
        L = math.dist(a, b); marge = max(0.0, (L - demo['largeur']) / 2); t = (b - a) / L
        A = Atelier('banc', a + t * marge, b - t * marge, MATIERES, {}, demo.get('lampes', M.LAMPES), M.AMBIANCE, M.CHAUD, metier=M.palette(), taille=(592, 200), y0=0, libres=((512, 0, 592, 200),))
        E.voiles(A); M.salle(A, **demo['salle']); M.poser(A, demo['pieces']); devanture(A, demo.get('porte'), marge, haut)
        # le jeu pose les pièces depuis le début de la façade de l'adresse, pas depuis celui de la boutique : après la cuisson, on les décale
        cuire = A.cuire
        def cuire_puis_decaler(profondeur, h):
            cuire(profondeur, h); A.poses = [(n, s + marge, *r) for n, s, *r in A.poses]
        A.cuire = cuire_puis_decaler; return A
    return f

# ---------------------------------------------------------------- la sonde (T850) : ce qui se voit sur le plan, sans rien cuire
TOUCHE, ACCROCHE = (0.002, 0.01), (0.015, 0.015)                                  # m, de côté et en hauteur : deux pièces qu'un pas de cette longueur sépare se touchent (posées, accolées), elles ne se traversent pas ; et ce qu'une pièce accrochée peut entrer dans un mur
SIEGE, TABLE = re.compile(r'(chaise|fauteuil|siege|bergere)'), re.compile(r'(table|gueridon|bureau|coiffeuse|poste)(?!.*lampe)')
MIROIR = re.compile(r'(miroir|glace)')


def monter(M, q, dehors=True):
    """La boutique `q` (une de `DEMOS`, ou le modèle) dans l'atelier, à sa largeur, sans lumière."""
    A = Atelier('banc', (0, 0), (q['largeur'], 0), MATIERES, {}, (), M.AMBIANCE, M.CHAUD, metier=M.palette(), taille=(592, 200), y0=0, libres=((512, 0, 592, 200),))
    E.voiles(A); M.salle(A, **q['salle']); M.poser(A, q['pieces'])
    if dehors: devanture(A, q.get('porte'), 0, 3.5)
    return A


def percent(S, T):
    """Une arête d'un triangle de `S` passe-t-elle à travers un triangle de `T` ? Tableaux (n, 3, 3) ; un bord qui affleure ne compte pas."""
    lo, hi = np.maximum(S.min((0, 1)), T.min((0, 1))) - 1e-3, np.minimum(S.max((0, 1)), T.max((0, 1))) + 1e-3
    if (hi - lo < 2e-3).any(): return False
    S, T = (X[((X.max(1) > lo) & (X.min(1) < hi)).all(1)] for X in (S, T))
    if not len(S) or not len(T): return False
    a = S.reshape(-1, 3)[:, None]; v = S[:, [1, 2, 0]].reshape(-1, 3)[:, None] - a; e1, e2 = (T[:, 1] - T[:, 0])[None], (T[:, 2] - T[:, 0])[None]
    h = np.cross(v, e2); det = (h * e1).sum(-1); plat = np.abs(det) < 1e-12; f = 1 / np.where(plat, 1, det); o = a - T[None, :, 0]; q = np.cross(o, e1)
    x, y, t = f * (o * h).sum(-1), f * (v * q).sum(-1), f * (q * e2).sum(-1); m = 1e-4
    return bool((~plat & (x > -m) & (y > -m) & (x + y < 1 + m) & (t > m) & (t < 1 - m)).any())


def traverse(X, Y, pas=TOUCHE):
    """Les deux se coupent, et les écarter de `pas` ne suffit pas, d'aucun côté."""
    coupe = lambda X: percent(X, Y) or percent(Y, X)
    return coupe(X) and all(coupe(X + np.array(p) * (pas[0], pas[0], pas[1])) for p in ((0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)))


def enfonce(X, Y):
    """Le pied de `X` est sous un dessus de `Y`, de plus de 6 mm et de moins de 5 cm : une petite base noyée dans son support n'en coupe aucune face, `traverse` ne la voit pas."""
    z = X[..., 2].min()
    if (np.minimum(X.max((0, 1)), Y.max((0, 1))) - np.maximum(X.min((0, 1)), Y.min((0, 1))) < 0.006).any(): return False
    n = np.cross(Y[:, 1] - Y[:, 0], Y[:, 2] - Y[:, 0]); haut = Y[(n[:, 2] > 0.8 * np.linalg.norm(n, axis=1)) & (n[:, 2] > 0) & (Y[..., 2].max(1) > z + 0.006) & (Y[..., 2].min(1) < z + 0.05)]
    if not len(haut): return False
    pied = X[X[..., 2] < z + 0.002]; c = pied.mean(0)[:2]; p = np.vstack([c, c + (pied[:, :2] - c) * 0.9])[:, None]; a, b, d = (haut[None, :, i, :2] for i in range(3))
    cote = lambda u, v: (v - u)[..., 0] * (p - u)[..., 1] - (v - u)[..., 1] * (p - u)[..., 0]
    return bool(((cote(a, b) >= 0) & (cote(b, d) >= 0) & (cote(d, a) >= 0)).any(1).mean() > 0.5)


def sonder(M, q, dehors=True):
    """[phrase] : les pièces de `q` qui en traversent une autre, la salle ou la devanture, et les sièges qui tournent le dos à leur table (sinon à leur miroir).
    Un contact voulu que la sonde prend pour un défaut (des lunettes sur leur support) se déclare dans le module, par débuts de noms : `VOULUS = (('totem-', 'vue-'),)`."""
    A = monter(M, q, dehors); G = {}; vus = []
    for (P, _, _, _, part, _), (_, pose) in zip(A.F, A.de): P = np.asarray(P); G.setdefault(part if pose is None else pose, []).extend([P] if len(P) == 3 else [P[:3], P[[0, 2, 3]]])
    G = {k: np.array(v) for k, v in G.items()}; dire_ = lambda k: '%s (%.2f, %.2f, %.2f)' % A.poses[k][:4] if isinstance(k, int) else 'la boutique, `%s`' % k
    nom = lambda k: A.poses[k][0] if isinstance(k, int) else str(k); voulus = getattr(M, 'VOULUS', ())
    admis = lambda a, b: any(nom(x).startswith(p) and nom(y).startswith(q) for x, y in ((a, b), (b, a)) for p, q in voulus) or isinstance(a, int) and isinstance(b, int) and A.poses[a][1:4] == A.poses[b][1:4] and '-soleil' in nom(a) + nom(b)      # la même pièce, faite pour le soleil : le modèle les cuit au même endroit
    for a, b in itertools.combinations(G, 2):
        if not (isinstance(a, int) or isinstance(b, int)) or admis(a, b): continue
        for x, y in ((a, b), (b, a)): isinstance(x, int) and enfonce(G[x], G[y]) and vus.append('%s est enfoncé dans %s' % (dire_(x), dire_(y)))
        if traverse(G[a], G[b], ACCROCHE if {a, b} & {'piece', 'mur', 'tapis'} else TOUCHE): vus.append('%s traverse %s' % ((dire_(a), dire_(b)) if isinstance(a, int) else (dire_(b), dire_(a))))
    lieux = lambda motif: [(k, np.array(p[1:3])) for k, p in enumerate(A.poses) if motif.match(p[0]) and k in G]
    for k, ici in lieux(SIEGE):
        V = G[k].reshape(-1, 3); z0, z1 = V[:, 2].min(), V[:, 2].max(); dos = V[V[:, 2] > z1 - 0.2 * (z1 - z0), :2]; dos = (dos.min(0) + dos.max(0)) / 2 - ici      # le dossier : ce qui est le plus haut
        for motif, portee in ((TABLE, 1.2), (MIROIR, 0.9)):                         # m : au-delà, un siège n'est pas à cette table
            pres = sorted((math.dist(ici, l), n) for n, l in lieux(motif) if math.dist(ici, l) < portee)
            if pres: vers = np.array(A.poses[pres[0][1]][1:3]) - ici; c = dos @ vers / (np.linalg.norm(dos) * np.linalg.norm(vers) + 1e-9); c > 0.35 and np.linalg.norm(dos) > 0.05 and vus.append('%s tourne le dos à %s' % (dire_(k), dire_(pres[0][1]))); break
    return vus


def sonder_metier(nom):
    """{'etroite', 'large', 'modele' : [phrase]}"""
    M = PP.importlib.import_module('metier_' + nom)
    return {**{c: sonder(M, q) for c, q in M.DEMOS.items()}, 'modele': sonder(M, dict(largeur=M.L, salle=getattr(M, 'SALLE', {}), pieces=M.MODELE), False)}


def mesurer(nom):
    """{'metier': …, 'demos': {clé: chiffres}, 'defauts': [phrases]} : tout ce que le métier doit tenir, sans rien écrire."""
    import annexe as AN
    d = {'metier': None, 'demos': {}, 'defauts': []}; defaut = d['defauts'].append; M = PP.importlib.import_module('metier_' + nom)
    P, mat, mailles, faire = PP.atelier_metier(nom, fiches.metiers().get(nom) or {'version': 1}); b64 = faire()
    tri = {m['nom']: PP.triangles([m]) for m in mailles}; m = {'version': 1, 'sha': '0' * 12, 'mat': mat['nom'], 'gpu': P.octets(), 'tri': tri}
    d['metier'] = {'pieces': len(mailles), 'octets': len(b64), 'gpu': P.octets()}
    if len(b64) > PP.OCTETS: defaut('paquet du métier : %d octets sur %d' % (len(b64), PP.OCTETS))
    if P.octets() > PP.TEXTURES - DEHORS_TEXTURES: defaut('atlas du métier : %.2f Mio, au plus %.2f (le dehors a les autres)' % (P.octets() / 1048576, (PP.TEXTURES - DEHORS_TEXTURES) / 1048576))
    if nom in fiches.metiers():                                                   # le paquet livré est celui de ces pièces-là
        f = os.path.join(fiches.SORTIE, fiches.nom_metier(nom, fiches.metiers()[nom]['version']))
        livre = {q['nom']: q['tri'] for q in AN.lire(f)[0]['mailles']} if os.path.exists(f) else None
        if livre != tri: defaut('paquet du métier absent ou d\'autres pièces que son module : python3 tools/lieux/lieu.py --metier ' + nom)
    demos = getattr(M, 'DEMOS', {})
    if set(demos) != set(LARGEURS): defaut('DEMOS doit avoir %s, il a %s' % (sorted(LARGEURS), sorted(demos)))
    p = adresse(); vues = []
    for cle in sorted(set(demos) & set(LARGEURS)):
        q = demos[cle]; bas, haut = LARGEURS[cle]
        if not {'largeur', 'salle', 'pieces'} <= set(q): defaut('%s : il faut `largeur`, `salle` et `pieces`' % cle); continue
        if not bas <= q['largeur'] <= haut: defaut('%s : %.2f m de large, attendu de %g à %g' % (cle, q['largeur'], bas, haut)); continue
        inconnues = sorted({n for n, *_ in q['pieces']} - set(M.PIECES))
        if inconnues: defaut('%s : pièces inconnues de PIECES : %s' % (cle, ', '.join(inconnues))); continue
        if not q['pieces']: defaut('%s : aucune pièce posée' % cle)
        vues.append(sorted((n, *(round(v, 2) for v in r)) for n, *r in q['pieces']))
        try:
            a, b = PP.coins(p); A = recette(M, q, p['haut'])(a, b); A.cuire(M.PROF, M.HAUT); marge = (math.dist(a, b) - q['largeur']) / 2
            dehors = sorted({n for n, s, *_ in A.poses if not marge - 0.3 <= s <= marge + q['largeur'] + 0.3})
            if dehors: defaut('%s : pièces posées hors de la boutique : %s' % (cle, ', '.join(dehors)))
            _, octets, total, gpu = PP.assembler(ADRESSE[0], {**p, 'metier': nom}, A, {nom: m})
        except SystemExit as e: defaut('%s : %s' % (cle, e)); continue
        lus = A.mailles(); dehors = (len(lus[0]['idx']) + len(lus[-1]['idx'])) // 3
        r = d['demos'][cle] = {'triangles': total, 'dedans': total - dehors, 'dehors': dehors, 'gpu': gpu, 'octets': len(octets)}
        if r['dedans'] > DEDANS: defaut('%s : %d triangles dedans, au plus %d' % (cle, r['dedans'], DEDANS))
        if total > PP.TRIANGLES: defaut('%s : %d triangles, au plus %d' % (cle, total, PP.TRIANGLES))
        if gpu > PP.TEXTURES: defaut('%s : %.2f Mio de textures, au plus 4' % (cle, gpu / 1048576))
        for l in sonder(M, q) if total <= PP.TRIANGLES else (): defaut('%s : %s' % (cle, l))                         # la boutique modèle, jamais vue, n'est dite que par --sonde
        if len(octets) > PP.OCTETS: defaut('%s : %d octets, au plus %d' % (cle, len(octets), PP.OCTETS))
    if len(vues) == 2 and vues[0] == vues[1]: defaut('les deux démonstrations ont le même agencement')
    return d


def dire(nom, d):
    m = d['metier']; print('métier %s : %d pièces, %d octets sur %d, atlas %.2f Mio' % (nom, m['pieces'], m['octets'], PP.OCTETS, m['gpu'] / 1048576))
    for cle, r in d['demos'].items():
        print('  %-8s %d triangles sur %d (dedans %d sur %d, dehors neutre %d), %.2f Mio sur 4, paquet d\'adresse %d octets sur %d' % (cle, r['triangles'], PP.TRIANGLES, r['dedans'], DEDANS, r['dehors'], r['gpu'] / 1048576, r['octets'], PP.OCTETS))
    for q in d['defauts']: print('  DÉFAUT : ' + q)


if __name__ == '__main__':
    noms = [a for a in sys.argv[1:] if a not in ('--json', '--sonde')] or fiches.modules_metiers()
    if '--sonde' in sys.argv:
        vus = {n: sonder_metier(n) for n in noms}
        if '--json' in sys.argv: print(json.dumps(vus, ensure_ascii=False))
        else: [print('%s, %s : %s' % (n, c, 'rien' if not l else '%d défaut(s)' % len(l)), *l, sep='\n  ') for n, d in vus.items() for c, l in d.items()]
        sys.exit(any(l for d in vus.values() for l in d.values()))
    tous = {n: mesurer(n) for n in noms}
    if '--json' in sys.argv: print(json.dumps(tous, ensure_ascii=False))
    else: [dire(n, d) for n, d in tous.items()]
    sys.exit(any(d['defauts'] for d in tous.values()))
