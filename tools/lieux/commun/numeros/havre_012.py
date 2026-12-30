"""12, rue du Havre (lieu `havre`, T776). `qui_est_la.py` : Krispy Kreme, « dessiner » (OpenStreetMap du 16 juil. 2026). Photos Panoramax du 15 oct. 2026, regardées seulement.
Une seule vitrine est vue, entre deux piliers de pierre ; la porte n'est sur aucune photo : sobre, à gauche (à confirmer).

croquignole (le jeu dit « Krispy Crème »)
  police : écriture grasse et penchée, à bouts ronds, K et C capitales puis bas de casse liées, rouge ; « DOUGHNUTS » en petites capitales espacées, vertes, dessous ; le nom prend presque toute l'enseigne
  couleurs : caisson blanc bordé de vert, lettres rouges, devanture noire, pierre beige claire, vitre sombre ; anneaux orange, rose et chocolat, vermicelles de cinq teintes
  forme en gros : une grande vitre presque carrée dans un cadre noir, un bandeau noir au-dessus ; pas de store
  enseigne sur la rue : aucune potence ; un caisson en saillie sur le bandeau, au milieu de la vitre, large d'environ la moitié d'elle
  signes distinctifs : de grands beignets collés sur la vitre, en couronne, deux traînées de vermicelles, un texte blanc au milieu

Le caisson, l'écriture et le texte de la vitre sont les nôtres : ni le contour de leur logo, ni leur slogan."""
import math
import random

import boutiques as BO
from devantures_outils import Panneau, aplat, souple
from enseignes_rue import ecrire, large

LIEU = 'havre'

NOIR, PIERRE, TROU = (24, 25, 24), BO.PIERRE, (38, 42, 42)
BLANC, VERT, ROUGE = (248, 248, 244), (0, 122, 72), (206, 34, 48)
GRAINS = ((246, 204, 52), (222, 56, 52), (238, 236, 228), (76, 166, 84), (238, 128, 170))
NOM, NOM_L, NOM_H = 'havre012-nom', 2.3, 0.76                                      # le caisson, au mètre : jamais étiré
TXT, TXT_L, TXT_H = 'havre012-texte', 1.6, 0.32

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


def ecrire_nom(t, x0, x1, z, h, c, e=0.155):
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

    t = Panneau(NOM_L, NOM_H, 80, VERT); t.rect(0.045, 0.045, NOM_L - 0.045, NOM_H - 0.045, BLANC)
    ecrire_nom(t, 0.1, NOM_L - 0.19, 0.34, 0.32, ROUGE)
    h = 0.1; w = large('DOUGHNUTS', 0.6, 0.22) * h; ecrire(t.d, *t.P((NOM_L - w) / 2, 0.085), h * t.k, 'DOUGHNUTS', VERT, 0.22, 0.6); r[NOM] = t.fini()

    t = Panneau(TXT_L, TXT_H, 55, TROU)                                              # une seule ligne : les petites seraient hachées
    h = min(0.2, (TXT_L - 0.06) / large('Beignets glacés', 0.22, 0.2)); w = large('Beignets glacés', 0.22, 0.2) * h
    ecrire(t.d, *t.P((TXT_L - w) / 2, 0.085), h * t.k, 'Beignets glacés', BLANC, 0.2, 0.22, 'plume')
    r[TXT] = t.fini()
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


ZS, ZV = 0.3, 2.72                                                                  # pied et sommet de la vitre
# les beignets sur la vitre : (abscisse en largeur de vitre, hauteur en mètres, diamètre, sorte)
BEIGNETS = ((0.17, 2.34, 0.92, 'glace'), (0.77, 2.42, 0.78, 'rose'), (0.91, 1.71, 0.70, 'choco'), (0.08, 1.31, 0.92, 'rose'), (0.45, 0.86, 0.94, 'choco'), (0.84, 0.84, 0.76, 'glace'))


def croquignole(F, s0, s1, H):
    q = BO.BOUTIQUES['croquignole']; fond, sol, mur, P = BO.garnir(q); prof = BO.PROF[q['rang']]
    k = (s1 - s0) / 10.2; zf = min(3.6, H - 0.05)
    p0, p1, v0, v1 = (s0 + x * k for x in (1.0, 3.0, 4.3, 8.9))                      # la porte, puis la vitrine
    F.pan(s0, s1, zf, H, 0.05, PIERRE)
    for a, b in ((s0, p0), (p1, v0), (v1, s1)): F.pan(a, b, 0.0, zf, 0.05, PIERRE)
    for a, b in ((p0, p1), (v0, v1)):
        _noir(F, a, b, ZV, zf, 0.06)
        for x in (a + 0.07, b - 0.07): _noir(F, x - 0.07, x + 0.07, 0.0, ZV, 0.055)
    F.boite(v0, v1, ZS, ZV, prof, fond, sol, mur); F.verre(v0, v1, ZS, ZV, 0.0, True, prof); _noir(F, v0, v1, 0.0, ZS, 0.04); F.etaler(v0, v1, ZS, prof, P, q['rang'], 0)
    F.pan(p0, p1, 0.0, ZV, 0.02, TROU)                                               # la porte, non vue : vitre sombre unie, deux vantaux
    _noir(F, (p0 + p1) / 2 - 0.04, (p0 + p1) / 2 + 0.04, 0.0, 2.25, 0.035); _noir(F, p0, p1, 2.25, 2.33, 0.035)
    l = v1 - v0; a, b = v0 + 0.1, v1 - 0.1
    for x, z, dia, sorte in BEIGNETS:
        A = [math.radians(22.5 + 45 * i) for i in range(8)]; r = dia / 2
        _colle(F, _couper([(v0 + x * l + r * 1.06 * math.cos(t), z + r * 1.06 * math.sin(t), 0.5 + 0.5 * math.cos(t), 0.5 + 0.5 * math.sin(t)) for t in A], a, b), 'havre012-' + sorte)
    R = random.Random(12)                                                            # deux traînées de vermicelles : du haut, et en bas à gauche
    for i in range(8):                                                             # peu : chaque grain pèse dans le paquet
        x, z = (0.57 - 0.035 * i + R.uniform(-0.05, 0.05), 2.58 - 0.2 * i + R.uniform(-0.06, 0.06)) if i < 5 else (0.2 + 0.05 * (i - 5), 0.42 + 0.14 * (i % 3))
        t = R.uniform(0, math.pi); c, s = math.cos(t), math.sin(t); x = v0 + x * l
        F.E.rel([F.q(x + c * g * 0.1 - s * h * 0.032, 0.022, z + s * g * 0.1 + c * h * 0.032) for g, h in ((-1, -1), (1, -1), (1, 1), (-1, 1))], (*F.n, 0), GRAINS[i % 5], 1.3, lampe=True)
    m = v0 + 0.52 * l; F.mur(m - TXT_L / 2, m + TXT_L / 2, 1.5, 1.5 + TXT_H, 0.025, TXT)
    m = v0 + 0.5 * l; z = ZV + 0.01
    e = 0.0125; h = NOM_H - 2 * e                                  # rogné d'un texel en haut et en bas : une enseigne de 75 cm au plus (t553)
    F.bloc(m - NOM_L / 2, m + NOM_L / 2, 0.06, 0.15, z, z + h, VERT, 'gdb'); F.mur(m - NOM_L / 2, m + NOM_L / 2, z, z + h, 0.15, NOM, (0, 1), (e / NOM_H, 1 - e / NOM_H))


FACADES = {'croquignole': croquignole}
LOIN = {'croquignole': ()}
