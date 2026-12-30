"""13, rue du Havre et 13, place du Havre (lieu `havre`, T776) : une seule boutique d'angle, deux faces, d'après `qui_est_la.py`, sous son nom de jeu.
Vu, regardé seulement, sur Panoramax : 15 octobre 2026, de la chaussée, à 18 et 25 m.

Morgon (`morganelle`), habillement
  police : capitales bâton géométriques mi-grasses, droites, très espacées, gris-bleu très sombre ; le premier O rouge ; une seule ligne, sur une plaque claire
  au-dessus de chaque entrée
  couleurs : devanture lisse gris clair de bout en bout, menuiseries et caisson du rideau noirs, plaque presque blanche, affiche rose pâle au chiffre rouge
  forme en gros : larges piles grises entre des baies rectangulaires sans store. Rue du Havre, de gauche à droite : pile, vitrine (caisson noir, grille au pied,
  écran bleu violet), pile, entrée ouverte sous le nom, large pile, vitrine étroite à l'affiche, pile. Place du Havre : large pile d'angle, entrée, pile sous
  le nom (à cheval sur l'entrée), vitrine sombre, pile
  enseigne sur la rue : aucune
  signes distinctifs : le nom deux fois, le O rouge, le gris uni ; les pastilles rouges des piles sont l'emblème de la marque : non refaites"""
import boutiques as BO
from devantures_outils import Panneau, aplat, glyphe, uni

LIEU = 'havre'

GRIS, CLAIR, NOIR, LETTRE, ROUGE = (156, 152, 143), (222, 220, 213), (24, 23, 25), (38, 34, 46), (200, 34, 48)
ZH, ZN, LN, HN = 2.75, 2.93, 2.2, 0.52                                             # haut des baies ; la plaque du nom


def images():
    a = Panneau(LN, HN, 72, CLAIR); e, h, esp = 0.19, 0.33, 0.5; g = [glyphe(c)[0] for c in 'MORGON']
    kx = (LN - 0.24 - e * h) / (sum(g) + 5 * esp); x = 0.12
    for i, c in enumerate('MORGON'):
        a.baton(x, x + g[i] * kx + e * h, (HN - h) / 2, h, c, ROUGE if i == 1 else LETTRE, e, 0.0, 0.0); x += (g[i] + esp) * kx
    p = Panneau(0.8, 1.3, 40, (238, 208, 208)); p.baton(0.07, 0.73, 0.44, 0.36, '-50', ROUGE, 0.24, 0.0, 0.2)
    for z in (0.93, 1.08): p.rect(0.16, z, 0.64, z + 0.07, LETTRE)
    return {'hav013-nom': a.fini(), 'hav013-affiche': p.fini(), 'hav013-gris': uni(GRIS), 'hav013-noir': uni(NOIR), 'hav013-ecran': uni((96, 92, 176))}


def salle(F, q, a, b, z0, k0):
    """La pièce de série derrière une baie (`boutiques.garnir`)."""
    fond, sol, mur, P = BO.garnir(q); prof = BO.PROF[q['rang']]
    F.boite(a, b, z0, ZH, prof, fond, sol, mur); k0 = F.etaler(a, b, z0, prof, P, q['rang'], k0); F.verre(a, b, z0, ZH, 0.0, False, prof)
    return k0


def mode(F, s0, s1, H):
    """Gris lisse, baies noires, le nom sur sa plaque ; le front de la rue du Havre fait 7,3 m, celui de la place 7,2 m."""
    rue = s1 - s0 > 7.25; X = lambda m: s0 + m * (s1 - s0) / (7.3 if rue else 7.2); q = BO.BOUTIQUES['morganelle']; haut = max(H, ZN + HN)
    gris, noir = 'hav013-gris', 'hav013-noir'
    #     (début, fin, pied) des baies ; la seconde est l'entrée de la rue, la première celle de la place
    baies = ((0.35, 2.45, 0.42), (3.15, 5.25, 0.0), (6.0, 7.05, 0.42)) if rue else ((1.5, 3.5, 0.0), (4.6, 6.6, 0.42))
    c = X(4.2 if rue else 3.95)
    F.mur(c - LN / 2, c + LN / 2, ZN, ZN + HN, 0.12, 'hav013-nom')
    for a, b, z0, z1 in ((s0, c - LN / 2, ZH, haut), (c + LN / 2, s1, ZH, haut), (c - LN / 2, c + LN / 2, ZH, ZN), (c - LN / 2, c + LN / 2, ZN + HN, haut)): aplat(F, a, b, z0, z1, 0.12, gris)
    F.plat(s0, s1, 0.0, 0.12, ZH, GRIS, False)
    bords = [0.0, *(v for a, b, _ in baies for v in (a, b)), 7.3 if rue else 7.2]
    for a, b in zip(bords[::2], bords[1::2]): aplat(F, X(a), X(b), 0.0, ZH, 0.1, gris)
    k = 0
    for a, b, z0 in baies:
        k = salle(F, q, X(a), X(b), z0, k)
        for x in (a, b - 0.08): aplat(F, X(x), X(x + 0.08), z0, ZH, 0.02, noir)
        aplat(F, X(a), X(b), ZH - (0.34 if z0 else 0.1), ZH, 0.04, noir)                 # caisson du rideau, ou traverse de la porte
        if z0:
            aplat(F, X(a), X(b), 0.0, z0, 0.04, noir)
            for z in (0.12, 0.27): aplat(F, X(a + 0.08), X(b - 0.08), z, z + 0.05, 0.05, gris)
        else:
            aplat(F, X(a + 0.68), X(a + 0.74), 0.0, ZH, 0.02, noir); aplat(F, X(a + 0.08), X(a + 0.68), 0.9, 0.98, 0.02, noir)   # le battant vitré
    if rue:
        aplat(F, X(1.45), X(2.3), 0.85, 2.1, 0.015, 'hav013-ecran')
        F.mur(X(6.14), X(6.91), 0.6, 1.95, 0.015, 'hav013-affiche')


FACADES = {'morganelle': mode}
LOIN = {c: () for c in FACADES}
