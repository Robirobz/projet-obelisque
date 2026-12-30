"""12, boulevard Montmartre (lieu `montmartre`, T909), « 10-12 » au relevé : le café à gauche de l'arche du passage Jouffroy (l'arche est un autre travail).
`qui_est_la.py` : Le Café Zéphyr (restaurant), OpenStreetMap du 2026-05-29, rien de plus récent contre lui ; petit indépendant, son vrai nom. Photos Panoramax
regardées seulement : 19 févr. 2025 à 8 m (lettres, mesures) et 29 oct. 2026 à 24 m (teintes, devanture ouverte). La clef `mon12-cafe` et sa largeur de `LISTE`
(11,6 m) sont gardées, mais le café n'est dessiné qu'à sa largeur estimée sur la photo (bandeau 7,5 m, store 9,2 m), contre l'arche ; à sa gauche, 2,4 m de pierre et la porte
sombre de l'immeuble. L'entresol à rideaux est au-dessus de l'entablement : au corps de l'immeuble, pas ici. Ni emblème, ni médaillon, ni plaque.

  police : « LE CAFÉ ZÉPHYR » en capitales à empattements, pleins et déliés, blanc crème, 38 % du bandeau, centrées un peu à gauche ; même nom en sombre au milieu
           du lambrequin, entre « BILLARD » et « BRASSERIE » plus petits
  couleurs : bandeau noir brun-violacé, store et lambrequin gris rosé bordé d'une ligne sombre, montants noirs, salle presque noire à rares lueurs
  forme en gros : bandeau plus étroit qu'un grand store incliné et profond à deux joues, baies sombres jusqu'au sol, porte en retrait
  enseigne sur la rue : aucune potence
  signes distinctifs : le bandeau sombre au nom, le grand store clair et ses trois mots, la terrasse (non dessinée)"""
import numpy as np
from PIL import ImageDraw, ImageFilter, Image

from devantures_outils import Panneau, aplat, uni

LIEU = 'montmartre'
NOIR, CREME, TOILE, CADRE, ENCRE = (58, 46, 45), (240, 234, 214), (188, 168, 171), (34, 27, 25), (28, 20, 22)
PIERRE = (172, 164, 148)
L_REF, H_REF = 11.6, 4.2

# capitales à empattements, à nous : hauteur 1, (avance, traits) ; un trait : (points, épaisseur)
G, F_ = 0.17, 0.08


def _e(x, z, d=0.1): return (((x - d, z), (x + d, z)), 0.075)


_E = [(((0.13, 0.03), (0.13, 0.97)), G), (((0.06, 0.96), (0.47, 0.96), (0.47, 0.8)), F_), (((0.13, 0.52), (0.36, 0.52)), F_), (((0.36, 0.63), (0.36, 0.41)), F_ * 0.8), (((0.06, 0.04), (0.49, 0.04), (0.5, 0.22)), F_)]
_R = [(((0.13, 0.03), (0.13, 0.97)), G), (((0.06, 0.96), (0.38, 0.96), (0.5, 0.86), (0.5, 0.66), (0.38, 0.53), (0.13, 0.52)), F_), (((0.47, 0.83), (0.48, 0.68)), G * 0.8), (((0.3, 0.52), (0.54, 0.04)), G), _e(0.13, 0.04), _e(0.55, 0.04, 0.07)]
LETTRES = {
    'A': (0.64, [(((0.08, 0.03), (0.32, 0.98)), F_), (((0.32, 0.98), (0.54, 0.03)), G), (((0.18, 0.32), (0.46, 0.32)), F_), _e(0.09, 0.04), _e(0.54, 0.04)]),
    'B': (0.56, [(((0.13, 0.03), (0.13, 0.97)), G), (((0.06, 0.96), (0.35, 0.96), (0.45, 0.86), (0.45, 0.64), (0.34, 0.53), (0.13, 0.53)), F_), (((0.34, 0.53), (0.49, 0.42), (0.49, 0.15), (0.37, 0.04), (0.06, 0.04)), F_), (((0.45, 0.82), (0.45, 0.69)), G * 0.7), (((0.48, 0.38), (0.48, 0.2)), G * 0.7)]),
    'C': (0.6, [(((0.52, 0.8), (0.52, 0.93), (0.4, 0.97), (0.26, 0.95), (0.13, 0.8), (0.09, 0.5), (0.13, 0.2), (0.26, 0.05), (0.4, 0.04), (0.53, 0.18)), F_ * 1.3), (((0.12, 0.68), (0.11, 0.32)), G)]),
    'D': (0.62, [(((0.13, 0.03), (0.13, 0.97)), G), (((0.06, 0.96), (0.3, 0.96), (0.47, 0.82), (0.53, 0.5), (0.47, 0.18), (0.3, 0.04), (0.06, 0.04)), F_), (((0.51, 0.66), (0.51, 0.34)), G)]),
    'E': (0.56, _E), 'É': (0.56, _E + [(((0.24, 1.12), (0.46, 1.25)), G * 0.6)]),
    'F': (0.52, _E[:4] + [_e(0.13, 0.04, 0.12)]),
    'H': (0.66, [(((0.13, 0.03), (0.13, 0.97)), G), (((0.52, 0.03), (0.52, 0.97)), G), (((0.13, 0.52), (0.52, 0.52)), F_), _e(0.13, 0.04), _e(0.13, 0.96), _e(0.52, 0.04), _e(0.52, 0.96)]),
    'I': (0.3, [(((0.15, 0.03), (0.15, 0.97)), G), _e(0.15, 0.04), _e(0.15, 0.96)]),
    'L': (0.52, [(((0.13, 0.03), (0.13, 0.97)), G), _e(0.13, 0.96), (((0.06, 0.04), (0.46, 0.04), (0.47, 0.26)), F_)]),
    'P': (0.54, [(((0.13, 0.03), (0.13, 0.97)), G), (((0.06, 0.96), (0.38, 0.96), (0.49, 0.85), (0.49, 0.62), (0.37, 0.49), (0.13, 0.48)), F_), (((0.47, 0.82), (0.48, 0.64)), G * 0.8), _e(0.13, 0.04, 0.12)]),
    'R': (0.6, _R),
    'S': (0.5, [(((0.41, 0.8), (0.4, 0.94), (0.27, 0.97), (0.13, 0.9), (0.1, 0.75), (0.15, 0.62)), F_), (((0.14, 0.64), (0.37, 0.4)), G), (((0.36, 0.42), (0.42, 0.27), (0.39, 0.1), (0.25, 0.03), (0.11, 0.07), (0.08, 0.22)), F_)]),
    'Y': (0.6, [(((0.08, 0.96), (0.31, 0.5)), G), (((0.53, 0.96), (0.31, 0.5)), F_), (((0.31, 0.5), (0.31, 0.04)), G), _e(0.08, 0.96), _e(0.52, 0.96), _e(0.31, 0.04, 0.12)]),
    'Z': (0.54, [(((0.08, 0.8), (0.09, 0.96), (0.47, 0.96)), F_), (((0.45, 0.95), (0.1, 0.05)), G), (((0.08, 0.04), (0.47, 0.04), (0.48, 0.22)), F_)])}
ESPACE = 0.36


def mot(texte, l, h, px, fond, c, gras=1.08):
    """Une plaque de `l` × `h` m au fond de sa surface (aucun panneau visible), le mot en capitales dans toute sa largeur ; l'accent monte au-dessus."""
    t = Panneau(l, h, px, fond); cap = (h - 0.04) / 1.29
    A = [LETTRES[q][0] if q != ' ' else ESPACE for q in texte]; k = (l - 0.08) / (sum(A) * cap); x = 0.04
    for q, a in zip(texte, A):
        for P, e in LETTRES[q][1] if q != ' ' else ():
            t.d.line([t.P(x + u * cap * k, 0.02 + v * cap) for u, v in P], fill=c, width=max(1, round(e * cap * t.k * gras)), joint='curve')
        x += a * cap * k
    return t.fini()


NOM = (2.85, 0.4)                                                                   # 38 % du bandeau
LAMB = (3.2, 0.42)
BILLARD, BRASSERIE = (1.25, 0.33), (1.8, 0.33)
# le long des 11,6 m de la clef : la porte de l'immeuble, puis le store, le bandeau plus étroit dedans
STORE, BANDEAU, PORTE, SEUIL = (2.4, 11.6), (3.25, 10.75), (7.6, 8.9), (0.6, 1.8)


def vitres():
    """La salle sous le store (8,6 × 2,7 m), presque noire : menuiseries à peine détachées, quelques silhouettes et de rares petites lueurs."""
    t = Panneau(8.6, 2.7, 7, (22, 14, 11)); d = t.d
    for x, z, e in ((1.3, 1.5, 1.0), (2.45, 1.2, 0.85), (6.6, 1.35, 0.9)):
        d.ellipse([*t.P(x - 0.13 * e, z + 0.14), *t.P(x + 0.13 * e, z - 0.16)], fill=(40, 30, 30))
        d.polygon([t.P(x - 0.2 * e, z - 0.14), t.P(x + 0.22 * e, z - 0.18), t.P(x + 0.3 * e, z - 0.8), t.P(x - 0.3 * e, z - 0.8)], fill=(26, 22, 27))
    for x in (0.02, 1.72, 3.5, 5.15, 6.95, 8.5): t.rect(x, 0.0, x + 0.09, 2.7, (46, 37, 33))
    t.rect(0.0, 2.05, 8.6, 2.12, (46, 37, 33))
    for x, z, r in ((0.8, 1.85, 0.07), (2.9, 1.95, 0.05), (6.1, 1.7, 0.06), (7.7, 1.9, 0.05)):
        t.rect(x - r * 2, z - r * 2, x + r * 2, z + r * 2, (44, 28, 18)); t.rect(x - r, z - r, x + r, z + r, (196, 148, 90))
    return t.fini()


def porte():
    """Une porte à deux battants sombres, poignées claires."""
    t = Panneau(1.3, 2.6, 8, CADRE)
    for x in (0.12, 0.7):
        t.rect(x, 0.3, x + 0.48, 2.2, (15, 13, 15))
    for x in (0.53, 0.72): t.rect(x, 0.95, x + 0.05, 1.3, (170, 160, 130))
    return t.fini()


def images():
    teintes = dict(noir=NOIR, toile=TOILE, cadre=CADRE, pierre=PIERRE)
    return {**{'mon012-' + n: uni(c) for n, c in teintes.items()},
            'mon012-nom': mot('LE CAFÉ ZÉPHYR', *NOM, 40, NOIR, CREME), 'mon012-lamb': mot('LE CAFÉ ZÉPHYR', *LAMB, 40, TOILE, ENCRE, 1.35),
            'mon012-billard': mot('BILLARD', *BILLARD, 40, TOILE, ENCRE, 1.35), 'mon012-brasserie': mot('BRASSERIE', *BRASSERIE, 40, TOILE, ENCRE, 1.35),
            'mon012-vitres': vitres(), 'mon012-porte': porte()}


def pente(F, nom, a, b, za, zb, da, db):
    """Un pan de teinte peinte, de (`za`, `da`) en bas à (`zb`, `db`) en haut."""
    u0, u1, v0, v1 = F.R.uv(nom, 0.25, 0.75, 0.25, 0.75)
    F.E._verser(F.E.rasant, [F.q(a, da, za), F.q(b, da, za), F.q(b, db, zb), F.q(a, db, zb)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def cafe(F, s0, s1, H):
    k = (H - 0.02) / H_REF; L = s1 - s0; X = lambda m: s0 + m * L / L_REF; Z = lambda z: z * k
    (ta, tb), (ba, bb), (pa, pb), (qa, qb) = STORE, BANDEAU, PORTE, SEUIL

    def retrait(a, b, fond, haut):
        F.mur(X(a), X(b), 0.0, Z(haut), fond, 'mon012-porte')
        for m, g in ((a, 1), (b, -1)): F.joue(X(m), fond, 0.0, 0.0, Z(haut), CADRE, g)
        F.plat(X(a), X(b), fond, 0.0, Z(haut), CADRE, False)

    # à gauche : la pierre de l'immeuble et sa porte sombre sous un auvent plat, sans un mot
    for a, b, z in ((0.0, qa, 0.0), (qb, ta, 0.0), (qa, qb, 2.6)): aplat(F, X(a), X(b), Z(z), H - 0.02, 0.0, 'mon012-pierre')
    retrait(qa, qb, -0.45, 2.6)
    aplat(F, X(qa - 0.2), X(qb + 0.2), Z(2.6), Z(2.95), 0.12, 'mon012-cadre')
    # la salle en creux sous le store, la porte du café plus au fond
    for a, b in ((ta + 0.2, pa), (pb, tb - 0.2)): F.mur(X(a), X(b), 0.0, Z(2.75), -0.32, 'mon012-vitres', ((a - ta - 0.2) / 8.8, (b - ta - 0.2) / 8.8))
    F.mur(X(pa), X(pb), 0.0, Z(2.6), -0.64, 'mon012-porte')
    for m, g in ((pa, 1), (pb, -1)): F.joue(X(m), -0.64, -0.32, 0.0, Z(2.6), CADRE, g)
    F.plat(X(pa), X(pb), -0.64, -0.32, Z(2.6), CADRE, False); aplat(F, X(pa), X(pb), Z(2.6), Z(2.75), -0.32, 'mon012-cadre')
    for a, b in ((ta, ta + 0.2), (tb - 0.2, tb)): aplat(F, X(a), X(b), 0.0, Z(3.3), 0.1, 'mon012-cadre')
    for m, g in ((ta + 0.2, 1), (tb - 0.2, -1)): F.joue(X(m), -0.32, 0.1, 0.0, Z(2.75), CADRE, g)
    F.joue(s1, -0.03, 0.1, 0.0, Z(3.3), CADRE, 1)
    F.plat(X(ta + 0.2), X(tb - 0.2), -0.32, 0.03, Z(2.75), CADRE, False); aplat(F, X(ta + 0.2), X(tb - 0.2), Z(2.75), Z(3.3), 0.03, 'mon012-cadre')
    # la pierre au-dessus du store, de part et d'autre du bandeau, puis le bandeau et son nom
    for a, b in ((ta, ba), (bb, L_REF)): aplat(F, X(a), X(b), Z(3.3), H - 0.02, 0.0, 'mon012-pierre')
    aplat(F, X(ba), X(bb), Z(3.3), H - 0.02, 0.12, 'mon012-noir'); F.plat(X(ba), X(bb), 0.0, 0.12, H - 0.02, (120, 112, 116))
    for m, g in ((ba, -1), (bb, 1)): F.joue(X(m), 0.0, 0.12, Z(3.3), H - 0.02, NOIR, g)
    c = ba + 0.475 * (bb - ba); za = Z(3.55)
    F.mur(X(c - NOM[0] / 2), X(c + NOM[0] / 2), za, za + Z(NOM[1]), 0.126, 'mon012-nom')
    # store : toile inclinée et profonde, coutures, deux joues, lambrequin de la même teinte bordé de sombre aux trois mots
    zl, zh, zt, da, dn = Z(2.2), Z(2.68), Z(3.32), 1.75, 0.14
    pente(F, 'mon012-toile', X(ta), X(tb), zh, zt, da, dn)
    for i in (1, 2, 3, 4):
        m = ta + i * (tb - ta) / 5
        pente(F, 'mon012-noir', X(m), X(m + 0.018), zh + 0.006, zt + 0.006, da, dn)
    for m, g in ((ta, -1), (tb, 1)):
        F.E.rel([F.q(X(m), dn, zl), F.q(X(m), da, zl), F.q(X(m), da, zh), F.q(X(m), dn, zt)], (F.t[0] * g, F.t[1] * g, 0), (138, 124, 136))
    F.plat(X(ta), X(tb), dn, da, zl + 0.02, (96, 84, 94), False)
    aplat(F, X(ta), X(tb), zl, zh, da, 'mon012-toile')
    for a, b in ((zl, zl + 0.055), (zh - 0.05, zh)): aplat(F, X(ta), X(tb), a, b, da + 0.004, 'mon012-noir')
    for nom, part, (l, h) in (('mon012-billard', 0.165, BILLARD), ('mon012-lamb', 0.45, LAMB), ('mon012-brasserie', 0.755, BRASSERIE)):
        m = ta + (tb - ta) * part; z = (zl + zh - Z(h)) / 2
        F.mur(X(m - l / 2), X(m + l / 2), z, z + Z(h), da + 0.008, nom)


FACADES = {'mon12-cafe': cafe}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'mon12-cafe': ((0.0, 2.2, -0.05, CADRE), (2.2, 3.3, 0.4, TOILE), (3.3, None, 0.05, NOIR))}
