"""Le théâtre du Rond-Point (Davioud, 1860 : la rotonde de l'ancien Panorama) et la fontaine du Cirque (Hittorff, 1839), T625.
Volumes et hauteurs : les parties du relevé (`docs/details-rondpoint.md`) ; baies, moulures et teintes à l'estime, sans photo."""
import math

import sculptures as SC

CREME, CLAIR, SOCLE, VITRE, BARRE = (232, 220, 178), (240, 232, 204), (176, 168, 146), (46, 56, 62), (228, 224, 212)
VERT, VERRIERE, ZINC, FONTE = (146, 190, 174), (92, 116, 128), (172, 178, 182), [0.05, 0.075, 0.062]
CENTRE, RAYON, PANS = (-779.3, -101.5), 20.3, 16                                # seize pans, une pile à chaque angle (relevé)
ONGLET = math.tan(math.pi / PANS)
FLEURS = ((206, 46, 60), (240, 236, 228), (232, 120, 150), (244, 196, 48), (150, 70, 170))    # massifs : rouge, blanc, rose, jaune, violet


class Mur:
    """Un pan droit de `a` à `b` : `q(s, d, z)` est le point à `s` m le long du pan, `d` m vers le dehors."""
    def __init__(self, T, a, b, dehors):
        self.T, self.L = T, math.dist(a, b); ux, uy = (b[0] - a[0]) / self.L, (b[1] - a[1]) / self.L; nx, ny = uy, -ux
        if nx * dehors[0] + ny * dehors[1] < 0: nx, ny = -nx, -ny
        self.n, self.u = (nx, ny, 0), (ux, uy, 0); self.q = lambda s, d, z: (a[0] + ux * s + nx * d, a[1] + uy * s + ny * d, z)

    def pan(self, s0, s1, z0, z1, c, d=0.0, k=1.0):
        q = self.q; self.T.plan([q(s0, d, z0), q(s1, d, z0), q(s1, d, z1), q(s0, d, z1)], c, self.n, k)

    def saillie(self, s0, s1, z0, z1, d, c, k=1.0, joues=True):
        """Socle, bandeau, corniche ou pile en avant du mur : sa face, son dessus, son dessous et ses joues."""
        q, T = self.q, self.T; self.pan(s0, s1, z0, z1, c, d, k)
        T.plan([q(s0, 0, z1), q(s1, 0, z1), q(s1, d, z1), q(s0, d, z1)], c, (0, 0, 1), k)
        if z0 > 0.05: T.plan([q(s0, 0, z0), q(s1, 0, z0), q(s1, d, z0), q(s0, d, z0)], c, (0, 0, -1), k * 0.85)
        for s, v in ((s0, -1), (s1, 1)) if joues else ():
            T.plan([q(s, 0, z0), q(s, d, z0), q(s, d, z1), q(s, 0, z1)], c, tuple(v * w for w in self.u), k)

    def perce(self, z0, z1, baies, c, prof=0.3, s0=0.0, s1=None):
        """Le mur de z0 à z1 percé de baies cintrées [(milieu, demi-largeur, appui, naissance)] : écoinçons, tableaux, voussure,
        vitrage en retrait de `prof`, un meneau et une traverse."""
        q, T, s = self.q, self.T, s0
        for m, r, za, zn in sorted(baies):
            self.pan(s, m - r, z0, z1, c); s = m + r
            if za > z0 + 0.02: self.pan(m - r, m + r, z0, za, c)
            arc = [(m - r * math.cos(math.pi * j / 6), zn + r * math.sin(math.pi * j / 6)) for j in range(7)]
            for (sa, ha), (sb, hb) in zip(arc, arc[1:]):
                T.plan([q(sa, 0, ha), q(sb, 0, hb), q(sb, 0, z1), q(sa, 0, z1)], c, self.n)
                T.plan([q(sa, 0, ha), q(sb, 0, hb), q(sb, -prof, hb), q(sa, -prof, ha)], c, (0, 0, -1), 0.8)
            for sg, v in ((m - r, 1), (m + r, -1)): T.plan([q(sg, 0, za), q(sg, -prof, za), q(sg, -prof, zn), q(sg, 0, zn)], c, tuple(v * w for w in self.u), 0.86)
            T.plan([q(m - r, 0, za), q(m + r, 0, za), q(m + r, -prof, za), q(m - r, -prof, za)], c, (0, 0, 1), 0.9)
            T.plan([q(m - r, -prof, za), q(m + r, -prof, za), *[q(a, -prof, h) for a, h in arc[::-1]]], VITRE, self.n)
            e, d = 0.06, -prof + 0.03
            T.plan([q(m - e, d, za), q(m + e, d, za), q(m + e, d, zn + r - 0.03), q(m - e, d, zn + r - 0.03)], BARRE, self.n)
            T.plan([q(m - r, d, zn - e), q(m + r, d, zn - e), q(m + r, d, zn + e), q(m - r, d, zn + e)], BARRE, self.n)
        self.pan(s, self.L if s1 is None else s1, z0, z1, c)


def rotonde(T):
    """Seize pans : socle, grande baie cintrée entre deux piles, bandeau, attique à table, corniche ; comble conique vert-de-gris
    à verrière annulaire, lanternon et flèche (parties du relevé : mur 10 m, comble 18, lanternon 20, flèche 26)."""
    cx, cy = CENTRE; P = lambda k, r=RAYON, z=None: (cx + r * math.cos(math.radians(11.25 + 22.5 * k)), cy + r * math.sin(math.radians(11.25 + 22.5 * k)), *(() if z is None else (z,)))
    for k in range(PANS):
        am = 22.5 * (k + 1); dehors = (math.cos(math.radians(am)), math.sin(math.radians(am))); M = Mur(T, P(k), P(k + 1), dehors); L = M.L
        if abs(am % 360 - 180) > 50:                                               # ailleurs, l'aile de l'entrée cache le bas du mur
            M.saillie(-0.14 * ONGLET, L + 0.14 * ONGLET, 0, 0.9, 0.14, SOCLE, joues=False)
            M.perce(0.9, 6.3, [(L / 2, 1.4, 0.5 if am % 360 == 0 else 1.9, 4.2)], CREME, 0.35)
            for s0, s1 in ((-0.44 * ONGLET, 0.5), (L - 0.5, L + 0.44 * ONGLET)): M.saillie(s0, s1, 0, 6.3, 0.44, CREME, 1.05)
        for z0, z1, d in ((6.3, 6.7, 0.24), (9.4, 10.0, 0.55)): M.saillie(-d * ONGLET, L + d * ONGLET, z0, z1, d, CLAIR, joues=False)
        M.pan(0, L, 6.7, 9.4, CREME); M.pan(L / 2 - 2.3, L / 2 + 2.3, 7.35, 8.8, CREME, 0.03, 0.9)
        for (ra, za, rb, zb), c in zip(((RAYON + 0.6, 10.0, 11.0, 14.16), (11.0, 14.16, 8.0, 15.42), (8.0, 15.42, 1.9, 18.0)), (VERT, VERRIERE, VERT)):
            T.plan([P(k, ra, za), P(k + 1, ra, za), P(k + 1, rb, zb), P(k, rb, zb)], c, (*dehors, 1.6))
    T.prisme(cx, cy, 1.9, 1.9, 18.0, 19.4, 8, CLAIR); T.prisme(cx, cy, 2.25, 0.0, 19.4, 20.7, 8, VERT); T.prisme(cx, cy, 0.1, 0.06, 20.7, 26.0, 4, (70, 76, 74))


def portique(T):
    """À l'est : quatre colonnes de 5 m sur deux marches, entablement et fronton (relevé : toit à deux pentes de 6,5 à 8 m)."""
    x0, x1, y0, y1 = -760.2, -754.1, -105.9, -96.8; ym = (y0 + y1) / 2
    T.bloc(x0, y0 - 0.35, x1 + 0.6, y1 + 0.35, 0, 0.25, SOCLE, 'hsne'); T.bloc(x0, y0, x1 + 0.25, y1, 0.25, 0.5, SOCLE, 'hsne')
    for y in (-105.4, -103.2, -100.3, -97.5):
        T.bloc(-755.05, y - 0.45, -754.15, y + 0.45, 0.5, 0.72, CLAIR, 'hsnoe'); T.prisme(-754.6, y, 0.36, 0.31, 0.72, 4.75, 8, CLAIR); T.bloc(-755.05, y - 0.45, -754.15, y + 0.45, 4.75, 5.0, CLAIR, 'hbsnoe')
    T.bloc(x0, y0, x1, y1, 5.0, 6.2, CREME, 'bsne'); T.bloc(x0, y0 - 0.25, x1 + 0.25, y1 + 0.25, 6.2, 6.5, CLAIR, 'bsne')
    T.plan([(x1, y0, 6.5), (x1, y1, 6.5), (x1, ym, 8.0)], CREME, (1, 0, 0))
    for y, n in ((y0 - 0.25, -1), (y1 + 0.25, 1)): T.plan([(x0, y, 6.5), (x1 + 0.25, y, 6.5), (x1 + 0.25, ym, 8.05), (x0, ym, 8.05)], ZINC, (0, n, 1.2))


def aile(T):
    """À l'ouest, vers le Rond-Point : la barre de l'entrée (35 m, comble à deux pentes), son avant-corps à trois portes cintrées
    et le corps bas qui la relie à la rotonde (relevé : 6,5 m, faîtage 8)."""
    X0, X1, Y0, Y1, XL = -811.2, -801.0, -119.0, -83.7, -790.6; xm = (X0 + X1) / 2
    O = Mur(T, (X0, Y0), (X0, Y1), (-1, 0)); O.saillie(0, O.L, 0, 0.8, 0.12, SOCLE)
    O.perce(0.8, 6.0, [(s, 1.0, 1.5, 4.0) for s in (2.6, 6.95, 11.3, 24.0, 28.35, 32.7)], CREME)
    for a, b, n in (((X0, Y1), (X1, Y1), (0, 1)), ((X1, Y1 - 0.9), (XL, Y1 - 0.9), (0, 1)), ((X0, Y0), (X1, Y0), (0, -1)), ((X1, Y0 + 1.0), (XL, Y0 + 1.0), (0, -1))):
        M = Mur(T, a, b, n); M.saillie(0, M.L, 0, 0.8, 0.12, SOCLE); M.perce(0.8, 6.0, [(M.L / 2, 1.0, 1.5, 4.0)], CREME); M.saillie(-0.3, M.L, 6.0, 6.5, 0.3, CLAIR)
    for y, n in ((Y1 - 0.9, 's'), (Y0 + 1.0, 'n')): T.bloc(X1, min(y, y + (0.9 if n == 's' else -1.0)), X1 + 0.01, max(y, y + (0.9 if n == 's' else -1.0)), 0, 6.5, CREME, 'e')
    O.saillie(-0.3, O.L + 0.3, 6.0, 6.5, 0.3, CLAIR)
    T.plan([(X1, Y0 + 1.0, 6.5), (XL, Y0 + 1.0, 6.5), (XL, Y1 - 0.9, 6.5), (X1, Y1 - 0.9, 6.5)], ZINC, (0, 0, 1))
    for x, n in ((X0 - 0.3, -1), (X1, 1)): T.plan([(x, Y0 - 0.3, 6.5), (x, Y1 + 0.3, 6.5), (xm, Y1 + 0.3, 8.0), (xm, Y0 - 0.3, 8.0)], ZINC, (n, 0, 1.2))
    for y, n in ((Y0, -1), (Y1, 1)): T.plan([(X0, y, 6.5), (X1, y, 6.5), (xm, y, 8.0)], CREME, (0, n, 0))
    # avant-corps de l'entrée : trois portes vitrées, comble à croupes
    A0, B0, B1 = -814.4, -105.1, -97.5; E = Mur(T, (A0, B0), (A0, B1), (-1, 0)); E.saillie(-0.2, E.L + 0.2, 0, 0.25, 0.5, SOCLE)
    E.perce(0.0, 6.0, [(s, 0.9, 0.25, 3.5) for s in (1.5, 3.8, 6.1)], CLAIR, 0.4); E.saillie(-0.3, E.L + 0.3, 6.0, 6.5, 0.3, CLAIR)
    for y, n in ((B0, 's'), (B1, 'n')): T.bloc(A0, y, X0, y, 0, 6.0, CLAIR, n); T.bloc(A0, y - (0.3 if n == 's' else 0), X0, y + (0.3 if n == 'n' else 0), 6.0, 6.5, CLAIR, 'b' + n)
    xa, f0, f1 = (A0 + X0) / 2, B0 + 1.6, B1 - 1.6
    T.plan([(A0 - 0.3, B0 - 0.3, 6.5), (A0 - 0.3, B1 + 0.3, 6.5), (xa, f1, 7.6), (xa, f0, 7.6)], ZINC, (-1, 0, 1.2)); T.plan([(X0, B0 - 0.3, 6.5), (X0, B1 + 0.3, 6.5), (xa, f1, 7.6), (xa, f0, 7.6)], ZINC, (1, 0, 1.2))
    for y, f, n in ((B0 - 0.3, f0, -1), (B1 + 0.3, f1, 1)): T.plan([(A0 - 0.3, y, 6.5), (X0, y, 6.5), (xa, f, 7.6)], ZINC, (0, n, 1.2))


def theatre(T):
    rotonde(T); portique(T); aile(T)


def nappe(jet, cx, cy, profil, n=10, u1=0.67):
    """Une nappe d'eau de révolution sur le matériau des jets (ni normale ni couleur) : `profil` [(rayon, z)] du haut vers le bas."""
    z0 = profil[0][1]
    for (ra, za), (rb, zb) in zip(profil, profil[1:]):
        k = jet.n()
        for q in range(n + 1):
            a = 2 * math.pi * q / n
            for r, z in ((ra, za), (rb, zb)): jet.a['position'] += [cx + r * math.cos(a), z, -(cy + r * math.sin(a))]; jet.a['uv'] += [u1 * q / n, (z0 - z) / 2.6]
        for q in range(n): jet.idx += [k + 2 * q, k + 2 * q + 2, k + 2 * q + 3, k + 2 * q, k + 2 * q + 3, k + 2 * q + 1]


def cirque(R, jet, cx, cy, zw):
    """La fontaine du Cirque, de fonte sombre : sur un pied à huit pans, quatre enfants (les saisons) adossés au fût portent une
    grande vasque d'où l'eau tombe en nappe ; au-dessus, une petite vasque et sa pomme de pin."""
    F = FONTE
    for r0, r1, z0, z1, n in ((1.1, 1.0, 0, 0.55, 8), (0.42, 0.34, 0.55, 2.0, 8), (0.4, 1.95, 2.0, 2.42, 12), (1.95, 1.95, 2.42, 2.54, 12), (0.22, 0.18, 2.54, 3.2, 8), (0.2, 0.85, 3.2, 3.45, 10), (0.16, 0.0, 3.5, 3.95, 6)): R.prisme(0, 0, r0, r1, z0, z1, n, F)
    for r, z, n in ((1.0, 0.55, 8), (1.95, 2.54, 12), (0.85, 3.45, 10)): R.plan([(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for k in range(n)], F, (0, 0, 1))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2; SC.verser_dans(R, SC.debout(), 0.66 * math.cos(a), 0.66 * math.sin(a), 0.55, a, 0.66, tuple(F))
    nappe(jet, cx, cy, [(1.97, 2.5), (2.08, 1.6), (2.14, zw)], 12); nappe(jet, cx, cy, [(0.87, 3.42), (0.98, 2.9), (1.02, 2.56)], 10, 0.4)
    nappe(jet, cx, cy, [(1.7, zw + 0.02), (2.7, zw + 0.02)], 12)


def jets(jet, cx, cy, zw, rayon, n=6, haut=1.7):
    """Couronne de petits jets droits autour du jet central d'un bassin : une colonne fine qui monte, une gerbe étroite qui retombe."""
    for k in range(n):
        a = 2 * math.pi * (k + 0.5) / n; x, y = cx + rayon * math.cos(a), cy + rayon * math.sin(a)
        nappe(jet, x, y, [(0.05, zw), (0.09, zw + haut)], 4, 0.23); nappe(jet, x, y, [(0.09, zw + haut), (0.32, zw + haut * 0.8), (0.48, zw)], 5, 0.4)

