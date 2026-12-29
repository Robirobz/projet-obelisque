"""`invalides` (T786) : l'Hôtel des Invalides, de la grille du fossé au pied du Dôme. Le brouillon commun donne le sol, les arbres et la
ville autour ; le fossé, la façade nord, la cour d'honneur, Saint-Louis et le Dôme sont dessinés ici en pierre lisse (`vcFlatP`), à la place
des emprises d'OpenStreetMap (le contour de l'hôtel n'a pas de trous : ses cours seraient pleines). Cotes et sources : docs/details-invalides.md.
Repère de la fiche : y vers le Dôme (x = 0 sur l'axe), x vers l'ouest. Étape 1 : volumes, sans statues ni trophées."""
import json, math, os

import brouillon as B
import facades as FC
import gare as GA
from repere import Repere
from zones_outils import ReliefRenvoi

# axe du lieu en mètres du jeu : origine et direction (vers le Dôme)
O, D = (-200.0, -965.0), (0.36488, -0.93106)
PIERRE, PALE, SALE, OMBRE, VITRE = (204, 192, 166), (217, 207, 184), (172, 160, 138), (112, 104, 92), (52, 58, 66)
ARDOISE, PLOMB, OR, BRONZE, BOIS, IF = (78, 84, 100), (92, 98, 108), (202, 164, 74), (74, 92, 76), (86, 64, 46), (44, 62, 40)
# aile nord : nu de la façade, demi-longueur, fond, égout ; porche : demi-largeur
NORD, DEMI, FOND, EGOUT, PORCHE = 150.0, 97.5, 170.0, 16.0, 6.6
# cour d'honneur : demi-largeur, nu sud
COUR, SUD = 31.8, 269.6
# centre du Dôme
DOME = 382.0
CANONS_COUR = [(-29.2, y) for y in (182.0, 191.0, 200.0, 209.0, 218.0, 227.0)]


def hors_hotel(b):
    """Une emprise du relevé qui n'est pas redessinée ici."""
    for x, y in b['s']:
        u = (x - O[0]) * D[0] + (y - O[1]) * D[1]; v = -(x - O[0]) * D[1] + (y - O[1]) * D[0]
        # rien au nord de la porte non plus : le parent (`esplanade`) le dessine et on y marche (test t715-murs)
        if u < 40 or (u < 500 and abs(v) < 145): return False
    return True


class Invalides(B.Brouillon):
    def __init__(self, nom, fiche, d):
        super().__init__(nom, fiche, d); self.Q = ReliefRenvoi(self.O, (1, 1, 1), FC.RENVOI, 0.4); self.murs_dessines = []

    def fermer_rue(self, u, w):
        """Une barrière sur les seules parts du bord de l'aire qui ne touchent aucun mur dessiné ici."""
        L = math.dist(u, w); n = max(1, round(L)); pt = lambda i: (u[0] + (w[0] - u[0]) * i / n, u[1] + (w[1] - u[1]) * i / n); debut = None
        def mur(i):
            x, y = pt(i + 0.5)
            return any(a - 1.1 <= x <= c + 1.1 and b - 1.1 <= y <= e + 1.1 for a, b, c, e in self.murs_dessines)
        for i in range(n + 1):
            if i < n and not mur(i): debut = i if debut is None else debut
            elif debut is not None:
                a, b = pt(debut), pt(i); debut = None
                GA.barriere(Repere(self.F, *a, math.atan2(b[1] - a[1], b[0] - a[0]), self.solide), math.dist(a, b), pas=4.0)

    # --------------------------------------------------------------- briques
    def masse(self, x0, y0, x1, y1, z, hr=0.0, c=PIERRE, z0=0.0, mur=True):
        """Un corps de bâtiment : murs, corniche et comble d'ardoise à quatre pans le long de son grand côté."""
        Q = self.Q; Q.bloc(x0, y0, x1, y1, z0, z - 0.5, c, 'snoe'); Q.bloc(x0 - 0.35, y0 - 0.35, x1 + 0.35, y1 + 0.35, z - 0.5, z, PALE, 'hsnoe')
        if hr:
            e = min(x1 - x0, y1 - y0) / 2; h = z + hr; lx = x1 - x0 >= y1 - y0
            a = (x0 + e, (y0 + y1) / 2, h) if lx else ((x0 + x1) / 2, y0 + e, h)
            b = (x1 - e, (y0 + y1) / 2, h) if lx else ((x0 + x1) / 2, y1 - e, h)
            p = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
            pans = ([p[0], p[1], b, a], [p[1], p[2], b], [p[2], p[3], a, b], [p[3], p[0], a]) if lx else ([p[0], p[1], a], [p[1], p[2], b, a], [p[2], p[3], b], [p[3], p[0], a, b])
            for pts, n in zip(pans, ((0, -1, 1), (1, 0, 1), (0, 1, 1), (-1, 0, 1))): Q.plan(pts, ARDOISE, n)
        else: Q.bloc(x0, y0, x1, y1, z, z, PLOMB, 'h')
        if mur: self.murs_dessines.append((x0, y0, x1, y1))
        if z0 == 0.0:
            self.O.boite(x0 + 0.3, y0 + 0.3, x1 - 0.3, y1 - 0.3, 0, z - 0.5); self.ombres_poly.append(([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z))

    def face(self, o, t, n, a, z0, b, z1, c, d=0.04):
        """Un rectangle posé sur un mur : origine `o`, direction `t`, normale `n`, de `a` à `b` le long du mur."""
        P = lambda s, z: (o[0] + t[0] * s + n[0] * d, o[1] + t[1] * s + n[1] * d, z)
        self.Q.plan([P(a, z0), P(b, z0), P(b, z1), P(a, z1)], c, (*n, 0))

    def travees(self, o, t, n, L, etages, pas, saute=()):
        """Fenêtres d'un mur de longueur `L` : `etages` = [(bas, haut, demi-largeur)]."""
        k = max(1, int(L / pas)); m = (L - k * pas) / 2
        for i in range(k):
            s = m + (i + 0.5) * pas
            if any(a < s < b for a, b in saute): continue
            for z0, z1, l in etages:
                self.face(o, t, n, s - l - 0.18, z0 - 0.2, s + l + 0.18, z1 + 0.25, PALE, 0.03); self.face(o, t, n, s - l, z0, s + l, z1, VITRE, 0.06)

    def lucarnes(self, o, t, n, L, z, pas, saute=()):
        """Lucarnes de pierre à fronton, posées à l'égout."""
        k = max(1, int(L / pas)); m = (L - k * pas) / 2
        for i in range(k):
            s = m + (i + 0.5) * pas
            if any(a < s < b for a, b in saute): continue
            P = lambda u, d, h: (o[0] + t[0] * u - n[0] * d, o[1] + t[1] * u - n[1] * d, h)
            self.face(o, t, n, s - 1.0, z, s + 1.0, z + 2.1, PALE, -0.4); self.face(o, t, n, s - 0.45, z + 0.3, s + 0.45, z + 1.7, VITRE, -0.36)
            self.Q.plan([P(s - 1.25, 0.4, z + 2.1), P(s + 1.25, 0.4, z + 2.1), P(s, 0.4, z + 3.0)], PIERRE, (*n, 0))
            for a, b in ((-1.25, 0.0), (0.0, 1.25)):
                za, zb = (z + 2.1, z + 3.0) if a < 0 else (z + 3.0, z + 2.1)
                self.Q.plan([P(s + a, 0.4, za), P(s + b, 0.4, zb), P(s + b, 2.2, zb), P(s + a, 2.2, za)], PLOMB, (0, 0, 1))
            for a in (-1.0, 1.0): self.Q.plan([P(s + a, 0.4, z), P(s + a, 2.2, z + 2.1), P(s + a, 0.4, z + 2.1)], SALE, (t[0] * a, t[1] * a, 0))

    def arcades(self, o, t, n, L, pas, saute=()):
        """Les deux étages d'arcades de la cour : piles et archivoltes au nu, fond de galerie à 0,8 m (galeries non praticables)."""
        k = max(1, round(L / pas)); w = L / k
        P = lambda s, z, d=0.0: (o[0] + t[0] * s - n[0] * d, o[1] + t[1] * s - n[1] * d, z)
        for z0, z1 in ((0.0, 7.0), (7.6, 13.4)):
            r = w / 2 - 0.65; zn = z1 - 0.5 - r
            for i in range(k):
                c = (i + 0.5) * w
                if z0 == 0 and any(a < c < b for a, b in saute): continue
                self.face(o, t, n, c - w / 2, z0, c - r, z1, PIERRE, 0.0); self.face(o, t, n, c + r, z0, c + w / 2, z1, PIERRE, 0.0)
                arc = [(c - r * math.cos(math.pi * j / 6), zn + r * math.sin(math.pi * j / 6)) for j in range(7)]
                for (a, za), (b, zb) in zip(arc, arc[1:]): self.Q.plan([P(a, za), P(b, zb), P(b, z1), P(a, z1)], PALE, (*n, 0))
                self.face(o, t, n, c - w / 2, z0, c + w / 2, z1, OMBRE, -0.8)
                if z0: self.face(o, t, n, c - r, z0, c + r, z0 + 1.0, SALE, -0.1)
        for z0, z1, d in ((7.0, 7.6, 0.25), (13.4, 14.2, 0.4)):
            self.face(o, t, n, 0, z0, L, z1, PALE, d); self.Q.plan([P(0, z1, -d), P(L, z1, -d), P(L, z1, 0), P(0, z1, 0)], PALE, (0, 0, 1))

    def fronton(self, a, b, y, z0, z1, sens, c=PALE):
        self.Q.plan([(a, y, z0), (b, y, z0), ((a + b) / 2, y, z1)], c, (0, sens, 0))

    def canon(self, x, y, dx, dy):
        """Un canon sur son affût, la bouche vers (dx, dy)."""
        Q = self.Q; lx, ly = (1.5, 0.28) if dx else (0.28, 1.5)
        Q.bloc(x - lx * 0.55, y - ly * 0.55, x + lx * 0.55, y + ly * 0.55, 0, 0.55, BOIS, 'hsnoe')
        Q.bloc(x - lx + 0.5 * dx, y - ly + 0.5 * dy, x + lx + 0.5 * dx, y + ly + 0.5 * dy, 0.6, 1.05, BRONZE, 'hsnoe')

    # --------------------------------------------------------------- les édifices
    def fosse(self):
        """Le parapet intérieur du fossé (relevé), ses canons, la grille et les deux pavillons d'entrée. Le fossé lui-même n'est pas creusé."""
        Q = self.Q
        for x0, y0, x1, y1 in ((-41, 26, -13, 27), (13, 26, 41, 27), (-101, 40, -41, 41), (41, 40, 101, 41), (-102, 41, -101, 150), (101, 41, 102, 150), (-41, 27, -39.6, 41.6), (39.6, 27, 41, 41.6)):
            Q.bloc(x0, y0, x1, y1, 0, 1.2, SALE, 'hsnoe'); self.murs_dessines.append((x0, y0, x1, y1))
        # les parapets du pont sur le fossé, de la porte aux pavillons
        for x0, x1 in ((-6.6, -6.0), (6.0, 6.6)): Q.bloc(x0, 8.0, x1, 25.0, 0, 1.2, SALE, 'hsnoe'); self.murs_dessines.append((x0, 8.0, x1, 25.0))
        for x in range(16, 40, 6): self.canon(x, 24.2, 0, -1); self.canon(-x, 24.2, 0, -1)
        for x in range(46, 100, 7): self.canon(x, 39.0, 0, -1); self.canon(-x, 39.0, 0, -1)
        for x in (-9.0, 9.0):
            self.masse(x - 2.8, 25.0, x + 2.8, 29.5, 5.2, 2.2)
            self.solide(x, 27.25, 2.8, 2.25, 'zone-pavillon', 5.0)
            self.face((x - 2.8, 25.0), (1, 0), (0, -1), 1.9, 0, 3.7, 3.0, OMBRE)
        # grille : deux vantaux ouverts contre les côtés du passage
        for x in (-5.9, 5.9):
            self.solide(x, 29.35, 0.12, 2.35, 'zone-grille', 4.2)
            for i in range(12): Q.bloc(x - 0.05, 27.0 + i * 0.42, x + 0.05, 27.06 + i * 0.42, 0, 4.2, ARDOISE, 'snoe')
            for z in (0.5, 3.6): Q.bloc(x - 0.07, 27.0, x + 0.07, 31.7, z, z + 0.12, ARDOISE, 'hsnoe')

    def facade_nord(self):
        for s in (-1, 1):
            a, b = sorted((s * PORCHE, s * DEMI)); self.masse(a, NORD, b, FOND, EGOUT, 6.5)
            o = (a, NORD); self.travees(o, (1, 0), (0, -1), b - a, [(1.6, 4.4, 0.85), (6.4, 9.2, 0.75), (11.4, 14.0, 0.75)], 4.6, ((0, 9),) if s > 0 else ((b - a - 9, b - a),))
            self.lucarnes(o, (1, 0), (0, -1), b - a, EGOUT, 4.6, ((0, 9),) if s > 0 else ((b - a - 9, b - a),))
            a, b = sorted((s * 98.2, s * 101.0)); self.Q.bloc(a, NORD - 0.4, b, NORD + 0.1, 0, 1.2, SALE, 'hsnoe'); self.murs_dessines.append((a, NORD - 0.4, b, NORD + 0.1))
            # pavillon d'angle et son fronton
            a, b = sorted((s * 83.0, s * 98.2)); self.masse(a, NORD - 1.4, b, FOND, EGOUT + 2.0, 7.0, PALE)
            self.travees((a, NORD - 1.4), (1, 0), (0, -1), b - a, [(1.6, 4.4, 0.85), (6.4, 9.2, 0.75), (11.4, 14.6, 0.75)], 4.6); self.fronton(a + 2, b - 2, NORD - 1.5, EGOUT + 2.0, EGOUT + 5.6, -1)
            self.solide((a + b) / 2, NORD - 0.7, (b - a) / 2, 0.7, 'zone-pavillon', 8.0)
        # pavillon central : la porte en arc de triomphe, 22 m à la corniche, son grand arc et le cintre du tympan
        y = NORD - 1.8
        for a, b in ((-12.5, -PORCHE), (PORCHE, 12.5)):
            self.Q.bloc(a, y - 1.1, b, y, 0, 0.5, SALE, 'hsnoe')
            self.masse(a, y, b, FOND, 22.0, 0, PALE)
            for x in (a + 1.0, b - 1.0): self.Q.prisme(x, y - 0.5, 0.55, 0.45, 1.2, 12.6, 8, PALE); self.Q.bloc(x - 0.8, y - 1.1, x + 0.8, y, 0, 1.2, SALE, 'hsnoe')
            self.solide((a + b) / 2, NORD - 1.65, (b - a) / 2 + 0.2, 1.3, 'zone-colonne', 8.0)
        self.masse(-PORCHE, y, PORCHE, FOND, 22.0, 0, PALE, 9.0, False); self.Q.bloc(-12.9, y - 0.7, 12.9, y, 13.0, 13.8, PALE, 'hsnoe')
        r, zc = 10.5, 22.0; arc = [(r * math.cos(math.pi * i / 14), zc + r * 0.62 * math.sin(math.pi * i / 14)) for i in range(15)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            self.Q.plan([(0, y - 0.1, zc), (a, y - 0.1, za), (b, y - 0.1, zb)], PIERRE, (0, -1, 0)); self.Q.plan([(a, y - 0.1, za), (a, y + 4, za), (b, y + 4, zb), (b, y - 0.1, zb)], PLOMB, (0, 0, 1))
        # les ifs taillés en cône devant la façade (photo de la fiche du musée)
        for x in [s * (18.0 + 10.0 * i) for s in (-1, 1) for i in range(7)]:
            self.Q.prisme(x, 143.0, 1.2, 0.08, 0.0, 3.4, 8, IF); self.solide(x, 143.0, 0.9, 0.9, 'zone-if', 3.0)
        # le relief équestre du tympan, en simple silhouette
        for p in ([(-2.4, 16.2), (2.0, 16.2), (2.0, 18.0), (-2.4, 18.0)], [(1.2, 18.0), (2.6, 19.8), (3.2, 19.2), (2.2, 17.6)], [(-0.6, 18.0), (0.6, 18.0), (0.4, 20.2), (-0.4, 20.2)]):
            self.Q.plan([(x, y - 0.16, z) for x, z in p], SALE, (0, -1, 0))
        # porche : joues et voûte
        for x, n in ((-PORCHE, 1), (PORCHE, -1)): self.Q.plan([(x, y, 0), (x, FOND, 0), (x, FOND, 9.0), (x, y, 9.0)], SALE, (n, 0, 0))
        self.Q.plan([(-PORCHE, y, 9.0), (PORCHE, y, 9.0), (PORCHE, FOND, 9.0), (-PORCHE, FOND, 9.0)], OMBRE, (0, 0, -1))

    def cour_honneur(self):
        """Quatre côtés à deux étages d'arcades, comble d'ardoise et lucarnes ; les passages vers les corridors sont aux angles sud."""
        a, b, L = FOND, SUD, SUD - FOND
        for o, t, n, l, saute in (((-COUR, a), (0, 1), (1, 0), L, ((89, 100),)), ((COUR, b), (0, -1), (-1, 0), L, ((0, 11),)),
                                  ((COUR, a), (-1, 0), (0, 1), 2 * COUR, ((COUR - 9, COUR + 9),)), ((-COUR, b), (1, 0), (0, -1), 2 * COUR, ((COUR - 4, COUR + 4),))):
            self.arcades(o, t, n, l, 5.3, saute); self.lucarnes(o, t, n, l, 14.2, 5.3)
            e = lambda s, d, z: (o[0] + t[0] * s - n[0] * d, o[1] + t[1] * s - n[1] * d, z)
            self.Q.plan([e(0, 0, 14.2), e(l, 0, 14.2), e(l, 7.0, 20.5), e(0, 7.0, 20.5)], ARDOISE, (n[0], n[1], 1))
        for s in (-1, 1):
            x0, x1 = sorted((s * COUR, s * 39.0)); self.masse(x0, 259.6, x1, 260.8, 7.0, 0, SALE)
            x0, x1 = sorted((s * (COUR + 7.0), s * 50.0)); self.masse(x0, FOND, x1, SUD - 9, 14.2, 6.3)
            self.murs_dessines.append((*sorted((s * COUR, s * 40)), FOND, 261.0))
        # portail de l'église : avant-corps, fronton, niche et sa statue en silhouette
        self.masse(-8.0, SUD + 0.2, -3.4, SUD + 3, 19.0, 0, PALE); self.masse(3.4, SUD + 0.2, 8.0, SUD + 3, 19.0, 0, PALE)
        self.Q.bloc(-3.4, SUD + 0.2, 3.4, SUD + 3, 6.4, 19.0, PALE, 'snoe'); self.Q.plan([(-3.4, SUD + 0.25, 8.0), (3.4, SUD + 0.25, 8.0), (3.4, SUD + 0.25, 15.0), (-3.4, SUD + 0.25, 15.0)], OMBRE, (0, -1, 0))
        self.fronton(-8.6, 8.6, SUD - 0.1, 19.0, 23.5, -1); self.Q.prisme(0, SUD - 0.1, 0.75, 0.35, 8.0, 11.6, 6, BRONZE); self.Q.prisme(0, SUD - 0.1, 0.3, 0.25, 11.6, 12.3, 6, BRONZE)
        for x in (-6.8, -4.4, 4.4, 6.8): self.Q.prisme(x, SUD, 0.4, 0.34, 0.6, 7.0, 8, PALE); self.Q.prisme(x, SUD, 0.34, 0.3, 7.6, 13.4, 8, PALE)
        for x, y in CANONS_COUR:
            self.canon(x, y, 1, 0); self.solide(x + 0.3, y, 2.0, 0.5, 'zone-canon', 1.1)

    def saint_louis(self):
        """La nef de Saint-Louis, les corridors de Metz et de Nîmes et les ailes basses autour d'eux."""
        self.masse(-14.0, SUD + 3, 14.0, 345.0, 25.5, 7.5)
        for s in (-1, 1):
            x = s * 14.0; self.travees((x, SUD + 6), (0, 1), (s, 0), 345.0 - SUD - 8, [(10.0, 17.0, 1.2)], 7.0)
            # murs du corridor : 32,3 et 37,7 m de l'axe
            for a, b, y0 in ((31.0, 32.4, SUD), (37.6, 39.0, SUD - 9)):
                x0, x1 = sorted((s * a, s * b)); self.masse(x0, y0, x1, 338.4, 7.0, 0, SALE)
                self.travees((s * (32.4 if a < 34 else 37.6), y0), (0, 1), (s if a < 34 else -s, 0), 338.4 - y0, [(1.0, 4.6, 1.1)], 5.0)
            x0, x1 = sorted((s * 39.0, s * 134.0)); self.masse(x0, 278.0, x1, 292.0, 15.0, 5.0, mur=False); self.masse(x0, 390.0, x1, 404.0, 15.0, 5.0, mur=False)
            x0, x1 = sorted((s * 52.0, s * 66.0)); self.masse(x0, 292.0, x1, 390.0, 15.0, 5.0, mur=False)
            x0, x1 = sorted((s * 50.0, s * 99.0)); self.masse(x0, 262.0, x1, 278.0, 15.0, 5.0, mur=False)
            x0, x1 = sorted((s * 85.0, s * 99.0)); self.masse(x0, FOND, x1, 262.0, 15.0, 5.0, mur=False)
        self.masse(-31.0, SUD, -8.0, 276.0, 14.2, 6.3, mur=False); self.masse(8.0, SUD, 31.0, 276.0, 14.2, 6.3, mur=False)

    def coupole(self, x, y, anneaux, n, c, z=0.0):
        for (r0, h0), (r1, h1) in zip(anneaux, anneaux[1:]): self.Q.prisme(x, y, r0, r1, z + h0, z + h1, n, c)

    def dome(self):
        """Le Dôme : socle carré de 28 m, tambour à deux niveaux et huit contreforts à colonnes, coupole de plomb à douze côtes dorées,
        lanterne et flèche à 101 m (fiche du musée de l'Armée ; OpenStreetMap s'arrête à 86 m)."""
        Q = self.Q; cy = DOME
        self.masse(-27.2, 345.0, 27.2, 413.0, 28.0)
        for x0, n in ((-27.0, -1), (27.0, 1)):
            self.travees((x0, 348.0), (0, 1), (n, 0), 62.0, [(3.0, 9.5, 1.3), (15.0, 22.0, 1.3)], 8.8)
        self.travees((-27.0, 413.0), (1, 0), (0, 1), 54.0, [(3.0, 9.5, 1.3), (15.0, 22.0, 1.3)], 9.0, ((13, 41),))
        # façade sud : avant-corps à deux ordres de colonnes et son fronton
        self.masse(-13.0, 413.0, 13.0, 415.5, 28.0, 0, PALE)
        self.face((-13.0, 415.5), (1, 0), (0, 1), 10.8, 0, 15.2, 8.5, BOIS); self.face((-13.0, 415.5), (1, 0), (0, 1), 11.0, 16.0, 15.0, 23.0, VITRE)
        for x in (-11.5, -8.8, -5.0, -3.0, 3.0, 5.0, 8.8, 11.5):
            Q.prisme(x, 416.4, 0.65, 0.55, 1.0, 12.6, 8, PALE); Q.prisme(x, 416.4, 0.55, 0.45, 15.0, 25.0, 8, PALE)
        for z0, z1 in ((0.0, 1.0), (12.6, 15.0), (25.0, 27.0)): Q.bloc(-12.6, 415.5, 12.6, 417.2, z0, z1, PALE, 'hsnoe')
        self.fronton(-12.6, 12.6, 417.2, 28.0, 33.5, 1)
        self.solide(0, 415.2, 12.8, 2.1, 'zone-portique', 8.0)
        for x in (-7.0, 7.0): Q.prisme(x, 418.6, 0.5, 0.3, 1.0, 4.2, 6, PALE); Q.prisme(x, 418.6, 0.8, 0.8, 0, 1.0, 6, SALE); self.solide(x, 418.6, 0.8, 0.8, 'zone-socle', 4.0)
        for x in (-18.0, 18.0):
            for y in (357.0, 401.0): self.coupole(x, y, [(5.5, 28), (5.5, 30), (4.8, 33), (2.8, 35.5), (0.3, 36.5)], 12, PLOMB)
        # tambour : niveau des colonnes puis attique à petites fenêtres
        self.coupole(0, cy, [(17.5, 28), (17.5, 33)], 32, PALE); self.coupole(0, cy, [(14.0, 33), (14.0, 47)], 32, PIERRE)
        for i in range(8):
            a = math.pi / 4 * i + math.pi / 8
            for da in (-0.11, 0.11): Q.prisme(16.2 * math.cos(a + da), cy + 16.2 * math.sin(a + da), 0.7, 0.6, 33.0, 45.5, 8, PALE)
            Q.prisme(15.4 * math.cos(a), cy + 15.4 * math.sin(a), 2.6, 2.6, 45.5, 47.5, 6, PALE); Q.prisme(15.4 * math.cos(a), cy + 15.4 * math.sin(a), 0.7, 0.2, 47.5, 51.0, 6, SALE)
        def anneau(r, a): return r * math.cos(a), cy + r * math.sin(a)
        def baie(r, a, da, z0, z1, c):
            p, q = anneau(r, a - da), anneau(r, a + da); Q.plan([(*p, z0), (*q, z0), (*q, z1), (*p, z1)], c, (math.cos(a), math.sin(a), 0))
        for i in range(16): baie(14.05, math.pi / 8 * i, 0.075, 35.5, 43.5, VITRE)
        self.coupole(0, cy, [(17.0, 47), (17.0, 48.2)], 32, PALE); self.coupole(0, cy, [(13.8, 48.2), (13.8, 55)], 32, PIERRE); self.coupole(0, cy, [(14.6, 55), (14.6, 56)], 32, PALE)
        for i in range(12): baie(13.9, math.pi / 6 * i + math.pi / 12, 0.08, 49.8, 53.6, VITRE)
        prof = [(14.0, 56), (13.9, 61), (13.0, 66), (11.2, 70.5), (8.6, 74.5), (5.6, 77.2), (4.2, 78)]
        self.coupole(0, cy, prof, 48, PLOMB)
        for i in range(12):
            a = math.pi / 6 * i
            for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
                p, q, r, s = anneau(r0 + 0.15, a - 0.045), anneau(r0 + 0.15, a + 0.045), anneau(r1 + 0.15, a + 0.055), anneau(r1 + 0.15, a - 0.055)
                Q.plan([(*p, z0), (*q, z0), (*r, z1), (*s, z1)], OR, (math.cos(a), math.sin(a), 0.5))
            # trophées dorés entre les côtes
            b = a + math.pi / 12
            p, q = anneau(14.05, b - 0.085), anneau(14.05, b + 0.085); h = anneau(13.45, b)
            Q.plan([(*p, 58.5), (*q, 58.5), (*h, 64.0)], OR, (math.cos(b), math.sin(b), 0.3))
        # lanterne, flèche et croix
        self.coupole(0, cy, [(4.6, 78), (4.6, 79.5)], 16, OR); self.coupole(0, cy, [(2.4, 79.5), (2.4, 86.5)], 8, OMBRE)
        for i in range(8): x, y = anneau(3.3, math.pi / 4 * i + math.pi / 8); Q.prisme(x, y, 0.4, 0.35, 79.5, 86.5, 6, OR)
        self.coupole(0, cy, [(4.0, 86.5), (4.0, 87.6), (2.4, 89), (1.1, 91), (0.55, 92), (0.12, 98.5)], 16, OR)
        Q.bloc(-0.12, cy - 0.12, 0.12, cy + 0.12, 98.0, 101.0, OR, 'hsnoe'); Q.bloc(-0.8, cy - 0.1, 0.8, cy + 0.1, 99.6, 99.9, OR, 'hsnoe')

    def immeubles_pierre(self):
        self.fosse(); self.facade_nord(); self.cour_honneur(); self.saint_louis(); self.dome(); super().immeubles_pierre()

    def arbres_releve(self, x0, x1, y0, y1):
        gardes = []
        for a in sorted(self.d['ville']['arbres'], key=lambda a: (round(a['p'][1]), a['p'][0])):
            x, y = a['p']
            # pas de grands arbres devant la façade nord (photo de la fiche du musée) : seulement les ifs
            if y < 14 or (abs(x) < 101 and 24 < y < NORD): continue
            if all(math.dist(a['p'], b['p']) >= 8.0 for b in gardes): gardes.append(a)
        self.d = {**self.d, 'ville': {**self.d['ville'], 'arbres': gardes}}
        super().arbres_releve(x0, x1, y0, y1)
        self.vertes = [c for c, _ in self.p.contours(self.p.herbe, 0.5, 25.0)]

    def _matieres(self, mailles, textures, mats, copies):
        super()._matieres(mailles, textures, mats, copies); mailles += [dict(nom=self.nom + '-hotel', mat='vcFlatP', m=self.Q)]


def construire(nom, fiche):
    f = os.path.join(B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    d = json.load(open(f, encoding='utf-8'))
    d = {**d, 'batiments': [b for b in d['batiments'] if hors_hotel(b)], 'parties': [], 'murs': [], 'grilles': [], 'portails': []}
    sim, vie, mailles, *reste = Invalides(nom, fiche, d).rendre(); return (sim, vie, B.CA.retirer(nom, mailles), *reste)
