"""36, boulevard des Italiens (lieu `capucines`, T899). `qui_est_la.py` (29 déc. 2026) : une restauration rapide (nom : `commerces.md`, OpenStreetMap du 2026-08-31 ; Sirene et la Ville donnent
le même nom), rien contre lui ; marque déformée en « Burger Kinq ».
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement (22 à 27 m, l'immeuble d'angle arrondi : le 36 est à gauche du 34, à la marquise de verre).

Restauration rapide (`ita36-rapide`)
  police : sur la retombée, un panneau blanc au petit carré rouge et capitales bâton brun-rouge, illisibles à cette distance (dessinées : « BURGER KINQ », le nom du jeu) ; au-dessus, deux
    écussons clairs à barres orange et lettres rouges, les plus lisibles de loin
  couleurs : brun-rouge rouille (bandeau), verre gris-vert de la marquise à nervures blanches, cadres noirs, lueurs orangées, affiche rose et rouge
  forme en gros : profonde marquise de verre inclinée sur toute la largeur, bandeau dessous, puis des vitres à cadres noirs, porte double à gauche du milieu
  enseigne sur la rue : les deux écussons au-dessus de la marquise
  signes distinctifs : la marquise à nervures, le bandeau rouille, les écussons, l'affiche au burger
Écart voulu : écusson à nous (deux barres orange arrondies et le nom déformé), non le logo ; l'affiche est un burger à nous. Vitrines : fond sombre à lueurs rondes, sans salle."""
import numpy as np

from devantures_outils import Panneau, aplat, uni

LIEU = 'capucines'

NOM = 'BURGER KINQ'
SOMBRE, NOIR, ROUILLE, BLANC, CREME, ORANGE, ROUGE, BRUN, VERRE, NERVURE, COEUR, ROSE = ((28, 22, 18), (34, 30, 28), (142, 58, 38), (238, 234, 226), (246, 238, 218), (232, 134, 34),
                                                                                       (196, 36, 30), (118, 44, 28), (112, 132, 126), (226, 230, 226), (255, 198, 110), (214, 60, 110))
PIERRE, METAL = (196, 186, 164), (132, 124, 112)


def images():
    r = {'italiens036-' + n: uni(c) for n, c in (('sombre', SOMBRE), ('noir', NOIR), ('rouille', ROUILLE), ('nervure', NERVURE), ('orange', ORANGE), ('coeur', COEUR), ('blanc', BLANC), ('pierre', PIERRE), ('metal', METAL))}
    # le panneau blanc de la retombée : un carré rouge et le nom en capitales brun-rouge
    p = Panneau(2.5, 0.36, 72, BLANC); p.rect(0.08, 0.06, 0.34, 0.3, ROUGE); p.rect(0.12, 0.2, 0.3, 0.23, BLANC); p.rect(0.12, 0.13, 0.3, 0.16, BLANC)
    p.baton(0.44, 2.4, 0.07, 0.23, NOM, BRUN, e=0.2, esp=0.24); r['italiens036-nom'] = p.fini()
    # l'écusson : fond crème, une barre orange arrondie en haut et en bas, le nom sur deux lignes
    p = Panneau(0.62, 0.56, 112, CREME); k = p.k
    p.d.rounded_rectangle([*p.P(0.05, 0.53), *p.P(0.57, 0.41)], round(0.06 * k), fill=ORANGE); p.d.rounded_rectangle([*p.P(0.05, 0.14), *p.P(0.57, 0.04)], round(0.05 * k), fill=ORANGE)
    p.baton(0.05, 0.57, 0.275, 0.12, 'BURGER', ROUGE, e=0.28, esp=0.22); p.baton(0.08, 0.54, 0.15, 0.12, 'KINQ', ROUGE, e=0.28, esp=0.22); r['italiens036-ecusson'] = p.fini()
    # la marquise : verre gris-vert, reflet, et ses nervures blanches
    p = Panneau(6.4, 1.2, 24, VERRE); p.rect(0, 0.7, 6.4, 0.95, (146, 164, 156))
    for i in range(10): p.rect(i * 0.7 + 0.02, 0, i * 0.7 + 0.09, 1.2, NERVURE)
    p.rect(0, 0.56, 6.4, 0.6, NERVURE); r['italiens036-verriere'] = p.fini()
    # la lueur ronde des salles
    d = np.hypot(*np.mgrid[-1:1:24j, -1:1:24j]); t = np.clip((1 - d) * 1.7, 0, 1)[..., None]
    r['italiens036-halo'] = (np.uint8(np.array(SOMBRE) + t * (np.array((214, 130, 50)) - np.array(SOMBRE))), 1, 1, None)
    # l'affiche : rose et rouge, un burger à nous
    p = Panneau(0.8, 1.0, 40, ROSE); p.rect(0, 0, 0.8, 0.34, ROUGE); p.d.ellipse([*p.P(0.1, 0.86), *p.P(0.7, 0.54)], fill=(226, 152, 60)); p.rect(0.08, 0.62, 0.72, 0.68, (96, 150, 56))
    p.rect(0.1, 0.52, 0.7, 0.62, (102, 44, 24)); p.d.rounded_rectangle([*p.P(0.11, 0.52), *p.P(0.69, 0.4)], round(0.05 * p.k), fill=(206, 130, 48)); p.rect(0.14, 0.14, 0.66, 0.22, CREME); r['italiens036-affiche'] = p.fini()
    return r


def a(F, s0, s1, z0, z1, d, nom):
    aplat(F, s0, s1, z0, z1, d, 'italiens036-' + nom)


ZM, ZB, D = 3.62, 3.08, 1.35   # la marquise : au mur, au bord, saillie


def rapide(F, s0, s1, H):
    """Vitres à cadres noirs sous une marquise de verre profonde ; bandeau rouille au panneau blanc nommé, deux écussons au-dessus."""
    L = s1 - s0; X = lambda f: s0 + f * L
    a(F, s0, s1, 0.0, ZM, -0.12, 'sombre')
    a(F, s0, s1, ZM - 0.04, H, 0.03, 'pierre')
    for f, z, r in ((0.07, 1.7, 0.45), (0.42, 2.0, 0.35), (0.62, 1.35, 0.55), (0.82, 1.95, 0.7), (0.93, 1.0, 0.45)):   # lueurs rondes, plus chaudes à droite
        F.mur(X(f) - r, X(f) + r, z - r * 0.8, z + r * 0.8, -0.113, 'italiens036-halo')
    F.verre(s0 + 0.1, s1 - 0.1, 0.35, 2.65, 0.0, False)
    for f in (0.0, 0.12, 0.34, 0.54, 0.76, 0.985):
        a(F, X(f), X(f) + 0.11, 0.0, 2.65, 0.06, 'noir')
    for f in (0.135, 0.227, 0.32):                                 # la porte double : montants et traverse en métal, deux poignées
        a(F, X(f), X(f) + 0.06, 0.0, 2.36, 0.07, 'metal')
    a(F, X(0.135), X(0.32) + 0.06, 2.3, 2.36, 0.072, 'metal')
    a(F, X(0.21), X(0.215) + 0.04, 0.95, 1.35, 0.08, 'blanc'); a(F, X(0.25), X(0.25) + 0.045, 0.95, 1.35, 0.08, 'blanc')
    a(F, X(0.35), X(1.0), 0.0, 0.35, 0.05, 'noir')
    F.mur(X(0.79), X(0.79) + 0.8, 1.0, 2.0, 0.09, 'italiens036-affiche')
    a(F, s0, s1, 2.62, 3.06, 0.14, 'rouille')
    c = X(0.34); F.mur(c - 1.25, c + 1.25, 2.66, 3.02, 0.16, 'italiens036-nom')
    # la marquise : verre incliné à nervures, joues, rive blanche ; le bandeau reste visible dessous
    u0, u1, v0, v1 = F.R.uv('italiens036-verriere', 0.0, 1.0, 0.0, 1.0)
    F.E._verser(F.E.rasant, [F.q(s0, D, ZB), F.q(s1, D, ZB), F.q(s1, 0.08, ZM), F.q(s0, 0.08, ZM)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    a(F, s0, s1, ZB - 0.07, ZB + 0.02, D + 0.01, 'nervure')
    for s, g in ((s0, -1), (s1, 1)):
        F.E.rel([F.q(s, 0.08, ZM), F.q(s, D, ZB), F.q(s, 0.08, ZB - 0.05)], (F.t[0] * g, F.t[1] * g, 0), NOIR, 1.0)
    for f in (0.2, 0.68):
        c = X(f); F.mur(c - 0.42, c + 0.42, 3.66, 4.42, 0.4, 'italiens036-ecusson')


FACADES = {'ita36-rapide': rapide}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'ita36-rapide': ((0.0, 2.62, -0.05, NOIR), (2.62, 3.08, 0.05, ROUILLE), (3.08, 3.6, 0.3, VERRE), (3.6, None, 0.02, (206, 196, 176)))}
