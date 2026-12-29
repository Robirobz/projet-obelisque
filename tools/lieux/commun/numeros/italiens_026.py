"""26, boulevard des Italiens (lieu `capucines`, T879). `qui_est_la.py` (29 déc. 2026) : « Hanoï Cà Phê Opéra » (bar) et « Ma! Le Bouillon Chic Italien »
(restaurant, au 26 et au 28), OpenStreetMap du 2026-08-15, rien contre eux. Le premier est une enseigne à plusieurs adresses : nom proche (`commerces.md`, « Hanoï Cà Pho »).
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement (22 à 25 m). Le premier est à l'angle ouest de la rue des Italiens, le second à l'angle est, devant le 28.
Mètres depuis le bord gauche vu de la rue (l'ouest) et depuis le trottoir.

Café vietnamien (`ita26-restaurant`)
  police : capitales bâton grasses, lumineuses, jaune crème, sur un caisson brun sombre pendu sous le store, au-dessus de l'entrée
  couleurs : store gris taupe à liseré rouge, front rouge sombre, trumeau ocre, pierre claire, intérieur sombre et lampes chaudes
  forme en gros : long store incliné ; à gauche une glace éclairée, l'entrée sombre sous le nom, un trumeau avec la carte, une glace sombre
  enseigne sur la rue : aucune
  signes distinctifs : le nom lumineux, le cartouche gris sur la pierre au-dessus du store (illisible : sans texte)

Restaurant italien, l'angle (`ita26-cafe`), suite du 28
  police : aucune (le grand nom est au 28, il n'est pas répété)
  couleurs : toile crème, bord et joues rouge orangé, pierre claire, bois blond, fond sombre
  forme en gros : à l'angle une porte à petits bois, puis le même store long et profond jusqu'au 28
  enseigne sur la rue : aucune
  signes distinctifs : le bord rouge du store
Vitrines : fonds sombres à lueurs, sans salle. La façade sur la rue des Italiens n'est pas à ce dessin."""
from devantures_outils import Panneau, aplat, uni
from enseignes_rue import ecrire, large

LIEU = 'capucines'

NOM = 'HANOÏ CÀ PHO'
GRIS, ROUGE, FRONT, OCRE, PIERRE, BRUN = (150, 144, 136), (182, 46, 30), (112, 32, 26), (176, 146, 104), (200, 188, 166), (58, 32, 22)
CREME, ORANGE, BOIS, SOMBRE, LUEUR, LETTRE = (238, 224, 190), (204, 70, 40), (192, 160, 112), (34, 26, 22), (232, 156, 66), (255, 226, 140)

# les deux lignes sont élargies jusqu'aux murs : l'angle de chaque côté de la rue des Italiens (LISTE leur donnait 3,6 et 9,2 m)
LIGNES = {'ita26-restaurant': ('N', 237.45, 4.3, 'ita26-restaurant', '', 'tables', 'T', 'rouge', dict(c=(112, 32, 26), pieces=('table1',), fond='f-feuilles')),
          'ita26-cafe': ('N', 264.5, 10.0, 'ita26-cafe', '', 'cafe', 'T', 'rouge', dict(st=ORANGE, porte=0.15))}


def images():
    r = {'italiens026-' + n: uni(c) for n, c in (('gris', GRIS), ('rouge', ROUGE), ('front', FRONT), ('ocre', OCRE), ('pierre', PIERRE), ('brun', BRUN), ('creme', CREME),
                                                  ('orange', ORANGE), ('bois', BOIS), ('sombre', SOMBRE), ('lueur', LUEUR), ('cartouche', (92, 90, 88)), ('violet', (150, 78, 172)))}
    # le caisson lumineux : capitales bâton sur 2,1 m (1,35 fois la croisée de l’étage sur la photo)
    l, z = 2.1, 0.34; p = Panneau(l, z, 100, BRUN); h = 0.22; e, esp = 0.17, 0.3; w = large(NOM, esp, e) * h
    im = Panneau(w + 0.2, 0.44, 100, (0, 0, 0)); ecrire(im.d, *im.P(0.1, 0.08), h * im.k, NOM, (255, 255, 255), e, esp, 'baton')
    g = im.im.convert('L'); g = g.resize((round(min(w + 0.2, l - 0.1) * p.k), round(g.height * p.k / im.k)))
    p.im.paste(LETTRE, ((p.im.width - g.width) // 2, round(p.im.height / 2 - g.height / 2 - 0.04 * p.k)), g)
    r['italiens026-nom'] = p.fini()
    return r


ZM, ZB, D1 = 3.42, 2.66, 1.35   # store : au mur, au bord, saillie (les mêmes qu'au 28 pour la suite)


def a(F, s0, s1, z0, z1, d, nom):
    aplat(F, s0, s1, z0, z1, d, 'italiens026-' + nom)


def store(F, s0, s1, toile, bord, zl):
    """Toile inclinée, lambrequin, liseré au mur et joues."""
    u0, u1, v0, v1 = F.R.uv('italiens026-' + toile, 0.25, 0.75, 0.25, 0.75)
    F.E._verser(F.E.rasant, [F.q(s0, D1, ZB), F.q(s1, D1, ZB), F.q(s1, 0.1, ZM), F.q(s0, 0.1, ZM)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    a(F, s0, s1, ZM - 0.03, ZM + 0.09, 0.11, bord)
    a(F, s0, s1, zl, ZB, D1, toile if toile == 'creme' else bord)
    a(F, s0, s1, ZB - 0.04, ZB + 0.012, D1 + 0.008, bord)
    for s, g in ((s0, -1), (s1, 1)):
        F.E.rel([F.q(s, 0.1, ZM + 0.02), F.q(s, D1, ZB), F.q(s, D1, zl), F.q(s, 0.1, zl + 0.3)], (F.t[0] * g, F.t[1] * g, 0), ROUGE if bord == 'rouge' else ORANGE, 1.2)


def cafe(F, s0, s1, H):
    """Glace éclairée, entrée sombre sous le nom, trumeau ocre, glace sombre ; le store gris et le cartouche sur la pierre."""
    L = s1 - s0; X = lambda f: s0 + f * L
    a(F, s0, s1, 0.0, ZM, -0.12, 'sombre')
    a(F, s0, s1, ZM, H, 0.03, 'pierre')
    # glaces : la salle n'est pas à ce dessin, quelques lampes inégales
    for f, z, l in ((0.04, 1.55, 0.5), (0.1, 1.05, 0.28), (0.36, 1.7, 0.2), (0.82, 1.62, 0.26), (0.92, 1.8, 0.18)):
        a(F, X(f), X(f) + l, z, z + 0.16, -0.11, 'lueur')
    a(F, X(0.47), X(0.53), 1.55, 1.75, -0.11, 'violet')
    F.verre(s0 + 0.1, X(0.22), 0.5, 2.5, 0.0, False); F.verre(X(0.8), s1 - 0.1, 0.5, 2.5, 0.0, False)
    # front rouge sombre : montants, soubassement, traverse ; le trumeau ocre et sa carte
    for s0_, s1_ in ((s0, s0 + 0.14), (X(0.22), X(0.27)), (X(0.61), X(0.66)), (s1 - 0.14, s1)):
        a(F, s0_, s1_, 0.0, 2.5, 0.08, 'front')
    for f, g in ((0.0, 0.22), (0.8, 1.0)): a(F, X(f), X(g), 0.0, 0.5, 0.06, 'front')
    a(F, X(0.66), X(0.8), 0.0, 2.5, 0.07, 'ocre')
    a(F, X(0.695), X(0.765), 1.0, 1.55, 0.09, 'brun')
    a(F, s0, s1, 2.45, 2.7, 0.06, 'front')
    # le cartouche gris sur la pierre, sans texte
    a(F, X(0.2), X(0.7), ZM + 0.18, ZM + 0.52, 0.07, 'cartouche')
    store(F, s0 + 0.03, s1 - 0.03, 'gris', 'rouge', 2.45)
    # le nom lumineux, pendu en avant de l'entrée, sous le bord du store
    c = X(0.45); F.mur(c - 1.05, c + 1.05, 2.04, 2.38, 0.75, 'italiens026-nom')


def angle(F, s0, s1, H):
    """Suite du restaurant du 28 : porte à petits bois à l'angle, puis le même long store, jusqu'à la porte du 28 (1 m au-delà de sa ligne)."""
    b = s1 + 1.0
    a(F, s0, b, 0.0, 2.6, -0.12, 'sombre')
    a(F, s0, b, ZM, H, 0.03, 'pierre')
    for u, z, l in ((0.22, 1.78, 0.34), (0.31, 1.6, 0.2), (0.5, 1.84, 0.3), (0.73, 1.66, 0.38), (0.9, 1.8, 0.22)):
        s = s0 + (b - s0) * u; a(F, s, s + l, z, z + 0.17, -0.11, 'lueur')
    F.verre(s0 + 0.1, b - 0.1, 0.45, 2.6, 0.0, False)
    k = s0 + 1.8
    for s in (s0 + 0.08, s0 + 0.65, s0 + 1.2, k): a(F, s - 0.05, s + 0.05, 0.0, 2.6, 0.07, 'bois')
    for z in (1.35, 2.15): a(F, s0, k, z, z + 0.07, 0.065, 'bois')
    a(F, s0, b, 0.0, 0.42, 0.05, 'bois')
    for z in (0.95, 1.55): a(F, k, b, z, z + 0.07, 0.04, 'bois')
    for i in range(1, 4):
        s = k + (b - k) * i / 3; a(F, s - 0.2 if i == 3 else s - 0.1, s if i == 3 else s + 0.1, 0.0, 2.6, 0.08, 'creme')
    store(F, s0 + 0.08, b, 'creme', 'orange', 2.18)


FACADES = {'ita26-restaurant': cafe, 'ita26-cafe': angle}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'ita26-restaurant': ((0.0, 2.45, -0.05, FRONT), (2.45, ZM, 0.05, GRIS), (ZM, None, 0.02, (170, 160, 140))),
        'ita26-cafe': ((0.0, 2.18, -0.05, SOMBRE), (2.18, ZM, 0.05, (222, 200, 164)), (ZM, None, 0.02, (170, 160, 140)))}
