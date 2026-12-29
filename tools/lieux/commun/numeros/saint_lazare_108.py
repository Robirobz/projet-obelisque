"""108-110, rue Saint-Lazare : les quatre commerces des arcades de l'hôtel (lieu `havre`, T776). `qui_est_la.py` : Grande Pharmacie Bailly et Le Pain Quotidien à dessiner
(OpenStreetMap, 16 oct. 2026) ; Quai 108 et Drinks&Co « à confirmer » (absents d'OpenStreetMap, vus en photo). Photos Panoramax regardées seulement :
23 juil. et 13 août 2025 (pharmacie, Quai 108, Drinks&Co), 18 mai 2018 (Le Pain Quotidien ; celles de 2025 montrent des bannes sombres à cet endroit : à confirmer).
La glace et la salle de l'hôtel restent : on ne dessine que ce qui est devant. `F.arches` : le vide de 3 m de chaque arcade.

pharmacie
  police : « GRANDE » en capitales fines, « PHARMACIE » grasses, bâton blanc sur bandeau noir, petit, au-dessus des portes
  couleurs : menuiserie noire sur pierre claire, croix vert vif
  forme en gros : bandeau et imposte noirs à croix, porte à deux vantaux dans l'arcade de gauche, vitrine à affiche verte dans celle de droite
  enseigne sur la rue : grande croix verte en potence entre les deux arcades
  signes distinctifs : les deux croix vertes des impostes

painjour
  police : « LE BAIN QUOTIDIEN » en capitales à empattements blanches, sur un panneau sombre au milieu ; une ligne blanche fine sur le lambrequin
  couleurs : store gris anthracite, menuiserie de bois brun presque noir, emblème crème
  forme en gros : un seul long store sur les deux arcades, capot bombé au milieu, panneau du nom pendu dessous
  enseigne sur la rue : aucune
  signes distinctifs : les ifs taillés en cône dans leurs bacs

quai
  police : « QUAI 108 » en capitales à empattements fines et blanches, sur chaque lambrequin et sur les pare-vent
  couleurs : bannes gris foncé, montants noirs, verdure
  forme en gros : une banne par arcade, montants fins, pare-vent sombres coiffés d'une haie
  enseigne sur la rue : aucune
  signes distinctifs : les haies en bac

verres
  police : « DRINGS&CO » en capitales bâton blanches et grasses sur chaque lambrequin
  couleurs : bannes bleu marine, montants noirs
  forme en gros : une banne par arcade, baie à montants
  enseigne sur la rue : enseigne ronde noire en potence
  signes distinctifs : les quatre bannes bleues alignées"""
import math

from devantures_outils import Panneau, aplat, uni
from enseignes_rue import ecrire, large

LIEU = 'havre'

NOIR, ANTHRACITE, GRIS, MARINE, BOIS, VERT, FEUILLE = (22, 22, 24), (70, 66, 68), (60, 57, 58), (40, 54, 104), (44, 32, 27), (22, 190, 92), (44, 80, 46)
BLANC, CREME = (240, 240, 236), (232, 222, 192)
UNIS = dict(noir=NOIR, anthracite=ANTHRACITE, gris=GRIS, marine=MARINE, bois=BOIS, vert=VERT, feuille=FEUILLE)


def mot(t, x0, x1, z, h, texte, c, e, esp, genre='baton'):
    """`texte` centré entre `x0` et `x1`, pied en `z`, capitales de `h` au plus : il rapetisse sans se déformer."""
    h = min(h, (x1 - x0) / large(texte, esp, e)); x = (x0 + x1 - large(texte, esp, e) * h) / 2
    ecrire(t.d, *t.P(x, z), h * t.k, texte, c, e, esp, genre)


def croix(t, x, z, r, c):
    t.rect(x - r, z - r / 3, x + r, z + r / 3, c); t.rect(x - r / 3, z - r, x + r / 3, z + r, c)


def images():
    r = {'lazare108-' + n: uni(c) for n, c in UNIS.items()}
    def p(nom, l, h, fond, px=110):
        t = Panneau(l, h, px, fond); r['lazare108-' + nom] = t; return t
    t = p('pharma', 2.9, 0.4, NOIR)                                                   # « GRANDE » fin, « PHARMACIE » gras, d'un seul tenant
    g, f, e = large('GRANDE', 0.3, 0.1), large('PHARMACIE', 0.26, 0.2), 0.55; h = min(0.22, 2.76 / (g + e + f)); x = (2.9 - (g + e + f) * h) / 2
    ecrire(t.d, *t.P(x, 0.09), h * t.k, 'GRANDE', BLANC, 0.1, 0.3); ecrire(t.d, *t.P(x + (g + e) * h, 0.09), h * t.k, 'PHARMACIE', BLANC, 0.2, 0.26)
    t = p('imposte', 1.2, 0.56, NOIR, 80); croix(t, 0.6, 0.28, 0.23, VERT)
    t = p('affiche', 1.0, 1.7, (34, 92, 54), 60); t.d.ellipse([*t.P(0.12, 1.45), *t.P(0.88, 0.69)], fill=(150, 196, 120)); t.rect(0.4, 0.3, 0.62, 1.0, (232, 232, 214))
    for z, a, b in ((1.53, 0.1, 0.9), (0.18, 0.2, 0.8)): t.rect(a, z, b, z + 0.07, BLANC)
    t = p('lambrequin', 8.6, 0.28, ANTHRACITE, 100)
    for a, b, texte in ((0.05, 2.7, 'Pain au Levain Biologique & Restaurant'), (5.9, 8.55, 'Petit-Déjeuner, Brunch, Déjeuner & Dîner')): mot(t, a, b, 0.09, 0.11, texte, BLANC, 0.14, 0.18)
    t = p('pain', 3.2, 0.44, (38, 34, 34)); mot(t, 0.08, 3.12, 0.1, 0.24, 'LE BAIN QUOTIDIEN', BLANC, 0.17, 0.2, 'plume')
    t = p('capot', 3.2, 0.62, ANTHRACITE, 80); t.rect(1.38, 0.1, 1.82, 0.54, CREME); t.d.ellipse([*t.P(1.45, 0.4), *t.P(1.75, 0.2)], fill=(150, 100, 50))       # emblème à nous : une miche
    for x in (1.53, 1.61, 1.69): t.d.line([t.P(x - 0.04, 0.26), t.P(x + 0.03, 0.36)], fill=CREME, width=round(0.022 * t.k))
    t = p('quai', 3.1, 0.34, GRIS); mot(t, 0.1, 3.0, 0.05, 0.24, 'QUAI 108', BLANC, 0.2, 0.34, 'plume')
    t = p('parevent', 2.9, 0.8, (34, 36, 40), 90); t.rect(0.04, 0.04, 2.86, 0.07, (150, 154, 160)); mot(t, 0.3, 2.6, 0.3, 0.26, 'QUAI 108', BLANC, 0.13, 0.36, 'plume')
    t = p('drings', 3.1, 0.3, MARINE); mot(t, 0.1, 3.0, 0.055, 0.2, 'DRINGS&CO', BLANC, 0.2, 0.24)
    t = p('rond', 0.7, 0.7, NOIR, 90); t.d.ellipse([*t.P(0.04, 0.66), *t.P(0.66, 0.04)], outline=BLANC, width=round(0.035 * t.k))
    mot(t, 0.11, 0.59, 0.27, 0.17, 'D&CO', BLANC, 0.2, 0.2)
    return {n: q.fini() if isinstance(q, Panneau) else q for n, q in r.items()}


# ---------------------------------------------------------------- pièces de relief (teintes peintes : un sommet teinté sort bien plus sombre)
def peint(F, points, vers, nom, uv=((0.3, 0.3), (0.7, 0.3), (0.7, 0.7), (0.3, 0.7))):
    """Une face [(s, d, z)] de la teinte d'une plaque, vue du côté `vers` ; `uv` : des points de la plaque, de 0 à 1."""
    F.E._verser(F.E.rasant, [F.q(*q) for q in points], (*vers, 0), None, uv=[F.R.uv(nom, u, u, v, v)[::2] for u, v in uv[:len(points)]])


def banne(F, a, b, toile, face, z_mur=3.42, z_bord=2.94, d=0.95, h=0.3):
    """Banne en pente de `a` à `b` : dessus, dessous, joues, et son lambrequin qui porte la plaque `face`."""
    haut = ((a, 0.02, z_mur), (b, 0.02, z_mur), (b, d, z_bord), (a, d, z_bord))
    peint(F, (haut[3], haut[2], haut[1], haut[0]), F.n, toile)
    peint(F, haut, (-F.n[0], -F.n[1]), toile)
    F.mur(a, b, z_bord - h, z_bord, d, face)
    for s, g in ((a, -1), (b, 1)): peint(F, ((s, 0.02, z_mur), (s, d, z_bord), (s, 0.02, z_bord)), (F.t[0] * g, F.t[1] * g), toile)


def montants(F, m, xs, z1, teinte='lazare108-noir', z0=0.0, l=0.09):
    """Montants devant la glace de l'hôtel (45 cm derrière le nu), à `xs` du milieu `m` de l'arcade."""
    for x in xs: aplat(F, m + x - l / 2, m + x + l / 2, z0, z1, -0.38, teinte)


def solide(F, a, b, d0, d1):
    """Ce qui est posé sur le trottoir arrête le marcheur."""
    F.R.etals.append((*F.q((a + b) / 2, (d0 + d1) / 2, 0)[:2], F.n[0], F.n[1], (b - a) / 2, (d1 - d0) / 2))


def potence(F, s, z, l, h, nom, points, d0=0.12):
    """Enseigne perpendiculaire au mur, découpée selon `points` [(u, v)] de sa plaque, la même sur ses deux faces."""
    for g in (1, -1):
        P = [(s + g * 0.03, d0 + l * (1 - u if g > 0 else u), z + h * v) for u, v in points]
        peint(F, P, (F.t[0] * g, F.t[1] * g), nom, points)


# ---------------------------------------------------------------- les quatre devantures
def pharmacie(F, s0, s1, H):
    for k, (a, b) in enumerate(F.arches):
        m = (a + b) / 2
        F.mur(m - 1.45, m + 1.45, 3.04, 3.44, -0.3, 'lazare108-pharma'); aplat(F, a, b, 2.48, 3.04, -0.34, 'lazare108-noir'); F.mur(m - 0.6, m + 0.6, 2.48, 3.04, -0.32, 'lazare108-imposte')
        montants(F, m, (-1.45, 1.45), 2.48, l=0.12)
        if k == 0: montants(F, m, (-0.8, 0.0, 0.8), 2.48); aplat(F, m - 0.8, m + 0.8, 2.3, 2.48, -0.36, 'lazare108-noir')
        else: F.mur(m - 0.55, m + 0.55, 0.5, 2.3, -0.4, 'lazare108-affiche'); aplat(F, a, b, 0.0, 0.5, -0.36, 'lazare108-noir')
    s = (s0 + s1) / 2; z = 3.0; r, e = 0.55, 0.36                                    # la croix : ses deux barres, sans carré autour
    bras = ((0, r - e / 2, 2 * r, e), (r - e / 2, 0, e, r - e / 2), (r - e / 2, r + e / 2, e, r - e / 2))
    for x, y, l, h in bras: potence(F, s, z + y, l, h, 'lazare108-vert', ((0, 0), (1, 0), (1, 1), (0, 1)), 0.14 + x)


def painjour(F, s0, s1, H):
    m = (s0 + s1) / 2
    for a, b in F.arches:
        c = (a + b) / 2; aplat(F, a, b, 2.36, 2.7, -0.34, 'lazare108-bois'); aplat(F, a, b, 0.0, 0.55, -0.36, 'lazare108-bois'); montants(F, c, (-1.45, -0.5, 0.5, 1.45), 2.36, 'lazare108-bois', 0.55, 0.13)
    a, b = m - 4.3, m + 4.3; banne(F, a, b, 'lazare108-anthracite', 'lazare108-lambrequin', 3.45, 2.95, 1.05, 0.28)
    # le capot bombé, puis le panneau du nom pendu dessous
    peint(F, [(m + 3.2 * (u - 0.5), 1.08, 2.95 + 0.62 * v) for u, v in BOMBE], F.n, 'lazare108-capot', BOMBE)
    F.mur(m - 1.6, m + 1.6, 2.5, 2.94, 1.09, 'lazare108-pain')
    for x in (-3.85, -2.15, 2.15, 3.85): if_(F, m + x)


BOMBE = ((0.0, 0.0), (1.0, 0.0), (0.97, 0.66), (0.8, 0.93), (0.5, 1.0), (0.2, 0.93), (0.03, 0.66))


def if_(F, s):
    """Un if taillé en cône dans son bac."""
    F.mur(s - 0.25, s + 0.25, 0.0, 0.5, 0.66, 'lazare108-noir')
    for x, g in ((-0.25, -1), (0.25, 1)): peint(F, ((s + x, 0.18, 0.0), (s + x, 0.66, 0.0), (s + x, 0.66, 0.5), (s + x, 0.18, 0.5)), (F.t[0] * g, F.t[1] * g), 'lazare108-noir')
    peint(F, ((s - 0.29, 0.42, 0.5), (s + 0.29, 0.42, 0.5), (s, 0.42, 1.8)), F.n, 'lazare108-feuille')
    for g in (-1, 1): peint(F, ((s, 0.16, 0.5), (s, 0.66, 0.5), (s, 0.42, 1.8)), (F.t[0] * g, F.t[1] * g), 'lazare108-feuille')
    solide(F, s - 0.29, s + 0.29, 0.14, 0.68)


def quai(F, s0, s1, H):
    for a, b in F.arches:
        m = (a + b) / 2; montants(F, m, (-1.45, 0.0, 1.45), 3.2, l=0.1)
        banne(F, m - 1.55, m + 1.55, 'lazare108-gris', 'lazare108-quai', h=0.34)
        F.mur(m - 1.45, m + 1.45, 0.0, 0.8, 0.3, 'lazare108-parevent')
        aplat(F, m - 1.45, m + 1.45, 0.8, 1.12, 0.29, 'lazare108-feuille')
        solide(F, m - 1.45, m + 1.45, 0.0, 0.32)


def verres(F, s0, s1, H):
    for a, b in F.arches:
        m = (a + b) / 2; montants(F, m, (-1.45, -0.5, 0.5, 1.45), 3.2, l=0.1); aplat(F, a, b, 0.0, 0.45, -0.36, 'lazare108-noir')
        banne(F, m - 1.55, m + 1.55, 'lazare108-marine', 'lazare108-drings')
    s = (F.arches[0][1] + F.arches[1][0]) / 2; c = math.cos(math.pi / 8) / 2; d = math.sin(math.pi / 8) / 2
    potence(F, s, 3.6, 0.7, 0.7, 'lazare108-rond', [(0.5 + x, 0.5 + y) for x, y in ((-d, -c), (d, -c), (c, -d), (c, d), (d, c), (-d, c), (-c, d), (-c, -d))])


FACADES = {'pharmacie': pharmacie, 'painjour': painjour, 'quai': quai, 'verres': verres}
LOIN = {c: () for c in FACADES}
