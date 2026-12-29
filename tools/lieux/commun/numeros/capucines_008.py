"""8, boulevard des Capucines (lieu `capucines`, T861). `qui_est_la.py` : les deux boutiques de vêtements d'OpenStreetMap, rien de plus récent contre elles ; le grand magasin
d'angle est lu sur les photos Panoramax du 29 oct. 2026, regardées seulement (travaux, à confirmer). Noms du jeu : `commerces.md`. Mètres depuis le bord gauche vu de la rue.

Lancelot (`cap8-magasin`)
  police : grandes capitales au trait égal, demi-grasses, sur le bandeau noir au-dessus de l'entrée, « LA » et la fin roses, « NC » blanches ; « PARIS 1875 » petit et espacé dessous
  couleurs : contreplaqué clair presque orangé, bandeau noir, pierre claire, lettres blanches et roses, stores rouges à l'étage
  forme en gros : palissade à panneaux et montants, entrée sombre aux deux tiers, bandeau, entresol à baies cintrées, trois stores rouges au-dessus
  enseigne sur la rue : aucune (les affiches à visage de la photo sont sur le kiosque, devant : non posées)
  signes distinctifs : le contreplaqué des travaux et son panneau blanc, les lettres qui emplissent le bandeau, les stores rouges

Birma (`cap8-vetements1`)
  police : capitales à empattements, grasses, larges, blanches, répétées sur chacune des trois glaces du haut ; petite redite sur le store du milieu
  couleurs : devanture noire entre des piliers de pierre claire, glaces gris-vert, stores gris chaud clair
  forme en gros : trois travées, glaces hautes à nom séparées de pierre, trois stores courts en pente, vitrines sombres et entrée dessous
  enseigne sur la rue : aucune
  signes distinctifs : le nom trois fois, la pierre claire autour du noir

Zaza (`cap8-vetements2`)
  police : capitales hautes à empattements très contrastées (pleins gras, déliés fins), serrées au point de se toucher, blanches, au milieu au-dessus de la porte
  couleurs : marbre noir à peine veiné, lettres blanches, piliers et montants de pierre claire, porte cuivrée
  forme en gros : quatre baies hautes et étroites entre des montants clairs, grands pans noirs pleins, une porte étroite au milieu
  enseigne sur la rue : aucune
  signes distinctifs : le noir presque entier, la porte cuivrée, pas de store"""
import numpy as np
from PIL import Image, ImageDraw

from devantures_outils import Panneau, aplat, uni
from enseignes_rue import glyphe

LIEU = 'capucines'

SOMBRE, CUIVRE = (46, 32, 18), (178, 112, 68)
BOIS, BOIS_B, AFFICHE = (214, 170, 108), (198, 154, 96), (232, 230, 224)
NOIR, BANDEAU, BLANC, ROSE = (36, 25, 11), (34, 23, 10), (242, 240, 236), (232, 128, 140)
GRIS_STORE, GLACE, MARBRE, CLAIR = (176, 164, 144), (112, 116, 94), (35, 23, 9), (214, 196, 164)
PIERRE, VITRE, ROUGE, SOCLE = (222, 204, 172), (172, 160, 136), (190, 36, 30), (120, 108, 90)


def baton(p, x, z, h, texte, teintes, e, esp):
    """`texte` au trait égal de `e` × `h`, centré sur `x`, pied en `z`, une teinte par lettre ; rend la largeur."""
    G = [glyphe(q)[0] if q != ' ' else 0.35 for q in texte]; l = (sum(G) + esp * (len(G) - 1)) * h; u = x - l / 2
    for q, w, c in zip(texte, G, teintes):
        if w == 0: p.rect(u, z, u + e * h, z + h, c)                # le I, sans largeur
        elif q != ' ': p.baton(u, u + w * h + e * h, z, h, q, c, e)
        u += (w + esp) * h
    return l


# Capitales à empattements, à nous : hauteur 1, x de gauche à droite ; (avance, polygones, anses) ; une anse est (bas, haut, départ du fût, bout, épaisseur de côté, de dessus)
def pave(x0, x1, z0, z1): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]


GRAS = {
    'B': (0.82, [pave(0.08, 0.27, 0, 1), pave(0, 0.3, 0.9, 1), pave(0, 0.3, 0, 0.1)], [(0.5, 1.0, 0.2, 0.72, 0.18, 0.1), (0.0, 0.57, 0.2, 0.78, 0.2, 0.1)]),
    'I': (0.4, [pave(0.1, 0.3, 0, 1), pave(0, 0.4, 0.9, 1), pave(0, 0.4, 0, 0.1)], []),
    'R': (0.92, [pave(0.08, 0.27, 0, 1), pave(0, 0.36, 0, 0.1), pave(0, 0.3, 0.9, 1), [(0.34, 0.5), (0.57, 0.5), (0.86, 0.0), (0.62, 0.0)], pave(0.58, 0.92, 0, 0.09)], [(0.45, 1.0, 0.2, 0.8, 0.19, 0.1)]),
    'M': (1.16, [pave(0.11, 0.2, 0, 1), pave(0.92, 1.08, 0, 1), [(0.1, 1.0), (0.34, 1.0), (0.66, 0.1), (0.56, 0.0)], [(0.55, 0.0), (0.64, 0.0), (1.02, 1.0), (0.93, 1.0)],
                 pave(0, 0.3, 0, 0.09), pave(0.82, 1.16, 0, 0.09), pave(0, 0.2, 0.91, 1), pave(0.94, 1.16, 0.91, 1)], []),
    'A': (0.92, [[(0.12, 0.0), (0.21, 0.0), (0.52, 1.0), (0.43, 1.0)], [(0.43, 1.0), (0.59, 1.0), (0.85, 0.0), (0.64, 0.0)], pave(0.26, 0.66, 0.28, 0.37), pave(0, 0.33, 0, 0.09), pave(0.56, 0.92, 0, 0.09)], [])}
# pour l'autre enseigne : déliés très fins, pleins très gras
FIN = {
    'Z': (0.66, [pave(0.04, 0.62, 0.955, 1.0), pave(0.02, 0.62, 0, 0.045), [(0.4, 1.0), (0.64, 1.0), (0.26, 0.0), (0.02, 0.0)], pave(0.04, 0.075, 0.78, 1), pave(0.585, 0.62, 0, 0.24)], []),
    'A': (0.68, [[(0.06, 0.0), (0.105, 0.0), (0.37, 1.0), (0.32, 1.0)], [(0.3, 1.0), (0.45, 1.0), (0.68, 0.0), (0.52, 0.0)], pave(0.18, 0.54, 0.3, 0.345), pave(0, 0.18, 0, 0.04), pave(0.44, 0.76, 0, 0.04)], [])}


def capitales(p, x, z, h, texte, c, alphabet, esp):
    l = (sum(alphabet[q][0] for q in texte) + esp * (len(texte) - 1)) * h; u = x - l / 2
    for q in texte:
        w, polys, anses = alphabet[q]
        for P in polys: p.d.polygon([p.P(u + a * h, z + b * h) for a, b in P], fill=c)
        for z0, z1, depart, bout, ex, ez in anses:
            rz = (z1 - z0) / 2; m = Image.new('L', p.im.size, 0); d = ImageDraw.Draw(m); cx = bout - rz
            for retrait_x, retrait_z, v in ((0, 0, 255), (ex, ez, 0)):
                a, b = z0 + retrait_z, z1 - retrait_z
                d.ellipse([*p.P(u + (cx - rz + retrait_x) * h, z + b * h), *p.P(u + (bout - retrait_x) * h, z + a * h)], fill=v)
                d.rectangle([*p.P(u + depart * h, z + b * h), *p.P(u + cx * h, z + a * h)], fill=v)
            p.im.paste(c, (0, 0), m)
        u += (w + esp) * h
    return l


def images():
    r = {'capucines008-bois': uni(BOIS), 'capucines008-bois-b': uni(BOIS_B), 'capucines008-blanc': uni(AFFICHE), 'capucines008-noir': uni(NOIR),
         'capucines008-store': uni(GRIS_STORE), 'capucines008-sombre': uni(SOMBRE), 'capucines008-cuivre': uni(CUIVRE), 'capucines008-glace': uni(GLACE),
         'capucines008-marbre': uni(MARBRE), 'capucines008-clair': uni(CLAIR), 'capucines008-pierre': uni(PIERRE), 'capucines008-vitre': uni(VITRE),
         'capucines008-rouge': uni(ROUGE), 'capucines008-socle': uni(SOCLE), 'capucines008-bandeau': uni(BANDEAU)}
    g = Panneau(4.7, 0.64, 80.5, BANDEAU)                                           # deux petites plaques : 0,1 Mio de textures au plus
    baton(g, 2.35, 0.04, 0.56, 'LANCELOT', [ROSE, ROSE, BLANC, BLANC, ROSE, ROSE, ROSE, ROSE], 0.17, 0.22)
    r['capucines008-lancelot'] = g.fini()
    q = Panneau(1.6, 0.22, 80.5, BANDEAU); baton(q, 0.8, 0.02, 0.18, 'PARIS 1875', [BLANC] * 10, 0.16, 0.34); r['capucines008-paris'] = q.fini()
    b = Panneau(2.0, 0.8, 30, PIERRE); d = b.d                                       # une baie cintrée de l'entresol
    d.rounded_rectangle([*b.P(0.14, 0.74), *b.P(1.86, -0.2)], radius=10, fill=(52, 40, 26)); d.rectangle([*b.P(0.98, 0.7), *b.P(1.02, 0.0)], fill=SOCLE)
    r['capucines008-baie'] = b.fini()
    v = Panneau(1.5, 0.42, 100, GLACE); capitales(v, 0.75, 0.04, 0.34, 'BIRMA', BLANC, GRAS, 0.1); r['capucines008-birma'] = v.fini()
    s = Panneau(0.8, 0.22, 100, GRIS_STORE); capitales(s, 0.4, 0.045, 0.13, 'BIRMA', BLANC, GRAS, 0.12); r['capucines008-lambrequin'] = s.fini()
    z = Panneau(2.2, 0.67, 90, MARBRE); capitales(z, 1.1, 0.03, 0.6, 'ZAZA', BLANC, FIN, -0.09); r['capucines008-zaza'] = z.fini()
    return r


def fond(F, a, b, z1, nom):
    """Derrière la glace, un fond uni : la pièce d'avant et ses objets ne tiennent pas dans les 200 triangles."""
    aplat(F, a, b, 0.05, z1, -0.3, nom); F.joue(a, -0.3, 0.1, 0.05, z1, SOMBRE, 1); F.joue(b, -0.3, 0.1, 0.05, z1, SOMBRE, -1); F.plat(a, b, -0.3, 0.1, z1, SOMBRE, False)


def cotes(F, s0, s1, H, c):
    F.joue(s0, -0.02, 0.12, 0, H - 0.04, c, -1); F.joue(s1, -0.02, 0.12, 0, H - 0.04, c, 1)


def magasin(F, s0, s1, H):
    """Le grand magasin en travaux : palissade à panneaux, entrée sombre aux deux tiers, bandeau au grand nom, entresol à baies cintrées, stores rouges à l'étage."""
    k = (s1 - s0) / 17.6; X = lambda m: s0 + m * k; zh, zb = 2.4, 3.4
    A = lambda a, b, z0, z1, d, nom: aplat(F, X(a), X(b), z0, z1, d, 'capucines008-' + nom)
    for a, b in ((0.45, 10.4), (13.2, 17.15)):
        n = round((b - a) / 2.45); w = (b - a) / n
        for i in range(n):
            A(a + i * w, a + (i + 1) * w, 0.0, zh, 0.1, ('bois', 'bois-b')[i % 2])
        for i in range(n + 1): u = min(max(a + i * w - 0.07, a), b - 0.14); A(u, u + 0.14, 0.0, zh, 0.15, 'socle')   # montants
        A(a, b, zh - 0.14, zh, 0.16, 'socle'); A(a, b, 0.0, 0.26, 0.18, 'socle'); F.plat(X(a), X(b), 0.1, 0.18, 0.26, VITRE)
    A(3.5, 5.3, 1.25, 1.95, 0.17, 'blanc')
    for z in (1.42, 1.62): A(3.7, 5.1, z, z + 0.07, 0.175, 'socle')
    fond(F, X(10.4), X(13.2), zh, 'capucines008-sombre'); F.verre(X(10.4), X(13.2), 0.05, zh, 0.0, False)
    for a, b in ((10.4, 10.55), (11.74, 11.86), (13.05, 13.2)): A(a, b, 0.0, zh, 0.14, 'noir')
    g0, g1, q0, q1 = X(8.95), X(13.65), X(10.5), X(12.1)                          # le nom : 4,7 m, sur l'entrée, « PARIS 1875 » dessous
    F.mur(g0, g1, 2.73, 3.37, 0.19, 'capucines008-lancelot'); F.mur(q0, q1, 2.48, 2.70, 0.19, 'capucines008-paris')
    for u, v, z0, z1 in ((0.45, 8.98, zh, zb), (13.62, 17.15, zh, zb), (8.95, 13.65, 3.34, zb), (8.95, 13.65, 2.69, 2.76),      # le bandeau autour, à cheval sur le bord des plaques
                         (8.95, 13.65, zh, 2.50), (8.95, 10.53, 2.48, 2.70), (12.07, 13.65, 2.48, 2.70)): A(u, v, z0, z1, 0.193, 'bandeau')
    F.plat(X(0.45), X(17.15), 0.0, 0.19, zh, NOIR, False); F.plat(X(0.45), X(17.15), 0.0, 0.19, zb, PIERRE)
    for i in range(6): a = 0.45 + i * 16.7 / 6; F.mur(X(a), X(a + 16.7 / 6), zb, H - 0.04, 0.05, 'capucines008-baie')
    for a, b in ((0.0, 0.45), (17.15, 17.6)): A(a, b, 0.0, H - 0.04, 0.2, 'pierre')
    cotes(F, s0, s1, H, PIERRE)
    for m in (0.67, 3.86, 7.05):                                                    # les stores rouges de l'étage, sur les trois premières croisées
        A(m - 0.6, m + 0.6, 5.2, 6.85, 0.04, 'rouge'); A(m - 0.6, m + 0.6, 6.85, 7.15, 0.05, 'blanc')


def birma(F, s0, s1, H):
    """Trois travées noires entre deux piliers de pierre : glace haute au nom, store court, vitrine sombre dessous, porte au milieu."""
    k = (s1 - s0) / 7.4; X = lambda m: s0 + m * k; zg = 2.45; haut = H - 0.14
    A = lambda a, b, z0, z1, d, nom: aplat(F, X(a), X(b), z0, z1, d, 'capucines008-' + nom)
    fond(F, X(0.55), X(6.85), zg, 'capucines008-sombre')
    F.verre(X(0.55), X(2.6), 0.3, zg, 0.0, False); F.verre(X(2.6), X(4.8), 0.05, zg, -0.2, False); F.verre(X(4.8), X(6.85), 0.3, zg, 0.0, False)
    for a, b in ((0.55, 2.6), (4.8, 6.85)): A(a, b, 0.0, 0.3, 0.1, 'noir')
    for a, b in ((0.55, 0.7), (2.55, 2.67), (4.73, 4.85), (6.7, 6.85)): A(a, b, 0.0, zg, 0.11, 'noir')
    A(0.55, 6.85, zg - 0.06, zg + 0.08, 0.11, 'noir'); A(0.55, 6.85, zg + 0.08, zg + 0.34, 0.11, 'pierre'); A(0.55, 6.85, haut, H - 0.02, 0.13, 'noir')
    u0, u1, v0, v1 = F.R.uv('capucines008-store', 0.25, 0.75, 0.25, 0.75)
    for i, (a, b) in enumerate(((0.7, 2.55), (2.77, 4.63), (4.85, 6.7))):
        A(a, b, zg + 0.34, haut, 0.05, 'glace'); c = (X(a) + X(b)) / 2
        F.mur(c - 0.75 * k, c + 0.75 * k, zg + 0.5, zg + 0.92, 0.06, 'capucines008-birma')
        d1, z0 = 0.45, 2.1
        F.E._verser(F.E.rasant, [F.q(X(a), d1, z0), F.q(X(b), d1, z0), F.q(X(b), 0.11, zg), F.q(X(a), 0.11, zg)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
        A(a, b, z0 - 0.2, z0, d1, 'store')
        if i == 1: F.mur(c - 0.4 * k, c + 0.4 * k, z0 - 0.21, z0 + 0.01, d1 + 0.005, 'capucines008-lambrequin')
    for a, b in ((0.55, 0.7), (2.55, 2.77), (4.63, 4.85), (6.7, 6.85)): A(a, b, zg + 0.34, haut, 0.09, 'pierre' if 1 < a < 6 else 'noir')
    for a, b in ((0.0, 0.55), (6.85, 7.4)): A(a, b, 0.0, H - 0.02, 0.18, 'pierre')
    cotes(F, s0, s1, H, PIERRE)


def zaza(F, s0, s1, H):
    """Marbre noir entre deux piliers clairs : quatre baies hautes et étroites, porte cuivrée étroite au milieu, nom au-dessus."""
    k = (s1 - s0) / 8.6; X = lambda m: s0 + m * k; zh, zf = 2.0, 2.67; haut = H - 0.1
    A = lambda a, b, z0, z1, d, nom: aplat(F, X(a), X(b), z0, z1, d, 'capucines008-' + nom)
    fond(F, X(3.55), X(5.05), zh, 'capucines008-cuivre'); F.verre(X(3.55), X(5.05), 0.05, zh, 0.0, False)
    for a, b in ((3.55, 3.67), (4.27, 4.33), (4.93, 5.05)): A(a, b, 0.05, zh, 0.02, 'socle')
    A(0.5, 3.55, 0.0, zh, 0.1, 'marbre'); A(5.05, 8.1, 0.0, zh, 0.1, 'marbre')
    for x, g in ((3.55, 1), (5.05, -1)): F.joue(X(x), -0.02, 0.1, 0.0, zh, MARBRE, g)
    z = 'capucines008-zaza'; g0, g1 = X(3.2), X(5.4)
    F.mur(g0, g1, zh, zf, 0.11, z); A(0.5, 3.2, zh, zf, 0.11, 'marbre'); A(5.4, 8.1, zh, zf, 0.11, 'marbre')
    A(0.5, 8.1, zf, haut, 0.04, 'marbre')
    for i in range(4):
        a = 1.05 + i * 1.83; A(a, a + 1.0, zf + 0.06, haut - 0.06, 0.05, 'vitre')
        for x in (a - 0.16, a + 1.0): A(x, x + 0.16, zf, haut, 0.08, 'pierre')
    A(0.5, 8.1, haut, H - 0.02, 0.12, 'marbre')
    for a, b in ((0.0, 0.5), (8.1, 8.6)): A(a, b, 0.0, H - 0.02, 0.18, 'pierre')
    cotes(F, s0, s1, H, PIERRE)


FACADES = {'cap8-magasin': magasin, 'cap8-vetements1': birma, 'cap8-vetements2': zaza}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'cap8-magasin': ((0.0, 2.4, 0.02, BOIS), (2.4, 3.4, 0.04, NOIR), (3.4, None, 0.02, PIERRE)),
        'cap8-vetements1': ((0.0, 1.9, -0.05, NOIR), (1.9, 2.8, 0.05, GRIS_STORE), (2.8, None, 0.02, GLACE)),
        'cap8-vetements2': ((0.0, 2.7, 0.02, MARBRE), (2.7, None, 0.02, VITRE))}
