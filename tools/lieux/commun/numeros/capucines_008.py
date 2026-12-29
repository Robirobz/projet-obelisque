"""8, boulevard des Capucines (lieu `capucines`, T861). `qui_est_la.py` : les deux boutiques de vêtements d'OpenStreetMap, rien de plus récent contre elles ; le grand magasin
d'angle est lu sur les photos Panoramax du 29 oct. 2026, regardées seulement (travaux, à confirmer). Noms du jeu : `commerces.md`. Mètres depuis le bord gauche vu de la rue.

Lancelot (`cap8-magasin`)
  police : grandes capitales au trait égal, demi-grasses, sur le bandeau noir au-dessus de l'entrée, « LA » et la fin roses, « NC » blanches ; « PARIS 1875 » petit et espacé dessous
  couleurs : contreplaqué clair presque orangé, bandeau noir, lettres blanches et roses
  forme en gros : palissade sur toute la hauteur du rez-de-chaussée, entrée sombre aux deux tiers, palissade encore à droite
  enseigne sur la rue : aucune
  signes distinctifs : le contreplaqué des travaux et son panneau blanc, les lettres qui débordent presque du bandeau

Birma (`cap8-vetements1`)
  police : capitales à empattements, grasses, larges, blanches, répétées sur chacune des trois glaces du haut ; petite redite sur le store du milieu
  couleurs : devanture noire, glaces gris vert sombre, stores gris moyen
  forme en gros : trois travées égales, glaces hautes à nom, trois stores gris en pente, vitrines sombres et entrée dessous
  enseigne sur la rue : aucune
  signes distinctifs : le nom trois fois, les trois stores gris

Zaza (`cap8-vetements2`)
  police : capitales hautes à empattements très contrastées (pleins gras, déliés fins), serrées au point de se toucher, blanches, petites, au milieu au-dessus de la porte
  couleurs : marbre noir à peine veiné, lettres blanches, fenêtres du haut claires et chaudes
  forme en gros : rangée de fenêtres claires en haut, grands pans noirs pleins, une porte vitrée haute au milieu
  enseigne sur la rue : aucune
  signes distinctifs : le noir presque entier, la porte éclairée, pas de store"""
import numpy as np
from PIL import Image, ImageDraw

from devantures_outils import Panneau, aplat, uni
from enseignes_rue import glyphe

LIEU = 'capucines'

SOMBRE, LUEUR = (46, 32, 18), (164, 120, 78)
BOIS, BOIS_B, AFFICHE = (214, 170, 108), (198, 154, 96), (232, 230, 224)
NOIR, BANDEAU, BLANC, ROSE = (36, 25, 11), (34, 23, 10), (242, 240, 236), (232, 128, 140)
GRIS_STORE, GLACE, MARBRE, CLAIR = (128, 130, 132), (58, 70, 68), (35, 23, 9), (214, 196, 164)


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
         'capucines008-store': uni(GRIS_STORE), 'capucines008-sombre': uni(SOMBRE), 'capucines008-lueur': uni(LUEUR), 'capucines008-glace': uni(GLACE),
         'capucines008-marbre': uni(MARBRE), 'capucines008-clair': uni(CLAIR)}
    g = Panneau(5.5, 1.3, 80.5, BANDEAU)
    baton(g, 2.75, 0.44, 0.74, 'LANCELOT', [ROSE, ROSE, BLANC, BLANC, ROSE, ROSE, ROSE, ROSE], 0.17, 0.2)
    baton(g, 2.75, 0.09, 0.23, 'PARIS 1875', [BLANC] * 10, 0.16, 0.34)
    r['capucines008-lancelot'] = g.fini()
    v = Panneau(1.5, 0.42, 100, GLACE); capitales(v, 0.75, 0.04, 0.34, 'BIRMA', BLANC, GRAS, 0.1); r['capucines008-birma'] = v.fini()
    s = Panneau(0.8, 0.22, 100, GRIS_STORE); capitales(s, 0.4, 0.045, 0.13, 'BIRMA', BLANC, GRAS, 0.12); r['capucines008-lambrequin'] = s.fini()
    z = Panneau(1.6, 0.52, 100, MARBRE); capitales(z, 0.8, 0.02, 0.48, 'ZAZA', BLANC, FIN, -0.09); r['capucines008-zaza'] = z.fini()
    return r


def fond(F, a, b, z1, nom):
    """Derrière la glace, un fond uni : la pièce d'avant et ses objets ne tiennent pas dans les 200 triangles."""
    aplat(F, a, b, 0.05, z1, -0.3, nom); F.joue(a, -0.3, 0.1, 0.05, z1, SOMBRE, 1); F.joue(b, -0.3, 0.1, 0.05, z1, SOMBRE, -1); F.plat(a, b, -0.3, 0.1, z1, SOMBRE, False)


def cotes(F, s0, s1, H, c):
    F.joue(s0, -0.02, 0.12, 0, H - 0.04, c, -1); F.joue(s1, -0.02, 0.12, 0, H - 0.04, c, 1)


def magasin(F, s0, s1, H):
    """Le grand magasin en travaux : palissade de contreplaqué, entrée sombre aux deux tiers, bandeau noir au grand nom."""
    k = (s1 - s0) / 17.6; X = lambda m: s0 + m * k; zh = 2.65; zb = min(3.95, H - 0.12)
    A = lambda a, b, z0, z1, d, nom: aplat(F, X(a), X(b), z0, z1, d, 'capucines008-' + nom)
    for i, (a, b) in enumerate(((0.3, 2.9), (2.9, 5.5), (5.5, 8.1), (8.1, 10.4), (13.2, 15.2), (15.2, 17.3))): A(a, b, 0.0, zh, 0.12, ('bois', 'bois-b')[i % 2])
    A(3.4, 5.4, 1.35, 2.05, 0.135, 'blanc')
    fond(F, X(10.4), X(13.2), zh, 'capucines008-sombre'); F.verre(X(10.4), X(13.2), 0.05, zh, 0.0, False)
    for a, b in ((10.4, 10.55), (11.74, 11.86), (13.05, 13.2), (0, 0.3), (17.3, 17.6)): A(a, b, 0.0, zh, 0.14, 'noir')
    g0, g1 = X(8.55), X(14.05)                                                      # le nom : 5,5 m, sur l'entrée
    F.mur(g0, g1, zh, zb, 0.15, 'capucines008-lancelot')
    for a, b in ((s0, g0), (g1, s1)): aplat(F, a, b, zh, zb, 0.15, ('capucines008-lancelot', (0.0, 0.02), (0.02, 0.1)))
    A(0, 17.6, zb, H - 0.04, 0.06, 'noir'); F.plat(s0, s1, 0.0, 0.15, zh, NOIR, False)
    cotes(F, s0, s1, H, NOIR)


def birma(F, s0, s1, H):
    """Trois travées noires : glace haute au nom, store gris en pente, vitrine sombre dessous, porte au milieu."""
    k = (s1 - s0) / 7.4; X = lambda m: s0 + m * k; zv, zg = 2.05, 2.45; haut = H - 0.1
    N = lambda a, b, z0, z1, d=0.1: aplat(F, X(a), X(b), z0, z1, d, 'capucines008-noir')
    fond(F, X(0.2), X(7.2), zg, 'capucines008-sombre')
    F.verre(X(0.2), X(2.55), 0.3, zg, 0.0, False); F.verre(X(2.55), X(4.85), 0.05, zg, -0.2, False); F.verre(X(4.85), X(7.2), 0.3, zg, 0.0, False)
    for a, b in ((0.2, 2.5), (4.9, 7.2)): N(a, b, 0.0, 0.3)
    for a, b in ((0, 0.2), (2.45, 2.62), (4.78, 4.95), (7.2, 7.4)): N(a, b, 0.0, haut, 0.12)
    N(0, 7.4, zg - 0.08, zg + 0.06, 0.11); N(0, 7.4, haut, H - 0.02, 0.13)
    u0, u1, v0, v1 = F.R.uv('capucines008-store', 0.25, 0.75, 0.25, 0.75)
    for i, (a, b) in enumerate(((0.2, 2.45), (2.62, 4.78), (4.95, 7.2))):
        aplat(F, X(a), X(b), zg + 0.06, haut, 0.05, 'capucines008-glace'); c = (X(a) + X(b)) / 2
        F.mur(c - 0.75 * k, c + 0.75 * k, zg + 0.3, zg + 0.72, 0.06, 'capucines008-birma')
        d1, z1, z0 = 0.6, zg, 2.05
        F.E._verser(F.E.rasant, [F.q(X(a), d1, z0), F.q(X(b), d1, z0), F.q(X(b), 0.11, z1), F.q(X(a), 0.11, z1)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
        aplat(F, X(a), X(b), z0 - 0.22, z0, d1, 'capucines008-store')
        if i == 1: F.mur(c - 0.4 * k, c + 0.4 * k, z0 - 0.22, z0, d1 + 0.005, 'capucines008-lambrequin')
    cotes(F, s0, s1, H, NOIR)


def zaza(F, s0, s1, H):
    """Marbre noir presque plein : fenêtres claires en haut, porte vitrée haute au milieu, petit nom au-dessus."""
    k = (s1 - s0) / 8.6; X = lambda m: s0 + m * k; zh, zf = 2.2, 2.82; haut = H - 0.16
    M = lambda a, b, z0, z1, d=0.1: aplat(F, X(a), X(b), z0, z1, d, 'capucines008-marbre')
    fond(F, X(3.1), X(5.5), zh, 'capucines008-lueur'); F.verre(X(3.1), X(5.5), 0.05, zh, 0.0, False)
    for a, b in ((3.1, 3.2), (4.26, 4.34), (5.4, 5.5)): aplat(F, X(a), X(b), 0.05, zh, 0.02, 'capucines008-clair')
    M(0, 3.1, 0.0, zh); M(5.5, 8.6, 0.0, zh)
    for x, g in ((3.1, 1), (5.5, -1)): F.joue(X(x), -0.02, 0.1, 0.0, zh, MARBRE, g)
    M(0, 3.2, zh, zf); M(5.4, 8.6, zh, zf); F.mur(X(3.5), X(5.1), zh + 0.05, zf - 0.05, 0.11, 'capucines008-zaza')
    M(3.2, 3.5, zh, zf, 0.1); M(5.1, 5.4, zh, zf, 0.1); M(3.5, 5.1, zh, zh + 0.05, 0.11); M(3.5, 5.1, zf - 0.05, zf, 0.11)
    aplat(F, X(0.45), X(8.15), zf, haut, 0.04, 'capucines008-clair')
    for x in (0.45, 2.33, 4.24, 6.15, 8.03): M(x, x + 0.12, zf, haut, 0.07)
    M(0, 0.45, zf, haut); M(8.15, 8.6, zf, haut); M(0, 8.6, haut, H - 0.02, 0.12)
    cotes(F, s0, s1, H, MARBRE)


FACADES = {'cap8-magasin': magasin, 'cap8-vetements1': birma, 'cap8-vetements2': zaza}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'cap8-magasin': ((0.0, 2.65, 0.02, BOIS), (2.65, None, 0.04, NOIR)),
        'cap8-vetements1': ((0.0, 2.05, -0.05, NOIR), (2.05, 2.45, 0.05, GRIS_STORE), (2.45, None, 0.02, NOIR)),
        'cap8-vetements2': ((0.0, 2.8, 0.02, MARBRE), (2.8, 3.4, -0.02, CLAIR), (3.4, None, 0.02, MARBRE))}
