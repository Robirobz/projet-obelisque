"""5, boulevard des Capucines (lieu `capucines`, T903). `qui_est_la.py` (29 déc. 2026) : un magasin d'électroménager, OpenStreetMap du 2026-08-30, rien
de plus récent contre lui. Le nom du jeu est « Vorwerc » (`commerces.md`) ; les deux noms des vitrines, des marques de ses appareils, sont écartés d'une ou deux lettres.
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement (20 à 23 m) : le front sombre à lettres vertes est bien celui du 5 (à sa droite la porte cochère et
la plaque « 5 », puis le 7 ; à sa gauche le café du 3). Mètres et parts lus sur ces vues redressées, de gauche à droite vu de la rue.

Électroménager (`cap5-maison`)
  police : capitales bâton grasses, vert vif lumineux, au milieu (un peu à droite) du bandeau, hautes de 6 % du front et larges de 19 %, dans un contour à deux
    lobes dessus et dessous ; sur les vitrines latérales deux noms plus petits en bas de casse grasses vertes, l'un à petit signe sur la fin
  couleurs : front noir chaud (pas bleu), piliers et soubassement plus noirs, vert vif des lettres, vitrines brun chaud éclairées, stores intérieurs crème
  forme en gros : trois baies et une porte sombre en retrait, entre la deuxième et la troisième ; une bande sombre au-dessus de chaque baie porte son nom
  enseigne sur la rue : une petite potence carrée noire à marque verte, en haut à droite
  signes distinctifs : les lettres vertes, le grand rond blanc collé sur la baie de gauche (texte illisible : des barres), les petits projecteurs sous les stores
  non lu : le texte du rond, la petite inscription verte à côté de lui, la porte (vide dans le dessin)
Vitrines : fonds sombres à lueurs rondes, produits en formes floues différentes d'une baie à l'autre ; aucun nom sur eux."""
from PIL import ImageDraw, ImageFilter

from devantures_outils import Panneau, aplat, creux, drapeau, uni
from enseignes_rue import ecrire, large

LIEU = 'capucines'

NOM, GAUCHE, DROITE = 'VORWERC', 'thermomik', 'koboll'
FRONT, PILIER, SOCLE, MOULURE, CADRE, VERT, NOIR = (56, 51, 27), (45, 37, 13), (50, 44, 20), (77, 70, 43), (36, 27, 3), (118, 255, 150), (44, 34, 6)

# parts de la largeur (s) et de la hauteur (z) du front, relevées sur la vue redressée
BAIES = ((0.054, 0.229), (0.308, 0.498), (0.679, 0.950))
PORTE = (0.523, 0.638)
ZB, ZH = 0.150, 0.630   # bas et haut des baies
NC, NZ = 0.571, 0.879                              # nom : milieu et hauteur de son milieu (part)


def images():
    r = {'capucines005-' + n: uni(c) for n, c in (('front', FRONT), ('pilier', PILIER), ('socle', SOCLE), ('moulure', MOULURE), ('cadre', CADRE))}
    # le nom et son contour à deux lobes, sur le noir même du bandeau : aucun panneau visible
    l, h = 1.62, 0.78; p = Panneau(l, h, 95, FRONT); k = p.k
    cap = 0.27
    mot(p, NOM, l / 2, h / 2 - cap / 2, cap, 1.43, 0.25, 0.17)
    t = round(0.045 * k)
    for cx in (l / 2 - 0.18, l / 2 + 0.18):   # deux arches en haut, deux en bas, qui se croisent
        for z0, z1, a0, a1 in ((0.40, 0.72, 192, 348), (0.02, 0.34, 12, 168)):
            p.d.arc([*p.P(cx - 0.24, z1), *p.P(cx + 0.24, z0)], a0, a1, fill=VERT, width=t)
    r['capucines005-nom'] = p.fini()
    for cle, nom, l, hc, w, marque in (('gauche', GAUCHE, 1.48, 0.23, 1.34, True), ('droite', DROITE, 1.04, 0.23, 0.92, False)):
        h = 0.34; p = Panneau(l, h, 90, FRONT); k = p.k
        mot(p, nom, l / 2, 0.04, hc, w, 0.23, 0.15)
        if marque:   # le petit signe au-dessus de la fin du mot
            cx, cz = (l - w) / 2 + w * large(nom[:-1], 0.15, 0.23) / large(nom, 0.15, 0.23) - 0.02, 0.305   # au-dessus du « i »
            p.d.polygon([p.P(cx - 0.045, cz), p.P(cx, cz + 0.045), p.P(cx + 0.045, cz), p.P(cx, cz - 0.045)], fill=VERT)
        r['capucines005-' + cle] = p.fini()
    # les vitrines : fond brun chaud éclairé par le haut, store crème et projecteurs, produits flous, lueurs rondes ; chaque baie la sienne
    for i, (l, h) in enumerate(((1.33, 2.0), (1.44, 2.0), (2.06, 2.0))):
        r[f'capucines005-baie{i}'] = vitrine(i, l, h)
    # la porte : noir profond, quelques lueurs chaudes au bord droit, une poignée
    p = Panneau(0.87, 2.6, 34, NOIR); k = p.k
    lueurs(p, ((0.71, 1.95, 0.08, (210, 118, 56)), (0.78, 1.55, 0.06, (232, 140, 72)), (0.68, 1.12, 0.05, (150, 80, 40)), (0.75, 0.85, 0.04, (170, 110, 60))), 0.04)
    p.rect(0.13, 0.9, 0.17, 1.3, (110, 104, 92))
    r['capucines005-porte'] = p.fini()
    p = Panneau(0.4, 0.5, 60, CADRE); k = p.k
    p.d.ellipse([*p.P(0.07, 0.38), *p.P(0.33, 0.12)], outline=VERT, width=round(0.04 * k))
    p.rect(0.13, 0.23, 0.27, 0.27, VERT)
    r['capucines005-potence'] = p.fini()
    return r


def mot(p, texte, cx, pied, cap, largeur, e, esp):
    """`texte` en bâton gras, capitales de `cap`, resserré à la `largeur` mesurée sur la photo et centré en `cx`."""
    w = large(texte, esp, e) * cap; q = Panneau(w + 0.2, cap * 1.6, round(p.k / 6), (0, 0, 0))
    ecrire(q.d, *q.P(0.1, cap * 0.3), cap * q.k, texte, (255, 255, 255), e, esp, 'baton')
    m = q.im.convert('L').crop((round(0.1 * q.k - e * cap * q.k / 2), 0, round((0.1 + w) * q.k + e * cap * q.k / 2), q.im.height))
    m = m.resize((round(largeur * p.k), round(m.height * p.k / q.k)))
    xy = (round(cx * p.k - m.width / 2), round(p.P(0, pied)[1] - cap * 1.3 * p.k))
    p.im.paste(VERT, xy, m); p.d = ImageDraw.Draw(p.im)


def lueurs(p, points, flou):
    """Des halos ronds, flous, sur la plaque."""
    for x, z, r, c in points:
        p.d.ellipse([*p.P(x - r, z + r), *p.P(x + r, z - r)], fill=c)
    p.im = p.im.filter(ImageFilter.GaussianBlur(flou * p.k)); p.d = ImageDraw.Draw(p.im)


def vitrine(i, l, h):
    p = Panneau(l, h, 34, (92, 56, 38) if i != 2 else (78, 54, 44)); k = p.k
    # le fond plus clair en haut, sous les projecteurs
    lueurs(p, (((0.62, 1.4, 0.55, (168, 108, 72)),), ((0.45, 1.45, 0.6, (176, 112, 74)), (1.1, 1.3, 0.3, (150, 100, 68))), ((0.55, 1.35, 0.5, (96, 122, 134)), (1.55, 1.4, 0.55, (160, 106, 74))))[i], 0.2)
    # des formes rondes et inégales, sourdes, à moitié fondues : (x, z, demi-largeur, demi-hauteur, teinte), d'après les masses de chaque baie
    produits = (
        ((0.22, 0.26, 0.15, 0.2, (196, 122, 62)), (0.55, 0.2, 0.11, 0.13, (214, 188, 150)), (0.96, 0.3, 0.19, 0.25, (164, 96, 52)), (0.4, 0.5, 0.09, 0.12, (170, 146, 122)), (1.12, 0.14, 0.1, 0.08, (206, 160, 100))),
        ((0.72, 0.13, 0.55, 0.06, (206, 196, 180)), (0.42, 0.88, 0.22, 0.28, (182, 166, 160)), (0.82, 0.96, 0.15, 0.19, (150, 116, 108)), (1.1, 0.72, 0.13, 0.24, (68, 52, 62)),
         (0.34, 0.36, 0.08, 0.2, (204, 148, 70)), (0.68, 0.28, 0.14, 0.11, (214, 204, 188)), (1.02, 0.3, 0.1, 0.15, (160, 72, 52))),
        ((0.34, 0.82, 0.2, 0.4, (66, 108, 122)), (0.66, 1.06, 0.24, 0.21, (96, 140, 148)), (0.86, 0.46, 0.05, 0.42, (188, 182, 170)), (1.34, 0.86, 0.34, 0.24, (38, 40, 52)),
         (1.3, 0.9, 0.17, 0.11, (80, 106, 160)), (1.18, 0.2, 0.13, 0.15, (196, 190, 180)), (1.58, 0.16, 0.19, 0.11, (166, 124, 92)), (1.82, 0.5, 0.05, 0.4, (182, 170, 156))))[i]
    for x, z, rx, rz, c in produits:
        p.d.ellipse([*p.P(x - rx, z + rz), *p.P(x + rx, z - rz * 0.9)], fill=c); p.d.ellipse([*p.P(x - rx * 0.7, z + rz * 0.2), *p.P(x + rx * 1.1, z - rz)], fill=c)
    p.im = p.im.filter(ImageFilter.GaussianBlur(0.035 * k)); p.d = ImageDraw.Draw(p.im)
    # la traverse crème du store intérieur, ses consoles et ses projecteurs allumés
    p.rect(0.04, h - 0.3, l - 0.04, h - 0.04, (176, 158, 130)); p.rect(0.04, h - 0.34, l - 0.04, h - 0.3, (226, 214, 190))
    n = (3, 3, 4)[i]
    for j in range(n):
        x = l * (j + 0.5 + 0.12 * ((j + i) % 2 - 0.5)) / n
        p.rect(x - 0.05, h - 0.45, x + 0.05, h - 0.34, (228, 220, 204)); p.d.ellipse([*p.P(x - 0.045, h - 0.44), *p.P(x + 0.045, h - 0.53)], fill=(255, 236, 196))
    if i == 0:   # le grand rond blanc collé sur la glace, au texte illisible (des barres)
        cx, cz, r = 0.66, 0.88, 0.50
        p.d.ellipse([*p.P(cx - r, cz + r), *p.P(cx + r, cz - r)], fill=(22, 20, 18), outline=(238, 236, 228), width=round(0.055 * k))
        for z, mots, c in ((1.13, ((-0.24, 0.02), (0.07, 0.26)), 0.05), (0.97, ((-0.39, -0.2), (-0.14, 0.14), (0.2, 0.38)), 0.09), (0.82, ((-0.38, 0.02), (0.08, 0.4)), 0.09), (0.66, ((-0.2, 0.22),), 0.05)):
            for a, b in mots: p.rect(cx + a, z - c / 2, cx + b, z + c / 2, (226, 224, 216))
    return p.fini()


def devanture(F, s0, s1, H):
    L = s1 - s0; X = lambda f: s0 + f * L; Z = lambda f: f * H
    a = lambda u, v, z0, z1, d, nom: aplat(F, u, v, z0, z1, d, 'capucines005-' + nom)
    # le bandeau et la bande des deux noms, les piliers, le soubassement
    a(s0, s1, Z(ZH), H, 0.05, 'front')
    a(s0, s1, Z(0.770), Z(0.787), 0.07, 'moulure')
    for u, v in ((0.0, BAIES[0][0]), (BAIES[0][1], BAIES[1][0]), (BAIES[1][1], PORTE[0]), (PORTE[1], BAIES[2][0]), (BAIES[2][1], 1.0)):
        a(X(u), X(v), 0.0, Z(ZH), 0.07, 'pilier')
    for i, (u, v) in enumerate(BAIES):
        a(X(u), X(v), 0.0, Z(ZB), 0.08, 'socle')
        F.mur(X(u), X(v), Z(ZB), Z(ZH), 0.02, f'capucines005-baie{i}')
        a(X(u), X(v), Z(ZB) - 0.02, Z(ZB) + 0.03, 0.09, 'moulure')
    # la porte en retrait, sous son linteau noir
    creux(F, X(PORTE[0]), X(PORTE[1]), 0.0, Z(0.645), 0.35, CADRE, NOIR)
    F.mur(X(PORTE[0]), X(PORTE[1]), 0.0, Z(0.645), -0.34, 'capucines005-porte')
    a(X(PORTE[0]), X(PORTE[1]), Z(0.645), Z(0.665), 0.08, 'moulure')
    # les lettres, non étirées, sur le noir même du front
    def pose(c, z, nom, l, h, d):
        F.mur(c - l / 2 * 0.93, c + l / 2 * 0.93, z - h / 2 * 0.92, z + h / 2 * 0.92, d, 'capucines005-' + nom, (0.035, 0.965), (0.04, 0.96))   # bords rentrés : la feuille bavait en filet
    k = min(1.0, H / 4.2)   # le front plus bas : les lettres suivent sa hauteur
    pose(X(NC), Z(NZ), 'nom', 1.62 * k, 0.78 * k, 0.075)
    pose(X(0.403), Z(0.701), 'gauche', 1.48 * k, 0.34 * k, 0.075)
    pose(X(0.815), Z(0.701), 'droite', 1.04 * k, 0.34 * k, 0.075)
    drapeau(F, X(0.945), Z(0.83), 'capucines005-potence', 0.4 * k, 0.5 * k, NOIR, d0=0.1, patte=NOIR)


FACADES = {'cap5-maison': devanture}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'cap5-maison': ((0.0, 0.7, 0.04, SOCLE), (0.7, 2.6, 0.02, (84, 58, 42)), (2.6, None, 0.05, FRONT))}
