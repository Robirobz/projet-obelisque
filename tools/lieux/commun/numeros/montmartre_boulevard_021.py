"""21, boulevard Montmartre (lieu `montmartre`, T913). `qui_est_la.py` : Taqueria Nomás (restauration rapide, OpenStreetMap du 2026-05-29) et la banque (OpenStreetMap du 2026-08-30),
rien de plus récent contre eux ; vus sur les photos Panoramax du 29 oct. 2026, regardées seulement. Mètres depuis le bord gauche vu de la rue et depuis le trottoir,
sur une hauteur de référence de 4,18 m (ramenée à H), mesurés sur les photos.

Taqueria Nomás (`mon21-rapide`, petit indépendant : son vrai nom)
  police : « TAQUERIA NOMÁS » en capitales bâton grasses (sans empattement), rouge brique, 0,42 m sur 4,4 m, 84 % du bandeau, au milieu, accent sur le A, large blanc entre les deux mots
  couleurs : faïence blanche à carreaux, bandeau blanc cerné de gris, menuiseries blanches, rouge du nom et du menu, deux appliques orange
  forme en gros : bandeau large, imposte vitrée, porte-accordéon blanche à vantaux étroits, le vantail de gauche ouvert sur une salle sombre, en retrait ; piliers de faïence, le gauche plus large
  enseigne sur la rue : aucune potence
  signes distinctifs : le bandeau blanc à lettres rouges, la faïence, les appliques rondes, le menu en petites lignes rouges, deux tabourets rouges

Banque (`mon21-banque` : la marque et son emblème ne sont ni écrits ni imités)
  police : « BANQUE » en capitales bâton moyennes gris clair sur les plaques grises au-dessus des deux fenêtres, et en noir sur l'enseigne en potence
  couleurs : pierre crème dorée, menuiseries gris-vert, vitres sombres, plaques grises translucides, potence blanche à liseré rouge
  forme en gros : distributeur à petit auvent blanc sous une grille, fenêtre à plaque, porte à imposte en retrait, fenêtre à plaque, haute fenêtre
  enseigne sur la rue : petite potence blanche au bout droit
  signes distinctifs : les trois hautes baies gris-vert à plaques, le distributeur"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from devantures_outils import Panneau, aplat, drapeau, uni
from enseignes_rue import ecrire, glyphe, large

LIEU = 'montmartre'
FAIENCE, ROUGE, BLANC, NOIR = (222, 219, 210), (216, 46, 44), (236, 234, 228), (30, 26, 24)
PIERRE, VERT, PLAQUE = (212, 192, 156), (104, 108, 98), (116, 120, 112)
REF = 4.18

NOM, NOM_L, NOM_H = 'TAQUERIA NOMAS', 5.3, 0.74


def nom_rouge():
    t = Panneau(NOM_L, NOM_H, 36, (232, 229, 221)); t.d.rectangle([*t.P(0.015, NOM_H - 0.015), *t.P(NOM_L - 0.015, 0.015)], outline=(150, 146, 138), width=round(0.035 * t.k))
    a, h, e, z = 0.42, 0.40, 0.23, 0.13; l = NOM_L - 2 * a
    t.baton(a, a + l, z, h, NOM, ROUGE, e=e, esp=0.26)
    w = [glyphe(c)[0] if c != ' ' else 0.1 for c in NOM]; k = (l - e * h) / (sum(w) + 0.26 * (len(w) - 1)); i = NOM.rindex('A')          # l'accent du A de NOMÁS
    x = a + e * h / 2 + (sum(w[:i]) + 0.26 * i + w[i] / 2) * k
    t.d.line([t.P(x - 0.02, z + h + 0.035), t.P(x + 0.09, z + h + 0.135)], fill=ROUGE, width=round(0.065 * t.k))
    return t.fini()


def faience():
    """Carreaux blancs carrés de 0,2 m, joints fins."""
    t = Panneau(1.4, 3.2, 20, FAIENCE)
    for i in range(8): t.d.line([t.P(i * 0.2, 0), t.P(i * 0.2, 3.2)], fill=(188, 186, 178), width=round(0.018 * t.k))
    for j in range(17): t.d.line([t.P(0, j * 0.2), t.P(1.4, j * 0.2)], fill=(188, 186, 178), width=round(0.018 * t.k))
    return t.fini()


def menu():
    """Le menu peint sur la faïence : des lignes rouges de longueurs inégales, sans un mot."""
    t = Panneau(0.8, 1.0, 30, FAIENCE)
    for z, l, e in ((0.9, 0.6, 0.07), (0.78, 0.44, 0.03), (0.71, 0.55, 0.03), (0.55, 0.38, 0.06), (0.43, 0.6, 0.03), (0.36, 0.5, 0.03), (0.2, 0.56, 0.06), (0.08, 0.4, 0.03)):
        t.rect(0.1, z, 0.1 + l, z + e, ROUGE)
    return t.fini()


def lueur(t, liste, flou):
    L = Image.new('RGB', t.im.size, 0); d = ImageDraw.Draw(L)
    for x, z, rx, rz, c in liste: d.ellipse([*t.P(x - rx, z + rz), *t.P(x + rx, z - rz)], fill=c)
    L = L.filter(ImageFilter.GaussianBlur(flou * t.k)); t.im = Image.fromarray(np.minimum(255, np.asarray(t.im, int) + np.asarray(L, int)).astype(np.uint8)); t.d = ImageDraw.Draw(t.im)


def salle():
    """La salle vue par la porte ouverte : très sombre, une ardoise de menu éclairée en haut, deux lueurs chaudes."""
    t = Panneau(1.15, 2.5, 20, NOIR)
    lueur(t, [(0.7, 1.5, 0.3, 0.12, (90, 50, 18)), (0.3, 1.0, 0.14, 0.2, (40, 24, 12))], 0.09)
    t.rect(0.05, 2.02, 1.02, 2.42, (150, 122, 92))
    for z, x, l in ((2.3, 0.1, 0.34), (2.18, 0.1, 0.26), (2.3, 0.6, 0.3), (2.12, 0.6, 0.24)): t.rect(x, z, x + l, z + 0.035, (96, 40, 32))
    t.rect(0.1, 0.0, 1.0, 0.72, (52, 34, 26))
    return t.fini()


def vantaux():
    """La porte-accordéon repliée : cinq vantaux étroits à montants blancs, vitre sombre aux reflets inégaux."""
    L, H_ = 2.75, 2.5; t = Panneau(L, H_, 24, (38, 32, 30))
    lueur(t, [(0.35, 1.6, 0.12, 0.3, (60, 38, 20)), (1.45, 1.35, 0.2, 0.1, (96, 56, 20)), (2.35, 1.9, 0.1, 0.22, (48, 40, 36))], 0.07)
    for x0, z0, x1, z1, c in ((0.18, 0.2, 0.4, 2.35, (64, 62, 66)), (1.75, 0.5, 2.0, 2.3, (60, 56, 58))): t.d.line([t.P(x0, z0), t.P(x1, z1)], fill=c, width=round(0.05 * t.k))
    for i in range(6):
        x = i * (L - 0.11) / 5; t.rect(x, 0, x + 0.11, H_, BLANC)
    t.rect(0, 0, L, 0.16, BLANC); t.rect(0, H_ - 0.09, L, H_, BLANC)
    for i in range(5): t.rect((i + 0.5) * (L - 0.11) / 5 + 0.14, 1.0, (i + 0.5) * (L - 0.11) / 5 + 0.17, 1.22, (170, 168, 160))
    return t.fini()


def imposte():
    t = Panneau(3.9, 0.5, 18, (64, 60, 56))
    lueur(t, [(0.6, 0.32, 0.12, 0.06, (150, 140, 110)), (2.9, 0.3, 0.08, 0.05, (140, 120, 80))], 0.04)
    t.d.line([t.P(1.3, 0.04), t.P(1.7, 0.46)], fill=(106, 104, 102), width=round(0.08 * t.k))
    t.d.rectangle([*t.P(0.02, 0.48), *t.P(3.88, 0.02)], outline=BLANC, width=round(0.06 * t.k)); t.rect(1.1, 0, 1.2, 0.5, BLANC); t.rect(2.5, 0, 2.58, 0.5, BLANC)
    return t.fini()


def fenetre(l, h, graine, plaque, mot=True):
    """Une haute baie gris-vert : vitre sombre (reflets de ciel en haut, propres à chaque baie) et, au-dessus de `plaque`, la plaque grise au nom."""
    t = Panneau(l, h, 26, (34, 40, 38)); rnd = np.random.default_rng(graine)
    haut = plaque or h
    for _ in range(3):                                                             # reflets de ciel en haut, ternes, chacun le sien
        x, z = rnd.uniform(0.15, l - 0.15), rnd.uniform(haut * 0.6, haut - 0.15); v = int(rnd.uniform(16, 42))
        lueur(t, [(x, z, rnd.uniform(0.06, 0.35), rnd.uniform(0.04, 0.16), (v, v + int(rnd.uniform(4, 14)), v + int(rnd.uniform(8, 22))))], 0.04)
    for _ in range(2):
        x, z = rnd.uniform(0.1, l - 0.4), rnd.uniform(0.2, 1.0); t.rect(x, z, x + rnd.uniform(0.1, 0.3), z + rnd.uniform(0.03, 0.5), (int(rnd.uniform(38, 58)),) * 3)
    if plaque:
        t.rect(0, plaque, l, h, PLAQUE)
        if mot:
            u = (l - 0.24) / large('BANQUE', 0.22, 0.15)
            ecrire(t.d, *t.P(0.12, plaque + (h - plaque - u) / 2), u * t.k, 'BANQUE', (232, 235, 228), 0.15, 0.22)
        t.rect(0, plaque - 0.05, l, plaque + 0.03, VERT)
    t.d.rectangle([*t.P(0.03, h - 0.03), *t.P(l - 0.03, 0.03)], outline=VERT, width=round(0.09 * t.k))
    return t.fini()


def porte():
    t = Panneau(1.4, 2.75, 18, (30, 38, 36))
    lueur(t, [(0.9, 1.9, 0.15, 0.3, (34, 56, 52)), (0.45, 1.0, 0.12, 0.08, (60, 50, 30))], 0.07)
    for x in (0.02, 0.62, 1.3): t.rect(x, 0, x + 0.09, 2.75, VERT)
    t.rect(0, 2.66, 1.4, 2.75, VERT); t.rect(0, 0, 1.4, 0.2, VERT); t.rect(0.78, 1.0, 0.82, 1.45, (188, 190, 180)); t.rect(0.2, 1.55, 0.44, 1.7, (80, 150, 108))
    return t.fini()


def distributeur():
    t = Panneau(1.1, 1.45, 24, (36, 38, 40))
    t.rect(0.1, 0.62, 1.0, 1.35, (16, 18, 22)); t.rect(0.24, 0.82, 0.78, 1.2, (60, 110, 170)); t.rect(0.3, 1.05, 0.66, 1.1, (200, 220, 240)); t.rect(0.14, 0.24, 0.96, 0.52, (150, 152, 148)); t.rect(0.28, 0.34, 0.56, 0.4, NOIR); t.rect(0.66, 0.34, 0.82, 0.4, (90, 180, 110))
    return t.fini()


def grille():
    t = Panneau(1.1, 0.8, 20, (96, 96, 90))
    for i in range(8): t.rect(0.05, 0.06 + i * 0.09, 1.05, 0.1 + i * 0.09, (46, 46, 44))
    return t.fini()


def potence():
    t = Panneau(0.62, 0.9, 40, (232, 232, 228)); t.rect(0, 0, 0.62, 0.16, ROUGE); t.d.rectangle([*t.P(0.015, 0.885), *t.P(0.605, 0.015)], outline=ROUGE, width=round(0.045 * t.k))
    u = 0.52 / large('BANQUE', 0.2, 0.16); ecrire(t.d, *t.P(0.05, 0.45), u * t.k, 'BANQUE', (34, 36, 40), 0.16, 0.2)
    return t.fini()


def globe():
    t = Panneau(0.4, 0.4, 40, FAIENCE)
    def rond(r, c): t.d.ellipse([*t.P(0.2 - r, 0.2 + r), *t.P(0.2 + r, 0.2 - r)], fill=c)
    rond(0.19, (240, 216, 170)); rond(0.14, (96, 70, 44)); rond(0.11, (255, 140, 40)); rond(0.055, (255, 232, 170))
    return t.fini()


def images():
    return {'mon021-nom': nom_rouge(), 'mon021-faience': faience(), 'mon021-menu': menu(), 'mon021-salle': salle(), 'mon021-vantaux': vantaux(), 'mon021-imposte': imposte(),
            'mon021-f1': fenetre(1.4, 3.7, 3, 2.55), 'mon021-f2': fenetre(1.4, 3.7, 11, 2.55), 'mon021-f3': fenetre(1.25, 3.7, 23, 0), 'mon021-haute': fenetre(1.4, 1.1, 7, 0),
            'mon021-porte': porte(), 'mon021-dab': distributeur(), 'mon021-grille': grille(), 'mon021-potence': potence(),
            'mon021-blanc': uni(BLANC), 'mon021-rouge': uni(ROUGE), 'mon021-applique': globe()}


def applique(F, s, z, H):
    """Une applique ronde qui sort de la faïence : globe orange au cœur clair, sur la plaque du carreau (sans bord visible)."""
    F.mur(s - 0.2, s + 0.2, z - 0.2 * H, z + 0.2 * H, 0.1, 'mon021-applique')


def rapide(F, s0, s1, H):
    k = (H - 0.02) / REF; L = s1 - s0; X = lambda m: s0 + m * L / 6.0; Z = lambda z: z * k
    pa, pm, pb = 1.35, 2.45, 5.25
    # piliers de faïence et allège au-dessus du bandeau
    F.mur(X(0), X(pa), 0.0, Z(3.2), 0.08, 'mon021-faience', (0.0, 1.0), (0.0, 1.0)); F.mur(X(pb), X(6.0), 0.0, Z(3.2), 0.08, 'mon021-faience', (0.0, 0.55), (0.0, 1.0))
    F.mur(s0, s1, Z(3.2), Z(4.05), 0.08, 'mon021-faience', (0.0, 1.0), (0.7, 0.95)); aplat(F, s0, s1, Z(4.05), H - 0.02, 0.03, 'mon021-blanc')
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.03, 0.08, 0.0, H - 0.02, FAIENCE, g)
    # bandeau au nom, en saillie
    F.mur(X(0.35), X(0.35 + NOM_L), Z(3.2), Z(3.2 + NOM_H), 0.18, 'mon021-nom'); F.plat(X(0.35), X(0.35 + NOM_L), 0.08, 0.18, Z(3.2), (150, 146, 138), False)
    # imposte, porte ouverte en retrait, vantaux repliés
    F.mur(X(pa), X(pb), Z(2.56), Z(3.2), 0.05, 'mon021-imposte')
    F.mur(X(pa), X(pm), 0.0, Z(2.56), -0.32, 'mon021-salle')
    for s, g in ((X(pa), 1), (X(pm), -1)): F.joue(s, -0.32, 0.08, 0.0, Z(2.56), BLANC, g)
    F.plat(X(pa), X(pm), -0.32, 0.05, Z(2.56), (170, 166, 156), False)
    F.mur(X(pm), X(pb), 0.0, Z(2.56), 0.04, 'mon021-vantaux')
    # menu, appliques, deux tabourets
    F.mur(X(0.3), X(1.1), Z(0.8), Z(1.8), 0.09, 'mon021-menu')
    applique(F, X(0.85), Z(2.25), k); applique(F, X(5.62), Z(2.5), k)
    for m in (0.55, 4.9):
        aplat(F, X(m), X(m + 0.36), 0.5, 0.58, 0.5, 'mon021-rouge')
        for a in (m + 0.03, m + 0.28): aplat(F, X(a), X(a + 0.05), 0.0, 0.5, 0.5, 'mon021-rouge')


def banque(F, s0, s1, H):
    k = (H - 0.02) / REF; L = s1 - s0; X = lambda m: s0 + m * L / 9.0; Z = lambda z: z * k
    # la pierre : piliers, soubassement et allège, de la teinte de l'immeuble
    baies = ((0.3, 1.4), (1.8, 3.2), (3.7, 5.1), (5.6, 7.0), (7.5, 8.75))
    bords = [0.0, *[v for b in baies for v in b], 9.0]
    for a, b in zip(bords[::2], bords[1::2]): F.pan(X(a), X(b), 0.0, Z(3.95), 0.06, PIERRE)
    F.pan(s0, s1, Z(3.95), H - 0.02, 0.06, PIERRE)
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.03, 0.06, 0.0, H - 0.02, PIERRE, g)
    for a, b in baies[1:]:
        if a != 3.7: F.pan(X(a), X(b), 0.0, Z(0.25), 0.02, PIERRE)
    # distributeur sous sa grille, petit auvent blanc
    F.mur(X(0.3), X(1.4), Z(0.0), Z(0.8), 0.0, 'mon021-grille', (0.0, 1.0), (0.0, 0.1)); F.mur(X(0.3), X(1.4), Z(0.8), Z(2.3), 0.0, 'mon021-dab')
    F.pan(X(0.3), X(1.4), Z(2.3), Z(2.95), 0.02, PIERRE); F.mur(X(0.3), X(1.4), Z(2.95), Z(3.75), 0.02, 'mon021-grille'); F.pan(X(0.3), X(1.4), Z(3.75), Z(3.95), 0.02, PIERRE)
    F.bloc(X(0.22), X(1.48), 0.0, 0.34, Z(2.36), Z(2.52), (226, 226, 220), 'fhb')
    # les fenêtres à plaque, la porte en retrait et son imposte, la haute fenêtre
    F.mur(X(1.8), X(3.2), Z(0.25), Z(3.95), -0.06, 'mon021-f1'); F.mur(X(5.6), X(7.0), Z(0.25), Z(3.95), -0.06, 'mon021-f2'); F.mur(X(7.5), X(8.75), Z(0.25), Z(3.95), -0.06, 'mon021-f3')
    F.mur(X(3.7), X(5.1), Z(2.75), Z(3.95), -0.06, 'mon021-haute'); F.mur(X(3.7), X(5.1), 0.0, Z(2.75), -0.28, 'mon021-porte')
    for s, g in ((X(3.7), 1), (X(5.1), -1)): F.joue(s, -0.28, 0.06, 0.0, Z(2.75), VERT, g)
    F.plat(X(3.7), X(5.1), -0.28, -0.06, Z(2.75), VERT, False)
    for a, b in baies[1:]:
        for s, g in ((X(a), 1), (X(b), -1)): F.joue(s, -0.06, 0.06, Z(2.75) if a == 3.7 else Z(0.25), Z(3.95), VERT, g)
    drapeau(F, X(8.9), Z(2.55), 'mon021-potence', 0.62, 0.9 * k, (180, 60, 56), d0=0.16)


FACADES = {'mon21-rapide': rapide, 'mon21-banque': banque}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'mon21-rapide': ((0.0, 2.6, -0.05, (120, 112, 104)), (2.6, 3.2, 0.02, (200, 198, 190)), (3.2, None, 0.05, FAIENCE)),
        'mon21-banque': ((0.0, 2.75, -0.05, (92, 94, 84)), (2.75, 3.9, -0.03, (110, 112, 100)), (3.9, None, 0.04, PIERRE))}
