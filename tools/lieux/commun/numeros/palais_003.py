"""3, boulevard du Palais (lieu `orfevres`, T825). `qui_est_la.py` : Les Deux Palais (OpenStreetMap, 28 juil. 2026) et Maison Bosc (30 sept. 2025) restent.
Allure vue sur les photos Panoramax du 11 et du 25 oct. 2025, regardées seulement. Clefs `palais-6` (le café, à gauche vu de la rue, à l'angle) et `palais-7` (le tailleur).
Mètres depuis le bord gauche vu de la rue (le nord) et depuis le trottoir.

Les Deux Palais (`palais-6`)
  police : « Les Deux Palais » en anglaise fine, sombre, sur le lambrequin gris beige de la guérite de droite ; une petite marque sombre illisible au-dessus, sur la toile verte ; aucune ligne secondaire lue
  couleurs : toiles vert sauge à rayures claires obliques, lambrequins rose beige à festons, menuiseries vert gris, soubassement vert sombre, vitres éclairées chaudes
  forme en gros : deux étages de stores sur une galerie claire, baies hautes à montants fins sur soubassement bas, guérite en saillie à droite
  enseigne sur la rue : la guérite à toit de toile
  signes distinctifs : les deux rangs de festons, les rayures, la guérite

Maison Bosc (`palais-7`)
  police : « Maison Bosc » en anglaise liée, brun rouge, au milieu du panneau bas (sur 63 % de sa largeur) ; deux petites lignes d'anglaise sur le panneau haut, illisibles : des traits, sans mots
  couleurs : pierre beige rosé, panneaux gris mauve, cadres crème, vitres très sombres, plaque noire à lettres dorées à gauche
  forme en gros : devanture étroite et haute : deux panneaux, une imposte vitrée entre eux, fenêtre à gauche et porte vitrée à droite
  enseigne sur la rue : aucune
  signes distinctifs : les deux panneaux mauves, la plaque noire, la plaque de laiton sur la porte"""
import math

from devantures_outils import Panneau, aplat, uni

LIEU = 'orfevres'

# Bosc : teintes relevées sur la photo (soir) puis éclaircies
PIERRE, MAUVE, CREME, VITRE, BRUN, LAITON = (218, 190, 154), (186, 174, 174), (222, 214, 196), (36, 32, 32), (112, 66, 56), (206, 172, 96)
# café
SAUGE, RAIE, ROSE, BOIS, SOCLE, AMBRE, GRIS, ENCRE = (112, 140, 126), (172, 190, 174), (198, 164, 144), (152, 170, 144), (62, 80, 72), (122, 90, 52), (178, 172, 154), (34, 40, 34)

# l'anglaise à nous, liée : hauteur 1 = la capitale, bas de casse à 0,56 ; (avance, chemins) pour `Panneau.plume`
ANGLAISE = {
    'M': (1.05, [[(0.0, 0.14), (0.12, 0.02), (0.22, 0.2), (0.34, 0.62), (0.42, 1.0), (0.46, 0.7), (0.5, 0.35), (0.62, 0.62), (0.8, 1.0), (0.76, 0.6), (0.74, 0.14), (0.82, 0.0), (1.0, 0.14)]]),
    'B': (0.8, [[(0.34, 0.92), (0.27, 0.55), (0.17, 0.08), (0.07, 0.0), (0.02, 0.1)], [(0.04, 0.72), (0.18, 0.94), (0.44, 1.02), (0.64, 0.9), (0.58, 0.66), (0.28, 0.53), (0.54, 0.48), (0.66, 0.28), (0.52, 0.06), (0.24, 0.02), (0.14, 0.14)]]),
    'L': (0.66, [[(0.5, 0.82), (0.44, 1.0), (0.32, 0.92), (0.28, 0.62), (0.2, 0.22), (0.06, 0.02), (0.0, 0.1), (0.14, 0.18), (0.36, 0.04), (0.64, 0.1)]]),
    'D': (0.86, [[(0.34, 0.96), (0.26, 0.55), (0.17, 0.06), (0.04, 0.03)], [(0.08, 0.8), (0.24, 0.98), (0.56, 0.96), (0.74, 0.72), (0.7, 0.36), (0.48, 0.08), (0.2, 0.02), (0.1, 0.08)]]),
    'P': (0.7, [[(0.34, 0.94), (0.26, 0.55), (0.18, 0.08), (0.06, 0.0), (0.02, 0.1)], [(0.06, 0.76), (0.22, 0.96), (0.52, 1.0), (0.66, 0.82), (0.54, 0.58), (0.28, 0.5)]]),
    'a': (0.54, [[(0.4, 0.46), (0.28, 0.56), (0.12, 0.44), (0.06, 0.18), (0.14, 0.02), (0.28, 0.1), (0.42, 0.52)], [(0.42, 0.52), (0.34, 0.16), (0.38, 0.01), (0.54, 0.12)]]),
    'c': (0.38, [[(0.3, 0.5), (0.18, 0.56), (0.08, 0.36), (0.06, 0.12), (0.18, 0.0), (0.38, 0.12)]]),
    'e': (0.4, [[(0.0, 0.12), (0.2, 0.26), (0.32, 0.45), (0.22, 0.57), (0.1, 0.42), (0.08, 0.16), (0.18, 0.01), (0.4, 0.12)]]),
    'i': (0.3, [[(0.0, 0.12), (0.18, 0.55), (0.11, 0.18), (0.14, 0.01), (0.3, 0.12)], [(0.23, 0.74), (0.25, 0.8)]]),
    'l': (0.36, [[(0.0, 0.12), (0.22, 0.55), (0.32, 0.9), (0.22, 0.99), (0.14, 0.78), (0.1, 0.3), (0.16, 0.01), (0.36, 0.12)]]),
    'n': (0.54, [[(0.0, 0.34), (0.14, 0.56), (0.1, 0.02)], [(0.11, 0.26), (0.24, 0.5), (0.36, 0.55), (0.37, 0.4), (0.33, 0.1), (0.4, 0.0), (0.54, 0.12)]]),
    'o': (0.46, [[(0.24, 0.55), (0.1, 0.4), (0.06, 0.12), (0.17, 0.0), (0.32, 0.12), (0.36, 0.4), (0.24, 0.55), (0.28, 0.4), (0.46, 0.44)]]),
    's': (0.4, [[(0.0, 0.12), (0.14, 0.32), (0.22, 0.58), (0.3, 0.36), (0.31, 0.14), (0.19, 0.0), (0.05, 0.07)], [(0.3, 0.08), (0.4, 0.12)]]),
    'u': (0.56, [[(0.04, 0.54), (0.06, 0.2), (0.14, 0.02), (0.28, 0.08), (0.4, 0.54)], [(0.4, 0.54), (0.34, 0.16), (0.4, 0.01), (0.56, 0.12)]]),
    'x': (0.5, [[(0.04, 0.46), (0.16, 0.55), (0.24, 0.34), (0.32, 0.05), (0.48, 0.1)], [(0.44, 0.54), (0.24, 0.3), (0.04, 0.0)]]),
    ' ': (0.34, [])}


def images():
    """Les plaques, pour la feuille des boutiques."""
    r = {'palais003-' + n: uni(c) for n, c in (('sauge', SAUGE), ('bois', BOIS), ('socle', SOCLE), ('ambre', AMBRE), ('gris', GRIS))}
    # Bosc : la pierre et ses joints, la plaque, l'imposte, la fenêtre et la porte
    t = Panneau(3.2, 3.45, 80, PIERRE)
    for k in range(1, 10): t.rect(0, 0.36 * k, 3.2, 0.36 * k + 0.018, (176, 156, 134))
    t.rect(0.46, 0.0, 2.74, 3.43, CREME)
    t.rect(0.54, 2.58, 2.66, 2.74, (84, 74, 64))                      # l'imposte
    for x0, x1 in ((0.54, 1.82), (1.9, 2.66)): t.rect(x0, 0.14, x1, 1.86, VITRE)
    t.d.polygon([t.P(0.7, 0.14), t.P(1.0, 0.14), t.P(1.5, 1.86), t.P(1.2, 1.86)], fill=(54, 52, 56))
    t.rect(1.99, 0.32, 2.57, 1.76, CREME); t.rect(2.02, 0.35, 2.54, 1.73, VITRE); t.rect(2.08, 0.9, 2.44, 1.04, LAITON)
    t.rect(0.54, 0.0, 2.66, 0.1, (150, 134, 116))
    t.rect(0.04, 1.0, 0.4, 1.56, (22, 20, 20))                        # la plaque noire, ses lignes dorées
    for z, e in ((1.44, 0.04), (1.33, 0.022), (1.24, 0.022), (1.15, 0.022), (1.06, 0.022)): t.rect(0.08, z, 0.36 if e > 0.03 else 0.32, z + e, LAITON)
    r['palais003-bosc'] = t.fini()
    t = Panneau(2.12, 0.62, 150, MAUVE); t.rect(0.04, 0.03, 2.08, 0.05, (158, 146, 148))
    t.plume(0.36, 1.76, 0.19, 0.29, 'Maison Bosc', BRUN, e=0.11, pente=0.3, alphabet=ANGLAISE)
    r['palais003-nom'] = t.fini()
    t = Panneau(2.12, 0.6, 130, MAUVE)
    for x0, x1, z in ((0.45, 1.66, 0.34), (0.82, 1.3, 0.18)):          # des boucles d'anglaise sans un mot : illisible sur la photo
        n = round((x1 - x0) / 0.012); P = [t.P(x0 + (x1 - x0) * i / n + 0.012 * math.sin(2.1 * i), z + 0.028 + 0.028 * math.cos(2.1 * i) * (1 if i % 11 else 2.1)) for i in range(n + 1)]
        for i in range(0, n, 17): t.d.line(P[i:i + 15], fill=(112, 100, 100), width=round(0.011 * t.k), joint='curve')
    r['palais003-lignes'] = t.fini()
    # le café : la toile rayée en oblique (une rayure tous les 20 cm), le lambrequin à festons (14 cm)
    t = Panneau(4.6, 0.4, 70, SAUGE)
    for k in range(-3, 24): x = 0.2 * k; t.d.polygon([t.P(x, 0), t.P(x + 0.09, 0), t.P(x + 0.33, 0.4), t.P(x + 0.24, 0.4)], fill=RAIE)
    r['palais003-toile'] = t.fini()
    t = Panneau(4.6, 0.3, 80, ROSE); t.rect(0, 0.27, 4.6, 0.3, (112, 92, 82)); t.rect(0, 0, 4.6, 0.07, AMBRE)
    for k in range(33): x = 0.14 * k; t.d.ellipse([*t.P(x + 0.005, 0.13), *t.P(x + 0.135, 0.01)], fill=ROSE)
    r['palais003-feston'] = t.fini()
    # la guérite : sa marque sur la toile, le nom sur le lambrequin
    t = Panneau(1.9, 0.62, 80, SAUGE); t.d.ellipse([*t.P(0.82, 0.42), *t.P(1.0, 0.24)], fill=ENCRE); t.d.polygon([t.P(0.95, 0.34), t.P(1.14, 0.3), t.P(0.95, 0.26)], fill=ENCRE)
    r['palais003-marque'] = t.fini()
    t = Panneau(1.9, 0.44, 150, GRIS); t.rect(0, 0, 1.9, 0.07, AMBRE)
    for k in range(14): x = 0.01 + 0.136 * k; t.d.ellipse([*t.P(x, 0.13), *t.P(x + 0.128, 0.01)], fill=GRIS)
    t.plume(0.06, 1.8, 0.165, 0.245, 'Les Deux Palais', ENCRE, e=0.11, pente=0.3, alphabet=ANGLAISE)
    r['palais003-guerite'] = t.fini()
    return r


def pente(F, a, b, d0, z0, d1, z1, nom, u=(0, 1)):
    """Une toile en pente, du bord avant (`d0`, `z0`) au bord arrière (`d1`, `z1`)."""
    u0, u1, v0, v1 = F.R.uv(nom, *u, 0, 1)
    F.E._verser(F.E.rasant, [F.q(a, d0, z0), F.q(b, d0, z0), F.q(b, d1, z1), F.q(a, d1, z1)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def joue_toile(F, s, g, d0, z0, d1, z1, bas, nom):
    """La joue d'une toile : de `bas` au bord avant, puis en pente jusqu'au mur."""
    u0, u1, v0, v1 = F.R.uv(nom, 0.3, 0.7, 0.3, 0.7)
    F.E._verser(F.E.rasant, [F.q(s, d0, bas), F.q(s, d1, bas), F.q(s, d1, z1), F.q(s, d0, z0)], (F.t[0] * g, F.t[1] * g, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def palais(F, s0, s1, H):
    """Le café : il déborde de 70 cm de chaque côté de son jour ; soubassement, baies à montants fins, deux rangs de stores, la guérite à droite."""
    a, b = s0 - 0.7, s1 + 0.7; g = b - 1.9; k = (g - a) / 2.7
    aplat(F, a, b, 0.0, 3.45, 0.012, 'palais003-ambre')                    # le fond sombre et chaud : on s'arrête à la vitre
    aplat(F, a, b, 0.0, 0.58, 0.07, 'palais003-socle'); aplat(F, a, b, 0.58, 0.66, 0.1, 'palais003-bois'); aplat(F, a, b, 2.4, 2.5, 0.08, 'palais003-bois')
    M = [a + k * 0.68 * i for i in range(4)] + [g, g + 0.5, g + 1.4, b]
    for x in M: aplat(F, max(a, x - 0.05), min(b, x + 0.05), 0.66, 2.4, 0.08, 'palais003-bois')
    for x, y in zip(M, M[1:]): F.verre(x + 0.05, y - 0.05, 0.66, 2.4, 0.03, False)
    aplat(F, g + 0.535, g + 1.365, 0.08, 0.66, 0.08, 'palais003-bois'); aplat(F, g + 1.26, g + 1.31, 1.05, 1.25, 0.1, 'palais003-gris')      # la porte et sa poignée
    # la galerie claire entre les deux rangs, et le rang du haut
    aplat(F, a, b, 2.96, 3.02, 0.14, 'palais003-gris'); aplat(F, a, b, 3.24, 3.3, 0.14, 'palais003-gris')
    for i in range(8): x = a + (b - a) * i / 7; aplat(F, max(a, x - 0.025), min(b, x + 0.025), 3.0, 3.26, 0.13, 'palais003-gris')
    pente(F, a, b, 0.6, 3.56, 0.1, 3.92, 'palais003-toile'); F.mur(a, b, 3.3, 3.56, 0.6, 'palais003-feston')
    part = (g - a) / (b - a)
    pente(F, a, g, 1.0, 2.66, 0.1, 3.0, 'palais003-toile', (0, part)); F.mur(a, g, 2.36, 2.66, 1.0, 'palais003-feston', (0, part))
    for s, sens in ((a, -1), (b, 1)): joue_toile(F, s, sens, 0.6, 3.56, 0.1, 3.92, 3.3, 'palais003-sauge')
    joue_toile(F, a, -1, 1.0, 2.66, 0.1, 3.0, 2.44, 'palais003-sauge')
    # la guérite
    pente(F, g, b + 0.02, 1.2, 2.92, 0.12, 3.54, 'palais003-marque'); F.mur(g, b + 0.02, 2.48, 2.92, 1.2, 'palais003-guerite')
    for s, sens in ((g, -1), (b + 0.02, 1)): joue_toile(F, s, sens, 1.2, 2.92, 0.12, 3.54, 2.55, 'palais003-sauge')


def bosc(F, s0, s1, H):
    """Le tailleur : la pierre, les deux panneaux mauves et leur imposte, la fenêtre et la porte, la plaque noire."""
    k = (s1 - s0) / 3.2; X = lambda m: s0 + m * k
    F.mur(s0, s1, 0.0, H, 0.02, 'palais003-bosc')
    F.mur(X(0.54), X(2.66), 1.94, 2.54, 0.05, 'palais003-nom'); F.mur(X(0.54), X(2.66), 2.78, H - 0.07, 0.05, 'palais003-lignes')
    for x, y in ((0.54, 1.82), (1.9, 1.99), (2.57, 2.66)): F.verre(X(x), X(y), 0.14, 1.86, 0.04, False)
    for x0, x1 in ((0.46, 0.54), (1.82, 1.9), (2.66, 2.74)): aplat(F, X(x0), X(x1), 0.0, 1.9, 0.06, ('palais003-bosc', (0.24, 0.245), (0.7, 0.71)))
    F.plat(X(0.46), X(2.74), 0.0, 0.1, H - 0.02, CREME)


FACADES = {'palais-6': palais, 'palais-7': bosc}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'palais-6': ((0.0, 2.36, 0.02, AMBRE), (2.36, 2.66, 0.1, ROSE), (2.66, None, 0.04, SAUGE)), 'palais-7': ((0.0, 1.9, -0.02, VITRE), (1.9, None, 0.02, MAUVE))}
