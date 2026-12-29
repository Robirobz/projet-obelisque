"""24, boulevard des Italiens (lieu `capucines`, T881) : le bar à l'angle de la rue Taitbout.
`qui_est_la.py` (29 déc. 2026) : « La Citadelle des Grands Boulevards » (bar), OpenStreetMap du 2026-08-16, rien contre lui (indépendant, nom réel).
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement, redressées sur le plan de la façade (90 texels par mètre ; longueurs à 10 % près).

Long bar (`ita24-bar`)
  police : au coin, néon bleu-vert en écriture liée, « La » petit au-dessus de « Citadelle » (1,8 × 1 m), seul grand nom ; sur le lambrequin, petites lignes
    rouges, fines, lettres de 0,22 m, chacune entre deux lampes. Leur texte est illisible : « Brasserie - Bar », le nom entier et « Cocktails » sont supposés
  couleurs : store rayé crème et saumon (une raie de chaque tous les 0,6 à 0,8 m), lambrequin vert-gris sombre, lampes rouge orangé, bois brun presque noir, pierre claire
  forme en gros : un store incliné, profond, sur toute la longueur (21 m vus, 9,6 m dans le jeu) ; dessous, des baies étroites à montants sombres, un bas plein d'un mètre, une porte à 40 % depuis la gauche
  enseigne sur la rue : le néon, au-dessus du store, au bout droit (l'angle)
  signes distinctifs : les lampes rouges qui ponctuent le lambrequin, deux globes allumés au-dessus du store
Vitrine : fond brun très sombre, lueurs chaudes inégales (l'intérieur n'est pas à ce dessin ; le décor clair de la devanture ordinaire est retiré)."""
from devantures_outils import Panneau, aplat, uni

LIEU = 'capucines'

CREME, SAUMON, LAMBR, ROUGE = (246, 228, 200), (232, 166, 124), (56, 62, 56), (214, 70, 54)
BOIS, BAS, FOND, PIERRE, RAIL = (54, 42, 32), (24, 20, 19), (30, 23, 19), (200, 188, 166), (38, 40, 36)

# écriture liée, à nous (hauteur d'x 0,5, montantes 1)
CURSIF = {
    'L': (0.66, [[(0.52, 0.86), (0.42, 1.0), (0.28, 0.92), (0.26, 0.6), (0.2, 0.2), (0.08, 0.01), (-0.02, 0.07), (0.08, 0.15), (0.3, 0.03), (0.5, 0.0), (0.68, 0.14)]]),
    'C': (0.64, [[(0.56, 0.8), (0.46, 0.98), (0.3, 0.97), (0.12, 0.72), (0.04, 0.36), (0.14, 0.05), (0.36, 0.02), (0.58, 0.18)]]),
    'a': (0.52, [[(0.4, 0.4), (0.3, 0.51), (0.13, 0.43), (0.06, 0.18), (0.15, 0.02), (0.3, 0.13), (0.42, 0.5), (0.35, 0.14), (0.41, 0.02), (0.52, 0.14)]]),
    'i': (0.28, [[(0.0, 0.14), (0.12, 0.5), (0.07, 0.12), (0.15, 0.02), (0.28, 0.14)], [(0.14, 0.68), (0.17, 0.76)]]),
    't': (0.36, [[(0.0, 0.14), (0.14, 0.5), (0.24, 0.84), (0.16, 0.4), (0.11, 0.12), (0.2, 0.02), (0.36, 0.14)], [(0.02, 0.6), (0.34, 0.62)]]),
    'd': (0.54, [[(0.4, 0.4), (0.3, 0.51), (0.13, 0.43), (0.06, 0.18), (0.15, 0.02), (0.3, 0.13), (0.4, 0.4), (0.5, 0.98), (0.4, 0.4), (0.35, 0.14), (0.42, 0.02), (0.54, 0.14)]]),
    'e': (0.44, [[(0.0, 0.14), (0.14, 0.22), (0.31, 0.36), (0.25, 0.5), (0.13, 0.45), (0.07, 0.24), (0.14, 0.04), (0.29, 0.02), (0.44, 0.14)]]),
    'l': (0.32, [[(0.0, 0.14), (0.2, 0.52), (0.3, 0.86), (0.24, 1.0), (0.16, 0.86), (0.1, 0.4), (0.1, 0.09), (0.18, 0.02), (0.32, 0.14)]])}

# lambrequin : (image, texte, longueur en mètres) ; les lampes tombent entre elles
LIGNES_ = (('italiens024-gauche', 'Brasserie - Bar', 1.55), ('italiens024-nom', 'La Citadelle des Grands Boulevards', 2.7), ('italiens024-droite', 'Cocktails', 1.1))


def images():
    r = {'italiens024-' + n: uni(c) for n, c in (('lambr', LAMBR), ('bois', BOIS), ('bas', BAS), ('fond', FOND), ('pierre', PIERRE), ('rail', RAIL), ('toile', (232, 104, 60)),
                                                 ('lueur', (232, 160, 72)), ('pale', (112, 96, 76)))}
    mur = (222, 206, 172)                                          # le fond du néon, réglé sur la pierre de l'étage (mesurée en jeu)
    s = Panneau(9.6, 0.2, 20, CREME)                              # les raies, à pas de 0,6 m
    for k in range(16): s.rect(k * 0.6, 0, k * 0.6 + 0.3, 0.2, SAUMON)
    r['italiens024-raies'] = s.fini()
    for nom, texte, l in LIGNES_:
        p = Panneau(l, 0.3, 52, LAMBR); p.baton(0.05, l - 0.05, 0.04, 0.22, texte, ROUGE, 0.13, 0.12, 0.2); r[nom] = p.fini()
    m = Panneau(0.6, 0.12, 48, (196, 44, 40))                     # une rampe de lampes
    for k in range(5): m.rect(0.04 + k * 0.11, 0.025, 0.12 + k * 0.11, 0.095, (255, 186, 110))
    r['italiens024-lampe'] = m.fini()
    n = Panneau(2.2, 1.14, 46, mur)                            # le néon : un halo sombre, le tube clair dedans
    for c, e1, e2 in (((14, 92, 100), 0.3, 0.3), ((24, 176, 168), 0.17, 0.18), ((150, 244, 224), 0.045, 0.05)):
        n.plume(0.14, 0.72, 0.75, 0.3, 'La', c, e1, 0.2, CURSIF); n.plume(0.1, 2.02, 0.1, 0.66, 'Citadelle', c, e2 * 0.66, 0.2, CURSIF)
    r['italiens024-neon'] = n.fini()
    return r


ZM, ZB, ZL, D1 = 3.55, 2.9, 2.45, 1.5   # store : au mur, au bord, bas du lambrequin, saillie
ZG = 2.75


def pente(F, a, b):
    u0, u1, v0, v1 = F.R.uv('italiens024-raies', 0, 1, 0.25, 0.75)
    F.E._verser(F.E.rasant, [F.q(a, D1, ZB), F.q(b, D1, ZB), F.q(b, 0.12, ZM), F.q(a, 0.12, ZM)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def bar(F, s0, s1, H):
    w = s1 - s0
    # le fond sombre, ses lueurs, la glace
    aplat(F, s0, s1, 0.0, ZG, -0.12, 'italiens024-fond')
    for u, z, l, h, t in ((0.07, 1.75, 0.45, 0.28, 'pale'), (0.16, 2.1, 0.14, 0.13, 'lueur'), (0.31, 1.55, 0.2, 0.1, 'lueur'), (0.55, 2.0, 0.22, 0.2, 'lueur'),
                          (0.63, 1.45, 0.5, 0.09, 'pale'), (0.79, 1.85, 0.12, 0.12, 'lueur'), (0.9, 1.3, 0.3, 0.16, 'pale')):
        aplat(F, s0 + w * u, s0 + w * u + l, z, z + h, -0.11, 'italiens024-' + t)
    F.verre(s0, s1, 1.0, ZG, 0.0, False)
    # le bas plein, la lisse, les montants étroits, la porte
    aplat(F, s0, s1, 0.0, 0.95, 0.05, 'italiens024-bas'); aplat(F, s0, s1, 0.95, 1.05, 0.065, 'italiens024-bois'); aplat(F, s0, s1, 2.2, 2.28, 0.06, 'italiens024-bois')
    pa, pb = s0 + w * 0.37, s0 + w * 0.37 + 1.25
    aplat(F, pa, pb, 0.0, 0.95, 0.07, 'italiens024-fond')
    for s in (s0 + 0.07, s0 + 1.15, s0 + 2.3, pa, (pa + pb) / 2, pb, s0 + 6.0, s0 + 7.2, s0 + 8.4, s1 - 0.07):
        aplat(F, s - 0.06, s + 0.06, 0.0, ZG, 0.075, 'italiens024-bois')
    # la pierre et le rail du store
    aplat(F, s0, s1, ZG, H, 0.03, 'italiens024-pierre')
    aplat(F, s0, s1, ZM - 0.02, ZM + 0.11, 0.14, 'italiens024-rail')
    for u in (0.34, 0.55): aplat(F, s0 + w * u, s0 + w * u + 0.18, ZM + 0.14, ZM + 0.3, 0.16, 'italiens024-lueur')
    # le store : la toile rayée, les joues, le lambrequin
    a, b = s0 + 0.05, s1 - 0.05
    pente(F, a, b); aplat(F, a, b, ZL, ZB, D1, 'italiens024-lambr')
    for s, g in ((a, -1), (b, 1)):
        F.E.rel([F.q(s, 0.1, ZM), F.q(s, D1, ZB), F.q(s, D1, ZL), F.q(s, 0.1, ZL + 0.4)], (F.t[0] * g, F.t[1] * g, 0), SAUMON, 1.2)
    # une rampe, une ligne, une rampe…
    jeu = (b - a - 4 * 0.6 - sum(l for *_, l in LIGNES_)) / 6
    s = a
    for k in range(4):
        aplat(F, s + 0.04, s + 0.56, ZL + 0.02, ZB - 0.14, D1 + 0.01, 'italiens024-toile'); F.mur(s, s + 0.6, ZB - 0.12, ZB, D1 + 0.02, 'italiens024-lampe'); s += 0.6
        if k < 3:
            nom, _, l = LIGNES_[k]; F.mur(s + jeu, s + jeu + l, ZL + 0.08, ZL + 0.38, D1 + 0.015, nom); s += l + 2 * jeu
    # le néon de l'angle
    F.mur(s1 - 2.35, s1 - 0.15, ZM + 0.14, ZM + 1.28, 0.5, 'italiens024-neon')     # devant l'entablement, plus haut que le rez-de-chaussée (3,73 m)


FACADES = {'ita24-bar': bar}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'ita24-bar': ((0.0, ZL, -0.05, BAS), (ZL, ZB, 0.3, LAMBR), (ZB, ZM, 0.1, (220, 170, 136)), (ZM, None, 0.02, (170, 160, 140)))}
