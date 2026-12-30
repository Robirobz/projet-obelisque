"""12, rue du Havre (lieu `havre`, T776). `qui_est_la.py` : Krispy Kreme, « dessiner » (OpenStreetMap du 16 juil. 2026). Photos Panoramax du 15 oct. 2026, regardées seulement.
De gauche à droite sur les photos entières : une baie étroite (enseigne, affiche blanche), un pilier, la vitrine, un pilier, la porte cochère de l'immeuble.

croquignole (le jeu dit « Krispy Crème »)
  police : écriture grasse et penchée, à bouts ronds, K et C capitales puis bas de casse liées, rouge ; « DOUGHNUTS » en petites capitales blanches espacées sur un bandeau vert ; texte de la vitre blanc, gras, à empattements
  couleurs : caisson blanc et vert, lettres rouges, cadres noirs minces, pierre crème à joints, vitre brun noir ; anneaux orange, rose et chocolat, vermicelles de cinq teintes
  forme en gros : une grande vitre presque carrée et, à sa gauche, une baie étroite à affiche blanche ; pas de store
  enseigne sur la rue : aucune potence ; un caisson en saillie au-dessus de chacune des deux baies
  signes distinctifs : cinq grands beignets espacés sur la vitre, coupés par les bords, vermicelles semés, un texte blanc un peu à gauche

Le caisson, l'écriture et le texte de la vitre sont les nôtres : ni le contour de leur logo, ni leur slogan."""
import math
import random

from devantures_outils import Panneau, aplat, souple, uni
from enseignes_rue import ecrire, large

LIEU = 'havre'

NOIR, PIERRE, TROU = (24, 25, 24), (214, 194, 160), (36, 31, 28)                   # TROU : la vitre, brun presque noir
JOINT, OMBRE = (150, 130, 104), (84, 66, 50)
PROF = 0.55                                                                          # la profondeur de la vitrine (t553 : 50 cm au moins)
BLANC, VERT, ROUGE = (248, 248, 244), (0, 122, 72), (206, 34, 48)
GRAINS = ((246, 204, 52), (222, 56, 52), (238, 236, 228), (76, 166, 84), (238, 128, 170))
NOM, NOM_L, NOM_H = 'havre012-nom', 2.1, 0.76                                      # le caisson, au mètre : jamais étiré
TXT, TXT_L, TXT_H = 'havre012-texte', 2.65, 0.52
MUR = 'havre012-pierre'

# ---------------------------------------------------------------- l'écriture : (avance, traits) ; capitale 1, bas de casse 0,66
LETTRES = {
    'K': (0.80, [[(0.14, 0.99), (0.09, 0.5), (0.04, 0.0)], [(0.70, 1.02), (0.44, 0.74), (0.11, 0.46)], [(0.28, 0.58), (0.44, 0.32), (0.56, 0.06), (0.74, 0.06)]]),
    'C': (0.76, [[(0.70, 0.84), (0.56, 0.99), (0.32, 0.94), (0.12, 0.68), (0.06, 0.34), (0.18, 0.05), (0.42, 0.01), (0.68, 0.18)]]),
    'r': (0.47, [[(0.07, 0.0), (0.11, 0.34), (0.13, 0.64)], [(0.11, 0.42), (0.24, 0.63), (0.43, 0.60)]]),
    'i': (0.30, [[(0.14, 0.63), (0.09, 0.14), (0.16, 0.01), (0.28, 0.09)], [(0.165, 0.90), (0.17, 0.92)]]),
    's': (0.52, [[(0.43, 0.56), (0.28, 0.66), (0.11, 0.53), (0.23, 0.36), (0.40, 0.23), (0.33, 0.03), (0.06, 0.07)]]),
    'p': (0.64, [[(0.14, 0.64), (0.08, 0.14), (0.01, -0.34)], [(0.12, 0.47), (0.30, 0.66), (0.52, 0.56), (0.52, 0.26), (0.35, 0.02), (0.11, 0.09)]]),
    'y': (0.60, [[(0.11, 0.64), (0.07, 0.24), (0.18, 0.04), (0.34, 0.12), (0.45, 0.34)], [(0.50, 0.64), (0.43, 0.14), (0.32, -0.26), (0.13, -0.36), (0.04, -0.24)]]),
    'è': (0.60, [[(0.11, 0.30), (0.46, 0.36), (0.45, 0.60), (0.28, 0.66), (0.11, 0.48), (0.07, 0.19), (0.23, 0.01), (0.51, 0.10)], [(0.22, 0.95), (0.36, 0.83)]]),
    'e': (0.58, [[(0.11, 0.30), (0.46, 0.36), (0.45, 0.60), (0.28, 0.66), (0.11, 0.48), (0.07, 0.19), (0.23, 0.01), (0.51, 0.10)]]),
    'm': (0.90, [[(0.11, 0.65), (0.08, 0.32), (0.05, 0.0)], [(0.09, 0.43), (0.25, 0.64), (0.42, 0.58), (0.40, 0.28), (0.37, 0.0)], [(0.41, 0.43), (0.57, 0.64), (0.74, 0.58), (0.72, 0.24), (0.74, 0.03), (0.88, 0.08)]]),
    ' ': (0.22, []),
}
MOT, PENTE = 'Krispy Crème', 0.2


def ecrire_nom(t, x0, x1, z, h, c, e=0.165):
    kx = (x1 - x0) / sum(LETTRES[q][0] for q in MOT); x, r = x0, e * h / 2 * t.k
    for q in MOT:
        for Q in LETTRES[q][1]:
            R = [t.P(x + u * kx + PENTE * v * h, z + v * h) for u, v in souple(Q)]
            t.d.line(R, fill=c, width=round(2 * r), joint='curve')
            for X, Y in R: t.d.ellipse([X - r, Y - r, X + r, Y + r], fill=c)
        x += LETTRES[q][0] * kx


def _beignet(pate, nappe, clair, grains):
    """Un anneau vu de face, qui remplit son carreau ; le trou a la teinte de la vitre."""
    t = Panneau(1.0, 1.0, 32, TROU); d, k = t.d, t.k; R = random.Random(len(grains) + pate[0])
    def rond(r, c, dx=0.0, dz=0.0): d.ellipse([*t.P(0.5 + dx - r, 0.5 + dz + r), *t.P(0.5 + dx + r, 0.5 + dz - r)], fill=c)
    rond(0.5, pate); rond(0.44, nappe, 0.0, 0.02)
    d.arc([*t.P(0.17, 0.85), *t.P(0.83, 0.19)], 190, 290, fill=clair, width=round(0.07 * k))
    for i in range(len(grains) and 22):
        a, r, b = i * 2.4, R.uniform(0.23, 0.39), R.uniform(0, math.pi); x, z = 0.5 + r * math.cos(a), 0.52 + r * math.sin(a)
        d.line([t.P(x - 0.04 * math.cos(b), z - 0.04 * math.sin(b)), t.P(x + 0.04 * math.cos(b), z + 0.04 * math.sin(b))], fill=grains[i % len(grains)], width=round(0.045 * k))
    rond(0.19, pate); rond(0.15, TROU)
    return t.fini()


def images():
    r = {'havre012-glace': _beignet((196, 104, 30), (232, 140, 40), (255, 204, 112), ()),
         'havre012-rose': _beignet((214, 150, 84), (244, 164, 188), (255, 214, 226), (BLANC, (222, 56, 92), (246, 204, 52))),
         'havre012-choco': _beignet((204, 136, 68), (106, 46, 30), (172, 100, 70), GRAINS)}

    t = Panneau(NOM_L, NOM_H, 64, VERT); t.rect(0.045, 0.27, NOM_L - 0.045, NOM_H - 0.045, BLANC)
    ecrire_nom(t, 0.09, NOM_L - 0.17, 0.39, 0.3, ROUGE)
    h = 0.16; w = large('DOUGHNUTS', 0.5, 0.2) * h; ecrire(t.d, *t.P((NOM_L - w) / 2, 0.06), h * t.k, 'DOUGHNUTS', BLANC, 0.2, 0.5); r[NOM] = t.fini()

    t = Panneau(TXT_L, TXT_H, 44, TROU)                                              # à même la vitre : le fond a sa teinte ; un filet de chaque côté
    h = min(0.32, (TXT_L - 0.46) / large('Beignets glacés', 0.14, 0.22)); w = large('Beignets glacés', 0.14, 0.22) * h
    ecrire(t.d, *t.P((TXT_L - w) / 2, 0.15), h * t.k, 'Beignets glacés', (255, 255, 255), 0.22, 0.14, 'plume')
    for x in (0.03, TXT_L - 0.15): t.rect(x, 0.26, x + 0.12, 0.3, BLANC)
    r[TXT] = t.fini(); r[MUR] = uni(PIERRE)
    return r


def _noir(F, a, b, z0, z1, d): F.pan(a, b, z0, z1, d, NOIR)                           # teinte de sommet : elle sort plus sombre, et un noir ne bave pas de loin


def _couper(P, a, b):
    """Le polygone [(s, z, u, v)] coupé aux montants `a` et `b`."""
    for x, g in ((a, 1), (b, -1)):
        Q = []
        for p, q in zip(P, P[1:] + P[:1]):
            if g * (p[0] - x) >= 0: Q.append(p)
            if (g * (p[0] - x) >= 0) != (g * (q[0] - x) >= 0): k = (x - p[0]) / (q[0] - p[0]); Q.append(tuple(i + (j - i) * k for i, j in zip(p, q)))
        P = Q
    return P


def _colle(F, P, nom, d=0.02):
    """Un polygone [(s, z, u, v)] collé sur la vitre, (u, v) dans la plaque `nom`."""
    uv = [(a, b) for a, _, b, _ in (F.R.uv(nom, u, u, v, v) for _, _, u, v in P)]
    F.E._verser(F.E.rasant, [F.q(s, d, z) for s, z, _, _ in P], (*F.jour, 0), None, uv=uv)


ZS, ZV = 0.25, 2.72                                                                  # pied et sommet de la vitre
# les beignets sur la vitre : (abscisse en largeur de vitre, hauteur en mètres, diamètre, sorte) ; cinq, espacés, coupés par les bords
BEIGNETS = ((0.19, 2.3, 0.95, 'glace'), (0.83, 2.48, 0.95, 'rose'), (0.0, 1.05, 0.95, 'rose'), (1.0, 1.55, 0.95, 'choco'), (0.56, 0.74, 0.98, 'choco'))
# les vermicelles semés : (abscisse en largeur de vitre, hauteur), hors du texte et des anneaux
SEMIS = ((0.36, 2.55), (0.45, 2.3), (0.53, 2.58), (0.6, 2.36), (0.66, 2.12), (0.57, 1.98), (0.7, 1.86), (0.4, 2.0), (0.93, 2.14), (0.79, 1.93), (0.08, 1.86),
         (0.1, 0.55), (0.18, 0.82), (0.24, 0.5), (0.3, 1.05), (0.35, 0.68), (0.2, 1.2), (0.76, 1.08), (0.83, 0.6), (0.91, 0.9), (0.72, 0.42), (0.4, 0.38))


def _beignet_colle(F, s, z, dia, sorte, a, b, d):
    A = [math.radians(15 + 30 * i) for i in range(12)]; r = dia * 0.518
    _colle(F, _couper([(s + r * math.cos(t), z + r * math.sin(t), 0.5 + 0.5 * math.cos(t), 0.5 + 0.5 * math.sin(t)) for t in A], a, b), 'havre012-' + sorte, d)


def croquignole(F, s0, s1, H):
    k = (s1 - s0) / 10.2; zf = min(3.5, H - 0.05)
    p0, p1, v0, v1, c0, c1 = (s0 + x * k for x in (0.25, 2.35, 3.35, 7.5, 8.35, 9.85))   # la baie étroite, la vitrine, la porte cochère
    piliers = ((s0, p0), (p1, v0), (v1, c0), (c1, s1))
    for a, b in piliers: aplat(F, a, b, 0.0, zf, 0.05, MUR)
    aplat(F, s0, s1, zf, H, 0.05, MUR)
    for a, b in piliers:
        for i in range(1, 7): F.pan(a, b, 0.5 * i, 0.5 * i + 0.025, 0.055, JOINT)
    _noir(F, c0, c1, 0.0, zf, 0.02)
    for a, b in ((p0, p1), (v0, v1)):
        _noir(F, a, b, ZV, zf, 0.06); _noir(F, a, b, 0.0, ZS, 0.04)
        for x in (a + 0.04, b - 0.04): _noir(F, x - 0.04, x + 0.04, ZS, ZV, 0.055)
    vitre = (TXT, (0.004, 0.012), (0.03, 0.12))                                      # le coin nu de la plaque du texte : la même teinte, sans cartouche
    l = v1 - v0
    aplat(F, v0, v1, ZS, ZV, -PROF, vitre)                                           # le fond, 55 cm derrière la glace, et ses joues : rien du décor de série
    for x, g in ((v0, 1), (v1, -1)): F.E.rel([F.q(x, -PROF, ZS), F.q(x, 0.03, ZS), F.q(x, 0.03, ZV), F.q(x, -PROF, ZV)], (F.t[0] * g, F.t[1] * g, 0), TROU)
    for z, g in ((ZS, 1), (ZV, -1)): F.E.rel([F.q(v0, -PROF, z), F.q(v1, -PROF, z), F.q(v1, 0.03, z), F.q(v0, 0.03, z)], (0, 0, g), TROU)
    F.verre(v0, v1, ZS, ZV, 0.03, False)                                             # la glace, devant les beignets et le texte : ses reflets passent sur tous
    for x, y, z in ((0.14, 0.4, 1.18), (0.66, 0.92, 1.0), (0.3, 0.46, 0.55)): F.pan(v0 + x * l, v0 + y * l, z, z + 0.035, 0.05 - PROF, OMBRE)   # l'intérieur, à peine deviné
    a, b = v0 + 0.08, v1 - 0.08
    for x, z, dia, sorte in BEIGNETS: _beignet_colle(F, v0 + x * l, z, dia, sorte, a, b, 0.022)
    R = random.Random(12)
    for i, (x, z) in enumerate(SEMIS):
        t = R.uniform(0, math.pi); c, sn = math.cos(t), math.sin(t); x = v0 + x * l
        F.E.rel([F.q(x + c * g * 0.11 - sn * h * 0.042, 0.024, z + sn * g * 0.11 + c * h * 0.042) for g, h in ((-1, -1), (1, -1), (1, 1), (-1, 1))], (*F.n, 0), GRAINS[i % 5], 1.5, lampe=True)
    m = v0 + 0.46 * l; F.mur(m - TXT_L / 2, m + TXT_L / 2, 1.35, 1.35 + TXT_H, 0.026, TXT)
    # la baie étroite : une affiche blanche, une boîte et ses beignets, sans un mot
    aplat(F, p0 + 0.2, p1 - 0.2, 0.5, 2.6, 0.02, (NOM, (0.026, 0.036), (0.45, 0.6))); m = (p0 + p1) / 2
    aplat(F, m - 0.62, m + 0.62, 0.8, 1.55, 0.025, MUR)
    for x, z, dia, sorte in ((-0.28, 1.58, 0.56, 'glace'), (0.3, 1.5, 0.56, 'choco')): _beignet_colle(F, m + x, z, dia, sorte, p0, p1, 0.03)
    e = 0.0125; h = NOM_H - 2 * e; z = ZV + 0.01                                       # rogné d'un texel en haut et en bas : 75 cm au plus (t553)
    for m in ((v0 + v1) / 2, (p0 + p1) / 2):
        F.bloc(m - NOM_L / 2, m + NOM_L / 2, 0.06, 0.15, z, z + h, VERT, 'gdb'); F.mur(m - NOM_L / 2, m + NOM_L / 2, z, z + h, 0.15, NOM, (0, 1), (e / NOM_H, 1 - e / NOM_H))


FACADES = {'croquignole': croquignole}
LOIN = {'croquignole': ()}
