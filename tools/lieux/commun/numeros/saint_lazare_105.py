"""105, rue Saint-Lazare (lieu `havre`, T776) : la boutique d'après `qui_est_la.py`, sous son nom de jeu.
Vu, regardé seulement, sur Panoramax : 23 juillet et 13 août 2025, 17 juillet 2024, de la chaussée, à 15 à 25 m. Mètres depuis le bord gauche vu de la rue
et depuis le trottoir.

Sud Exprès (`sudexpres`), habillement, à côté du 107
  police : « SUD » en capitales bâton grasses, une petite étoile en exposant, « exprès » en cursive fine, liée, en bas de casse, qui monte ; noir, au milieu du
  bandeau, la moitié de sa largeur
  couleurs : bandeau et montants crème, lettres noires, vitrine claire
  forme en gros : bandeau plein sur toute la largeur, sans store ; grande glace à gauche, porte vitrée à imposte à droite du milieu, glace plus étroite à droite
  enseigne sur la rue : petite, carrée, blanche, en photo ; non dessinée (poids du paquet)
  signes distinctifs : l'étoile, la cursive qui monte
Derrière les glaces, un seul fond uni et chaud (poids du paquet) : l'intérieur reste à faire ailleurs."""
from devantures_outils import Panneau, aplat, boite, souple, uni

LIEU = 'havre'
LIGNES = {'sudexpres': dict(place=[[59.0, 137.45], 7.0], metier='mode', rang='T')}

CREME, MONTANT, NOIR, FOND = (232, 227, 214), (240, 237, 226), (18, 18, 18), (214, 190, 156)
ZH, ZF = 2.85, 3.55                                                                 # haut des glaces et du bandeau, ceux du 107
LN, HN, PN = 3.5, 0.7, 40                                                           # le nom : plaque et texels par mètre
# la cursive, à nous : un tracé souple par geste, case de 1 (hauteur des minuscules) : (avance, chemins)
LIEE = {'e': (0.66, [[(0.02, 0.36), (0.3, 0.52), (0.48, 0.82), (0.36, 1.0), (0.17, 0.82), (0.07, 0.42), (0.17, 0.05), (0.4, 0.02), (0.66, 0.3)]]),
        'x': (0.76, [[(0.0, 0.74), (0.18, 0.98), (0.33, 0.62), (0.44, 0.16), (0.58, 0.0), (0.76, 0.26)], [(0.72, 0.98), (0.5, 0.74), (0.24, 0.24), (0.0, 0.0)]]),
        'p': (0.72, [[(0.0, 0.5), (0.2, 1.02), (0.14, 0.5), (0.0, -0.2), (-0.12, -0.72)], [(0.12, 0.62), (0.34, 0.98), (0.56, 0.9), (0.56, 0.45), (0.38, 0.06), (0.14, 0.05)], [(0.38, 0.06), (0.54, 0.05), (0.72, 0.32)]]),
        'r': (0.68, [[(0.0, 0.3), (0.2, 0.78), (0.2, 1.06), (0.3, 0.88), (0.54, 0.92), (0.46, 0.45), (0.45, 0.08), (0.68, 0.24)]]),
        'è': (0.66, [[(0.02, 0.36), (0.3, 0.52), (0.48, 0.82), (0.36, 1.0), (0.17, 0.82), (0.07, 0.42), (0.17, 0.05), (0.4, 0.02), (0.66, 0.3)], [(0.26, 1.5), (0.48, 1.22)]]),
        's': (0.62, [[(0.0, 0.18), (0.26, 0.55), (0.4, 1.02), (0.42, 0.72), (0.56, 0.4), (0.46, 0.06), (0.22, -0.01), (0.07, 0.14)], [(0.46, 0.06), (0.62, 0.22)]])}


def liee(p, x0, x1, z, h, monte, c, trait):
    """« exprès » de `x0` à `x1`, ligne de pied en `z` à gauche et `z` + `monte` à droite."""
    mot = 'exprès'; kx = (x1 - x0) / sum(LIEE[q][0] for q in mot); x = x0; g = max(1, round(trait * p.k))
    for q in mot:
        for Q in LIEE[q][1]:
            R = [p.P(x + s * kx + 0.12 * w * h, z + w * h + monte * (x + s * kx - x0) / (x1 - x0)) for s, w in souple(Q)]
            p.d.line(R, fill=c, width=g, joint='curve')
            for u, v in (R[0], R[-1]): p.d.ellipse([u - g / 2, v - g / 2, u + g / 2, v + g / 2], fill=c)
        x += LIEE[q][0] * kx


def etoile(p, x, z, r):
    import math
    p.d.polygon([p.P(x + (r if k % 2 == 0 else r * 0.42) * math.sin(math.pi * k / 5), z + (r if k % 2 == 0 else r * 0.42) * math.cos(math.pi * k / 5)) for k in range(10)], fill=NOIR)


def images():
    a = Panneau(LN, HN, PN, CREME); a.baton(0.08, 1.3, 0.2, 0.38, 'SUD', NOIR, 0.21, 0.0, 0.2); etoile(a, 1.4, 0.54, 0.09)
    liee(a, 1.62, 3.4, 0.2, 0.23, 0.11, NOIR, 0.04)
    return {'stl105-sud': a.fini(), 
            'stl105-creme': uni(CREME), 'stl105-montant': uni(MONTANT), 'stl105-fond': uni((178, 148, 120))}


def bandeau(F, s0, s1, H, nom, l, fond):
    m = (s0 + s1) / 2
    F.mur(m - l / 2, m + l / 2, ZH, ZF, 0.12, nom); aplat(F, s0, m - l / 2, ZH, ZF, 0.12, fond); aplat(F, m + l / 2, s1, ZH, ZF, 0.12, fond)
    F.plat(s0, s1, 0.0, 0.12, ZH, (120, 116, 108), False)


def mode(F, s0, s1, H):
    """Bandeau crème au nom, grande glace, porte à imposte, glace étroite ; un fond uni derrière."""
    L = s1 - s0; X = lambda m: s0 + m * L / 7.0; fond = 'stl105-creme'
    bandeau(F, s0, s1, H, 'stl105-sud', LN, fond)
    a, b = X(0.22), X(6.78); F.verre(a, b, 0.18, ZH, 0.0, False, 0.6); aplat(F, a, b, 0.18, ZH, -0.6, 'stl105-fond')   # peint, pas teinté : un fond lisible par t553
    # la pièce fermée : joues, sol et plafond, pour qu'on ne voie pas au travers de biais
    boite(F, a - 0.01, a, -0.6, 0.02, 0.18, ZH, FOND, 'd'); boite(F, b, b + 0.01, -0.6, 0.02, 0.18, ZH, FOND, 'g')
    boite(F, a, b, -0.6, 0.02, 0.17, 0.18, FOND, 'h'); boite(F, a, b, -0.6, 0.02, ZH, ZH + 0.01, FOND, 'b')
    aplat(F, s0, a, 0.0, ZH, 0.1, fond); aplat(F, b, s1, 0.0, ZH, 0.1, fond); aplat(F, a, b, 0.0, 0.18, 0.07, 'stl105-montant')
    for x, l in ((3.35, 0.2), (5.05, 0.2)): aplat(F, X(x), X(x + l), 0.0, ZH, 0.08, 'stl105-montant')
    aplat(F, X(3.55), X(5.05), 2.2, 2.34, 0.075, 'stl105-montant'); aplat(F, X(3.64), X(3.73), 0.18, 2.2, 0.07, 'stl105-montant'); aplat(F, X(4.87), X(4.96), 0.18, 2.2, 0.07, 'stl105-montant')
    aplat(F, a, b, ZH - 0.1, ZH, 0.075, 'stl105-montant')


FACADES = {'sudexpres': mode}
LOIN = {c: () for c in FACADES}
