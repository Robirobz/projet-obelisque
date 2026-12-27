"""Hôtel particulier de style Renaissance italienne (T628, l'hôtel de la Païva, 1866) : genre 'p' de `style.fronts` (maisons.py).
Cinq travées de 3 m, les trois du milieu en avant-corps : rez-de-chaussée à refends et arcades en plein cintre, bandeau et balcon,
étage noble à colonnes engagées, baies cintrées et médaillons aux écoinçons, niches à statue aux deux bouts, entablement à modillons,
balustrade, comble d'ardoise en retrait. La façade est peinte par pièces dans l'atlas des façades, de 27 à 35,5 m : les tons 2 à 4 et
les croisées qu'un lieu à fronts sculptés (T451) ne lit pas ; un lieu qui en use ne prend pas le genre 'p'. Dessiné de mémoire, sans photo."""
import math

import zones_royale_facades as A

W, AV = 3.0, 0.3                                                                  # travée, avancée de l'avant-corps
H_RDC, Z_ETAGE, H_ETAGE, H_ENT, H_BAL, H_REF = 4.4, 5.0, 3.9, 1.0, 0.9, 9.9      # hauteurs du dessin, pour une corniche à 9,9 m
PI, CL, SOMBRE, FOND, CREUX = (222, 208, 180), (242, 233, 212), (138, 124, 100), (96, 98, 104), (150, 134, 108)
# pièces de l'atlas : coin bas gauche (u, z) en mètres
ZA, ZB = 27.05, 31.0
P_ETAGE, P_NICHE, P_RDC, P_PORTE, P_PILE = (0.0, ZA), (3.05, ZA), (0.0, ZB), (3.05, ZB), (6.1, ZB)
P_ENT, P_BAL, P_BANDE, P_FUT, P_CHAP, P_BASE, P_UNI = (7.25, ZB), (7.25, ZB + 1.05), (7.25, ZB + 2.0), (7.25, ZB + 2.65), (7.95, ZB + 2.65), (7.95, ZB + 3.1), (8.65, ZB + 2.65)
L_PILE, R_RDC, ZS_RDC, R_ET, ZS_ET, BAS_ET = 1.05, 0.95, 2.6, 0.7, 2.3, 0.9      # demi-largeur et naissance des arcs, allège de l'étage
R_COL = 0.19


class _Piece:
    """Un cadre de l'atlas peint dans son propre repère (mètres depuis son coin bas gauche)."""
    def __init__(self, T, o): self.T, self.u, self.v = T, o[0], o[1]
    def R(self, x0, z0, x1, z1, c, m=None): self.T.R(self.u + x0, self.v + z0, self.u + x1, self.v + z1, c, m or self.T.PIERRE)
    def O(self, x0, z0, x1, z1, bas, haut=None): self.T.ombre(self.u + x0, self.v + z0, self.u + x1, self.v + z1, bas, haut)
    def demi(self, cx, cz, r, c, m=None): self.T.demi(self.u + cx, self.v + cz, r, c, m or self.T.PIERRE)
    def poly(self, pts, c, m=None): self.T.poly([(self.u + x, self.v + z) for x, z in pts], c, m or self.T.PIERRE)
    def trait(self, x0, z0, x1, z1, c, l=1): self.T.trait(self.u + x0, self.v + z0, self.u + x1, self.v + z1, c, l)
    def disque(self, cx, cz, r, c, m=None):
        T = self.T; b = [T.X(self.u + cx - r), T.Z(self.v + cz + r), T.X(self.u + cx + r), T.Z(self.v + cz - r)]; T.d.ellipse(b, fill=c); T.dm.ellipse(b, fill=m or T.PIERRE)
    def pierre(self, l, h, assise=0.39, ecart=0.014, joint=0.972): self.T.appareil(self.u, self.v, self.u + l, self.v + h, PI, assise, (0.9, 1.5), ecart, joint)
    def moulure(self, x0, x1, z0, z1):
        """Bandeau mouluré : filet clair en haut, corps, ombre dessous."""
        self.R(x0, z0, x1, z1, PI); self.R(x0, z1 - (z1 - z0) * 0.3, x1, z1, CL); self.O(x0, z0, x1, z0 + (z1 - z0) * 0.28, 0.74); self.O(x0, z0 - 0.07, x1, z0, 0.8, 1.0)
    def vitrage(self, cx, r, z0, zs, porte=False):
        """Baie cintrée vue de face : dormant clair, vantaux vitrés (ou porte de chêne à panneaux), imposte en éventail."""
        T = self.T; bois, verre, mv = (66, 46, 32), (50, 53, 58), (0, 60, 70); c, m = (bois, T.MAT) if porte else (A.MENUISERIE, T.PEINT)
        self.R(cx - r, z0, cx + r, zs, c, m); self.demi(cx, zs, r, c, m); e = 0.07
        A._vitre(T, self.u + cx - r + e, self.v + zs + e * 0.6, self.u + cx + r - e, self.v + zs + r * 0.5, verre, mv); self.demi(cx, zs + e * 0.6, r - e, verre, mv)
        for k in range(1, 6): t = math.pi * k / 6; self.trait(cx, zs + e, cx + math.cos(t) * (r - e), zs + e + math.sin(t) * (r - e), c, 2)
        self.demi(cx, zs + e * 0.6, r * 0.24, c, m)
        for a, b in ((cx - r + e, cx - e / 2), (cx + e / 2, cx + r - e)):
            if porte:
                for za, zb in ((z0 + 0.12, z0 + 0.95), (z0 + 1.05, zs - 0.1)): self.R(a + 0.06, za, b - 0.06, zb, (86, 62, 42), T.MAT); self.R(a + 0.12, za + 0.06, b - 0.12, zb - 0.06, (58, 40, 28), T.MAT)
            else:
                n = max(2, round((zs - z0 - 0.4) / 0.62)); h = (zs - z0 - 0.38) / n; self.R(a, z0, b, z0 + 0.3, c, m)
                for k in range(n): A._vitre(T, self.u + a, self.v + z0 + 0.34 + k * h, self.u + b, self.v + z0 + 0.3 + (k + 1) * h, verre, mv)
                x0, x1 = (a, a + (b - a) * 0.42) if a < cx - 0.1 else (b - (b - a) * 0.42, b)
                for k in range(n): self.R(x0, z0 + 0.34 + k * h, x1, z0 + 0.3 + (k + 1) * h, A.VOILAGE, T.PEINT); self.O(x0 + (x1 - x0) * 0.45, z0 + 0.34 + k * h, x0 + (x1 - x0) * 0.6, z0 + 0.3 + (k + 1) * h, 0.86)
        if porte: self.R(cx - 0.11, z0 + 1.0, cx - 0.05, z0 + 1.22, (198, 170, 104), T.MAT)
        self.O(cx - r, z0, cx - r + 0.14, zs, 0.62); self.O(cx - r, zs + r * 0.62, cx + r, zs + r, 0.6, 0.8)

    def archivolte(self, cx, r, z0, zs, e, n):
        """Chambranle et archivolte à claveaux autour d'une baie cintrée, clef saillante."""
        self.demi(cx + 0.02, zs, r + e + 0.05, SOMBRE); self.R(cx + r + e, z0, cx + r + e + 0.06, zs, SOMBRE); self.demi(cx, zs, r + e, CL); self.R(cx - r - e, z0, cx + r + e, zs, CL)
        self.demi(cx, zs, r + e * 0.5, SOMBRE); self.demi(cx + 0.012, zs, r + e * 0.5 - 0.025, PI); self.R(cx - r - e * 0.5, z0, cx + r + e * 0.5, zs, PI); self.O(cx + r, z0, cx + r + e, zs, 0.86)
        for k in range(1, n):
            t = math.pi * k / n; self.trait(cx + math.cos(t) * r, zs + math.sin(t) * r, cx + math.cos(t) * (r + e), zs + math.sin(t) * (r + e), SOMBRE, 1)
        self.poly([(cx - 0.11, zs + r - 0.04), (cx + 0.11, zs + r - 0.04), (cx + 0.16, zs + r + e + 0.16), (cx - 0.16, zs + r + e + 0.16)], CL); self.O(cx + 0.11, zs + r, cx + 0.2, zs + r + e + 0.12, 0.72)
        self.disque(cx, zs + r + e * 0.5 + 0.05, 0.07, PI)

    def balustres(self, x0, x1, z0, h):
        """Balustrade : socle, balustres ventrus sur un fond sombre, main courante."""
        self.R(x0, z0, x1, z0 + h, FOND, self.T.MAT); self.R(x0, z0, x1, z0 + h * 0.17, CL); self.R(x0, z0 + h * 0.8, x1, z0 + h, CL); self.O(x0, z0 + h * 0.72, x1, z0 + h * 0.8, 0.7)
        n = max(1, round((x1 - x0) / 0.25)); w = (x1 - x0) / n; a, b = z0 + h * 0.17, z0 + h * 0.8; q = b - a
        for k in range(n):
            x = x0 + (k + 0.5) * w; self.poly([(x - 0.04, a), (x - 0.085, a + q * 0.3), (x - 0.03, a + q * 0.78), (x - 0.06, b), (x + 0.06, b), (x + 0.03, a + q * 0.78), (x + 0.085, a + q * 0.3), (x + 0.04, a)], CL)
            self.poly([(x + 0.01, a), (x + 0.085, a + q * 0.3), (x + 0.03, a + q * 0.78), (x + 0.03, a)], PI)
        self.O(x0, z0, x1, z0 + h * 0.05, 0.8)


def peindre(T):
    """Les pièces de la façade, dans la partie de l'atlas que les fronts sculptés ne lisent pas."""
    r0, r1 = T.Z(35.5), T.Z(27.0); T.omb[r0:r1] = 1.0; T.sal[r0:r1] = 1.0; T.appareil(0, 27.0, T.AL, 35.5, PI, 0.39, (0.9, 1.5), 0.012, 0.975)
    # --- rez-de-chaussée : refends, arcade, fenêtre ou porte
    for o, porte in ((P_RDC, False), (P_PORTE, True)):
        q = _Piece(T, o); q.pierre(W, H_RDC, 0.44, 0.03, 0.95); cx = W / 2
        for k in range(1, 10): z = 0.44 * k; q.O(0, z - 0.05, W, z, 0.7); q.R(0, z - 0.09, W, z - 0.05, CL) if z > 0.6 else None
        q.R(0, 0, W, 0.5, (206, 195, 172)); q.O(0, 0.42, W, 0.5, 0.82); q.O(0, 0, W, 0.2, 0.86, 1.0)
        q.archivolte(cx, R_RDC, 0.5, ZS_RDC, 0.24, 9); q.moulure(0, cx - R_RDC - 0.24, ZS_RDC - 0.16, ZS_RDC); q.moulure(cx + R_RDC + 0.24, W, ZS_RDC - 0.16, ZS_RDC)
        q.R(cx - R_RDC, 0, cx + R_RDC, ZS_RDC, (60, 56, 52), T.MAT); q.demi(cx, ZS_RDC, R_RDC, (60, 56, 52), T.MAT)
        if porte: q.vitrage(cx, R_RDC - 0.04, 0.04, ZS_RDC, True)
        else:
            q.R(cx - R_RDC, 0, cx + R_RDC, 1.05, PI); q.R(cx - R_RDC + 0.16, 0.2, cx + R_RDC - 0.16, 0.86, SOMBRE); q.R(cx - R_RDC + 0.2, 0.22, cx + R_RDC - 0.2, 0.84, PI); q.R(cx - R_RDC, 1.05, cx + R_RDC, 1.16, CL); q.O(cx - R_RDC, 0.96, cx + R_RDC, 1.05, 0.72)
            q.vitrage(cx, R_RDC - 0.04, 1.16, ZS_RDC)
        q.moulure(0, W, H_RDC - 0.2, H_RDC)
    q = _Piece(T, P_PILE); q.pierre(L_PILE, H_RDC, 0.44, 0.03, 0.95)
    for k in range(1, 10): z = 0.44 * k; q.O(0, z - 0.05, L_PILE, z, 0.7); q.R(0, z - 0.09, L_PILE, z - 0.05, CL) if z > 0.6 else None
    q.R(0, 0, L_PILE, 0.5, (206, 195, 172)); q.O(0, 0.42, L_PILE, 0.5, 0.82); q.moulure(0, L_PILE, H_RDC - 0.2, H_RDC)
    # --- étage noble : allège à balustres, baie cintrée, médaillons, frise de guirlandes
    q = _Piece(T, P_ETAGE); q.pierre(W, H_ETAGE); cx = W / 2
    for x in (0.0, W - 0.3): q.R(x, 0, x + 0.3, H_ETAGE, CL); q.R(x + 0.3, 0, x + 0.33, H_ETAGE, SOMBRE) if x < 1 else q.R(x - 0.02, 0, x, H_ETAGE, SOMBRE)
    q.R(0.3, 0, W - 0.3, BAS_ET, PI); q.balustres(cx - R_ET - 0.2, cx + R_ET + 0.2, 0.0, BAS_ET)
    q.archivolte(cx, R_ET, BAS_ET, ZS_ET, 0.16, 7); q.moulure(0.3, cx - R_ET - 0.16, ZS_ET - 0.13, ZS_ET); q.moulure(cx + R_ET + 0.16, W - 0.3, ZS_ET - 0.13, ZS_ET)
    q.R(cx - R_ET, BAS_ET, cx + R_ET, ZS_ET, (60, 56, 52), T.MAT); q.demi(cx, ZS_ET, R_ET, (60, 56, 52), T.MAT); q.vitrage(cx, R_ET - 0.03, BAS_ET + 0.02, ZS_ET)
    for s in (-1, 1):                                                              # médaillons à buste dans les écoinçons
        x, z = cx + s * 1.0, ZS_ET + 0.74; q.disque(x + 0.02, z - 0.025, 0.3, SOMBRE); q.disque(x, z, 0.29, CL); q.disque(x, z, 0.225, SOMBRE); q.disque(x + 0.015, z - 0.015, 0.205, CREUX)
        q.poly([(x - 0.15, z - 0.17), (x - 0.06, z - 0.03), (x + 0.06, z - 0.03), (x + 0.15, z - 0.17)], CL); q.disque(x, z + 0.045, 0.085, CL); q.disque(x + 0.03, z + 0.03, 0.06, PI)
    q.R(0.3, H_ETAGE - 0.42, W - 0.3, H_ETAGE - 0.06, (214, 201, 176)); q.O(0.3, H_ETAGE - 0.12, W - 0.3, H_ETAGE - 0.06, 0.8)
    for k in range(4):                                                             # guirlandes
        x = 0.3 + (k + 0.5) * (W - 0.6) / 4
        for j in range(-4, 5): q.disque(x + j * 0.06, H_ETAGE - 0.17 - 0.1 * (1 - (j / 4.0) ** 2), 0.035, CL)
        q.R(x - 0.29, H_ETAGE - 0.2, x - 0.25, H_ETAGE - 0.1, CL); q.R(x + 0.25, H_ETAGE - 0.2, x + 0.29, H_ETAGE - 0.1, CL)
    # --- travée de bout : niche à statue sur son piédestal, table au-dessus
    q = _Piece(T, P_NICHE); q.pierre(L_PILE, H_ETAGE); x = L_PILE / 2
    q.R(x - 0.4, 0.5, x + 0.4, 0.62, CL); q.O(x - 0.4, 0.4, x + 0.4, 0.5, 0.74); q.R(x - 0.37, 0.62, x + 0.37, 2.4, CL); q.demi(x, 2.4, 0.37, CL); q.demi(x + 0.02, 2.4, 0.33, SOMBRE)
    q.R(x - 0.3, 0.62, x + 0.3, 2.4, CREUX); q.demi(x, 2.4, 0.3, CREUX); q.O(x - 0.3, 0.62, x - 0.16, 2.4, 0.72); q.O(x - 0.3, 2.4, x + 0.3, 2.7, 0.8)
    q.poly([(x - 0.2, 0.62), (x - 0.15, 1.45), (x - 0.21, 1.95), (x - 0.12, 2.06), (x + 0.12, 2.06), (x + 0.21, 1.95), (x + 0.15, 1.45), (x + 0.2, 0.62)], CL)
    q.poly([(x + 0.03, 0.62), (x + 0.06, 1.45), (x + 0.04, 2.06), (x + 0.12, 2.06), (x + 0.21, 1.95), (x + 0.15, 1.45), (x + 0.2, 0.62)], PI); q.trait(x - 0.08, 0.66, x - 0.05, 1.4, PI, 1); q.trait(x + 0.1, 0.66, x + 0.08, 1.4, SOMBRE, 1)
    q.poly([(x - 0.21, 1.95), (x - 0.26, 1.5), (x - 0.2, 1.45), (x - 0.15, 1.8)], CL); q.disque(x, 2.19, 0.1, CL); q.disque(x + 0.03, 2.17, 0.07, PI)
    q.R(x - 0.34, 2.95, x + 0.34, 3.4, (214, 201, 176)); q.O(x - 0.34, 3.34, x + 0.34, 3.4, 0.8); q.R(x - 0.34, 2.95, x + 0.34, 2.99, CL)
    # --- entablement : architrave, frise à rinceaux, denticules, modillons, cimaise
    q = _Piece(T, P_ENT); q.R(0, 0, W, H_ENT, PI); q.R(0, 0.12, W, 0.15, CL); q.O(0, 0.07, W, 0.12, 0.8); q.R(0, 0.26, W, 0.3, CL); q.O(0, 0.2, W, 0.26, 0.8); q.R(0, 0.3, W, 0.6, (214, 201, 176))
    for k in range(10):
        x = (k + 0.5) * W / 10; q.disque(x, 0.45, 0.075, CL); q.disque(x + 0.012, 0.44, 0.045, (200, 187, 162))
        q.trait(x + 0.075, 0.45, x + 0.225, 0.45, CL, 2)
    q.O(0, 0.54, W, 0.6, 0.7); q.R(0, 0.62, W, 0.7, SOMBRE)
    for k in range(30): q.R(k * 0.1 + 0.015, 0.62, k * 0.1 + 0.075, 0.7, CL)
    q.R(0, 0.7, W, 0.74, CL); q.R(0, 0.74, W, 0.88, (150, 140, 122))
    for k in range(10): x = k * 0.3 + 0.07; q.R(x, 0.74, x + 0.15, 0.88, CL); q.O(x + 0.11, 0.74, x + 0.15, 0.88, 0.78)
    q.R(0, 0.88, W, H_ENT, CL); q.O(0, 0.88, W, 0.91, 0.84)
    q = _Piece(T, P_BAL); q.balustres(0, W, 0, H_BAL)
    q = _Piece(T, P_BANDE); q.R(0, 0, W, 0.6, PI); q.moulure(0, W, 0.0, 0.14); q.R(0, 0.14, W, 0.44, (214, 201, 176)); q.moulure(0, W, 0.44, 0.6)
    for k in range(12): x = (k + 0.5) * 0.25; q.poly([(x - 0.07, 0.29), (x, 0.37), (x + 0.07, 0.29), (x, 0.21)], CL)
    # --- colonne : fût cannelé, chapiteau à feuilles et volutes, base à tores ; pierre unie des dés et des joues
    q = _Piece(T, P_FUT); q.R(0, 0, 0.6, 1.75, CL)
    for k in range(12): x = k * 0.05; q.O(x + 0.03, 0, x + 0.05, 1.75, 0.78)
    for x, k in ((0.0, 0.9), (0.36, 0.86), (0.48, 0.7)): q.O(x, 0, x + 0.12, 1.75, k)
    q = _Piece(T, P_CHAP); q.R(0, 0, 0.6, 0.4, PI); q.R(0, 0.32, 0.6, 0.4, CL); q.O(0, 0.28, 0.6, 0.32, 0.72); q.R(0, 0, 0.6, 0.04, CL)
    for j, z in enumerate((0.06, 0.17)):
        for k in range(5 - j): x = 0.06 + j * 0.06 + k * 0.12; q.poly([(x - 0.05, z), (x - 0.06, z + 0.09), (x, z + 0.13), (x + 0.06, z + 0.09), (x + 0.05, z)], CL); q.trait(x, z, x, z + 0.11, SOMBRE, 1)
    for x in (0.06, 0.54): q.disque(x, 0.26, 0.055, CL); q.disque(x, 0.26, 0.025, SOMBRE)
    q = _Piece(T, P_BASE); q.R(0, 0, 0.6, 0.3, PI); q.R(0, 0, 0.6, 0.1, CL); q.O(0, 0.1, 0.6, 0.13, 0.72); q.R(0, 0.13, 0.6, 0.2, CL); q.O(0, 0.2, 0.6, 0.23, 0.75); q.R(0, 0.23, 0.6, 0.3, CL)
    _Piece(T, P_UNI).pierre(1.6, 1.75)


def monter(face, P, p, N, G, D, sa, sb, h, toit):
    """La géométrie, de `sa` à `sb` le long du front, corniche à `h` : `face` (polygone texturé, uv en mètres de l'atlas), `P` (pierre
    peinte, pour les tableaux et les dessous) et `p` (point du front) sont ceux de `Maisons.front`."""
    l = sb - sa; w = min(W, l / 5.5); e = (l - 5 * w) / 2; kz = h / H_REF; fx = W / w; n = 8
    zr, ze, zn, zc = H_RDC * kz, Z_ETAGE * kz, (Z_ETAGE + H_ETAGE) * kz, h; a1, a4 = sa + e + w, sa + e + 4 * w; b1, b4 = a1 - 0.3, a4 + 0.3
    vers = lambda ds, dz: (G[0] * ds, G[1] * ds, dz)
    def rect(a, b, z0, z1, o, pr, du=0.0, lu=None, hv=None, nor=N):
        """Rectangle lu dans la pièce `o` : `lu` × `hv` mètres d'atlas à partir de `du`."""
        lu = (b - a) * fx if lu is None else lu; hv = (z1 - z0) / kz if hv is None else hv
        face([(a, z0), (b, z0), (b, z1), (a, z1)], [(o[0] + du, o[1]), (o[0] + du + lu, o[1]), (o[0] + du + lu, o[1] + hv), (o[0] + du, o[1] + hv)], pr, n=nor)
    def joue(s, pr0, pr1, z0, z1, vers_, o=P_UNI):
        face([(s, pr0, z0), (s, pr1, z0), (s, pr1, z1), (s, pr0, z1)], [(o[0] + 0.02, o[1] + 0.02), (o[0] + 0.02 + min(1.5, abs(pr1 - pr0)), o[1] + 0.02), (o[0] + 0.02 + min(1.5, abs(pr1 - pr0)), o[1] + 0.02 + min(1.7, z1 - z0)), (o[0] + 0.02, o[1] + 0.02 + min(1.7, z1 - z0))], 0.0, n=vers_)
    def frise(a, b, z0, z1, o, pr, dv=0.0, hv=None):
        """Bande répétée par travée de 3 m d'atlas."""
        s = a
        while s < b - 0.01: t = min(b, s + w); hv_ = (z1 - z0) / kz if hv is None else hv; face([(s, z0), (t, z0), (t, z1), (s, z1)], [(o[0], o[1] + dv), (o[0] + (t - s) * fx, o[1] + dv), (o[0] + (t - s) * fx, o[1] + dv + hv_), (o[0], o[1] + dv + hv_)], pr); s = t
    def baie(a, z0, z1, o, pr, r, zs, bas, rec):
        """Une travée [a, a + w] × [z0, z1] lue dans `o`, sa baie cintrée renfoncée de `rec` : mur taillé autour de l'arc, fond, tableaux."""
        U = lambda s, z: (o[0] + (s - a) * fx, o[1] + (z - z0) / kz); f = lambda pts, q: face(pts, [U(*v) for v in pts], q); cx = a + w / 2; r /= fx; zs = z0 + zs * kz; zb = z0 + bas * kz
        C = [(cx - math.cos(math.pi * k / n) * r, zs + math.sin(math.pi * k / n) * r * kz * fx) for k in range(n + 1)]
        f([(a, z0), (cx - r, z0), (cx - r, z1), (a, z1)], pr); f([(cx + r, z0), (a + w, z0), (a + w, z1), (cx + r, z1)], pr)
        if zb > z0 + 0.01: f([(cx - r, z0), (cx + r, z0), (cx + r, zb), (cx - r, zb)], pr)
        for (s0, u0), (s1, u1) in zip(C, C[1:]): f([(s0, u0), (s1, u1), (s1, z1), (s0, z1)], pr)
        Q = [(cx - r, zb)] + C + [(cx + r, zb)]; f(Q, pr - rec)
        for (s0, u0), (s1, u1) in zip(Q, Q[1:] + [Q[0]]):
            if abs(s0 - s1) + abs(u0 - u1) < 1e-6 or (abs(u0 - u1) < 1e-6 and u0 < z0 + 0.01): continue
            m = ((s0 + s1) / 2, (u0 + u1) / 2); d = vers(cx - m[0], (zs if m[1] > zs else m[1]) - m[1]) if abs(u0 - u1) > 1e-6 or u0 > zb + 0.01 else (0, 0, 1)
            P.plan([p(s0, pr - rec, u0), p(s1, pr - rec, u1), p(s1, pr, u1), p(s0, pr, u0)], PI, d, 0.9 if d[2] > 0.5 else 0.62 if m[0] < cx else 0.8)
    def saillie(a, b, z0, z1, pr0, pr1, faces, c=PI):
        """Corps en saillie de pr0 à pr1 : dessus `h`, dessous `b`, face `f`, joues `g` (au début) et `d` (à la fin)."""
        if 'h' in faces: P.plan([p(a, pr0, z1), p(b, pr0, z1), p(b, pr1, z1), p(a, pr1, z1)], c, (0, 0, 1), 1.0)
        if 'b' in faces: P.plan([p(a, pr0, z0), p(b, pr0, z0), p(b, pr1, z0), p(a, pr1, z0)], c, (0, 0, -1), 0.66)
        if 'f' in faces: P.plan([p(a, pr1, z0), p(b, pr1, z0), p(b, pr1, z1), p(a, pr1, z1)], c, N, 0.96)
        if 'g' in faces: P.plan([p(a, pr0, z0), p(a, pr1, z0), p(a, pr1, z1), p(a, pr0, z1)], c, D, 0.9)
        if 'd' in faces: P.plan([p(b, pr0, z0), p(b, pr1, z0), p(b, pr1, z1), p(b, pr0, z1)], c, G, 0.72)
    # --- les cinq travées et les deux bouts, sur deux niveaux
    for a, b in ((sa, sa + e), (sb - e, sb)): rect(a, b, 0.0, zr, P_PILE, 0.0, lu=L_PILE); rect(a, b, ze, zn, P_NICHE, 0.0, lu=L_PILE)
    for k in range(5):
        a = sa + e + k * w; q = AV if 1 <= k <= 3 else 0.0; baie(a, 0.0, zr, P_PORTE if k == 2 else P_RDC, q, R_RDC, ZS_RDC, 0.0, 0.42); baie(a, ze, zn, P_ETAGE, q, R_ET, ZS_ET, BAS_ET, 0.3)
    for a, b, s, v in ((b1, a1, b1, D), (a4, b4, b4, G)): rect(a, b, 0.0, zr, P_PILE, AV, lu=0.3); rect(a, b, ze, zn, P_UNI, AV, du=0.05, lu=0.3, hv=1.7); joue(s, 0.0, AV, 0.0, ze, v); joue(s, 0.0, AV, ze, zn, v)
    # --- bandeau entre les niveaux, entablement, balustrade : trois corps, celui du milieu en avant
    zf, zt = zn + 0.6 * kz, h + H_BAL * kz
    for a, b, q in ((sa, b1, 0.0), (b1, b4, AV), (b4, sb, 0.0)):
        bouts = ('g' if a == sa else '') + ('d' if b == sb else '')
        frise(a, b, zr, ze, P_BANDE, q + 0.1); saillie(a, b, zr, ze, q, q + 0.1, 'hb' + bouts)
        frise(a, b, zn, zf, P_ENT, q + 0.12, 0.0, 0.6); frise(a, b, zf, zc, P_ENT, q + 0.5, 0.6, 0.4); saillie(a, b, zn, zf, q, q + 0.12, 'b' + bouts); saillie(a, b, zf, zc, q + 0.12, q + 0.5, 'b' + bouts)
        face([(a, q + 0.5, zc), (b, q + 0.5, zc), (b, -1.2, zc), (a, -1.2, zc)], [(0.0, A.Z_ZINC + 0.05), (b - a, A.Z_ZINC + 0.05), (b - a, A.Z_ZINC + 1.0), (0.0, A.Z_ZINC + 1.0)], 0.0, n=(0, 0, 1))
        frise(a, b, zc, zt, P_BAL, q + 0.3); saillie(a, b, zt - 0.02, zt, q + 0.14, q + 0.32, 'h', CL)
        for s, v in ((a, D), (b, G)) if q else ():
            joue(s, 0.1, q + 0.1, zr, ze, v); joue(s, 0.12, q + 0.12, zn, zf, v); joue(s, 0.5, q + 0.5, zf, zc, v); joue(s, 0.3, q + 0.3, zc, zt, v, P_BAL)
    # --- balcon de l'avant-corps sur quatre consoles
    zd = ze - 0.02; saillie(a1 - 0.1, a4 + 0.1, ze - 0.2, zd, AV + 0.1, AV + 0.8, 'hbfgd', CL); frise(a1 - 0.1, a4 + 0.1, zd, zd + H_BAL, P_BAL, AV + 0.74); saillie(a1 - 0.1, a4 + 0.1, zd + H_BAL - 0.02, zd + H_BAL, AV + 0.6, AV + 0.76, 'h', CL)
    for s, v in ((a1 - 0.1, D), (a4 + 0.1, G)): joue(s, AV, AV + 0.74, zd, zd + H_BAL, v, P_BAL)
    for k in range(4):
        s = a1 + k * w; z0, z1 = ze - 0.75, ze - 0.2
        P.plan([p(s - 0.12, AV + 0.1, z0), p(s + 0.12, AV + 0.1, z0), p(s + 0.12, AV + 0.7, z1), p(s - 0.12, AV + 0.7, z1)], PI, (N[0], N[1], -1.0), 0.8)
        for u, v in ((s - 0.12, D), (s + 0.12, G)): P.plan([p(u, AV + 0.1, z0), p(u, AV + 0.7, z1), p(u, AV + 0.1, z1)], PI, v, 0.86)
    # --- six colonnes engagées devant l'étage noble, un dé de balustrade au-dessus de chacune
    for k in range(6):
        sc = sa + e + k * w; q = AV if 1 <= k <= 4 else 0.0; z0, z1 = ze + 0.28 * kz, zn - 0.42 * kz
        C = [(sc - math.cos(math.pi * j / 5) * R_COL, q + math.sin(math.pi * j / 5) * R_COL) for j in range(6)]
        for j, ((s0, q0), (s1, q1)) in enumerate(zip(C, C[1:])):
            t = math.pi * (j + 0.5) / 5; nor = (-math.cos(t) * G[0] + math.sin(t) * N[0], -math.cos(t) * G[1] + math.sin(t) * N[1], 0.0)
            face([(s0, q0, z0), (s1, q1, z0), (s1, q1, z1), (s0, q0, z1)], [(P_FUT[0] + 0.12 * j, P_FUT[1] + 0.02), (P_FUT[0] + 0.12 * (j + 1), P_FUT[1] + 0.02), (P_FUT[0] + 0.12 * (j + 1), P_FUT[1] + 1.73), (P_FUT[0] + 0.12 * j, P_FUT[1] + 1.73)], 0.0, n=nor)
        for za, zb, o, hv, dl, pr in ((ze, z0, P_BASE, 0.3, 0.25, 0.25), (z1, zn, P_CHAP, 0.4, 0.27, 0.27)):
            rect(sc - dl, sc + dl, za, zb, o, q + pr, lu=0.6, hv=hv)
            for s, v in ((sc - dl, D), (sc + dl, G)): face([(s, q, za), (s, q + pr, za), (s, q + pr, zb), (s, q, zb)], [(o[0] + 0.15, o[1]), (o[0] + 0.45, o[1]), (o[0] + 0.45, o[1] + hv), (o[0] + 0.15, o[1] + hv)], 0.0, n=v)
        saillie(sc - 0.25, sc + 0.25, ze, z0, q, q + 0.25, 'h'); saillie(sc - 0.27, sc + 0.27, z1, zn, q, q + 0.27, 'b')
        rect(sc - 0.3, sc + 0.3, zc, zt + 0.08, P_UNI, q + 0.36, du=0.05, lu=0.6, hv=0.98)
        for s, v in ((sc - 0.3, D), (sc + 0.3, G)): joue(s, q + 0.1, q + 0.36, zc, zt + 0.08, v)
        saillie(sc - 0.3, sc + 0.3, zc, zt + 0.08, q + 0.1, q + 0.36, 'h', CL)
    # --- comble d'ardoise à lucarnes en retrait de la balustrade, terrasson de zinc, murs des voisins au-dessus du toit
    f = h + 2.4; rec = 2.5; T = A.TRAVEE
    for a, b, ua, ub in ((sa, sa + e, T - 0.5, T + 0.5), (sa + e, sb - e, 0.0, 5 * T), (sb - e, sb, T - 0.5, T + 0.5)):
        face([(a, -1.2, h), (b, -1.2, h), (b, -rec, f), (a, -rec, f)], [(ua, A.Z_ARDOISE), (ub, A.Z_ARDOISE), (ub, A.Z_ARDOISE + A.H_ARDOISE), (ua, A.Z_ARDOISE + A.H_ARDOISE)], 0.0, n=(N[0] * 0.87, N[1] * 0.87, 0.5))
    face([(sa, -rec, f), (sb, -rec, f), (sb, -toit, f), (sa, -toit, f)], [(0.0, A.Z_ZINC + 0.05), (l, A.Z_ZINC + 0.05), (l, A.Z_ZINC + 1.0), (0.0, A.Z_ZINC + 1.0)], 0.0, n=(0, 0, 1))
    for s, v in ((sa, G), (sb, D)): P.plan([p(s, 0.0, h), p(s, -toit, h), p(s, -toit, max(12.05, f + 0.3)), p(s, 0.0, max(12.05, f + 0.3))], PI, v, 0.94)
