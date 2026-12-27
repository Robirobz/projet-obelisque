"""Monument au maréchal Moncey, au centre de la place de Clichy (T617) : piédestal de pierre et groupe de bronze (A. Doublemard, 1870, domaine public).
Cotes prises sur la vue Panoramax a637d124 (docs/details-clichy.md), à un mètre près. x devant (le maréchal regarde le nord), z en haut."""
import math

import oeuvres as OE
import zones_tuileries_statues as ST

PIERRE, CLAIR, SOMBRE, CREUX = (190, 180, 160), (204, 196, 178), (158, 149, 132), (170, 160, 142)
BRONZE = (0.13, 0.17, 0.13)
HAUT = 6.6                                        # dessus du piédestal (mesuré sur photo : environ 6,5 m)
PORTEE, PIVOT = 200.0, 8.5


def _homme(L, x, y, z, k, penche=0.0):
    """Silhouette debout : jambes, long manteau, buste, tête ; `k` l'échelle, `penche` l'avancée des épaules."""
    P = lambda u, v, w, a, b: (x + u * k + penche * w * k / 2, y + v * k, z + w * k, a * k, b * k)
    for s in (-1, 1): L.tuyau([P(0.05, s * 0.17, 0.0, 0.12, 0.1), P(0.02, s * 0.14, 0.5, 0.1, 0.1), P(0.0, s * 0.12, 0.95, 0.14, 0.14)], 7, 1)
    L.tuyau([P(-0.06, 0, 0.55, 0.3, 0.36), P(-0.02, 0, 0.95, 0.22, 0.27), P(0.0, 0, 1.2, 0.17, 0.21), P(0.02, 0, 1.5, 0.21, 0.29), P(0.01, 0, 1.64, 0.1, 0.16)], 10, 1)
    L.tuyau([P(0.02, 0, 1.64, 0.07, 0.07), P(0.04, 0, 1.78, 0.12, 0.11), P(0.03, 0, 1.92, 0.08, 0.08), P(0.03, 0, 1.96, 0.01, 0.01)], 8, 1)
    return P


def _groupe():
    L = ST.Lisse()
    # la Ville de Paris au milieu, haute et drapée, la hampe levée à bout de bras
    Q = _homme(L, -0.1, 0.0, 0.9, 1.6)
    L.tuyau([Q(-0.05, 0, -0.5, 0.45, 0.5), Q(-0.05, 0, 0.6, 0.33, 0.36), Q(0.0, 0, 1.15, 0.18, 0.22), Q(0.0, 0, 1.5, 0.2, 0.28)], 10, 1)
    L.tuyau([Q(0.0, 0.24, 1.5, 0.09, 0.09), Q(0.05, 0.3, 1.95, 0.065, 0.065), Q(0.08, 0.2, 2.35, 0.045, 0.045)], 7, 1)
    L.tuyau([Q(0.08, 0.2, 2.15, 0.025, 0.025), Q(0.1, 0.18, 2.75, 0.02, 0.02)], 5, 1)
    L.tuyau([Q(0.1, 0.18, 2.68, 0.02, 0.02), Q(0.1, 0.18, 2.82, 0.1, 0.13), Q(0.1, 0.18, 2.95, 0.01, 0.01)], 7, 1)
    L.tuyau([Q(-0.1, -0.2, 1.55, 0.06, 0.1), Q(-0.35, -0.3, 0.9, 0.08, 0.28), Q(-0.45, -0.3, 0.1, 0.06, 0.34), Q(-0.45, -0.3, -0.3, 0.01, 0.04)], 8, 1)
    # le maréchal devant, au nord, l'épée pointée vers le sol
    P = _homme(L, 0.85, -0.25, 0.45, 1.45)
    L.tuyau([P(0.0, -0.27, 1.52, 0.09, 0.09), P(0.14, -0.38, 1.2, 0.07, 0.07), P(0.34, -0.36, 1.0, 0.05, 0.05)], 7, 1)
    L.tuyau([P(0.34, -0.36, 1.0, 0.03, 0.02), P(0.62, -0.5, 0.3, 0.014, 0.01)], 4, 1)
    L.tuyau([P(0.0, 0.27, 1.52, 0.09, 0.09), P(-0.1, 0.34, 1.22, 0.07, 0.07), P(-0.35, 0.22, 1.3, 0.05, 0.05)], 7, 1)
    # le défenseur blessé derrière, à demi couché, et le canon
    L.tuyau([(-1.25, 0.2, 0.75, 0.17, 0.17), (-0.95, 0.15, 0.9, 0.27, 0.27), (-0.6, 0.1, 1.45, 0.28, 0.32), (-0.55, 0.1, 1.8, 0.11, 0.12)], 9, 1)
    L.tuyau([(-0.55, 0.1, 1.83, 0.1, 0.1), (-0.66, 0.12, 2.02, 0.16, 0.15), (-0.72, 0.13, 2.18, 0.02, 0.02)], 8, 1)
    L.tuyau([(-0.65, 0.35, 1.6, 0.09, 0.09), (-0.35, 0.45, 2.0, 0.07, 0.07), (-0.15, 0.3, 2.45, 0.05, 0.05)], 7, 1)
    for y in (-0.05, 0.4): L.tuyau([(-1.2, y, 0.75, 0.15, 0.15), (-1.45, y - 0.3, 0.9, 0.12, 0.12), (-1.35, y - 0.55, 0.25, 0.09, 0.09)], 7, 1)
    L.tuyau([(-0.4, -0.85, 0.75, 0.24, 0.24), (-1.45, -0.55, 0.55, 0.17, 0.17), (-1.52, -0.53, 0.53, 0.02, 0.02)], 9, 1)
    # la butte, sur le dôme de bronze
    L.tuyau([(0.0, 0.0, -0.05, 1.5, 1.5), (0.0, 0.0, 0.3, 1.4, 1.4), (-0.1, 0.0, 0.7, 0.95, 0.95), (-0.15, 0.0, 1.0, 0.45, 0.5), (-0.15, 0.0, 1.1, 0.02, 0.02)], 14, 1)
    pos, nor, col, idx = L.rendre(BRONZE, 1.0)
    m = OE.Metal(); m.a['position'] = [v for v in pos]; m.a['normal'] = list(nor)
    m.a['color'] = [c for i in range(0, len(col), 3) for c in (*col[i:i + 3], 0.1)]; m.idx = list(idx)
    p = m.a['position']
    for i in range(0, len(p), 3): p[i + 1] += HAUT - PIVOT
    return m


def monument(E, q):
    x, y, cap = q['x'], q['y'], q['cap']; F = E._place(q)
    n = 16
    for r, z0, z1, c in ((3.5, 0.0, 0.18, SOMBRE), (2.9, 0.18, 0.32, SOMBRE), (2.3, 0.32, 1.6, PIERRE), (2.0, 1.6, 1.85, CLAIR), (1.7, 1.85, 2.45, PIERRE), (1.48, 2.45, 3.5, CLAIR), (1.5, 3.5, 5.0, CREUX), (1.55, 5.0, 5.15, CLAIR), (1.48, 5.15, 5.9, PIERRE), (1.62, 5.9, 6.1, PIERRE), (1.75, 6.1, HAUT, CLAIR)):
        F.prisme(0.0, 0.0, r, r, z0, z1, n, c, True)
    # le bas-relief de pierre : des silhouettes en saillie, de tailles mêlées
    for k in range(26):
        a = k * math.tau / 26; h = 0.75 + 0.5 * ((k * 7) % 5) / 4
        F.prisme(1.5 * math.cos(a), 1.5 * math.sin(a), 0.13, 0.08, 3.55, 3.55 + h, 5, CLAIR, True)
        F.prisme(1.52 * math.cos(a + 0.05), 1.52 * math.sin(a + 0.05), 0.09, 0.07, 3.55 + h, 3.75 + h, 5, PIERRE, True)
    # les médaillons de la frise haute
    for k in range(10):
        a = k * math.tau / 10
        F.prisme(1.47 * math.cos(a), 1.47 * math.sin(a), 0.17, 0.17, 5.3, 5.75, 6, CLAIR, True)
    F.solide(0.0, 0.0, 2.4, 2.4, 'zone-pavillon', HAUT + 5.4)
    E.modeles.append(('moncey', _groupe(), [x, PIVOT, -y, math.radians(cap), 1.0], PORTEE))
    E.prendre(x, y, 4.2); E.ombre(x, y, 2.4, 2.4, 9.0, 0.7)
