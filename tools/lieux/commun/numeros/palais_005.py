"""5, boulevard du Palais (lieu `orfevres`, T825). `qui_est_la.py` : L'Annexe (restaurant, OpenStreetMap, 30 sept. 2025) et le commerce de souvenirs sans nom (même date) restent.
Allure vue sur les photos Panoramax du 11 et du 25 oct. 2025, regardées seulement. Clefs `palais-8` (le tabac-souvenirs, à gauche vu de la rue) et `palais-9` (L'Annexe).
Mètres depuis le bord gauche vu de la rue (le nord) et depuis le trottoir.

Le tabac-souvenirs (`palais-8`), sans nom
  police : la carotte rouge, « TABAC » en bâtons blancs l'un sous l'autre ; aucun nom de boutique lu
  couleurs : rideau gris clair à lames, graffitis rouge, vert vif et violet, marquise ardoise à lambrequin bleu, piliers de pierre
  forme en gros : une seule travée étroite sous une marquise de fer à consoles, rideau baissé entre deux piliers
  enseigne sur la rue : la carotte à gauche ; au-dessus, une oriflamme rouge et blanche « TABAC » / « SOUVENIRS »
  signes distinctifs : la marquise, le rideau tagué, la carotte

L'Annexe (`palais-9`)
  police : « L'ANNEXE » en capitales à empattements, grasses et étroites, dorées, au milieu d'un bandeau sombre (un tiers de sa largeur) ; « l'annexe » en petite anglaise brune sur le lambrequin crème
  couleurs : bandeau vert noir, store taupe clair, lambrequin crème festonné, joue orangée à droite et crème à gauche, menuiseries bois sombre, vitres noires
  forme en gros : devanture large : bandeau haut, store sur toute la longueur, terrasse vitrée à montants noirs dessous
  enseigne sur la rue : les deux petites toiles en bout de store
  signes distinctifs : les lettres d'or sur le bandeau sombre, la guirlande verte sous le store
"""
import math

from devantures_outils import Panneau, aplat, souple, uni

LIEU = 'orfevres'

# teintes des photos (soir), éclaircies
FOND, BOIS, NOIR, TOILE, CREME, ORANGE, OR, BRUN, VERT = (74, 68, 32), (104, 70, 44), (34, 28, 20), (168, 154, 126), (232, 220, 184), (196, 116, 64), (232, 184, 72), (110, 76, 52), (66, 98, 52)
PIERRE, LAME, ARDOISE, BLEU, ROUGE, BLANC = (214, 194, 160), (204, 204, 200), (62, 70, 82), (38, 78, 128), (190, 36, 40), (240, 238, 232)

# capitales à empattements, à nous : (largeur, pleins en polygones, case de 1 de haut)
def _ser(x0, x1, z0=0.0, z1=1.0): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
def _barre(x0, z0, x1, z1, e): return [(x0, z0), (x0 + e, z0), (x1 + e, z1), (x1, z1)]
CAP = {
    'L': (0.62, [_ser(0.08, 0.26), _ser(0.0, 0.36, 0.91), _ser(0.0, 0.62, 0.0, 0.11), _ser(0.52, 0.62, 0.0, 0.3)]),
    "'": (0.2, [[(0.04, 1.0), (0.18, 1.0), (0.08, 0.64), (0.04, 0.66)]]),
    'A': (0.76, [_barre(0.04, 0.0, 0.3, 1.0, 0.09), _barre(0.54, 0.0, 0.3, 1.0, 0.18), _ser(0.2, 0.56, 0.26, 0.36), _ser(0.0, 0.2, 0.0, 0.08), _ser(0.46, 0.76, 0.0, 0.08)]),
    'N': (0.74, [_ser(0.08, 0.17), _ser(0.58, 0.67), _barre(0.5, 0.0, 0.08, 1.0, 0.17), _ser(0.0, 0.26, 0.0, 0.08), _ser(0.0, 0.17, 0.92), _ser(0.48, 0.74, 0.92)]),
    'E': (0.6, [_ser(0.08, 0.26), _ser(0.0, 0.58, 0.89), _ser(0.0, 0.6, 0.0, 0.11), _ser(0.26, 0.44, 0.46, 0.56), _ser(0.5, 0.58, 0.68, 0.9), _ser(0.52, 0.6, 0.1, 0.34), _ser(0.38, 0.45, 0.36, 0.66)]),
    'X': (0.76, [_barre(0.06, 0.0, 0.52, 1.0, 0.09), _barre(0.5, 0.0, 0.06, 1.0, 0.2), _ser(0.0, 0.24, 0.0, 0.08), _ser(0.54, 0.76, 0.0, 0.08), _ser(0.0, 0.34, 0.92), _ser(0.46, 0.68, 0.92)]),
}
MONTANTS = (0.05, 0.62, 1.2, 1.78, 2.72, 3.3, 3.93, 4.55)
# l'anglaise du lambrequin, à nous : (avance, chemins) pour `Panneau.plume`
MAIN = {
    'l': (0.36, [[(0.0, 0.12), (0.22, 0.55), (0.32, 0.9), (0.22, 0.99), (0.14, 0.78), (0.1, 0.3), (0.16, 0.01), (0.36, 0.12)]]),
    "'": (0.18, [[(0.12, 0.96), (0.05, 0.72)]]),
    'a': (0.54, [[(0.4, 0.46), (0.28, 0.56), (0.12, 0.44), (0.06, 0.18), (0.14, 0.02), (0.28, 0.1), (0.42, 0.52)], [(0.42, 0.52), (0.34, 0.16), (0.38, 0.01), (0.54, 0.12)]]),
    'n': (0.54, [[(0.0, 0.34), (0.14, 0.56), (0.1, 0.02)], [(0.11, 0.26), (0.24, 0.5), (0.36, 0.55), (0.37, 0.4), (0.33, 0.1), (0.4, 0.0), (0.54, 0.12)]]),
    'e': (0.4, [[(0.0, 0.12), (0.2, 0.26), (0.32, 0.45), (0.22, 0.57), (0.1, 0.42), (0.08, 0.16), (0.18, 0.01), (0.4, 0.12)]]),
    'x': (0.5, [[(0.04, 0.46), (0.16, 0.55), (0.24, 0.34), (0.32, 0.05), (0.48, 0.1)], [(0.44, 0.54), (0.24, 0.3), (0.04, 0.0)]])}


def capitales(t, x0, x1, z, h, texte, c, esp=0.1):
    """`texte` de `x0` à `x1`, pied en `z`, hautes de `h`."""
    L = sum(CAP[q][0] + esp for q in texte) - esp; k = (x1 - x0) / L; x = x0
    for q in texte:
        for poly in CAP[q][1]: t.d.polygon([t.P(x + u * k, z + v * h) for u, v in poly], fill=c)
        x += (CAP[q][0] + esp) * k


def images():
    """Les plaques, pour la feuille des boutiques."""
    r = {'palais005-' + n: uni(c) for n, c in (('fond', FOND), ('noir', NOIR), ('creme', CREME), ('orange', ORANGE), ('bleu', BLEU), ('ardoise', ARDOISE))}
    # le vitrage de L'Annexe (on s'arrête à la vitre) : montants de bois, soubassement et traverse noirs, la guirlande en haut ; 0 à 3 m
    t = Panneau(4.6, 3.0, 45, NOIR)
    for x, y in zip(MONTANTS, MONTANTS[1:]): t.d.polygon([t.P(x + 0.25, 0.42), t.P(x + 0.4, 0.42), t.P(y - 0.1, 2.0), t.P(y - 0.25, 2.0)], fill=(52, 44, 36))
    for x in MONTANTS: t.rect(x - 0.05, 0.0, x + 0.05, 2.5, BOIS)
    t.rect(0, 0, 4.6, 0.42, (20, 18, 14)); t.rect(0.05, 1.12, 1.78, 1.2, NOIR); t.rect(2.72, 1.12, 4.55, 1.2, NOIR)
    for i in range(230):
        x, z = (i * 0.618) % 1 * 4.6, 2.02 + (i * 0.414) % 1 * 0.13; t.d.ellipse([*t.P(x, z + 0.05), *t.P(x + 0.09, z)], fill=((66, 98, 52), VERT, (44, 70, 40))[i % 3])
    r['palais005-vitrage'] = t.fini()
    # L'Annexe : le bandeau 4,6 × 0,5, les lettres d'or au tiers de la largeur, hautes de 27 cm
    t = Panneau(4.6, 0.5, 100, FOND); t.rect(0.12, 0.05, 4.48, 0.065, (74, 72, 58)); t.rect(0.12, 0.435, 4.48, 0.45, (74, 72, 58))
    capitales(t, 1.46, 3.3, 0.11, 0.29, "L'ANNEXE", OR)
    r['palais005-annexe'] = t.fini()
    # le lambrequin à festons (un feston tous les 15 cm), l'anglaise entre deux points
    t = Panneau(3.6, 0.3, 100, CREME); t.rect(0, 0.27, 3.6, 0.3, TOILE); t.rect(0, 0, 3.6, 0.06, NOIR)
    for k in range(24): x = 0.15 * k; t.d.ellipse([*t.P(x + 0.004, 0.11), *t.P(x + 0.146, 0.012)], fill=CREME)
    t.plume(1.34, 2.26, 0.09, 0.15, "l'annexe", BRUN, e=0.12, pente=0.3, alphabet=MAIN)
    for x in (1.22, 2.36): t.d.ellipse([*t.P(x, 0.175), *t.P(x + 0.04, 0.135)], fill=BRUN)
    r['palais005-lambrequin'] = t.fini()
    # la toile : trois coutures claires, comme sur la photo
    t = Panneau(3.6, 0.5, 30, TOILE)
    for x in (0.7, 1.75, 2.8): t.d.polygon([t.P(x, 0), t.P(x + 0.035, 0), t.P(x + 0.2, 0.5), t.P(x + 0.165, 0.5)], fill=(210, 200, 174))
    r['palais005-store'] = t.fini()
    t = Panneau(0.55, 0.5, 40, ORANGE); t.d.ellipse([*t.P(0.18, 0.34), *t.P(0.38, 0.14)], fill=(226, 210, 184)); r['palais005-joue'] = t.fini()
    # le tabac : le rideau à lames et ses graffitis (des taches et des traits à nous, sans un mot)
    t = Panneau(3.2, 3.0, 60, LAME)
    for k in range(25): t.rect(0.42, 0.1 * k, 2.78, 0.1 * k + 0.016, (146, 146, 146))
    t.rect(0.42, 2.5, 2.78, 3.0, NOIR); t.rect(0.5, 2.55, 2.7, 2.82, (44, 48, 62))     # l'imposte
    for x in (0.0, 2.78):                                                              # les piliers et leurs joints
        t.rect(x, 0, x + 0.42, 3.0, PIERRE)
        for i in range(1, 8): t.rect(x, 0.42 * i, x + 0.42, 0.42 * i + 0.025, (132, 120, 100))
    def tache(cx, cz, rx, rz, c, graine):
        t.d.polygon([t.P(0.45 + cx + rx * (0.8 + 0.28 * math.sin(graine + 5 * a)) * math.cos(a), cz + rz * (0.8 + 0.28 * math.cos(graine + 3 * a)) * math.sin(a)) for a in (i * math.tau / 40 for i in range(40))], fill=c)
    def trait(P, c, e): t.d.line([t.P(0.45 + x, z) for x, z in P], fill=c, width=round(e * t.k), joint='curve')
    tache(1.12, 1.34, 1.0, 0.5, (30, 34, 28), 1.0); tache(1.12, 1.35, 0.93, 0.44, (118, 196, 44), 1.0)
    tache(1.14, 0.46, 1.04, 0.4, (146, 122, 196), 4.0)
    for x in (0.28, 0.66, 1.04, 1.42, 1.8):
        j = 0.05 * math.sin(7 * x)                                        # des boucles toutes différentes : un tag, pas des lettres
        trait(souple([(x, 0.2 + j), (x + 0.1, 0.72), (x + 0.2 + j, 0.34), (x + 0.34, 0.66 - j), (x + 0.26, 0.18)]), (44, 36, 80), 0.05)
        trait(souple([(x + 0.02, 1.14 - j), (x + 0.24, 1.6 + j), (x + 0.3 + j, 1.34), (x + 0.04, 1.3), (x + 0.3, 1.1 + j)]), (32, 56, 24), 0.04)
    for x in (0.48, 0.86, 1.24):
        tache(x + 0.16, 2.04, 0.2, 0.2, (48, 30, 30), x * 9); trait([(x + 0.04, 1.92), (x + 0.1, 2.16), (x + 0.26, 1.96), (x + 0.28, 2.14)], (196, 60, 52), 0.045)
    r['palais005-rideau'] = t.fini()
    # la carotte et l'oriflamme
    t = Panneau(0.36, 0.95, 130, ROUGE)
    for k, q in enumerate('TABAC'): t.baton(0.11, 0.25, 0.72 - 0.135 * k, 0.11, q, BLANC, e=0.22)
    r['palais005-carotte'] = t.fini()
    t = Panneau(0.62, 1.25, 110, BLANC); t.rect(0, 0, 0.31, 1.25, ROUGE)
    for k, q in enumerate('TABAC'): t.baton(0.08, 0.23, 1.0 - 0.21 * k, 0.16, q, BLANC, e=0.2)
    for k, q in enumerate('SOUVENIRS'):
        z = 1.13 - 0.132 * k
        if q == 'I': t.rect(0.455, z, 0.475, z + 0.1, ROUGE)          # un I seul n'a pas de chasse pour `baton`
        else: t.baton(0.41, 0.52, z, 0.1, q, ROUGE, e=0.2)
    r['palais005-oriflamme'] = t.fini()
    return r


def pente(F, a, b, d0, z0, d1, z1, nom, u=(0, 1)):
    """Une toile en pente, du bord avant (`d0`, `z0`) au bord arrière (`d1`, `z1`)."""
    u0, u1, v0, v1 = F.R.uv(nom, *u, 0, 1)
    F.E._verser(F.E.rasant, [F.q(a, d0, z0), F.q(b, d0, z0), F.q(b, d1, z1), F.q(a, d1, z1)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def panneau_de_cote(F, s, pts, nom, coins):
    """Un quadrilatère perpendiculaire au mur en `s`, des deux côtés, à l'endroit : `pts` [(d, z)] du mur vers la rue, `coins` les coordonnées dans la plaque."""
    for g in (1, -1):
        uv = []
        for x, y in coins: u0, u1, v0, v1 = F.R.uv(nom, 1 - x if g > 0 else x, 1 - x if g > 0 else x, y, y); uv.append((u0, v0))
        F.E._verser(F.E.rasant, [F.q(s + g * 0.004, d, z) for d, z in pts][::-g], (F.t[0] * g, F.t[1] * g, 0), None, uv=uv[::-g])


def annexe(F, s0, s1, H):
    """Le restaurant : il déborde de 70 cm de chaque côté de son jour ; bandeau, store, guirlande, vitrage à montants noirs."""
    a, b = s0 - 0.7, s1 + 0.7
    F.mur(a, b, 0.0, 3.0, 0.02, 'palais005-vitrage'); F.verre(a + 0.1, b - 0.1, 0.42, 1.98, 0.03, False)
    F.mur(a, b, 2.95, H, 0.09, 'palais005-annexe')
    # le store, ses joues et ses deux petites toiles de bout
    m0, m1 = a + 0.5, b - 0.55
    pente(F, m0, m1, 0.95, 2.62, 0.1, 2.97, 'palais005-store'); F.mur(m0, m1, 2.32, 2.62, 0.95, 'palais005-lambrequin')
    pente(F, a, m0, 0.7, 2.66, 0.1, 2.97, 'palais005-creme'); F.mur(a, m0, 2.52, 2.66, 0.7, 'palais005-creme')
    pente(F, m1, b, 0.8, 2.42, 0.1, 2.95, 'palais005-joue'); F.mur(m1, b, 2.28, 2.42, 0.8, 'palais005-orange')


def tabac(F, s0, s1, H):
    """Le tabac-souvenirs : deux piliers, le rideau baissé, la marquise à lambrequin bleu et ses consoles, la carotte, l'oriflamme."""
    a, b = s0 + 0.42, s1 - 0.42
    F.mur(s0, s1, 0.0, 3.0, 0.02, 'palais005-rideau')
    pente(F, s0 + 0.05, s1 - 0.05, 1.05, 3.12, 0.06, 3.42, 'palais005-ardoise')
    F.mur(s0 + 0.05, s1 - 0.05, 3.03, 3.12, 1.05, 'palais005-noir'); F.mur(s0 + 0.1, s1 - 0.1, 2.82, 3.03, 0.98, 'palais005-bleu')
    for s in (a, b):
        panneau_de_cote(F, s, [(0.05, 2.15), (0.12, 2.15), (0.92, 3.05), (0.8, 3.05)], 'palais005-noir', [(0.3, 0.3), (0.7, 0.3), (0.7, 0.7), (0.3, 0.7)])
    # la carotte : un losange allongé, perpendiculaire au mur, à gauche
    s = s0 + 0.06
    for pts, coins in (([(1.18, 2.5), (1.36, 2.72), (1.0, 2.72), (1.18, 2.5)], [(0.5, 0), (1, 0.23), (0, 0.23), (0.5, 0)]),
                       ([(1.0, 2.72), (1.36, 2.72), (1.36, 3.22), (1.0, 3.22)], [(0, 0.23), (1, 0.23), (1, 0.77), (0, 0.77)]),
                       ([(1.0, 3.22), (1.36, 3.22), (1.18, 3.45), (1.18, 3.45)], [(0, 0.77), (1, 0.77), (0.5, 1), (0.5, 1)])):
        panneau_de_cote(F, s, pts, 'palais005-carotte', coins)
    panneau_de_cote(F, s0 + 0.9, [(0.1, 3.55), (0.72, 3.55), (0.72, 4.8), (0.1, 4.8)], 'palais005-oriflamme', [(0, 0), (1, 0), (1, 1), (0, 1)])


FACADES = {'palais-8': tabac, 'palais-9': annexe}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'palais-8': ((0.0, 2.5, -0.02, LAME), (2.5, 3.12, 0.1, BLEU), (3.12, None, 0.02, PIERRE)), 'palais-9': ((0.0, 2.3, -0.02, NOIR), (2.3, 2.95, 0.1, TOILE), (2.95, None, 0.04, FOND))}
