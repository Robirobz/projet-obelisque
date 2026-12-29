"""`invalides` (T786, T787) : l'Hôtel des Invalides, de la grille du fossé au pied du Dôme. Le brouillon commun donne les arbres et la ville
autour ; le fossé, la façade nord, la cour d'honneur, l'église des Soldats et le Dôme sont dessinés ici, à la place des emprises d'OpenStreetMap (le
contour de l'hôtel n'a pas de trous : ses cours seraient pleines). Pierre claire dans la pierre des quais (`t111-quai` : joints, grain), le reste
en couleurs lisses (`vcFlatP`), une maille par tiers du parcours. Cotes et sources : docs/details-invalides.md.
Repère de la fiche : y vers le Dôme (x = 0 sur l'axe), x vers l'ouest."""
import json, math, os

import numpy as np

import brouillon as B
import facades as FC
import gare as GA
import zones_outils as ZO
from repere import Repere, oreilles
from zones_outils import ReliefRenvoi, lin

# axe du lieu en mètres du jeu : origine et direction (vers le Dôme)
O, D = (-200.0, -965.0), (0.36488, -0.93106)
PIERRE, PALE, SALE, OMBRE, VITRE = (208, 196, 170), (224, 214, 192), (182, 169, 144), (112, 104, 92), (46, 52, 60)
ARDOISE, PLOMB, OR, BRONZE, BOIS, IF = (78, 84, 100), (92, 98, 108), (206, 164, 70), (74, 92, 76), (86, 64, 46), (44, 62, 40)
OCRE, BRIQUE, HERBE_FOSSE = (208, 190, 156), (150, 96, 76), (112, 134, 66)
# les murs du fossé et les parapets prennent les joints et le grain des quais ; aux façades les mêmes joints, plus gros que nature, faisaient de la brique
QUAI = (181, 168, 143)
PIERRES = {QUAI}
# aile nord : nu de la façade, demi-longueur, fond, égout ; porche : demi-passage, demi-pavillon
NORD, FOND, EGOUT, PORCHE, PAVILLON = 150.0, 170.0, 16.0, 3.2, 10.3
# cour d'honneur : demi-largeur, nu sud ; centre du Dôme
COUR, SUD, DOME = 31.8, 269.6, 382.0
CANONS_COUR = [(-29.2, y) for y in (182.0, 191.0, 200.0, 209.0, 218.0, 227.0)]
# le fossé à l'est de l'axe (l'autre est son miroir) : contrescarpe relevée, escarpe redressée le long de l'aire ; fond à l'estime
FOSSE = [(6.6, 15.5), (50.0, 15.5), (50.0, 23.4), (109.0, 33.0), (109.0, 150.0), (102.0, 150.0), (102.0, 40.0), (41.0, 40.0), (41.0, 26.0), (11.8, 26.0), (11.8, 25.0), (6.6, 25.0)]
FOND_FOSSE = -4.0
# les pelouses de l'avant-cour et du parterre sud (relevé), à l'est de l'axe
PELOUSES = [
    [(52.9, 138.6), (52.2, 139.9), (24.0, 140.0), (23.2, 137.4), (20.1, 131.3), (15.9, 126.4), (11.5, 123.5), (7.6, 121.8), (7.6, 59.2), (8.0, 59.2)],
    [(88.9, 119.1), (87.7, 120.2), (23.8, 50.3), (27.0, 46.6), (29.5, 42.8), (89.1, 52.3)],
    [(88.7, 130.9), (88.6, 140.3), (65.1, 140.5), (17.2, 55.4), (19.0, 54.3)],
    [(16.0, 431.0), (32.8, 431.0), (35.5, 434.0), (35.5, 474.0), (13.0, 474.0), (13.0, 434.0)]]
DIAGONALE = [(6.0, 52.0), (57.0, 141.0), (60.0, 151.0), (68.0, 151.0), (64.0, 141.0), (11.0, 47.0)]
# échelle du tambour : douze travées ; les huit paires de colonnes hors des axes portent sur un contrefort
TRAVEE = math.pi / 6


def miroir(P): return [(-x, y) for x, y in P]


def dans(P, x, y):
    """Le point est-il dans le polygone (tableaux admis) ?"""
    r = np.zeros(np.broadcast(x, y).shape, bool)
    for (a, b), (c, e) in zip(P, P[1:] + P[:1]):
        if b != e: r ^= ((b > y) != (e > y)) & (x < (c - a) * (y - b) / (e - b) + a)
    return r


def au_fosse(x, y): return dans(FOSSE, np.abs(x), y)


def couper_y(P, y, s):
    """La part du polygone au-dessus (`s` = 1) ou au-dessous (-1) de `y` ; ici chaque polygone n'est coupé qu'en un morceau."""
    r = []
    for a, b in zip(P, P[1:] + P[:1]):
        if (a[1] - y) * s >= 0: r.append(a)
        if (a[1] - y) * (b[1] - y) < 0: r.append((a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]), y))
    return r


def hors_hotel(b):
    """Une emprise du relevé qui n'est pas redessinée ici."""
    for x, y in b['s']:
        u = (x - O[0]) * D[0] + (y - O[1]) * D[1]; v = -(x - O[0]) * D[1] + (y - O[1]) * D[0]
        # rien au nord de la porte non plus : le parent (`esplanade`) le dessine et on y marche (test t715-murs)
        if u < 40 or (u < 500 and abs(v) < 145): return False
    return True


class Lit(ReliefRenvoi):
    """Relief dont les faces que le soleil rase reçoivent aussi la lumière renvoyée. La façade sud du Dôme est à 1,4 degré du soleil : juste au-dessus
    du seuil `DOS`, elle n'avait ni soleil ni renvoi et sortait en ardoise. `normales` : une par sommet, pour ce qui est rond ; `ks` : une clarté
    par sommet (ombre de contact, crasse), sans triangle de plus."""
    RASE = 0.30

    def plan(self, pts, c, vers=None, k=1.0, normales=None, ks=None):
        n0 = self.n(); ZO.Relief.plan(self, pts, c, vers, k); a = self.a; i = n0 * 3
        nx, nz, my = a['normal'][i:i + 3]; plein = [v * k for v in lin(c)]; col = a['color'][i:i + 3]
        portee = any(abs(v - p) > 1e-9 for v, p in zip(col, plein))
        for j in range(len(pts)):
            n = normales[j] if normales else (nx, -my, nz); nl = sum(p * q for p, q in zip(n, ZO.VERS_SOLEIL))
            if nz > 0.75: f = [v + (p - v) * self.sol for v, p in zip(col, plein)] if portee else plein
            else:
                m = (1.0 if nz > -0.5 else 0.6) * (1.0 if portee else min(1.0, max(0.0, 1 - nl / self.RASE))); f = [v * (1 + (r - 1) * m) for v, r in zip(col, self.renvoi)]
            q = ks[j] if ks else 1.0; o = i + j * 3; a['color'][o:o + 3] = [v * q for v in f]
            if normales: a['normal'][o:o + 3] = [n[0], n[2], -n[1]]


class Aiguille(Lit):
    """Envoie chaque face vers la maille de sa matière et de son tiers du parcours (`suivre`)."""
    def __init__(self, ombres):
        super().__init__(ombres, (1, 1, 1), FC.RENVOI, 0.4); self.parts, self.ici = {}, None

    def suivre(self, nom): self.ici = nom

    def plan(self, pts, c, vers=None, k=1.0, normales=None, ks=None):
        cle = (self.ici, 't111-quai' if c in PIERRES else 'vcFlatP')
        if cle not in self.parts: self.parts[cle] = Lit(self.o, self.gain, self.renvoi, self.sol)
        self.parts[cle].plan(pts, c, vers, k, normales, ks)


class Invalides(B.Brouillon):
    def __init__(self, nom, fiche, d):
        super().__init__(nom, fiche, d); self.Q = Aiguille(self.O); self.murs_dessines = []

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
    def masse(self, x0, y0, x1, y1, z, hr=0.0, c=PIERRE, z0=0.0, mur=True, faces='snoe', corniche=0.35):
        """Un corps de bâtiment : murs (assombris au pied), corniche et comble d'ardoise à quatre pans le long de son grand côté."""
        Q = self.Q
        for f, a, b, n in (('s', (x0, y0), (x1, y0), (0, -1)), ('n', (x1, y1), (x0, y1), (0, 1)), ('o', (x0, y1), (x0, y0), (-1, 0)), ('e', (x1, y0), (x1, y1), (1, 0))):
            if f in faces: self.pan(a, ((b[0] - a[0]) / (math.dist(a, b) or 1), (b[1] - a[1]) / (math.dist(a, b) or 1)), n, 0, z0, math.dist(a, b), z - 0.5, c, pas=11.0 if mur else 30.0)
        if corniche: Q.bloc(x0 - corniche, y0 - corniche, x1 + corniche, y1 + corniche, z - 0.5, z, PALE, 'b' + 'h' * (not hr) + faces)
        if hr: self.comble(x0 - corniche, y0 - corniche, x1 + corniche, y1 + corniche, z, hr)
        else: Q.bloc(x0, y0, x1, y1, z, z, PLOMB, 'h')
        if mur: self.murs_dessines.append((x0, y0, x1, y1))
        if z0 == 0.0:
            self.O.boite(x0 + 0.3, y0 + 0.3, x1 - 0.3, y1 - 0.3, 0, z - 0.5); self.ombres_poly.append(([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z))

    def comble(self, x0, y0, x1, y1, z, hr, faite=0.0):
        """Quatre pans d'ardoise et leur faîtage de plomb ; `faite` : longueur gardée au faîte d'un pavillon carré."""
        Q = self.Q; e = (min(x1 - x0, y1 - y0) - faite) / 2; h = z + hr
        a, b, c, d = (x0 + e, y0 + e, h), (x1 - e, y0 + e, h), (x1 - e, y1 - e, h), (x0 + e, y1 - e, h)
        p = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
        for q, n in (([p[0], p[1], b, a], (0, -1, 1)), ([p[1], p[2], c, b], (1, 0, 1)), ([p[2], p[3], d, c], (0, 1, 1)), ([p[3], p[0], a, d], (-1, 0, 1))):
            u = [v for i, v in enumerate(q) if math.dist(v, q[i - 1]) > 1e-6]; Q.plan(u, ARDOISE, n, ks=[0.86, 0.86] + [1.1] * (len(u) - 2))
        g = 0.22
        if x1 - x0 >= y1 - y0: Q.bloc(a[0], a[1] - g, b[0], c[1] + g, h - 0.1, h + 0.25, PLOMB, 'hsn')
        else: Q.bloc(a[0] - g, a[1], b[0] + g, c[1], h - 0.1, h + 0.25, PLOMB, 'hoe')

    def pan(self, o, t, n, a, z0, b, z1, c, d=0.0, bas=0.8, haut=0.88, pas=11.0):
        """Un mur coupé tous les `pas` mètres (l'ombre portée est cuite au centre de chaque face), plus sombre au pied et sous la corniche."""
        k = max(1, round((b - a) / pas)); zs = [z0, 5.5, z1] if z0 < 0.5 and z1 > 14 and pas < 20 else [z0, z1]
        P = lambda s, z: (o[0] + t[0] * s + n[0] * d, o[1] + t[1] * s + n[1] * d, z)
        for i in range(k):
            u, v = a + (b - a) * i / k, a + (b - a) * (i + 1) / k
            for j, (za, zb) in enumerate(zip(zs, zs[1:])):
                ka, kb = (bas if j == 0 else 1.0), (haut if zb == z1 else 1.0); use = 0.97 + 0.03 * math.sin(7.1 * i + 3.3 * z0 + a)
                self.Q.plan([P(u, za), P(v, za), P(v, zb), P(u, zb)], c, (*n, 0), use, ks=[ka, ka, kb, kb])

    def face(self, o, t, n, a, z0, b, z1, c, d=0.04, k=1.0, ks=None):
        """Un rectangle posé sur un mur : origine `o`, direction `t`, normale `n`, de `a` à `b` le long du mur, `d` en avant."""
        P = lambda s, z: (o[0] + t[0] * s + n[0] * d, o[1] + t[1] * s + n[1] * d, z)
        self.Q.plan([P(a, z0), P(b, z0), P(b, z1), P(a, z1)], c, (*n, 0), k, ks=ks)

    def boite_mur(self, o, t, n, a, z0, b, z1, d0, d1, c, faces='fgdhb', k=1.0):
        """Une boîte accrochée à un mur, de `d0` à `d1` en avant : f face, g et d joues, h dessus, b dessous."""
        P = lambda s, d, z: (o[0] + t[0] * s + n[0] * d, o[1] + t[1] * s + n[1] * d, z); Q = self.Q
        if 'f' in faces: Q.plan([P(a, d1, z0), P(b, d1, z0), P(b, d1, z1), P(a, d1, z1)], c, (*n, 0), k)
        if 'g' in faces: Q.plan([P(a, d0, z0), P(a, d1, z0), P(a, d1, z1), P(a, d0, z1)], c, (-t[0], -t[1], 0), k)
        if 'd' in faces: Q.plan([P(b, d0, z0), P(b, d1, z0), P(b, d1, z1), P(b, d0, z1)], c, (t[0], t[1], 0), k)
        if 'h' in faces: Q.plan([P(a, d0, z1), P(b, d0, z1), P(b, d1, z1), P(a, d1, z1)], c, (0, 0, 1), k)
        if 'b' in faces: Q.plan([P(a, d0, z0), P(b, d0, z0), P(b, d1, z0), P(a, d1, z0)], c, (0, 0, -1), 0.6 * k)

    def panneau(self, o, t, n, a, b, z0, z1, baies, c=PIERRE, prof=0.5, fond=VITRE, seg=4, d=0.0, arc=PALE, bas=0.85):
        """Un mur percé pour de vrai, de `a` à `b` : `baies` = [(centre, demi-largeur, bas, naissance, flèche)], tableaux et cintres rentrés de
        `prof`, au fond un plan `fond` (rien si None)."""
        Q = self.Q; P = lambda s, z, e=0.0: (o[0] + t[0] * s + n[0] * (d - e), o[1] + t[1] * s + n[1] * (d - e), z); N = (*n, 0); s0 = a
        for m, l, zb, zn, fl in sorted(baies):
            if m - l > s0 + 1e-6: self.pan(o, t, n, s0, z0, m - l, z1, c, d, bas)
            s0 = m + l
            if zb > z0 + 1e-6:
                self.face(o, t, n, m - l, z0, m + l, zb, c, d); Q.plan([P(m - l, zb), P(m + l, zb), P(m + l, zb, prof), P(m - l, zb, prof)], PALE, (0, 0, 1))
            A = [(m - l * math.cos(math.pi * j / seg), zn + fl * math.sin(math.pi * j / seg)) for j in range(seg + 1)] if fl else [(m - l, zn), (m + l, zn)]
            for (u, zu), (v, zv) in zip(A, A[1:]):
                Q.plan([P(u, zu), P(v, zv), P(v, z1), P(u, z1)], arc, N)
                Q.plan([P(u, zu), P(v, zv), P(v, zv, prof), P(u, zu, prof)], SALE, (t[0] * (m - (u + v) / 2), t[1] * (m - (u + v) / 2), -l), 0.62)
            for s, e in ((m - l, 1), (m + l, -1)): Q.plan([P(s, zb), P(s, zb, prof), P(s, zn, prof), P(s, zn)], SALE, (t[0] * e, t[1] * e, 0), ks=[0.8, 0.62, 0.62, 0.8])
            if fond: Q.plan([P(m - l, zb, prof), P(m + l, zb, prof)] + [P(u, z, prof) for u, z in reversed(A)], fond, N, ks=[1.15, 1.15] + [0.75] * len(A))
        if b > s0 + 1e-6: self.pan(o, t, n, s0, z0, b, z1, c, d, bas)

    def travees(self, o, t, n, L, etages, pas, saute=()):
        """Fenêtres d'un mur de longueur `L`, posées dessus : `etages` = [(bas, haut, demi-largeur)]. Leurs encadrements : étape 2."""
        k = max(1, int(L / pas)); m = (L - k * pas) / 2
        for i in range(k):
            s = m + (i + 0.5) * pas
            if any(a < s < b for a, b in saute): continue
            for z0, z1, l in etages:
                self.face(o, t, n, s - l - 0.18, z0 - 0.2, s + l + 0.18, z1 + 0.25, PALE, 0.03); self.face(o, t, n, s - l, z0, s + l, z1, VITRE, 0.06, ks=[1.2, 1.2, 0.8, 0.8])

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

    def rond(self, x, y, r0, r1, z0, z1, n, c, k=1.0, ks=None):
        """Un tronc de cône lissé (normales du cercle) : fûts, tambour, plomb du Dôme."""
        s = (r0 - r1) / (z1 - z0); q = math.hypot(1, s); W = [2 * math.pi * i / n for i in range(n + 1)]
        N = [(math.cos(w) / q, math.sin(w) / q, s / q) for w in W]
        for i in range(n):
            (a, b), (e, f) = (N[i][0] * q, N[i][1] * q), (N[i + 1][0] * q, N[i + 1][1] * q); m = (W[i] + W[i + 1]) / 2
            pts = [(x + r0 * a, y + r0 * b, z0), (x + r0 * e, y + r0 * f, z0), (x + r1 * e, y + r1 * f, z1), (x + r1 * a, y + r1 * b, z1)]
            self.Q.plan(pts, c, (math.cos(m), math.sin(m), s), k, [N[i], N[i + 1], N[i + 1], N[i]], ks)

    def colonne(self, x, y, z0, z1, r, n=9, c=PALE, base=True):
        """Une colonne : plinthe, fût galbé, chapiteau évasé et son tailloir."""
        Q = self.Q; h = r * 1.9
        if base: Q.bloc(x - 1.35 * r, y - 1.35 * r, x + 1.35 * r, y + 1.35 * r, z0, z0 + 0.6 * r, c, 'hsnoe'); self.rond(x, y, 1.2 * r, r, z0 + 0.6 * r, z0 + 1.1 * r, n, c)
        self.rond(x, y, r, 0.86 * r, z0 + (1.1 * r if base else 0), z1 - h, n, c, ks=[0.92, 0.92, 1.0, 1.0]); self.rond(x, y, 0.88 * r, 1.3 * r, z1 - h, z1 - 0.3 * r, 6, c, 0.94)
        Q.bloc(x - 1.35 * r, y - 1.35 * r, x + 1.35 * r, y + 1.35 * r, z1 - 0.3 * r, z1, c, 'snoe')

    def pilastre(self, o, t, n, s, l, z0, z1, d=0.0, e=0.3):
        self.boite_mur(o, t, n, s - l, z0, s + l, z1 - 1.0, d, d + e, PALE, 'fgd'); self.boite_mur(o, t, n, s - l * 1.2, z1 - 1.0, s + l * 1.2, z1, d, d + e * 1.6, PALE, 'fgdb')

    def entablement(self, o, t, n, a, b, z0, z1, d=0.0, saillie=0.9, bouts='gd', modillons=0.0):
        """Architrave, frise en retrait, corniche en saillie sur ses modillons (tous les `modillons` m, 0 : aucun)."""
        h = z1 - z0; zf, zc = z0 + 0.32 * h, z0 + 0.68 * h
        self.boite_mur(o, t, n, a, z0, b, zf, d - 0.6, d + 0.12, PALE, 'fb' + bouts); self.boite_mur(o, t, n, a, zf, b, zc, d - 0.6, d, PIERRE, 'f' + bouts)
        self.boite_mur(o, t, n, a - 0.2, zc, b + 0.2, z1 - 0.13 * h, d - 0.6, d + 0.55 * saillie, PALE, 'fb' + bouts, 0.93)
        self.boite_mur(o, t, n, a - 0.4, z1 - 0.13 * h, b + 0.4, z1, d - 1.2, d + saillie, PALE, 'fbh' + bouts)
        if modillons:
            for i in range(round((b - a) / modillons)): s = a + (i + 0.5) * (b - a) / round((b - a) / modillons); self.boite_mur(o, t, n, s - 0.27, zc - 0.02 * h, s + 0.27, z1 - 0.13 * h, d, d + 0.88 * saillie, PALE, 'fgd')

    def balustrade(self, o, t, n, a, b, z, h=1.1, d=0.0, pas=0.55, e=0.3):
        """Socle, balustres plats et main courante."""
        k = max(1, round((b - a) / pas)); w = (b - a) / k
        self.boite_mur(o, t, n, a, z, b, z + 0.2 * h, d - e, d, PALE, 'fh'); self.boite_mur(o, t, n, a, z + 0.82 * h, b, z + h, d - e, d + 0.05, PALE, 'fhb')
        for i in range(k): self.face(o, t, n, a + (i + 0.24) * w, z + 0.2 * h, a + (i + 0.76) * w, z + 0.82 * h, PALE, d - e / 2)

    def fronton(self, o, t, n, a, b, z0, z1, d=0.0, saillie=0.6, tympan=PIERRE):
        """Tympan en retrait, deux rampants en saillie et leur dessus de plomb jusqu'au mur."""
        P = lambda s, z, e: (o[0] + t[0] * s + n[0] * e, o[1] + t[1] * s + n[1] * e, z); m = (a + b) / 2; Q = self.Q; h = 0.5
        Q.plan([P(a, z0, d), P(b, z0, d), P(m, z1, d)], tympan, (*n, 0), 0.92)
        for u in (a - 0.5, b + 0.5):
            Q.plan([P(u, z0, d + saillie), P(m, z1, d + saillie), P(m, z1 + h, d + saillie), P(u, z0 + h, d + saillie)], PALE, (*n, 0))
            Q.plan([P(u, z0, d), P(m, z1, d), P(m, z1, d + saillie), P(u, z0, d + saillie)], SALE, (0, 0, -1), 0.7)
            Q.plan([P(u, z0 + h, d + saillie), P(m, z1 + h, d + saillie), P(m, z1 + h, d - 2.5), P(u, z0 + h, d - 2.5)], PLOMB, (0, 0, 1))

    def canon(self, x, y, dx, dy):
        """Un canon sur son affût, la bouche vers (dx, dy)."""
        Q = self.Q; lx, ly = (1.5, 0.28) if dx else (0.28, 1.5)
        Q.bloc(x - lx * 0.55, y - ly * 0.55, x + lx * 0.55, y + ly * 0.55, 0, 0.55, BOIS, 'hsnoe')
        Q.bloc(x - lx + 0.5 * dx, y - ly + 0.5 * dy, x + lx + 0.5 * dx, y + ly + 0.5 * dy, 0.6, 1.05, BRONZE, 'hsnoe')

    def souche(self, x, y, z, lx=1.6, ly=0.8, h=3.0):
        self.Q.bloc(x - lx / 2, y - ly / 2, x + lx / 2, y + ly / 2, z, z + h, BRIQUE, 'snoe'); self.Q.bloc(x - lx / 2 - 0.15, y - ly / 2 - 0.15, x + lx / 2 + 0.15, y + ly / 2 + 0.15, z + h, z + h + 0.35, PALE, 'hsnoe')

    def bordurer(self, P, l=0.32, h=0.1):
        """La bordure de pierre d'une pelouse : elle cache le bord flou de la feuille de sol."""
        n = len(P); aire = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])); s = 1 if aire > 0 else -1; coins = []
        for i in range(n):
            a, b, c = P[i - 1], P[i], P[(i + 1) % n]; u = [(b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b)]; v = [(c[0] - b[0]) / math.dist(b, c), (c[1] - b[1]) / math.dist(b, c)]
            nx, ny = -(u[1] + v[1]) * s, (u[0] + v[0]) * s; q = max(0.35, (nx * nx + ny * ny) / 2); coins.append((b[0] + nx * l / q, b[1] + ny * l / q))
        for i in range(n):
            a, b, c, e = P[i - 1], P[i], coins[i], coins[i - 1]; w = ((b[1] - a[1]) * s, -(b[0] - a[0]) * s, 0)
            self.Q.plan([(*a, h), (*b, h), (*c, h), (*e, h)], PALE, (0, 0, 1), 0.92); self.Q.plan([(*a, 0), (*b, 0), (*b, h), (*a, h)], PALE, w, 0.8)
            self.Q.plan([(*e, 0), (*c, 0), (*c, h), (*e, h)], SALE, (-w[0], -w[1], 0), 0.7)

    # --------------------------------------------------------------- les édifices
    def fosse(self):
        """Le fossé creusé (escarpe, contrescarpe, fond d'herbe), son parapet, ses canons, la grille et les deux pavillons d'entrée."""
        Q = self.Q
        for P in (FOSSE, miroir(FOSSE)):
            s = 1 if P is FOSSE else -1
            for a, b in zip(P, P[1:] + P[:1]):
                if a[1] == b[1] == 150.0: continue
                L = math.dist(a, b); t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); self.pan(a, t, (-t[1] * s, t[0] * s), 0, FOND_FOSSE, L, 0.0, QUAI, bas=0.55, haut=0.95, pas=12)
            for t in oreilles(P): Q.plan([(*P[i], FOND_FOSSE) for i in t], HERBE_FOSSE, (0, 0, 1), 0.8)
            for a, b in zip(P[:4], P[1:5]):
                L = math.dist(a, b); t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); self.boite_mur(a, t, (t[1] * s, -t[0] * s), 0, 0, L, 0.5, 0, 0.5, PALE, 'fh'); self.face(a, t, (-t[1] * s, t[0] * s), 0, 0, L, 0.5, PALE, 0.0)
        for x0, y0, x1, y1 in ((-41, 26, -11.8, 27), (11.8, 26, 41, 27), (-102, 40, -41, 41), (41, 40, 102, 41), (-102, 41, -101, 150), (101, 41, 102, 150), (-41, 27, -39.6, 41), (39.6, 27, 41, 41)):
            Q.bloc(x0, y0, x1, y1, 0, 0.95, QUAI, 'snoe', 0.95); Q.bloc(x0 - 0.12, y0 - 0.12, x1 + 0.12, y1 + 0.12, 0.95, 1.2, PALE, 'hsnoe'); self.murs_dessines.append((x0, y0, x1, y1))
        # les parapets du pont sur le fossé, de la porte aux pavillons
        for x0, x1 in ((-6.6, -6.0), (6.0, 6.6)): Q.bloc(x0, 8.0, x1, 25.0, 0, 1.2, QUAI, 'hsnoe'); self.murs_dessines.append((x0, 8.0, x1, 25.0))
        for x, y in [(s * x, 28.0) for s in (-1, 1) for x in range(16, 40, 6)] + [(s * x, 42.0) for s in (-1, 1) for x in range(46, 100, 18)]:
            self.canon(x, y, 0, -1); self.solide(x, y - 0.3, 0.5, 1.5, 'zone-canon', 1.1)
        for x in (-9.0, 9.0):
            self.masse(x - 2.8, 25.0, x + 2.8, 29.5, 5.2, 2.6)
            self.solide(x, 27.25, 2.8, 2.25, 'zone-pavillon', 5.0)
            for a in (-2.35, 2.35): self.boite_mur((x, 25.0), (1, 0), (0, -1), a - 0.35, 0, a + 0.35, 4.7, 0, 0.12, PALE, 'fgd')
            self.face((x - 2.8, 25.0), (1, 0), (0, -1), 1.9, 0, 3.7, 3.0, OMBRE, k=0.6)
        # grille : deux vantaux ouverts contre les côtés du passage
        for x in (-5.9, 5.9):
            self.solide(x, 29.35, 0.12, 2.35, 'zone-grille', 4.2)
            for i in range(9): Q.bloc(x - 0.05, 27.0 + i * 0.57, x + 0.05, 27.06 + i * 0.57, 0, 4.2, ARDOISE, 'snoe', 0.6)
            for z in (0.5, 3.6): Q.bloc(x - 0.07, 27.0, x + 0.07, 31.7, z, z + 0.12, ARDOISE, 'hsnoe', 0.6)
        for P in PELOUSES[:3]: self.bordurer(P); self.bordurer(miroir(P))

    def facade_nord(self):
        Q = self.Q; etages = [(1.6, 4.4, 0.85), (6.4, 9.2, 0.75), (11.4, 14.0, 0.75)]; T, N = (1, 0), (0, -1)
        for s in (-1, 1):
            a, b = sorted((s * PAVILLON, s * 83.0)); o = (a, NORD); self.masse(a, NORD, b, FOND, EGOUT, 6.5, faces='s'); u, v = sorted((s * 39.0, s * 83.0)); self.pan((v, FOND), (-1, 0), (0, 1), 0, 0, v - u, EGOUT, PIERRE)
            self.travees(o, T, N, b - a, etages, 4.6); self.lucarnes(o, T, N, b - a, EGOUT, 4.6)
            for z0, z1, d in ((0.0, 0.9, 0.18), (5.3, 5.7, 0.14), (10.2, 10.6, 0.14)): self.boite_mur(o, T, N, 0, z0, b - a, z1, 0, d, PALE, 'fh')
            for i in range(5): self.souche(s * (18 + 14.5 * i), 160.0, EGOUT + 5.6)
            a, b = sorted((s * 98.2, s * 101.0)); Q.bloc(a, NORD - 0.4, b, NORD + 0.1, 0, 1.2, QUAI, 'hsnoe'); self.murs_dessines.append((a, NORD - 0.4, b, NORD + 0.1))
            # pavillon d'angle, ses chaînes et son fronton
            a, b = sorted((s * 83.0, s * 98.2)); o = (a, NORD - 1.4); self.masse(a, NORD - 1.4, b, FOND, EGOUT + 2.0, 8.0, PALE)
            self.travees(o, T, N, b - a, [(1.6, 4.4, 0.85), (6.4, 9.2, 0.75), (11.4, 14.6, 0.75)], 4.6); self.fronton(o, T, N, 2.2, b - a - 2.2, EGOUT + 2.0, EGOUT + 5.2)
            for u in (0.6, b - a - 0.6): self.boite_mur(o, T, N, u - 0.6, 0, u + 0.6, EGOUT + 1.5, 0, 0.15, PALE, 'fgd')
            self.solide((a + b) / 2, NORD - 0.7, (b - a) / 2, 0.7, 'zone-pavillon', 8.0)
        # pavillon central (photo de la fiche du musée) : deux piles, un grand arc en plein cintre au-dessus du faîte des ailes, tympan en retrait
        y, yt, R, r, zc = NORD - 1.6, NORD - 0.2, 9.9, 7.4, 16.2; o = (0, y); g = PAVILLON
        for s in (-1, 1):
            a, b = sorted((s * r, s * g)); self.pan(o, T, N, a, 0, b, zc - 0.9, PIERRE); self.boite_mur(o, T, N, a - 0.15, 0, b + 0.15, 1.5, 0, 0.3, PALE, 'fgdh')
            self.pilastre(o, T, N, s * (r + g) / 2, 0.85, 1.5, zc - 1.0, 0, 0.35); self.boite_mur(o, T, N, a - 0.3, zc - 1.0, b + 0.3, zc, -1.4, 0.7, PALE)
            Q.plan([(s * r, y, 0), (s * r, yt, 0), (s * r, yt, zc - 1), (s * r, y, zc - 1)], SALE, (-s, 0, 0), 0.8); self.boite_mur((s * g, y), (0, 1), (s, 0), 0, 0, NORD - y, zc, -0.5, 0, PIERRE, 'f')
            self.solide(s * (g + r) / 2, NORD - 1.0, (g - r) / 2 + 0.1, 1.0, 'zone-colonne', 8.0); self.murs_dessines.append((a, y, b, FOND))
            self.O.boite(min(s * 3.4, s * 10.0), NORD, max(s * 3.4, s * 10.0), FOND - 0.3, 0, 22.0)
            self.ombres_poly.append(([(a, y), (b, y), (b, FOND), (a, FOND)], 22.0))
        W = [math.pi * i / 16 for i in range(17)]; A = lambda q, w, e: (q * math.cos(w), e, zc + q * math.sin(w))
        for u, v in zip(W, W[1:]):
            m = (math.cos((u + v) / 2), 0, math.sin((u + v) / 2)); Nn = [(math.cos(w), 0, math.sin(w)) for w in (u, v, v, u)]
            Q.plan([A(r, u, y), A(R, u, y), A(R, v, y), A(r, v, y)], PALE, (0, -1, 0))
            Q.plan([A(R - 0.7, u, y - 0.45), A(R + 0.25, u, y - 0.45), A(R + 0.25, v, y - 0.45), A(R - 0.7, v, y - 0.45)], PALE, (0, -1, 0))
            Q.plan([A(R - 0.7, u, y - 0.45), A(R - 0.7, u, y), A(R - 0.7, v, y), A(R - 0.7, v, y - 0.45)], SALE, (-m[0], 0, -m[2]), 0.7)
            Q.plan([A(r, u, y), A(r, u, yt), A(r, v, yt), A(r, v, y)], SALE, (-m[0], 0, -m[2]), 0.72)
            Q.plan([A(R + 0.25, u, y - 0.45), A(R + 0.25, u, 166.0), A(R + 0.25, v, 166.0), A(R + 0.25, v, y - 0.45)], PLOMB, m, 1.0, Nn)
            Q.plan([(0, yt, zc), A(r, u, yt), A(r, v, yt)], PIERRE, (0, -1, 0), ks=[1.0, 0.8, 0.8]); Q.plan([(0, 166.0, zc), A(R + 0.25, u, 166.0), A(R + 0.25, v, 166.0)], ARDOISE, (0, 1, 0))
        self.panneau((0, yt), T, N, -r, r, 0, zc, [(0, PORCHE, 0, 4.8, PORCHE), (-5.4, 0.9, 1.6, 5.0, 0.9), (5.4, 0.9, 1.6, 5.0, 0.9)], PIERRE, 0.0, None, 8)
        for x in (-5.4, 5.4):
            self.panneau((x, yt), T, N, -0.9, 0.9, 1.6, 6.0, [(0, 0.9, 1.6, 5.0, 0.9)], PIERRE, 0.8, SALE, 6, 0.0); Q.prisme(x, yt + 0.35, 0.5, 0.2, 1.7, 4.6, 6, PALE)
        for x in (-4.7, 0.0, 4.7): self.face((x, yt), T, N, -1.15, 9.0, 1.15, 13.6, PALE, 0.06); self.face((x, yt), T, N, -0.85, 9.3, 0.85, 13.3, VITRE, 0.1)
        self.boite_mur((0, yt), T, N, -r, 8.25, r, 8.7, 0, 0.3, PALE, 'fhb'); self.boite_mur((0, yt), T, N, -r, 14.6, r, 15.4, 0, 0.45, PALE, 'fhb')
        # le relief équestre du tympan sur son socle, en silhouette pleine (étape 3)
        self.boite_mur((0, yt), T, N, -3.6, 15.4, 3.6, 16.8, 0, 0.6, PALE, 'fgdh')
        for p in ([(-2.4, 18.0), (2.0, 18.0), (2.2, 19.9), (-2.6, 19.9)], [(1.2, 19.9), (2.0, 18.9), (3.4, 21.0), (2.7, 21.7)], [(-0.7, 19.9), (0.7, 19.9), (0.5, 22.3), (-0.4, 22.3)], [(-2.3, 16.8), (-1.7, 16.8), (-1.6, 18.0), (-2.3, 18.0)], [(1.2, 16.8), (1.7, 16.8), (1.9, 18.0), (1.2, 18.0)]):
            Q.plan([(x, yt - 0.4, z) for x, z in p], PALE, N + (0,), 1.05)
        # le passage : joues et berceau, sombres au milieu
        for y0, y1, ka, kb in ((yt, 154.0, 0.8, 0.5), (154.0, 165.0, 0.5, 0.5), (165.0, FOND, 0.5, 0.8)):
            for s in (-1, 1): Q.plan([(s * PORCHE, y0, 0), (s * PORCHE, y1, 0), (s * PORCHE, y1, 4.8), (s * PORCHE, y0, 4.8)], PALE, (-s, 0, 0), ks=[ka * 0.85, kb * 0.85, kb, ka])
            for i in range(8):
                u, v = math.pi * i / 8, math.pi * (i + 1) / 8; q = lambda w, e: (PORCHE * math.cos(w), e, 4.8 + PORCHE * math.sin(w)); m = (u + v) / 2
                Q.plan([q(u, y0), q(u, y1), q(v, y1), q(v, y0)], PALE, (-math.cos(m), 0, -math.sin(m)), 0.9, ks=[ka, kb, kb, ka])
        for s in (-1, 1):
            for y0 in (154.0, 160.0, 165.0): Q.bloc(min(s * 2.98, s * PORCHE), y0, max(s * 2.98, s * PORCHE), y0 + 0.9, 0, 4.8, PALE, 'sn' + ('e' if s < 0 else 'o'), 0.6)
        # les ifs taillés en cône devant la façade (photo de la fiche du musée)
        for x in [s * (18.0 + 10.0 * i) for s in (-1, 1) for i in range(7)]:
            self.rond(x, 143.0, 1.25, 0.1, 0.0, 3.4, 7, IF, ks=[0.7, 0.7, 1.1, 1.1]); self.solide(x, 143.0, 0.9, 0.9, 'zone-if', 3.0)

    def arcades(self, o, t, n, a, b, k, perce=(), vide=(), d=0.0):
        """Deux étages de `k` arcades de `a` à `b`, `d` en avant : piles de 0,8 m, derrière une galerie creuse de 3,2 m, où l'on marche au rez-de-chaussée. `perce` :
        travées ouvertes sur un passage au rez-de-chaussée ; `vide` : travées que le portail remplace."""
        w = (b - a) / k; r = w / 2 - 0.72; Q = self.Q; P = lambda s, e, z: (o[0] + t[0] * s + n[0] * (d - e), o[1] + t[1] * s + n[1] * (d - e), z)
        trous = sorted(vide); pans = [(0, trous[0]), (trous[-1] + 1, k)] if trous else [(0, k)]; milieux = [a + (i + 0.5) * w for i in range(k)]
        for z0, z1, zn, h, seg in ((0.0, 7.0, 4.15, 6.75, 6), (7.6, 13.4, 10.4, 13.2, 5)):
            for i, j in pans:
                u, v = a + i * w, a + j * w; self.panneau(o, t, n, u, v, z0, z1, [(m, r, z0, zn, r) for m in milieux[i:j]], PIERRE, 0.8, None, seg, d)
                for q in range(i, j + 1): self.boite_mur(o, t, n, max(u, a + q * w - w / 2 + r), zn - 0.3, min(v, a + q * w + w / 2 - r), zn, d, d + 0.12, PALE, 'f')
                if z0: self.boite_mur(o, t, n, u, z0 + 0.86, v, z0 + 1.05, d - 0.4, d - 0.1, PALE, 'fh')
                for p in range(i, j):
                    if z0:
                        for q in range(4): l = r / 2; s = milieux[p] - r + (q + 0.5) * l; self.face(o, t, n, s - 0.2 * l, z0, s + 0.2 * l, z0 + 0.86, PALE, d - 0.25)
                    # une porte par travée en bas, une sur deux à l'étage
                    if (p % 2 if z0 else p in perce): continue
                    l, m = (0.95 if z0 else 1.15), milieux[p]; Q.plan([P(m - l, 3.96, z0 + 0.1), P(m + l, 3.96, z0 + 0.1), P(m + l, 3.96, z0 + 3.9), P(m - l, 3.96, z0 + 3.9)], BOIS, (*n, 0), 0.5)
                libres = [p for p in range(i, j) if z0 or p not in perce]
                if not libres: continue
                f, g = a + libres[0] * w, a + (libres[-1] + 1) * w; c = max(1, round((g - f) / 14))
                for q in range(c):
                    u, v = f + (g - f) * q / c, f + (g - f) * (q + 1) / c
                    Q.plan([P(u, 4.0, z0), P(v, 4.0, z0), P(v, 4.0, h), P(u, 4.0, h)], OCRE, (*n, 0), ks=[0.66, 0.66, 0.42, 0.42]); Q.plan([P(u, 0.8, h), P(v, 0.8, h), P(v, 4.0, h), P(u, 4.0, h)], PALE, (0, 0, -1), 0.7)
        self.boite_mur(o, t, n, a, 7.0, b, 7.6, d - 0.8, d + 0.25, PALE, 'fhb'); self.entablement(o, t, n, a, b, 13.4, 14.6, d, 0.65, '')

    def cour_honneur(self):
        """Quatre côtés à deux étages d'arcades, avant-corps à fronton au milieu des longs côtés, comble d'ardoise et lucarnes, pavillons d'angle ;
        les passages vers les corridors sont aux angles sud."""
        a, b, L, Q = FOND, SUD, SUD - FOND, self.Q; w = L / 19
        for o, t, n, sens in (((-COUR, a), (0, 1), (1, 0), 1), ((COUR, b), (0, -1), (-1, 0), -1)):
            perce = {17, 18} if sens > 0 else {0, 1}
            self.arcades(o, t, n, 0, 8 * w, 8, {i for i in perce if i < 8}); self.arcades(o, t, n, 11 * w, L, 8, {i - 11 for i in perce if i > 10}); self.arcades(o, t, n, 8 * w, 11 * w, 3, d=1.2)
            for s, e in ((8 * w, 'g'), (11 * w, 'd')): self.boite_mur(o, t, n, s, 0, s, 14.6, 0, 1.2, PIERRE, e)
            # la joue du fond : la galerie de l'avant-corps est moins profonde que ses voisines, le ciel passait entre les deux murs
            for s, v in ((8 * w, -1), (11 * w, 1)):
                e = lambda d, z: (o[0] + t[0] * s - n[0] * d, o[1] + t[1] * s - n[1] * d, z)
                for z in (0.0, 7.6): Q.plan([e(2.8, z), e(4.0, z), e(4.0, z + 6.75), e(2.8, z + 6.75)], OCRE, (t[0] * v, t[1] * v, 0), ks=[0.66, 0.66, 0.42, 0.42])
            for s in (8 * w + 0.36, 9 * w, 10 * w, 11 * w - 0.36):
                for z0, z1 in ((0.0, 7.0), (7.6, 13.4)): self.pilastre(o, t, n, s, 0.36, z0, z1, 1.2, 0.18)
            self.fronton(o, t, n, 8 * w, 11 * w, 14.6, 18.6, 1.2); self.oculus(o, t, n, 9.5 * w, 16.1, 0.8, 1.24, VITRE)
            # les galeries se marchent : une pile, un solide ; derrière l'avant-corps le mur du fond avance avec lui
            for q in (*range(8), *range(12, 20)): self.solide(-n[0] * (COUR + 0.4), a + min(q * w, L - 0.36), 0.4, 0.36 if q == 19 else 0.72, 'zone-colonne', 7.0)
            for q, v in ((8, -0.36), (11, 0.36)): self.solide(-n[0] * (COUR + 0.4), a + q * w + v, 0.4, 0.36, 'zone-colonne', 7.0); self.solide(-n[0] * (COUR - 0.8), a + q * w - v, 0.4, 0.36, 'zone-colonne', 7.0)
            for q in (9, 10): self.solide(-n[0] * (COUR - 0.8), a + q * w, 0.4, 0.72, 'zone-colonne', 7.0)
            self.solide(-n[0] * 35.6, (a + b) / 2, 1.0, 1.5 * w, 'zone-pavillon', 7.0)
            for u, v in ((0, 8 * w), (11 * w, L)): self.lucarnes((o[0] + t[0] * u, o[1] + t[1] * u), t, n, v - u, 14.6, w, ((0, 7),) if (u == 0) == (sens > 0) else ((v - u - 7, v - u),))
        self.arcades((COUR, a), (-1, 0), (0, 1), 0, 2 * COUR, 13, vide={5, 6, 7}); self.arcades((-COUR, b), (1, 0), (0, -1), 0, 2 * COUR, 13, vide={5, 6, 7})
        for o, t, n in (((COUR, a), (-1, 0), (0, 1)), ((-COUR, b), (1, 0), (0, -1))): self.lucarnes(o, t, n, 2 * COUR, 14.6, 2 * COUR / 13, ((0, 6), (COUR - 10, COUR + 10), (2 * COUR - 6, 2 * COUR)))
        for o, t, n, l in (((-COUR, a), (0, 1), (1, 0), L), ((COUR, b), (0, -1), (-1, 0), L), ((COUR, a), (-1, 0), (0, 1), 2 * COUR), ((-COUR, b), (1, 0), (0, -1), 2 * COUR)):
            e = lambda s, d, z: (o[0] + t[0] * s - n[0] * d, o[1] + t[1] * s - n[1] * d, z)
            for i in range(8): Q.plan([e(l * i / 8, 0.1, 14.6), e(l * (i + 1) / 8, 0.1, 14.6), e(l * (i + 1) / 8, 6.2, 21.0), e(l * i / 8, 6.2, 21.0)], ARDOISE, (n[0], n[1], 1), ks=[0.86, 0.86, 1.1, 1.1])
            Q.plan([e(0, 6.2, 21.0), e(l, 6.2, 21.0), e(l, 7.4, 21.0), e(0, 7.4, 21.0)], PLOMB, (0, 0, 1))
            for i in (1, 3, 5, 7) if t[0] == 0 else (2, 6): x, y, _ = e(l * i / 8, 6.6, 0); self.souche(x, y, 20.6, *((0.8, 1.6) if t[0] == 0 else (1.6, 0.8)), 2.2)
        for x in (-COUR, COUR):
            for y, s in ((a, 1), (b, -1)): u, v = sorted((x - math.copysign(0.4, x), x + math.copysign(9.0, x))); p, q = sorted((y + s * 6.6, y - s * 3.0)); Q.bloc(u, p, v, q, 14.0, 15.4, PALE, 'bsnoe'); self.comble(u, p, v, q, 15.4, 9.0, 2.4)
        for s in (-1, 1):
            x0, x1 = sorted((s * COUR, s * 39.0)); self.masse(x0 + 0.9 * (s > 0), 259.6, x1 - 0.9 * (s < 0), 260.8, 7.0, 0, SALE); self.solide(s * 35.85, 260.2, 3.15, 0.6, 'zone-pavillon', 7.0); u, v = sorted((s * (COUR + 0.8), s * 39.0)); Q.plan([(u, 260.8, 6.9), (v, 260.8, 6.9), (v, SUD, 6.9), (u, SUD, 6.9)], OCRE, (0, 0, -1), 0.7)
            x0, x1 = sorted((s * (COUR + 7.0), s * 50.0)); self.masse(x0, FOND, x1, SUD - 9, 14.2, 6.3, faces='oe'[s > 0]); self.O.boite(min(s * 35.8, s * 50.0), FOND, max(s * 35.8, s * 50.0), SUD - 9, 0, 20.0)
            self.O.boite(min(s * 32.2, s * 39.0), FOND, max(s * 32.2, s * 39.0), SUD, 13.6, 18.0); self.murs_dessines.append((min(s * COUR, s * 40), FOND, max(s * COUR, s * 40), 261.0))
            for q in range(6):
                for y in (FOND - 0.4, SUD + 0.4): self.solide(s * (COUR - q * 2 * COUR / 13), y, 0.72, 0.4, 'zone-colonne', 7.0)
            # l'angle des piles, où deux files se rencontrent
            for y, m in ((FOND - 0.8, 's'), (SUD, 'n')): u, v = sorted((s * COUR, s * (COUR + 0.8))); Q.bloc(u, y, v, y + 0.8, 0, 13.4, PIERRE, m + ('e' if s > 0 else 'o'), 0.8)
            # les bouts des galeries nord et sud, contre les portails, et les angles nord
            for y0, y1 in ((FOND - 4.0, FOND), (SUD, SUD + 4.0)):
                self.boite_mur((s * 6.8, y0), (0, 1), (s, 0), 0, 0, 4.0, 13.4, 0, 0, OCRE, 'f', 0.6); self.solide(s * 7.0, (y0 + y1) / 2, 0.34, 2.0, 'zone-pavillon', 7.0)
                u, v = sorted((s * 7.0, s * 36.0)); self.murs_dessines.append((u, y0 - 0.5, v, y0) if y0 < FOND else (u, y1, v, y1 + 0.5))
            for z in (0.0, 7.6):
                Q.plan([(s * 35.8, FOND - 4, z), (s * 35.8, FOND, z), (s * 35.8, FOND, z + 6), (s * 35.8, FOND - 4, z + 6)], OCRE, (-s, 0, 0), ks=[0.6, 0.6, 0.42, 0.42]); Q.plan([(s * COUR, FOND - 4, z), (s * 35.8, FOND - 4, z), (s * 35.8, FOND - 4, z + 6), (s * COUR, FOND - 4, z + 6)], OCRE, (0, 1, 0), ks=[0.6, 0.6, 0.42, 0.42])
            self.ombres_poly.append(([(s * COUR, FOND), (s * 39.0, FOND), (s * 39.0, SUD), (s * COUR, SUD)], 14.6))
        self.O.boite(-39, 155, 39, FOND - 4.2, 0, 20.0); self.O.boite(-39, SUD + 4.2, 39, SUD + 9, 0, 18.0); self.ombres_poly.append(([(-39, SUD), (39, SUD), (39, SUD + 6), (-39, SUD + 6)], 14.6))
        # portail nord de la cour : le passage, deux ordres de pilastres, un fronton
        o, t, n = (COUR, a), (-1, 0), (0, 1); u, v = COUR - 7.34, COUR + 7.34
        self.panneau(o, t, n, u, v, 0, 7.6, [(COUR, PORCHE, 0, 4.15, 2.6)], PALE, 0.6, None, 8, 0.15); self.panneau(o, t, n, u, v, 7.6, 14.2, [(COUR, 2.0, 7.9, 11.0, 2.0), (COUR - 5.0, 0.9, 8.6, 11.6, 0.9), (COUR + 5.0, 0.9, 8.6, 11.6, 0.9)], PALE, 0.7, VITRE, 6, 0.15)
        self.entablement(o, t, n, u, v, 7.0, 7.9, 0.15, 0.5); self.entablement(o, t, n, u, v, 13.4, 14.8, 0.15, 0.8); self.fronton(o, t, n, u, v, 14.8, 18.8, 0.15); self.oculus(o, t, n, COUR, 16.4, 0.85, 0.2, VITRE)
        for s in (0.6, 3.6, 11.08, 14.08):
            for z0, z1 in ((0.0, 7.0), (7.9, 13.4)): self.pilastre(o, t, n, u + s, 0.42, z0, z1, 0.15, 0.25)
        # portail de l'église des Soldats : deux ordres de quatre paires de colonnes, arc à chaque étage, fronton à l'horloge
        o, t, n = (-COUR, b), (1, 0), (0, -1)
        self.panneau(o, t, n, COUR - 7.34, COUR + 7.34, 0, 8.0, [(COUR, 2.1, 0, 4.2, 2.1)], PALE, 1.2, BOIS, 8, 0.2); self.panneau(o, t, n, COUR - 7.34, COUR + 7.34, 8.0, 15.0, [(COUR, 2.1, 8.4, 11.4, 2.1)], PALE, 2.2, OCRE, 8, 0.2)
        for z0, z1 in ((7.0, 8.4), (14.0, 15.6)): self.entablement(o, t, n, COUR - 7.5, COUR + 7.5, z0, z1, 1.3, 0.6)
        self.boite_mur(o, t, n, COUR - 7.6, 0, COUR - 2.3, 0.6, 0, 1.7, PALE, 'fgdh'); self.boite_mur(o, t, n, COUR + 2.3, 0, COUR + 7.6, 0.6, 0, 1.7, PALE, 'fgdh')
        for x in (-6.9, -5.7, -3.9, -2.7, 2.7, 3.9, 5.7, 6.9):
            for z0, z1 in ((0.6, 7.0), (8.4, 14.0)): self.colonne(x, SUD - 0.95, z0, z1, 0.4, 7, base=False)
        self.fronton(o, t, n, COUR - 7.5, COUR + 7.5, 15.6, 20.0, 1.3); self.oculus(o, t, n, COUR, 17.4, 1.25, 1.45, OR); self.oculus(o, t, n, COUR, 17.4, 1.05, 1.5, PALE)
        for s in (-1, 1): self.solide(s * 4.95, SUD - 0.85, 2.65, 0.85, 'zone-portique', 8.0)
        Q.bloc(-0.9, SUD + 0.2, 0.9, SUD + 1.6, 8.4, 9.0, PALE, 'hsoe'); self.rond(0, SUD + 0.9, 0.62, 0.3, 9.0, 11.4, 7, BRONZE); self.rond(0, SUD + 0.9, 0.24, 0.2, 11.4, 11.95, 6, BRONZE)
        for x, y in CANONS_COUR:
            self.canon(x, y, 1, 0); self.solide(x + 0.3, y, 2.0, 0.5, 'zone-canon', 1.1)

    def oculus(self, o, t, n, s, z, r, d, c, seg=12):
        self.Q.plan([(o[0] + t[0] * (s + r * math.cos(2 * math.pi * i / seg)) + n[0] * d, o[1] + t[1] * (s + r * math.cos(2 * math.pi * i / seg)) + n[1] * d, z + r * math.sin(2 * math.pi * i / seg)) for i in range(seg)], c, (*n, 0))

    def eglise_soldats(self):
        """La nef de l'église des Soldats et ses bas-côtés, les corridors de Metz et de Nîmes et les ailes basses autour d'eux."""
        self.masse(-7.5, SUD + 4, 7.5, 345.0, 25.8, 9.5, faces='oe'); self.masse(-14.0, SUD + 6, 14.0, 342.0, 15.0, 0, faces='oe')
        for s in (-1, 1):
            Q = self.Q; Q.plan([(s * 14, SUD + 6, 15.0), (s * 14, 342, 15.0), (s * 7.5, 342, 18.6), (s * 7.5, SUD + 6, 18.6)], ARDOISE, (s, 0, 1))
            self.travees((s * 14.0, SUD + 8), (0, 1), (s, 0), 62.0, [(8.0, 13.0, 1.2)], 7.0); self.travees((s * 7.5, SUD + 8), (0, 1), (s, 0), 62.0, [(19.6, 23.8, 1.1)], 7.0)
            self.rond(s * 12.1, 345.0, 4.7, 4.7, 0, 15.0, 12, PIERRE); self.rond(s * 12.1, 345.0, 5.0, 3.6, 15.0, 17.6, 12, PLOMB); self.rond(s * 12.1, 345.0, 3.6, 0.2, 17.6, 19.0, 12, PLOMB)
            # murs du corridor : 32,3 et 37,7 m de l'axe
            for a, b, y0 in ((31.0, 32.4, SUD), (37.6, 39.0, SUD - 9)):
                x0, x1 = sorted((s * a, s * b)); f = 'e' if (s > 0) == (a < 34) else 'o'; self.masse(x0, y0, x1, 338.4, 7.0, 0, PIERRE, faces=('oe' if a < 34 else f) + 'sn')
                o, n = (s * (32.4 if a < 34 else 37.6), y0), (s if a < 34 else -s, 0); self.travees(o, (0, 1), n, 338.4 - y0, [(1.0, 4.6, 1.1)], 5.0); self.boite_mur(o, (0, 1), n, 0, 5.3, 338.4 - y0, 5.6, 0, 0.12, PALE, 'fhb')
            for x0, y0, x1, y1 in ((39.0, 278.0, 134.0, 292.0), (39.0, 390.0, 134.0, 404.0), (52.0, 292.0, 66.0, 390.0), (50.0, 262.0, 99.0, 278.0), (85.0, FOND, 99.0, 262.0)):
                a, b = sorted((s * x0, s * x1)); self.masse(a, y0, b, y1, 15.0, 5.0, mur=False)
            # les fenêtres des ailes basses qui regardent le Dôme (encadrements : étape 2)
            for o, n, L in (((s * 52.0, 292.0), (-s, 0), 98.0), ((s * 39.0, 404.0), (0, 1), 50.0), ((s * 39.0, 390.0), (-s, 0), 14.0)): self.travees(o, (0, 1) if n[0] else (s, 0), n, L, [(1.4, 4.8, 0.9), (7.4, 10.6, 0.85)], 6.4)
            a, b = sorted((s * 8.0, s * 31.0)); self.masse(a, SUD + 5, b, 276.0, 14.2, 4.0, mur=False, faces='n')

    def dome(self):
        """Le Dôme : bloc carré de 28 m à deux ordres superposés, portique sud en trois plans, tambour de douze travées et huit contreforts à colonnes
        jumelées, attique, coupole de plomb à douze côtes dorées, lanterne et flèche à 101 m."""
        Q = self.Q; cy = DOME; X, NU, CENTRE = 27.4, 407.6, 410.2; T, N = (-1, 0), (0, 1)
        self.O.boite(-X + 0.3, 345.7, X - 0.3, NU - 0.3, 0, 28.0); self.O.boite(-13.2, NU - 1, 13.2, CENTRE - 1.8, 0, 31.0); self.O.boite(-11, cy - 11, 11, cy + 11, 28, 57); self.O.boite(-7, cy - 7, 7, cy + 7, 57, 70)
        self.murs_dessines += [(-X, 345.4, X, NU + 0.4), (-21.6, NU, 21.6, 410.4)]; self.ombres_poly.append(([(-X, 345.4), (X, 345.4), (X, NU), (-X, NU)], 29.5))
        R = 14.0; self.ombres_poly.append(([(R * math.cos(math.pi * i / 6), cy + R * math.sin(math.pi * i / 6)) for i in range(12)], 62.0))
        bande = lambda o, t, n, a, b, m=0.0, bouts='gd': (self.entablement(o, t, n, a, b, 13.1, 15.4, 0.0, 0.95, bouts, m), self.entablement(o, t, n, a, b, 26.2, 28.4, 0.0, 0.95, bouts, m))
        # flancs est et ouest : cinq travées par étage, avant-corps à fronton
        for s in (-1, 1):
            o, t, n = (s * X, 345.4), (0, 1), (s, 0); L = NU - 345.4; bas = [(u, 1.5, 4.2, 9.4, 0.9) for u in (7.5, 19.0, 54.0)]; haut = [(u, 1.5, 17.6, 22.6, 0.9) for u in (7.5, 19.0, 54.0)]
            self.panneau(o, t, n, 0, 28.6, 0, 13.1, bas[:2]); self.panneau(o, t, n, 45.1, L, 0, 13.1, bas[2:]); self.panneau(o, t, n, 0, 28.6, 15.4, 26.2, haut[:2]); self.panneau(o, t, n, 45.1, L, 15.4, 26.2, haut[2:])
            o2 = (s * (X + 0.9), 345.4); self.panneau(o2, t, n, 28.6, 45.1, 0, 13.1, [(36.85, 1.8, 2.3, 9.0, 1.8)]); self.panneau(o2, t, n, 28.6, 45.1, 15.4, 26.2, [(36.85, 1.8, 17.6, 22.2, 1.8)])
            for u, e in ((28.6, 'g'), (45.1, 'd')): self.boite_mur(o, t, n, u, 0, u, 28.0, 0, 0.9, PIERRE, e)
            bande(o, t, n, 0, 28.6, 0, 'g'); bande(o, t, n, 45.1, L, 0, 'd'); bande(o2, t, n, 28.6, 45.1); self.fronton(o2, t, n, 28.6, 45.1, 28.4, 32.6)
            for u in (1.0, 13.2, 25.0, 48.0, 60.6): self.pilastre(o, t, n, u, 0.75, 1.4, 13.1); self.pilastre(o, t, n, u, 0.65, 16.6, 26.2)
            for u in (30.2, 43.5): self.pilastre(o2, t, n, u, 0.75, 1.4, 13.1); self.pilastre(o2, t, n, u, 0.65, 16.6, 26.2)
            self.boite_mur(o, t, n, 0, 0, L, 1.4, 0, 0.35, PALE, 'fh'); self.boite_mur(o2, t, n, 28.6, 0, 45.1, 1.4, 0, 0.35, PALE, 'fhgd')
            for a, b in ((0.8, 27.0), (46.5, L - 0.8)): self.balustrade(o, t, n, a, b, 28.4, 1.4, -0.1, 1.1)
            self.solide(s * (X + 0.65), 345.4 + 36.85, 0.65, 8.5, 'zone-pavillon', 8.0)
        self.pan((-X, 345.4), (1, 0), (0, -1), 0, 0, 2 * X, 28.4, PIERRE)
        # façade sud, ailes : une fenêtre par étage, colonnes au rez-de-chaussée, pilastres au-dessus, balustrade
        for s in (-1, 1):
            o, t = (0, NU), (s, 0); f = [(17.4, 1.65, 4.0, 10.2, 0.7)]; g = [(17.4, 1.65, 17.8, 23.6, 0.7)]
            self.panneau(o, t, N, 13.4, X, 0, 13.1, f, prof=0.8, seg=6); self.panneau(o, t, N, 13.4, X, 15.4, 26.2, g, prof=0.8, seg=6)
            self.entablement(o, t, N, 13.4, 21.6, 13.1, 15.4, 1.9, 0.95, 'd', 2.0); self.entablement(o, t, N, 21.6, X, 13.1, 15.4, 0, 0.95, 'd', 2.0); self.entablement(o, t, N, 13.4, X, 26.2, 28.4, 0, 0.95, 'd', 2.0)
            for z, m in ((13.1, -1), (15.4, 1)): Q.plan([(s * 13.4, NU, z), (s * 21.6, NU, z), (s * 21.6, NU + 1.4, z), (s * 13.4, NU + 1.4, z)], SALE, (0, 0, m), 0.65 if m < 0 else 1.0)
            self.boite_mur(o, t, N, 13.4, 0, 21.6, 2.3, 0, 2.3, PALE, 'fdh'); self.boite_mur(o, t, N, 21.6, 0, X, 1.4, 0, 0.35, PALE, 'fdh')
            for u in (14.6, 20.2): self.colonne(s * u, 408.7, 2.3, 13.1, 0.72); self.pilastre(o, t, N, u, 0.68, 2.3, 13.1, 0, 0.2); self.pilastre(o, t, N, u, 0.6, 16.4, 26.2); self.boite_mur(o, t, N, u - 0.85, 15.4, u + 0.85, 16.4, 0, 0.5, PALE, 'fgdh')
            self.boite_mur(o, t, N, 26.0, 0, X, 13.1, 0, 0.12, PALE, 'fg'); self.balustrade(o, t, N, 14.2, X - 0.5, 28.4, 1.4, -0.1, 1.1)
            for u in (14.6, 20.2): self.rond(s * u, 408.9, 0.42, 0.16, 15.4, 17.9, 5, PALE)
            self.solide(s * 17.5, 408.9, 4.1, 1.5, 'zone-portique', 8.0)
        # façade sud, milieu : deux plans de colonnes, niche profonde, porte dorée et grand arc
        o, t = (0, CENTRE), (1, 0)
        for z0, z1, zb, zn in ((0.0, 13.1, 4.2, 8.2), (15.4, 28.4, 18.0, 24.0)):
            for s in (-1, 1):
                u = (s, 0); self.panneau(o, u, N, 7.0, 13.4, z0, z1, [(10.05, 1.0, zb, zn, 1.0)] if z0 == 0 else [(10.05, 1.35, zb, zn, 0)], prof=0.9 if z0 == 0 else 0.25, fond=SALE, seg=6)
                self.boite_mur((0, NU), u, N, 13.4, z0, 13.4, z1, 0, CENTRE - NU, PIERRE, 'd'); self.pan((0, 408.6), u, N, 2.9, z0, 7.0, z1, PIERRE, bas=0.6, haut=0.7)
                Q.plan([(s * 7.0, 408.6, z0), (s * 7.0, CENTRE, z0), (s * 7.0, CENTRE, z1), (s * 7.0, 408.6, z1)], SALE, (-s, 0, 0), 0.7)
                if z0 == 0: self.rond(s * 10.05, CENTRE - 0.4, 0.5, 0.22, 4.3, 7.4, 6, PALE)
        q = (0, 408.6); self.panneau(q, t, N, -2.9, 2.9, 0, 13.1, [(0, 2.1, 2.3, 9.9, 0)], PALE, 0.7, OR, 4, bas=0.7); self.panneau(q, t, N, -2.9, 2.9, 15.4, 28.4, [(0, 2.45, 17.2, 22.9, 2.45)], PALE, 1.4, OCRE, 8)
        for a in (-1.95, 0.1):
            for z0, z1 in ((2.6, 4.4), (4.7, 7.6), (7.9, 9.6)): self.face(q, t, N, a + 0.22, z0, a + 1.63, z1, BRONZE, -0.66, 0.55); self.face(q, t, N, a + 0.5, z0 + 0.25, a + 1.35, z1 - 0.25, OR, -0.62)
        self.face(q, t, N, -2.2, 17.2, 2.2, 22.6, VITRE, -1.32, ks=[1.2, 1.2, 0.8, 0.8]); self.boite_mur(q, t, N, -2.45, 22.6, 2.45, 23.0, -1.4, -1.1, PALE, 'fb')
        for z0, z1, m in ((13.1, 15.4, 1.8), (28.0, 31.0, 1.8)):
            for s in (-1, 1): self.entablement(o, (s, 0), N, 7.35, 13.5, z0, z1, 2.1, 0.95, 'd', m)
            self.entablement(o, t, N, -7.25, 7.25, z0, z1, 4.1, 0.95, 'gd', m); Q.plan([(-7.25, 408.6, z0), (7.25, 408.6, z0), (7.25, 414.3, z0), (-7.25, 414.3, z0)], SALE, (0, 0, -1), 0.6)
            for s in (-1, 1): a, b = sorted((s * 7.25, s * 13.5)); Q.plan([(a, CENTRE, z0), (b, CENTRE, z0), (b, 412.3, z0), (a, 412.3, z0)], SALE, (0, 0, -1), 0.65)
        for s in (-1, 1):
            for x, y in ((3.6, 413.5), (6.3, 413.5), (7.9, 411.6), (12.3, 411.6)): self.colonne(s * x, y, 2.3, 13.1, 0.74, 8); self.colonne(s * x, y, 17.0, 28.0, 0.66, 8, base=False)
            u = (s, 0); self.boite_mur(o, u, N, 2.7, 0, 7.2, 2.3, 0, 4.4, PALE, 'fgdh'); self.boite_mur(o, u, N, 7.2, 0, 13.4, 2.3, 0, 2.4, PALE, 'fdh')
            self.boite_mur(o, u, N, 2.7, 15.4, 7.2, 17.0, 0, 4.2, PALE, 'fgdh'); self.boite_mur(o, u, N, 7.2, 15.4, 13.2, 17.0, 0, 2.2, PALE, 'fdh')
            self.boite_mur((s * 13.5, 402.0), (0, 1), (s, 0), 0, 28.0, 10.0, 31.0, 0, 0, PIERRE, 'f'); self.pan((s * 7.25, CENTRE), (0, 1), (s, 0), 0, 28.0, 4.0, 31.0, PIERRE)
        Q.bloc(-13.5, 402.0, 13.5, 412.3, 31.0, 31.0, PLOMB, 'h'); self.fronton(o, t, N, -7.0, 7.0, 31.0, 34.4, 4.1, 0.85)
        # degrés en demi-hexagone (plan ancien), portique et degrés fermés au joueur
        for i, (l, y1) in enumerate(((9.6, 419.4), (8.3, 418.4), (7.0, 417.4), (5.7, 416.4), (4.4, 415.4))):
            z0, z1 = i * 0.46, (i + 1) * 0.46; P = [(-l - 2.2, 414.0), (-l, y1), (l, y1), (l + 2.2, 414.0)]
            for a, b in zip(P, P[1:]): Q.plan([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], PALE, ((a[0] + b[0]) / 2, 4.0, 0), 0.88)
            Q.plan([(x, y, z1) for x, y in P], PALE, (0, 0, 1))
        Q.bloc(-2.7, CENTRE - 1.8, 2.7, 414.2, 2.28, 2.28, PALE, 'h')
        self.solide(0, 410.3, 13.5, 2.4, 'zone-portique', 8.0); self.solide(0, 413.6, 7.3, 1.2, 'zone-portique', 8.0); self.solide(0, 414.9, 11.6, 0.9, 'zone-portique', 1.4); self.solide(0, 416.4, 10.5, 0.7, 'zone-portique', 1.4); self.solide(0, 418.1, 9.9, 1.1, 'zone-portique', 1.4)
        # terrasse de plomb, six petites coupoles, stylobate
        Q.bloc(-X, 345.4, X, NU, 28.4, 28.4, PLOMB, 'h')
        for x, y in ((-22.2, 372.8), (22.7, 391), (-9.3, 405.0), (22.7, 372.6), (9.9, 405.0), (-22.3, 391.2)): self.rond(x, y, 2.2, 1.9, 28.4, 30.0, 8, PLOMB); self.rond(x, y, 1.9, 0.1, 30.0, 31.6, 8, PLOMB)
        A = lambda r, w: (r * math.cos(w), cy + r * math.sin(w))
        self.rond(0, cy, 16.6, 16.6, 28.4, 33.6, 24, PIERRE); self.rond(0, cy, 17.1, 17.1, 33.6, 34.2, 24, PALE); Q.prisme(0, cy, 17.1, 17.1, 34.2, 34.2, 20, PALE, True)
        # tambour et attique : douze baies cintrées, une paire de colonnes entre deux
        def anneau(r, z0, z1, l, zb, zn, prof, seg):
            c = 2 * r * math.tan(TRAVEE / 2)
            for i in range(12):
                w = TRAVEE * (i + 0.5); m = (math.cos(w), math.sin(w)); t = (-m[1], m[0]); p = (r * m[0] - t[0] * c / 2, cy + r * m[1] - t[1] * c / 2)
                self.panneau(p, t, m, 0, c, z0, z1, [(c / 2, l, zb, zn, l)], PIERRE, prof, VITRE, seg); yield p, t, m, c
        def couronne(r0, z0, z1, c=PALE, r1=None, n=20): self.rond(0, cy, r0, r1 or r0, z0, z1, n, c)
        for p, t, m, c in anneau(13.7, 34.2, 45.6, 1.35, 36.2, 42.4, 0.7, 5): self.boite_mur(p, t, m, c / 2 - 1.7, 35.5, c / 2 + 1.7, 36.2, 0, 0.25, PALE, 'fhgd')
        for i in range(12):
            w = TRAVEE * i; m = (math.cos(w), math.sin(w)); t = (-m[1], m[0]); fort = i % 3 != 0; rc = 15.9 if fort else 14.9; p = (0.0, cy)
            if fort: self.boite_mur(p, t, m, -1.9, 34.2, 1.9, 45.6, 13.5, 15.0, PIERRE, 'fgd')
            for s in (-0.95, 0.95): self.colonne(m[0] * rc + t[0] * s, cy + m[1] * rc + t[1] * s, 34.2, 45.6, 0.62, 7, base=False)
            if fort: self.boite_mur(p, t, m, -2.0, 45.6, 2.0, 47.0, 13.5, 16.7, PALE, 'fgdb'); self.boite_mur(p, t, m, -2.4, 47.0, 2.4, 47.8, 13.5, 17.3, PALE, 'fgdbh')
            # contrefort en volute de l'attique et son pot à feu
            V = [(12.9, 48.0), (16.0, 48.0), (15.6, 49.4), (14.1, 50.6), (13.6, 53.6), (12.9, 54.4)]
            for s in (-0.5, 0.5): Q.plan([(m[0] * r + t[0] * s, cy + m[1] * r + t[1] * s, z) for r, z in V], PIERRE, (t[0] * s, t[1] * s, 0))
            for (r0, z0), (r1, z1) in zip(V[1:], V[2:]): Q.plan([(m[0] * r + t[0] * s, cy + m[1] * r + t[1] * s, z) for r, z, s in ((r0, z0, -0.5), (r0, z0, 0.5), (r1, z1, 0.5), (r1, z1, -0.5))], PALE, (*m, 0.5))
            x, y = A(13.7, w); self.rond(x, y, 0.5, 0.3, 56.0, 57.0, 5, PLOMB); self.rond(x, y, 0.55, 0.08, 57.0, 58.6, 5, PLOMB)
        couronne(15.2, 45.6, 46.4); couronne(14.95, 46.4, 47.0, PIERRE); couronne(15.3, 47.0, 47.4, PALE, 16.1); couronne(16.1, 47.4, 47.8); Q.prisme(0, cy, 16.1, 16.1, 47.8, 47.8, 20, PALE, True)
        couronne(15.0, 47.8, 49.0); Q.prisme(0, cy, 15.15, 15.15, 49.0, 49.2, 20, PALE, True)
        for _ in anneau(13.0, 48.0, 55.0, 0.95, 50.0, 52.6, 0.5, 4): pass
        couronne(13.4, 55.0, 55.4, PALE, 14.2); couronne(14.2, 55.4, 56.0); Q.prisme(0, cy, 14.2, 14.2, 56.0, 56.0, 20, PALE, True)
        # coupole : plomb, bague d'or, côtes doubles, trophées empilés entre deux côtes
        prof = [(13.1, 56.0), (13.0, 58.6), (12.4, 61.6), (11.1, 64.8), (9.0, 67.8), (6.6, 70.0), (4.6, 71.2)]; pente = [math.atan2(b[0] - a[0], b[1] - a[1]) for a, b in zip(prof, prof[1:])]
        for (r0, z0), (r1, z1) in zip(prof, prof[1:]): self.rond(0, cy, r0, r1, z0, z1, 30, PLOMB)
        self.rond(0, cy, 13.3, 13.25, 56.0, 57.0, 30, OR); rayon = lambda z: float(np.interp(z, [q[1] for q in prof], [q[0] for q in prof]))
        for i in range(12):
            w = TRAVEE * i; m = (math.cos(w), math.sin(w))
            for ((r0, z0), (r1, z1)), e in zip(zip(prof, prof[1:]), pente):
                for l0, l1, d, c in ((-1.0, -0.55, 0.14, OR), (-0.55, 0.55, 0.28, PLOMB), (0.55, 1.0, 0.14, OR)):
                    f0, f1 = 0.35 + 0.65 * r0 / 13.1, 0.35 + 0.65 * r1 / 13.1; K = lambda r, l, z: (m[0] * (r + d) - m[1] * l, cy + m[1] * (r + d) + m[0] * l, z)
                    Q.plan([K(r0, l0 * f0, z0), K(r0, l1 * f0, z0), K(r1, l1 * f1, z1), K(r1, l0 * f1, z1)], c, (m[0], m[1], -math.sin(e)), 1.35 if c is PLOMB else 1.0)
            w += TRAVEE / 2; m = (math.cos(w), math.sin(w))
            for z0, z1, l in ((57.6, 61.2, 1.25), (61.5, 64.6, 1.05), (64.9, 67.2, 0.75), (67.5, 69.4, 0.45)):
                K = lambda l, z, d: (m[0] * (rayon(z) + d) - m[1] * l, cy + m[1] * (rayon(z) + d) + m[0] * l, z); zm = z0 + 0.6 * (z1 - z0); P = [K(-0.35 * l, z0, 0.1), K(0.35 * l, z0, 0.1), K(l, zm, 0.1), K(0, z1, 0.1), K(-l, zm, 0.1)]
                for a, b in zip(P, P[1:] + P[:1]): Q.plan([a, b, K(0, zm, 0.55)], OR, (*m, 0.3))
        # lanterne ajourée, flèche et croix
        for a, b in zip([(4.0, 71.2), (4.9, 72.6), (4.9, 74.4), (3.9, 74.5)], [(4.9, 72.6), (4.9, 74.4), (3.9, 74.5), (3.9, 75.2)]): self.rond(0, cy, a[0], b[0], a[1], b[1], 16, OR)
        Q.prisme(0, cy, 3.9, 3.9, 75.2, 75.2, 16, OR, True)
        for i in range(8): x, y = A(3.2, math.pi / 4 * i + math.pi / 8); self.rond(x, y, 0.42, 0.36, 75.2, 81.4, 5, OR)
        for a, b in zip([(3.0, 80.6), (3.7, 81.4), (3.7, 82.6), (2.6, 83.6), (1.7, 85.6), (1.0, 87.2), (0.8, 88.4)], [(3.7, 81.4), (3.7, 82.6), (2.6, 83.6), (1.7, 85.6), (1.0, 87.2), (0.8, 88.4), (0.12, 98.4)]): self.rond(0, cy, a[0], b[0], a[1], b[1], 12, OR)
        for i in range(4): x, y = A(3.4, math.pi / 2 * i + math.pi / 4); self.rond(x, y, 0.35, 0.1, 82.6, 85.2, 5, OR)
        Q.bloc(-0.12, cy - 0.12, 0.12, cy + 0.12, 98.0, 101.0, OR, 'hsnoe'); Q.bloc(-0.8, cy - 0.1, 0.8, cy + 0.1, 99.6, 99.9, OR, 'hsnoe')
        # parterre sud : pelouses bordées, deux ifs
        self.bordurer(PELOUSES[3]); self.bordurer(miroir(PELOUSES[3]))
        for x in (-19.0, 19.0): self.rond(x, 426.0, 1.7, 1.2, 0, 2.0, 9, IF, ks=[0.7, 0.7, 1, 1]); self.rond(x, 426.0, 1.2, 0.1, 2.0, 4.2, 9, IF); self.solide(x, 426.0, 1.3, 1.3, 'zone-if', 3.5)

    def dresser(self):
        for nom, faire in (('nord', (self.fosse, self.facade_nord)), ('cour', (self.cour_honneur,)), ('dome', (self.eglise_soldats, self.dome))):
            self.Q.suivre(nom)
            for f in faire: f()

    def immeubles_pierre(self):
        """Deux passes : la première ne garde que les volumes qui font de l'ombre, la seconde dessine avec tous les autres déjà là."""
        garde = self.ombres_poly, self.murs_dessines; self.ombres_poly, self.murs_dessines, self.solide = [], [], lambda *a, **k: None
        self.dresser(); del self.solide; self.ombres_poly, self.murs_dessines = garde
        self.Q = Aiguille(self.O); self.O.boite = lambda *a, **k: None; self.dresser(); del self.O.boite
        super().immeubles_pierre()

    # --------------------------------------------------------------- sol
    def hors_chaussee(self):
        """Rien au-dessus du fossé ; une fente de 25 cm, hors d'atteinte, le relie au bord du cadre : une dalle sans trou n'a pas de pont à croiser."""
        x, y = np.abs(self.p.X[None, :]), self.p.Y[:, None]; return ~self.p.chaussee & ~au_fosse(x, y) & ~((x > 108.5) & (np.abs(y - 100.125) < 0.2))

    def nappe(self, sol, xs, rangs, eaux):
        """Le sol à plat, ouvert au-dessus du fossé ; coupé par rang (la feuille est repliée)."""
        x0, x1, y0, y1 = self.p.cadre; r = lambda a, b, c, d: [(a, b), (c, b), (c, d), (a, d)]
        coin = [(50.0, 15.5), (x1, 15.5), (x1, 150.0), (109.0, 150.0), (109.0, 33.0), (50.0, 23.4)]
        for P in (r(x0, y0, x1, 15.5), coin, miroir(coin), r(-6.6, 15.5, 6.6, 25.0), r(-11.8, 25.0, 11.8, 26.0), r(-41, 26, 41, 40), r(-102, 40, 102, 150), r(x0, 150.0, x1, y1)):
            for a, b in rangs:
                C = couper_y(couper_y(P, a, 1), b, -1)
                for t in oreilles(C) if len(C) > 2 else []: sol.face([(*C[i], 0) for i in t], (0, 0, 1), uv=[self.Fe.uv(*C[i]) for i in t])

    def peindre_sol(self):
        """Par-dessus le sol commun : gravier de l'avant-cour et du parterre sud, pavés de l'axe, des diagonales et de la cour, dalles au pied des
        façades, pelouses du relevé, usure (surfaces d'OpenStreetMap : sett, compacted, concrete:plates, pebblestone)."""
        super().peindre_sol(); Fe = self.Fe; x, y, ax = Fe.x, Fe.y, np.abs(Fe.x); r = np.random.RandomState(87)
        def poser(m, c, masque): Fe.rgb[m] = c; Fe.masque[m] = masque
        avant = (y > 26) & (y < NORD); sud = (y > 405) | ((ax > 27) & (y > 338)); cour = (ax < COUR + 4.2) & (y > FOND - 0.5) & (y < SUD + 4)
        gravier = (avant | sud); poser(gravier, B.GRAVIER, (0, 0, B.GRAIN_SABLE, 0))
        poser(avant & (y > 144.2), B.SR.DALLE, (0, 0, 0, 0))
        pave = ((ax < 5.6) & (y > 6) & (y < 170)) | (dans(DIAGONALE, ax, y) & (y < 144.2)) | cour | ((ax > 31) & (ax < 39) & (y > 258) & (y < 340)); poser(pave, B.SR.PAVE, (255, 0, 0, 0))
        # dans la cour : un trottoir de dalles le long des arcades, un caniveau à son bord
        poser(cour & ((ax > COUR - 2.4) | (y < FOND + 2.4) | (y > SUD - 2.4)), B.SR.DALLE, (0, 0, 0, 0))
        bord = np.minimum(np.minimum(COUR - 2.4 - ax, y - FOND - 2.4), SUD - 2.4 - y); Fe.rgb[cour & (np.abs(bord - 0.3) < 0.45)] *= 0.8
        herbe = np.zeros(x.shape, bool)
        for P in PELOUSES: herbe |= dans(P, ax, y)
        raies = 1 + 0.05 * np.sign(np.sin(y * math.pi / 1.6)); v = np.asarray(self.st.get('herbe', B.HERBE), float); Fe.rgb[herbe] = (v * raies[..., None])[herbe]; Fe.masque[herbe] = (0, 0, 255, 0)
        # usure : passage clair au milieu des allées, taches larges, pied des murs
        w = np.exp(-(x / 2.2) ** 2) * ((y > 6) & (y < SUD)); Fe.rgb *= 1 + 0.07 * w[..., None]
        t = B.Image.fromarray((r.rand(max(2, int(Fe.LY / 7)), max(2, int(Fe.LX / 7))) * 255).astype(np.uint8)).resize((Fe.W, Fe.H), B.Image.BICUBIC); Fe.rgb *= 1 + ((np.asarray(t, float) / 255 - 0.5) * 0.14 * ~herbe)[..., None] * np.array([1.0, 1.05, 1.2])
        p = lambda *a: B.SR.pied(Fe, *a)
        for s in (-1, 1):
            p(s * 10.3, NORD, s * 98, NORD, 0, -1, 1.6, 0.45); p(s * COUR, FOND, s * COUR, SUD, -s, 0, 1.4, 0.5); p(s * 5, SUD, s * COUR, SUD, 0, -1, 1.4, 0.5); p(s * 5, FOND, s * COUR, FOND, 0, 1, 1.4, 0.5); p(s * 27.4, 345, s * 27.4, 407, s, 0, 1.6, 0.5)
        p(-27, 409, 27, 409, 0, 1, 2.0, 0.5)

    def arbres_releve(self, x0, x1, y0, y1):
        gardes = []
        for a in sorted(self.d['ville']['arbres'], key=lambda a: (round(a['p'][1]), a['p'][0])):
            x, y = a['p']
            # pas de grands arbres devant la façade nord (photo de la fiche du musée), ni dans le fossé
            if y < 14 or (abs(x) < 101 and 24 < y < NORD) or bool(au_fosse(np.array(x), y)): continue
            if all(math.dist(a['p'], b['p']) >= 8.0 for b in gardes): gardes.append(a)
        self.d = {**self.d, 'ville': {**self.d['ville'], 'arbres': gardes}}
        super().arbres_releve(x0, x1, y0, y1)
        self.vertes = [c for c, _ in self.p.contours(self.p.herbe, 0.5, 25.0)]

    def _matieres(self, mailles, textures, mats, copies):
        super()._matieres(mailles, textures, mats, copies)
        mailles += [dict(nom='%s-%s-%s' % (self.nom, ou, 'pierre' if mat == 't111-quai' else 'lisse'), mat=mat, m=m) for (ou, mat), m in self.Q.parts.items()]


def construire(nom, fiche):
    f = os.path.join(B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    d = json.load(open(f, encoding='utf-8'))
    d = {**d, 'batiments': [b for b in d['batiments'] if hors_hotel(b)], 'parties': [], 'murs': [], 'grilles': [], 'portails': []}
    sim, vie, mailles, *reste = Invalides(nom, fiche, d).rendre(); return (sim, vie, B.CA.retirer(nom, mailles), *reste)
