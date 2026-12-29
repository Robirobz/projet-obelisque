"""105, rue Saint-Lazare (lieu `havre`, T776) : deux boutiques d'après `qui_est_la.py`, sous leurs noms de jeu.
Vu, regardé seulement, sur Panoramax : 23 juillet et 13 août 2025, 17 juillet 2024, de la chaussée, à 15 à 25 m. Mètres depuis le bord gauche vu de la rue
et depuis le trottoir.

Sud Exprès (`sudexpres`), habillement, à côté du 107
  police : « SUD » en capitales bâton grasses, une petite étoile en exposant, « exprès » en cursive fine, liée, en bas de casse, qui monte ; noir, au milieu du
  bandeau, la moitié de sa largeur
  couleurs : bandeau et montants crème, lettres noires, vitrine claire
  forme en gros : bandeau plein sur toute la largeur, sans store ; grande glace à gauche, porte vitrée à imposte à droite du milieu, glace plus étroite à droite
  enseigne sur la rue : petite, carrée, blanche, « SUD » et « exprès » dessous, au bout droit
  signes distinctifs : l'étoile, la cursive qui monte

Courrir (`courrir`), chaussures : à confirmer (aucune photo ne montre de front à son nom ; devanture sobre de son métier)
  police : « COURRIR » en capitales bâton grasses, penchées, blanches, au milieu du bandeau
  couleurs : noir et blanc
  forme en gros : bandeau ; glace, porte au milieu, glace
  enseigne sur la rue : aucune
  signes distinctifs : aucun"""
import boutiques as BO
from devantures_outils import Panneau, aplat, drapeau, souple, uni
from enseignes_rue import ecrire, large

LIEU = 'havre'
LIGNES = {'sudexpres': dict(place=[[59.0, 137.45], 7.0], metier='mode', rang='T'),
          'courrir': dict(place=[[66.0, 137.8], 6.0], metier='chaussures', rang='T')}

CREME, MONTANT, NOIR, BLANC = (232, 227, 214), (240, 237, 226), (18, 18, 18), (244, 244, 240)
ZH, ZF = 2.85, 3.55                                                                 # haut des glaces et du bandeau, ceux du 107
LN, HN, PN = 3.5, 0.7, 45                                                           # le nom : plaque et texels par mètre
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
    d = Panneau(0.55, 0.55, 56, BLANC); d.baton(0.06, 0.49, 0.27, 0.19, 'SUD', NOIR, 0.18, 0.0, 0.3); liee(d, 0.07, 0.5, 0.09, 0.09, 0.02, NOIR, 0.022)
    c = Panneau(2.2, 0.7, 45, NOIR); nom, h, e, pente = 'COURRIR', 0.3, 0.2, 0.22
    n = large(nom, 0.2, e) + e + pente; hk = h * c.k; x = (2.2 - n * h) / 2
    ecrire(c.d, (x + e * h / 2) * c.k, (0.7 - 0.2) * c.k, hk, nom, BLANC, e, 0.2, 'baton', pente)
    return {'stl105-sud': a.fini(), 'stl105-drapeau': d.fini(), 'stl105-courrir': c.fini(),
            'stl105-creme': uni(CREME), 'stl105-montant': uni(MONTANT), 'stl105-noir': uni(NOIR)}


def bandeau(F, s0, s1, H, nom, l, fond):
    m = (s0 + s1) / 2
    F.mur(m - l / 2, m + l / 2, ZH, ZF, 0.12, nom); aplat(F, s0, m - l / 2, ZH, ZF, 0.12, fond); aplat(F, m + l / 2, s1, ZH, ZF, 0.12, fond)
    F.plat(s0, s1, 0.0, 0.12, ZH, (120, 116, 108), False)


def salle(F, clef, a, b, z0):
    """La pièce de série derrière les glaces (`boutiques.garnir`)."""
    q = BO.BOUTIQUES[clef]; fond, sol, mur, P = BO.garnir(q); prof = BO.PROF[q['rang']]
    F.boite(a, b, z0, ZH, prof, fond, sol, mur); F.etaler(a, b, z0, prof, P, q['rang'], 0); F.verre(a, b, z0, ZH, 0.0, False, prof)


def mode(F, s0, s1, H):
    """Bandeau crème au nom, grande glace, porte à imposte, glace étroite ; petite enseigne blanche au bout droit."""
    L = s1 - s0; X = lambda m: s0 + m * L / 7.0; fond = 'stl105-creme'
    bandeau(F, s0, s1, H, 'stl105-sud', LN, fond)
    a, b = X(0.22), X(6.78); salle(F, 'sudexpres', a, b, 0.18)
    aplat(F, s0, a, 0.0, ZH, 0.1, fond); aplat(F, b, s1, 0.0, ZH, 0.1, fond); aplat(F, a, b, 0.0, 0.18, 0.07, 'stl105-montant')
    for x, l in ((3.35, 0.2), (5.05, 0.2)): aplat(F, X(x), X(x + l), 0.0, ZH, 0.08, 'stl105-montant')
    aplat(F, X(3.55), X(5.05), 2.2, 2.34, 0.075, 'stl105-montant'); aplat(F, X(3.64), X(3.73), 0.18, 2.2, 0.07, 'stl105-montant'); aplat(F, X(4.87), X(4.96), 0.18, 2.2, 0.07, 'stl105-montant')
    aplat(F, a, b, ZH - 0.1, ZH, 0.075, 'stl105-montant')
    drapeau(F, s1 - 0.12, ZF - 0.5, 'stl105-drapeau', 0.55, 0.55, MONTANT, 0.2)


def sport(F, s0, s1, H):
    """Sobre : bandeau noir au nom blanc, glace, porte au milieu, glace."""
    m = (s0 + s1) / 2; a, b = s0 + 0.2, s1 - 0.2
    bandeau(F, s0, s1, H, 'stl105-courrir', 2.2, 'stl105-noir')
    salle(F, 'courrir', a, b, 0.4)
    aplat(F, s0, a, 0.0, ZH, 0.1, 'stl105-noir'); aplat(F, b, s1, 0.0, ZH, 0.1, 'stl105-noir'); aplat(F, a, b, 0.0, 0.4, 0.06, 'stl105-noir')
    for x in (m - 0.7, m + 0.62): aplat(F, x, x + 0.08, 0.0, ZH, 0.05, 'stl105-noir')


FACADES = {'sudexpres': mode, 'courrir': sport}
LOIN = {c: () for c in FACADES}
