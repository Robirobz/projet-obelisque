"""11, boulevard des Italiens (lieu `montmartre`, T883). `qui_est_la.py` (29 déc. 2026) : « Café Le Marivaux » (photo du 29 oct. 2026, Sirene et la Ville ; absent d'OpenStreetMap au numéro : à confirmer), indépendant, son vrai nom ;
le caviste (OpenStreetMap du 3 sept. 2026 et photo) est une marque : VINICOLAS (`commerces.md`) ; « merci Jérôme ! » (photo et Sirene ; à confirmer). Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement.
Parts de la largeur depuis le bord gauche vu de la rue. Ni étages ni porte de l'immeuble. La terrasse n'est pas en volume.

Café (`mita11-cafe`, à l'angle de la rue de Marivaux, à droite)
  police : « LE MARIVAUX » en capitales sans empattement grasses et serrées, rose pâle à liseré rouge (néon), sur le bandeau noir au-dessus du premier niveau, à droite vers l'angle ; « CAFE » et « LE MARIVAUX » blancs, gras, sur le lambrequin
  couleurs : store rouge franc à filet doré, bandeau noir à filet orange allumé, piliers crème et laiton, salle très sombre à lueurs chaudes, chaises rouges
  forme en gros : deux niveaux : baies sombres sous un long store rouge profond ; au-dessus, un entresol vitré à montants crème et, à gauche, une ardoise noire à lettres dorées ; puis le bandeau noir
  enseigne sur la rue : « FONDUE RACLETTE » en potence à gauche, lettres orange et jaunes autour d'une marmite
  signes distinctifs : les petites lampes rouges sous le store, les deux noms blancs et le grand nom rose

Caviste (`mita11-caviste`, au milieu)
  police : « VINICOLAS » en capitales à empattements dorées dans un cartouche arrondi à double filet doré, un peu à gauche du milieu
  couleurs : devanture rouge bordeaux, or, vitres sombres
  forme en gros : étroit ; montants rouges, porte ouverte au milieu, petit store rouge à droite au lambrequin à lettres dorées, plinthe rouge
  enseigne sur la rue : petite enseigne carrée rouge à lettre dorée en potence à gauche
  signes distinctifs : le cartouche doré, le petit store
  (le 29 oct. 2026, des panneaux de contreplaqué bouchent les glaces : provisoire, non dessiné)

Boulangerie (`mita11-boulangerie`, à gauche, après la porte)
  police : « merci jérôme ! » en bas de casse orange, petites et rondes, à droite du milieu du bandeau noir
  couleurs : devanture noire, orange, salle sombre et dorée
  forme en gros : bandeau noir bas et débordant, grande entrée ouverte au milieu, pilier noir à droite
  enseigne sur la rue : aucune
  signes distinctifs : le globe blanc à droite de l'entrée, le chevalet blanc, le petit texte blanc sur le pilier"""
from devantures_outils import Panneau, aplat, uni, drapeau
from enseignes_rue import ecrire, large

LIEU = 'montmartre'

ROUGE, NOIR, CREME, BORDEAUX, OR = (184, 24, 30), (20, 19, 20), (196, 178, 136), (142, 24, 38), (232, 182, 70)


def mot(t, x, z, h, texte, c, e, esp=0.14, genre='baton', l=None, ombre=None):
    """`texte` centré sur `x`, pied en `z`, capitales de `h` ; serré à `l` mètres au plus. `ombre` : un liseré derrière."""
    w = large(texte, esp, e) * h; k = min(1.0, l / w) if l else 1.0; h *= k; w *= k
    if ombre: ecrire(t.d, *t.P(x - w / 2, z), h * t.k, texte, ombre, e * 1.5, esp, genre)
    ecrire(t.d, *t.P(x - w / 2, z), h * t.k, texte, c, e, esp, genre)


def lueurs(t, L):
    for x, z, a, c in L: t.d.ellipse([*t.P(x - a / 2, z + a / 3), *t.P(x + a / 2, z - a / 3)], fill=c)


def images():
    r = {'italiens011-' + n: uni(c) for n, c in (('rouge', ROUGE), ('noir', NOIR), ('creme', CREME), ('bordeaux', BORDEAUX), ('or', OR), ('neon', (255, 142, 40)), ('lampe', (255, 112, 62)), ('globe', (255, 244, 220)), ('blanc', (222, 218, 208)), ('bois', (40, 28, 24)), ('pierre', (206, 190, 160)))}
    # le café : le grand nom rose à liseré rouge
    t = Panneau(3.9, 0.66, 40, NOIR); mot(t, 1.95, 0.09, 0.48, 'LE MARIVAUX', (255, 214, 204), 0.21, 0.11, l=3.72, ombre=(190, 36, 40)); r['italiens011-nom'] = t.fini()
    # le lambrequin rouge : filet doré en haut, deux noms blancs
    t = Panneau(8.8, 0.46, 30, ROUGE); t.rect(0, 0.41, 8.8, 0.46, (238, 186, 90))
    mot(t, 1.4, 0.07, 0.28, 'CAFE', (248, 242, 234), 0.2, l=1.5); mot(t, 6.2, 0.07, 0.29, 'LE MARIVAUX', (248, 242, 234), 0.2, 0.1, l=2.9); r['italiens011-lambrequin'] = t.fini()
    # la salle : très sombre, lueurs chaudes inégales ; au bas, les dossiers rouges de la terrasse
    t = Panneau(9.0, 2.5, 8, (22, 14, 11))
    lueurs(t, ((0.8, 1.7, 0.5, (96, 56, 26)), (2.1, 1.5, 0.22, (255, 196, 110)), (3.3, 1.2, 0.7, (62, 38, 22)), (4.6, 1.85, 0.2, (232, 150, 70)), (5.5, 1.4, 0.45, (112, 62, 30)), (6.7, 1.9, 0.18, (255, 210, 140)), (7.9, 1.3, 0.6, (70, 46, 24))))
    for x, h, c in ((0.5, 0.82, (132, 30, 32)), (1.35, 0.74, (150, 40, 36)), (2.5, 0.86, (110, 24, 28)), (3.6, 0.72, (148, 112, 66)), (4.3, 0.84, (136, 32, 34)), (5.6, 0.78, (120, 28, 30)), (6.5, 0.86, (146, 108, 62)), (7.4, 0.76, (134, 30, 32)), (8.4, 0.82, (112, 26, 28))):
        t.d.ellipse([*t.P(x - 0.27, h), *t.P(x + 0.27, h - 0.42)], fill=c); t.rect(x - 0.22, 0.12, x - 0.13, h - 0.3, c); t.rect(x + 0.13, 0.12, x + 0.22, h - 0.3, c)
    r['italiens011-salle'] = t.fini()
    # l'entresol : glaces sombres aux reflets pâles, l'ardoise à lettres dorées à gauche
    t = Panneau(9.0, 0.9, 24, (44, 40, 42))
    # les reflets de la façade d'en face : des bandes pâles inégales entre des montants fins, jamais deux pareilles
    t.rect(2.2, 0.07, 8.85, 0.83, (128, 138, 152))
    for u, w, z, c in ((2.3, 0.5, 0.83, (214, 210, 200)), (3.0, 0.28, 0.72, (188, 184, 178)), (3.75, 0.62, 0.83, (222, 216, 204)), (4.75, 0.22, 0.6, (160, 156, 156)), (5.3, 0.55, 0.83, (204, 200, 194)), (6.25, 0.4, 0.66, (180, 176, 172)), (7.1, 0.3, 0.83, (216, 210, 198)), (7.9, 0.5, 0.74, (150, 148, 152))):
        t.rect(u, 0.07, u + w, z, c); t.rect(u + 0.08, 0.2, u + 0.15, z - 0.14, (78, 80, 92))
    for u in (2.9, 3.6, 4.55, 5.1, 6.05, 6.9, 7.7, 8.5): t.rect(u, 0.07, u + 0.06, 0.83, (58, 44, 42))
    t.rect(2.2, 0.62, 8.85, 0.66, (58, 44, 42))
    t.rect(0.12, 0.05, 1.85, 0.86, (16, 15, 15)); mot(t, 0.98, 0.5, 0.25, 'Happy', (222, 180, 90), 0.15, 0.1, 'main', l=1.5); mot(t, 0.98, 0.2, 0.22, 'Hours', (222, 180, 90), 0.15, 0.1, 'main', l=1.5)
    r['italiens011-entresol'] = t.fini()
    # la potence : marmite bleu gris sur flamme rouge, mots orange et jaunes
    t = Panneau(0.9, 1.3, 40, (30, 22, 24))
    mot(t, 0.45, 1.05, 0.18, 'FONDUE', (255, 176, 40), 0.22, 0.1, l=0.84); mot(t, 0.45, 0.07, 0.17, 'RACLETTE', (255, 214, 60), 0.22, 0.1, l=0.84)
    t.d.ellipse([*t.P(0.14, 0.66), *t.P(0.76, 0.28)], fill=(204, 44, 34)); t.d.rounded_rectangle([*t.P(0.2, 0.92), *t.P(0.7, 0.45)], radius=0.12 * t.k, fill=(104, 126, 150)); t.rect(0.16, 0.86, 0.74, 0.96, (222, 190, 60))
    t.rect(0.41, 0.6, 0.49, 0.82, (232, 230, 224)); t.rect(0.34, 0.67, 0.56, 0.75, (232, 230, 224)); r['italiens011-potence'] = t.fini()
    # le caviste : cartouche doré
    t = Panneau(3.0, 0.64, 40, BORDEAUX)
    t.d.rounded_rectangle([*t.P(0.05, 0.6), *t.P(2.95, 0.04)], radius=0.13 * t.k, outline=OR, width=round(0.05 * t.k))
    mot(t, 1.5, 0.15, 0.34, 'VINICOLAS', (255, 214, 72), 0.17, 0.3, 'plume', l=2.66); r['italiens011-cartouche'] = t.fini()
    t = Panneau(1.9, 0.3, 32, BORDEAUX); mot(t, 0.95, 0.08, 0.14, 'VINS CHAMPAGNES', (232, 186, 86), 0.15, 0.12, l=1.76); r['italiens011-bavette'] = t.fini()
    t = Panneau(0.55, 0.55, 40, BORDEAUX); t.d.rectangle([*t.P(0.04, 0.51), *t.P(0.51, 0.04)], outline=OR, width=round(0.045 * t.k)); mot(t, 0.275, 0.12, 0.31, 'V', (255, 208, 90), 0.2, genre='plume'); r['italiens011-carre'] = t.fini()
    # ses glaces : sombres, des rangs de bouteilles à peine éclairés
    t = Panneau(4.4, 2.2, 14, (26, 17, 15))
    for z in (0.55, 1.05, 1.55):
        t.rect(0.2, z - 0.05, 4.2, z, (74, 48, 30))
        for k in range(17): x = 0.28 + 0.235 * k; t.rect(x, z, x + 0.09, z + 0.24 + 0.05 * (k * 3 % 3), ((70, 30, 30), (38, 56, 32), (110, 72, 34), (48, 26, 24))[(k * 5 + int(z * 2)) % 4])
    lueurs(t, ((1.0, 1.85, 0.4, (170, 112, 52)), (3.2, 1.9, 0.25, (240, 190, 110))))
    r['italiens011-cave'] = t.fini()
    # la boulangerie : le nom orange sur le bandeau noir
    t = Panneau(2.5, 0.5, 40, NOIR); mot(t, 1.25, 0.15, 0.26, 'merci jérôme !', (255, 152, 62), 0.17, 0.1, l=2.38); r['italiens011-jerome'] = t.fini()
    t = Panneau(8.0, 2.55, 8, (24, 17, 12))
    lueurs(t, ((1.6, 1.85, 0.16, (255, 214, 140)), (3.0, 1.1, 0.14, (255, 190, 100)), (4.0, 2.05, 0.18, (255, 222, 150)), (5.0, 1.55, 0.14, (240, 170, 84)), (1.1, 1.5, 0.6, (90, 58, 28)), (2.9, 2.0, 0.2, (255, 206, 120)), (3.7, 1.3, 0.8, (118, 74, 32)), (4.5, 1.9, 0.22, (246, 180, 90)), (5.2, 0.9, 0.5, (86, 52, 24)), (6.6, 1.6, 0.4, (60, 42, 26))))
    r['italiens011-four'] = t.fini()
    # le pilier : quelques lignes de texte blanc ; le chevalet
    t = Panneau(0.7, 0.9, 24, NOIR)
    for k, w in enumerate((0.42, 0.5, 0.34, 0.46, 0.3)): t.rect(0.12, 0.72 - 0.13 * k, 0.12 + w, 0.76 - 0.13 * k, (196, 194, 188))
    r['italiens011-texte'] = t.fini()
    return r


def pente(F, a, b, zm, zb, d1, nom):
    """Toile inclinée, du mur (`zm`) au bord (`zb`, saillie `d1`)."""
    u0, u1, v0, v1 = F.R.uv(nom, 0.25, 0.75, 0.25, 0.75)
    F.E._verser(F.E.rasant, [F.q(a, d1, zb), F.q(b, d1, zb), F.q(b, 0.1, zm), F.q(a, 0.1, zm)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def flancs(F, a, b, zm, zb, d1, c, h):
    for s, g in ((a, -1), (b, 1)): F.E.rel([F.q(s, 0.1, zm), F.q(s, d1, zb), F.q(s, d1, zb - h)], (F.t[0] * g, F.t[1] * g, 0), c)


def cafe(F, s0, s1, H):
    L = s1 - s0; X = lambda f: s0 + f * L
    F.mur(s0, s1, 0.0, 2.5, -0.14, 'italiens011-salle'); F.verre(s0, s1, 0.95, 2.5, 0.0, False)
    for f in (0.0, 0.2, 0.47, 0.72, 0.987): aplat(F, X(f), X(f) + 0.11, 0.0, 2.6, 0.05, 'italiens011-noir')
    aplat(F, s0, s1, 2.5, 3.08, 0.04, 'italiens011-noir')
    # l'entresol et ses montants crème
    F.mur(s0, s1, 3.08, 3.98, 0.05, 'italiens011-entresol')
    for f in (0.245, 0.49, 0.735, 0.975): aplat(F, X(f), X(f) + 0.14, 3.08, 3.98, 0.1, 'italiens011-creme')
    # le bandeau noir, son filet orange, le grand nom vers l'angle
    aplat(F, s0, s1, 3.98, 4.74, 0.2, 'italiens011-noir'); F.plat(s0, s1, 0.0, 0.2, 3.98, NOIR, False); F.plat(s0, s1, 0.0, 0.2, 4.74, NOIR)
    a = X(0.975) - 3.9; aplat(F, s0 + 0.15, a - 0.15, 4.3, 4.36, 0.215, 'italiens011-neon'); F.mur(a, a + 3.9, 4.03, 4.69, 0.22, 'italiens011-nom')
    if H > 4.74: aplat(F, s0, s1, 4.74, H, 0.03, 'italiens011-creme')
    # le long store rouge, profond
    g0, g1 = X(0.008), X(0.992); pente(F, g0, g1, 3.06, 2.5, 1.35, 'italiens011-rouge'); flancs(F, g0, g1, 3.06, 2.5, 1.35, ROUGE, 0.46)
    F.mur(g0, g1, 2.04, 2.5, 1.35, 'italiens011-lambrequin')
    for k in range(9):
        x = g0 + 0.45 + (g1 - g0 - 0.9) * k / 8 + 0.07 * (k * 7 % 3 - 1); aplat(F, x - 0.06, x + 0.06, 1.91, 2.02, 1.34, 'italiens011-lampe')
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.14, 0.1, 0.0, 3.98, NOIR, g)
    drapeau(F, s0 + 0.12, 3.2, 'italiens011-potence', 0.9, 1.3, (60, 44, 40), d0=0.28)


def caviste(F, s0, s1, H):
    L = s1 - s0; X = lambda f: s0 + f * L
    p0, p1 = X(0.42), X(0.66)
    F.mur(s0, p0, 0.4, 2.55, -0.1, 'italiens011-cave', (0, 0.45), (0, 1)); F.mur(p1, s1, 0.4, 2.55, -0.1, 'italiens011-cave', (0.65, 1), (0, 1)); F.verre(s0, p0, 0.4, 2.55, 0.0, False); F.verre(p1, s1, 0.4, 2.55, 0.0, False)
    aplat(F, p0, p1, 0.0, 2.55, -0.3, 'italiens011-bois'); F.joue(p0, -0.3, 0.06, 0.0, 2.55, BORDEAUX, 1); F.joue(p1, -0.3, 0.06, 0.0, 2.55, BORDEAUX, -1)
    for a, b in ((s0, p0), (p1, s1)): aplat(F, a, b, 0.0, 0.42, 0.08, 'italiens011-bordeaux'); F.plat(a, b, -0.1, 0.08, 0.42, BORDEAUX)
    for a in (s0, p0 - 0.09, p1, s1 - 0.26): aplat(F, a, a + (0.26 if a in (s0, s1 - 0.26) else 0.09), 0.42 if a in (s0, s1 - 0.26) else 0.0, 2.55, 0.09, 'italiens011-bordeaux')
    aplat(F, s0, s1, 2.55, 3.55, 0.1, 'italiens011-bordeaux'); F.plat(s0, s1, -0.1, 0.1, 2.55, (90, 16, 26), False); F.plat(s0, s1, 0.0, 0.1, 3.55, BORDEAUX)
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.1, 0.1, 0.0, 3.55, BORDEAUX, g)
    if H > 3.55: aplat(F, s0, s1, 3.55, H, 0.02, 'italiens011-pierre')
    a = X(0.46) - 1.5; F.mur(a, a + 3.0, 2.76, 3.4, 0.12, 'italiens011-cartouche')
    g0, g1 = X(0.54), X(0.97); pente(F, g0, g1, 2.68, 2.3, 0.95, 'italiens011-bordeaux'); flancs(F, g0, g1, 2.68, 2.3, 0.95, BORDEAUX, 0.3)
    F.mur(g0, g1, 2.0, 2.3, 0.95, 'italiens011-bavette')
    drapeau(F, s0 + 0.1, 2.7, 'italiens011-carre', 0.55, 0.55, OR, d0=0.2)


def boulangerie(F, s0, s1, H):
    L = s1 - s0; X = lambda f: s0 + f * L
    p0, p1, p2 = X(0.3), X(0.68), X(0.86)
    F.mur(s0, p2, 0.0, 2.55, -0.3, 'italiens011-four'); F.verre(s0, p0, 0.5, 2.45, 0.0, False); F.verre(p1, p2, 0.5, 2.45, 0.0, False)
    for a, b in ((s0, p0), (p1, p2)): aplat(F, a, b, 0.0, 0.5, 0.06, 'italiens011-noir')
    for x in (s0, X(0.15), p0 - 0.1, p1, p2 - 0.1): aplat(F, x, x + 0.1, 0.0, 2.55, 0.05, 'italiens011-noir')
    aplat(F, X(0.485), X(0.485) + 0.08, 0.0, 2.2, -0.24, 'italiens011-noir'); aplat(F, p0, p1, 2.18, 2.26, -0.2, 'italiens011-noir')
    # le pilier de droite : texte blanc et globe
    aplat(F, p2, s1, 0.0, 2.55, 0.08, 'italiens011-noir'); F.mur(p2 + 0.2, p2 + 0.9, 0.75, 1.65, 0.09, 'italiens011-texte')
    aplat(F, p2 - 0.36, p2 - 0.02, 1.9, 2.22, 0.2, 'italiens011-globe'); aplat(F, p2 - 0.28, p2 - 0.1, 1.82, 2.3, 0.19, 'italiens011-globe')
    # le bandeau noir, débordant, et le nom
    aplat(F, s0, s1, 2.55, 3.2, 0.3, 'italiens011-noir'); F.plat(s0, s1, -0.3, 0.3, 2.55, (30, 26, 24), False); F.plat(s0, s1, 0.0, 0.3, 3.2, NOIR)
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.3, 0.3, 2.55, 3.2, NOIR, g); F.joue(s, -0.3, 0.06, 0.0, 2.55, NOIR, g)
    a = X(0.68) - 1.25; F.mur(a, a + 2.5, 2.63, 3.13, 0.31, 'italiens011-jerome')
    if H > 3.2: aplat(F, s0, s1, 3.2, H, 0.02, 'italiens011-pierre')
    # le chevalet blanc contre le pilier
    aplat(F, p2 - 0.55, p2 - 0.05, 0.05, 0.85, 0.34, 'italiens011-blanc'); aplat(F, p2 - 0.47, p2 - 0.13, 0.45, 0.72, 0.345, 'italiens011-bois')


FACADES = {'mita11-cafe': cafe, 'mita11-caviste': caviste, 'mita11-boulangerie': boulangerie}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'mita11-cafe': ((0.0, 2.05, -0.05, (34, 24, 20)), (2.05, 3.06, 0.05, ROUGE), (3.06, 3.98, 0.02, (60, 62, 68)), (3.98, 4.74, 0.04, NOIR), (4.74, None, 0.02, CREME)),
        'mita11-caviste': ((0.0, 2.55, -0.05, (50, 24, 24)), (2.55, 3.55, 0.05, BORDEAUX), (3.55, None, 0.02, CREME)),
        'mita11-boulangerie': ((0.0, 2.55, -0.05, (30, 22, 18)), (2.55, 3.2, 0.05, NOIR), (3.2, None, 0.02, (206, 190, 160)))}
