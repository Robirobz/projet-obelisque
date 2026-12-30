"""12, boulevard Montmartre (lieu `montmartre`, T909), « 10-12 » au relevé : le café à gauche de l'arche du passage Jouffroy (l'arche est un autre travail).
`qui_est_la.py` : Le Café Zéphyr (restaurant), OpenStreetMap du 2026-05-29, rien de plus récent contre lui ; petit indépendant, son vrai nom. Photos Panoramax
regardées seulement : 19 févr. 2025 à 8 m (lettres, mesures) et 29 oct. 2026 à 24 m (teintes, devanture ouverte). La clef `mon12-cafe` et sa largeur de `LISTE`
(11,6 m) sont gardées ; les proportions de la photo (bandeau de 7,5 m) y sont étirées en bloc. Ni emblème, ni médaillon, ni dessin de la toile : non repris.

  police : « LE CAFÉ ZÉPHYR » en capitales à empattements, pleins et déliés, blanc crème, 38 % du bandeau, centrées un peu à gauche ; même nom en sombre au milieu
           du lambrequin, entre « BILLARD » et « BRASSERIE » plus petits
  couleurs : bandeau vert-noir, store blanc à lambrequin vert d'eau, menuiseries vert très sombre, intérieur brun à petites lampes chaudes, chaises en rotin orangé
  forme en gros : long front : bandeau, store profond et incliné sur toute la largeur, baies ouvertes jusqu'au sol, porte en retrait un peu à droite du milieu
  enseigne sur la rue : aucune potence
  signes distinctifs : le bandeau sombre au nom, le grand store clair et ses trois mots, la terrasse"""
import numpy as np
from PIL import ImageDraw, ImageFilter, Image

from devantures_outils import Panneau, aplat, uni

LIEU = 'montmartre'
NOIR, CREME, TOILE, EAU, VERT, ENCRE = (22, 33, 32), (240, 234, 214), (232, 238, 236), (188, 217, 202), (30, 48, 40), (28, 34, 38)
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


def mot(texte, l, h, px, fond, c):
    """Une plaque de `l` × `h` m au fond de sa surface (aucun panneau visible), le mot en capitales dans toute sa largeur ; l'accent monte au-dessus."""
    t = Panneau(l, h, px, fond); cap = (h - 0.04) / 1.29
    A = [LETTRES[q][0] if q != ' ' else ESPACE for q in texte]; k = (l - 0.08) / (sum(A) * cap); x = 0.04
    for q, a in zip(texte, A):
        for P, e in LETTRES[q][1] if q != ' ' else ():
            t.d.line([t.P(x + u * cap * k, 0.02 + v * cap) for u, v in P], fill=c, width=max(1, round(e * cap * t.k * 1.08)), joint='curve')
        x += a * cap * k
    return t.fini()


NOM = (4.45, 0.52)                                                                  # capitale de 0,38 m, 38 % de la largeur
LAMB = (3.0, 0.36)
BILLARD, BRASSERIE = (1.1, 0.29), (1.55, 0.29)


def vitres():
    """Ce qu'on voit sous le store, d'un seul tenant (11 × 2,7 m, aucune baie pareille) : menuiseries vertes, comptoir, silhouettes, lampes, tables et chaises."""
    t = Panneau(11.0, 2.7, 11.5, (40, 29, 24)); d = t.d
    lueurs = Image.new('RGB', t.im.size, 0); h = ImageDraw.Draw(lueurs)
    lampes = ((0.55, 1.85, 0.09), (1.3, 2.1, 0.06), (2.75, 1.7, 0.05), (3.55, 2.0, 0.1), (5.0, 1.9, 0.06), (7.35, 2.12, 0.07), (8.1, 1.78, 0.05), (9.2, 2.02, 0.1), (10.45, 1.66, 0.06))
    for x, z, r in lampes: h.ellipse([*t.P(x - r * 3.2, z + r * 3), *t.P(x + r * 3.2, z - r * 3)], fill=(112, 62, 22))
    lueurs = lueurs.filter(ImageFilter.GaussianBlur(0.11 * t.k)); t.im = Image.fromarray(np.minimum(255, np.asarray(t.im, int) + np.asarray(lueurs, int)).astype(np.uint8)); t.d = d = ImageDraw.Draw(t.im)
    for x, z, r in lampes: d.ellipse([*t.P(x - r, z + r), *t.P(x + r, z - r)], fill=(255, 214, 142))
    # comptoir et bouteilles à gauche
    t.rect(0.35, 0.3, 2.3, 1.15, (96, 56, 32)); t.rect(0.3, 1.12, 2.38, 1.2, (168, 122, 72))
    for x, z, c in ((0.6, 1.5, (70, 110, 80)), (0.8, 1.46, (160, 100, 50)), (1.15, 1.53, (130, 150, 160)), (1.7, 1.45, (170, 70, 40))): t.rect(x, 1.34, x + 0.09, z + 0.14, c)
    # silhouettes : tête et buste, tailles et poses inégales
    for x, z, e, c in ((1.95, 1.55, 1.0, (16, 14, 16)), (3.2, 1.22, 0.85, (58, 42, 44)), (3.95, 1.38, 0.95, (22, 24, 34)), (5.45, 1.62, 1.05, (14, 13, 14)), (7.7, 1.18, 0.8, (74, 66, 60)), (9.65, 1.34, 0.95, (30, 22, 26))):
        d.ellipse([*t.P(x - 0.13 * e, z + 0.14), *t.P(x + 0.13 * e, z - 0.16)], fill=(150, 104, 80))
        d.polygon([t.P(x - 0.2 * e, z - 0.14), t.P(x + 0.22 * e, z - 0.18), t.P(x + 0.3 * e, z - 0.8), t.P(x - 0.3 * e, z - 0.8)], fill=c)
    # tables rondes et chaises en rotin, à des places inégales
    for x, z in ((2.85, 0.76), (4.55, 0.82), (8.05, 0.74), (10.15, 0.8)):
        t.rect(x - 0.3, z - 0.02, x + 0.3, z + 0.05, (196, 190, 176)); t.rect(x - 0.03, 0.15, x + 0.03, z, (110, 106, 100))
    for x, s, c in ((0.75, 1, (190, 118, 56)), (2.45, 1, (206, 134, 62)), (3.45, -1, (174, 104, 50)), (4.15, 1, (210, 146, 74)), (7.55, 1, (196, 122, 58)), (8.65, -1, (212, 142, 66)), (9.6, 1, (170, 100, 48)), (10.75, -1, (200, 128, 60))):
        d.line([t.P(x, 0.55), t.P(x - 0.08 * s, 1.02)], fill=c, width=round(0.14 * t.k)); t.rect(x - 0.22, 0.46, x + 0.22, 0.57, c)
        for u, v in ((-0.18, -0.26), (0.18, 0.24)): d.line([t.P(x + u, 0.46), t.P(x + v, 0.12)], fill=c, width=round(0.07 * t.k))
    # menuiseries vertes : montants à pas inégal, traverse haute, petits bois
    for x in (0.02, 1.5, 2.55, 4.9, 6.02, 7.02, 9.0, 10.88): t.rect(x, 0.0, x + 0.11, 2.7, VERT); t.rect(x + 0.11, 0.0, x + 0.14, 2.7, (70, 100, 84))
    t.rect(0.0, 2.22, 11.0, 2.31, VERT)
    for x in (0.75, 2.05, 3.75, 8.0, 9.95): t.rect(x, 2.31, x + 0.05, 2.7, VERT)
    for x0, x1 in ((0.0, 1.5), (7.02, 9.0)): t.rect(x0, 0.0, x1, 0.28, VERT)
    return t.fini()


def porte():
    """La porte vitrée en retrait : deux battants verts, poignées claires, une lueur au fond."""
    t = Panneau(1.5, 2.7, 11.5, VERT)
    for x in (0.14, 0.82):
        t.rect(x, 0.35, x + 0.54, 2.12, (52, 38, 30)); t.rect(x + 0.06, 1.55, x + 0.2, 1.75, (150, 112, 64))
    t.rect(0.14, 2.28, 1.36, 2.6, (88, 58, 34)); t.rect(0.6, 0.95, 0.65, 1.35, (222, 202, 140)); t.rect(0.86, 0.95, 0.91, 1.35, (222, 202, 140))
    return t.fini()


def images():
    return {'mon012-noir': uni(NOIR), 'mon012-toile': uni(TOILE), 'mon012-eau': uni(EAU), 'mon012-vert': uni(VERT),
            'mon012-nom': mot('LE CAFÉ ZÉPHYR', *NOM, 32, NOIR, CREME), 'mon012-lamb': mot('LE CAFÉ ZÉPHYR', *LAMB, 34, EAU, ENCRE),
            'mon012-billard': mot('BILLARD', *BILLARD, 34, EAU, ENCRE), 'mon012-brasserie': mot('BRASSERIE', *BRASSERIE, 34, EAU, ENCRE),
            'mon012-vitres': vitres(), 'mon012-porte': porte()}


def pente(F, nom, a, b, za, zb, da, db):
    """Un pan de teinte peinte, de (`za`, `da`) en bas à (`zb`, `db`) en haut."""
    u0, u1, v0, v1 = F.R.uv(nom, 0.25, 0.75, 0.25, 0.75)
    F.E._verser(F.E.rasant, [F.q(a, da, za), F.q(b, da, za), F.q(b, db, zb), F.q(a, db, zb)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def cafe(F, s0, s1, H):
    k = (H - 0.02) / H_REF; L = s1 - s0; X = lambda m: s0 + m * L / L_REF; Z = lambda z: z * k
    # vitres en creux sous le store (baies ouvertes de la photo), porte en retrait dans le creux
    pa, pb = 6.45, 7.95
    F.mur(X(0.3), X(pa), 0.0, Z(2.75), -0.32, 'mon012-vitres', (0.0, (pa - 0.3) / 11.0)); F.mur(X(pb), X(11.3), 0.0, Z(2.75), -0.32, 'mon012-vitres', ((pb - 0.3) / 11.0, 1.0))
    F.mur(X(pa), X(pb), 0.0, Z(2.6), -0.64, 'mon012-porte')
    for s, g in ((X(pa), 1), (X(pb), -1)): F.joue(s, -0.64, -0.32, 0.0, Z(2.6), VERT, g)
    F.plat(X(pa), X(pb), -0.64, -0.32, Z(2.6), VERT, False); aplat(F, X(pa), X(pb), Z(2.6), Z(2.75), -0.32, 'mon012-vert')
    # piliers des deux bouts, leurs tableaux, et le linteau derrière le store
    for a, b in ((0.0, 0.3), (11.3, 11.6)): aplat(F, X(a), X(b), 0.0, Z(3.3), 0.14, 'mon012-vert')
    for s, g in ((X(0.3), 1), (X(11.3), -1)): F.joue(s, -0.32, 0.14, 0.0, Z(2.75), VERT, g)
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.03, 0.14, 0.0, H - 0.02, VERT, g)
    F.plat(X(0.3), X(11.3), -0.32, 0.03, Z(2.75), VERT, False); aplat(F, X(0.3), X(11.3), Z(2.75), Z(3.3), 0.03, 'mon012-vert')
    # bandeau sombre : le nom un peu à gauche du milieu
    aplat(F, s0, s1, Z(3.3), H - 0.02, 0.12, 'mon012-noir'); F.plat(s0, s1, 0.0, 0.12, H - 0.02, (120, 130, 126))
    c = 0.475 * L_REF; za = Z(3.45)
    F.mur(X(c - NOM[0] / 2), X(c + NOM[0] / 2), za, za + Z(NOM[1]), 0.126, 'mon012-nom')
    # store : toile claire inclinée et profonde, joues, lambrequin vert d'eau aux trois mots
    zl, zh, zt, da, dn = Z(2.3), Z(2.72), Z(3.32), 1.4, 0.14
    pente(F, 'mon012-toile', X(0.1), X(11.5), zh, zt, da, dn)
    for s, g in ((X(0.1), -1), (X(11.5), 1)):
        F.E.rel([F.q(s, dn, zl), F.q(s, da, zl), F.q(s, da, zh), F.q(s, dn, zt)], (F.t[0] * g, F.t[1] * g, 0), (170, 192, 182))
    F.plat(X(0.1), X(11.5), dn, da, zl + 0.02, (150, 164, 156), False)
    aplat(F, X(0.1), X(11.5), zl, zh, da, 'mon012-eau')
    for nom, part, (l, h) in (('mon012-billard', 0.18, BILLARD), ('mon012-lamb', 0.435, LAMB), ('mon012-brasserie', 0.71, BRASSERIE)):
        m = 0.1 + 11.4 * part; z = (zl + zh - Z(h)) / 2
        F.mur(X(m - l / 2), X(m + l / 2), z, z + Z(h), da + 0.006, nom)


FACADES = {'mon12-cafe': cafe}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'mon12-cafe': ((0.0, 2.3, -0.05, VERT), (2.3, 3.3, 0.4, TOILE), (3.3, None, 0.05, NOIR))}
