"""T826, étape 1 : Notre-Dame en volumes. Plans et hauteurs de masse : parties de bâtiment du relevé (OpenStreetMap) ; niveaux de la face
ouest : mesurés sur une photo libre du parvis (4 avril 2025), calée sur 69 m et 41 m (docs/details-notredame.md). Le portail, la rose et la
galerie des rois ne sont que des creux et des colonnes : leur sculpture vient aux étapes suivantes.

Repère du dessin (u, v, z) : u le long de l'axe vers le chevet, 0 au nu des contreforts de l'ouest ; v vers le nord, 0 sur l'axe.
Tout va dans un seul maillage à couleurs de sommet (`M`), copié une fois sur le bois de la place (`bois-arbre`) : ce matériau lit une tuile
grise à la position du modèle, donc l'appareil de pierre sans coordonnées de texture, un seul appel, et l'ombre cuite au sommet."""
import math

import numpy as np
from PIL import Image, ImageFilter

from repere import Repere
from zones_outils import Maille

PIERRE, PLOMB, FLECHE = (211, 203, 186), (142, 145, 146), (96, 99, 101)
NOIR, VERRE, PORTE, TYMPAN = (34, 31, 30), (58, 59, 62), (58, 40, 30), (194, 182, 160)
# le bois de la place étire ce qui passe 3 unités de modèle : le haut de la flèche est posé dessous (`Z0`) ; `ECH` : côté de la tuile, en mètres
ECH, Z0, COTE = 5.0, 84.0, 512


def tuile(graine=826):
    """Appareil de Notre-Dame, 5 m de côté : assises de 33 à 48 cm, pierres de 0,5 à 1,3 m, joints fins, grain ; gris moyen 128 (neutre du matériau)."""
    r = np.random.RandomState(graine); n = COTE; g = np.zeros((n, n))
    H = r.uniform(0.33, 0.48, 12); L = np.round(np.cumsum(H) / H.sum() * n).astype(int); a = 0; joint = np.zeros((n, n))
    for b in L:
        W = r.uniform(0.5, 1.3, 6); X = (np.round(np.cumsum(W) / W.sum() * n).astype(int) + r.randint(n)) % n; X.sort()
        for i in range(len(X)):
            x0, x1 = X[i], X[(i + 1) % len(X)] + (n if i == len(X) - 1 else 0); c = np.arange(x0, x1) % n
            g[a:b, c] = r.normal(0, 7.5); joint[a:b, x0 % n] = 1; joint[a + 1:b, (x0 + 1) % n] = -0.5
        joint[a] = 1; joint[(a + 1) % n] = np.minimum(joint[(a + 1) % n], 0) - 0.4; a = b
    def nappe(m, f):
        q = Image.fromarray((r.rand(m, m) * 255).astype(np.uint8)); t = Image.new('L', (3 * m, 3 * m)); [t.paste(q, (i * m, j * m)) for i in range(3) for j in range(3)]
        return (np.asarray(t.resize((3 * n, 3 * n), Image.BICUBIC), float)[n:2 * n, n:2 * n] / 255 - 0.5) * f
    g += nappe(9, 14) + nappe(40, 16) + nappe(150, 20) - 40 * np.clip(joint, 0, 1) + 10 * np.clip(-joint, 0, 1)
    g += 128 - g.mean(); return (np.clip(g, 0, 255) // 6 * 6 + 2).astype(np.uint8).tobytes()


def ogive(w, z0, zs, za, n=4):
    """Contour ouvert (s, z) d'une baie en arc brisé, du pied gauche au pied droit ; naissance `zs`, pointe `za`."""
    h, r = w / 2, za - zs; R = (h * h + r * r) / (2 * h); t = math.asin(min(1.0, r / R)) if R >= h else math.pi - math.asin(min(1.0, r / R))
    g = [(-h + R * (1 - math.cos(t * i / n)), zs + R * math.sin(t * i / n)) for i in range(n + 1)]; g[-1] = (0.0, za)
    return [(-h, z0)] + g + [(-s, z) for s, z in g[-2::-1]] + [(h, z0)]


class Face:
    """Un mur droit : `s` le long du mur, `d` vers le dehors, `z` la hauteur."""
    def __init__(self, R, u, v, du, dv, nu, nv): self.R, self.o, self.t, self.n = R, (u, v), (du, dv), (nu, nv)

    def P(self, s, d, z): return self.o[0] + s * self.t[0] + d * self.n[0], self.o[1] + s * self.t[1] + d * self.n[1], z

    def _v(self, a, b, c=0.0): return a * self.t[0] + b * self.n[0], a * self.t[1] + b * self.n[1], c

    def quad(self, s0, s1, z0, z1, d, c=PIERRE, k=1.0, ps=99.0, pz=7.0):
        a, b = max(1, math.ceil((s1 - s0) / ps - 1e-6)), max(1, math.ceil((z1 - z0) / pz - 1e-6)); S = np.linspace(s0, s1, a + 1); Z = np.linspace(z0, z1, b + 1)
        for x0, x1 in zip(S, S[1:]):
            for y0, y1 in zip(Z, Z[1:]): self.R.plan([self.P(x0, d, y0), self.P(x1, d, y0), self.P(x1, d, y1), self.P(x0, d, y1)], c, self._v(0, 1), k)

    def cote(self, s, d0, d1, z0, z1, sens, c=PIERRE, k=0.92, pz=9.0):
        """Tranche du mur en `s`, tournée vers `sens`."""
        b = max(1, math.ceil((z1 - z0) / pz)); Z = np.linspace(z0, z1, b + 1)
        for y0, y1 in zip(Z, Z[1:]): self.R.plan([self.P(s, d0, y0), self.P(s, d1, y0), self.P(s, d1, y1), self.P(s, d0, y1)], c, self._v(sens, 0), k)

    def plat(self, s0, s1, d0, d1, z, sens=1, c=PIERRE, k=1.0, z1=None):
        """Dessus (`sens` 1) ou dessous d'une saillie ; `z1` : hauteur au bord `d1`, pour un glacis."""
        z1 = z if z1 is None else z1; self.R.plan([self.P(s0, d0, z), self.P(s1, d0, z), self.P(s1, d1, z1), self.P(s0, d1, z1)], c, (0, 0, sens), k)

    def bloc(self, s0, s1, d0, d1, z0, z1, f='agdhb', c=PIERRE, k=1.0, pz=7.0):
        """Saillie : a avant, g et d ses côtés, h dessus, b dessous."""
        if 'a' in f: self.quad(s0, s1, z0, z1, d1, c, k, pz=pz)
        if 'g' in f: self.cote(s0, d0, d1, z0, z1, -1, c, k * 0.96)
        if 'd' in f: self.cote(s1, d0, d1, z0, z1, 1, c, k * 0.96)
        if 'h' in f: self.plat(s0, s1, d0, d1, z1, 1, c, k)
        if 'b' in f: self.plat(s0, s1, d0, d1, z0, -1, c, k * 0.7)

    def contrefort(self, s, w, d0, etages, c=PIERRE, f='agd'):
        """Contrefort à retraites : `etages` [(d avant, z haut)] du bas vers le haut, un glacis à chaque retraite."""
        z = 0.0
        for i, (d, h) in enumerate(etages):
            self.bloc(s - w / 2, s + w / 2, d0, d, z, h, f, c, 1.0 if i else 0.97)
            d2 = etages[i + 1][0] if i + 1 < len(etages) else d0; self.plat(s - w / 2, s + w / 2, d2, d, h + (d - d2) * 0.9, 1, c, 1.0, h)
            if d - d2 > 0.25:
                for x, q in ((s - w / 2, -1), (s + w / 2, 1)): self.R.plan([self.P(x, d2, h), self.P(x, d, h), self.P(x, d2, h + (d - d2) * 0.9)], c, self._v(q, 0), 0.95)
            z = h

    def bande(self, pts, qts, dp, dq, c, vers, k):
        """Ruban entre deux contours de même nombre de points, aux profondeurs `dp` et `dq`."""
        for a, b, e, f in zip(pts, pts[1:], qts[1:], qts): self.R.plan([self.P(a[0], dp, a[1]), self.P(b[0], dp, b[1]), self.P(e[0], dq, e[1]), self.P(f[0], dq, f[1])], c, vers((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, b[0] - a[0], b[1] - a[1]), k)

    def baie(self, s, w, z0, zs, za, d, ordres, fond=VERRE, c=PIERRE, n=4, k=1.0, kf=1.0):
        """Baie en arc brisé creusée dans le mur `d` : `ordres` [(rétrécissement, profondeur)] ; rend son contour extérieur, à donner à `perce`."""
        C = lambda w: [(s + x, z) for x, z in ogive(w, z0, zs, zs + (za - zs) * w / w0, n)]; w0 = w; q = exter = C(w); e = d
        for i, (r, p) in enumerate(ordres):
            self.bande(q, q, e, e - p, c, lambda x, z, ds, dz: self._v(dz, 0, -ds), k * (0.9 - 0.07 * i)); e -= p
            if r: w -= 2 * r; q2 = C(w); self.bande(q, q2, e, e, c, lambda *_: self._v(0, 1), k * (0.97 - 0.05 * i)); q = q2
        if fond is not None:
            m = (s, z0 + 0.6 * (zs - z0))
            for a, b in zip(q, q[1:] + q[:1]): self.R.plan([self.P(m[0], e, m[1]), self.P(a[0], e, a[1]), self.P(b[0], e, b[1])], fond, self._v(0, 1), kf)
        self.fond = e; return exter

    def perce(self, s0, s1, z0, z1, d, baies, c=PIERRE, k=1.0, pz=8.0):
        """Mur plein de `s0` à `s1`, ouvert aux contours `baies` (rangés de gauche à droite)."""
        x = s0
        for q in baies:
            if q[0][0] - x > 0.02: self.quad(x, q[0][0], z0, z1, d, c, k, pz=pz)
            if q[0][1] - z0 > 0.02: self.quad(q[0][0], q[-1][0], z0, q[0][1], d, c, k, pz=pz)
            for a, b in zip(q, q[1:]):
                if b[0] - a[0] > 1e-4: self.R.plan([self.P(a[0], d, a[1]), self.P(b[0], d, b[1]), self.P(b[0], d, z1), self.P(a[0], d, z1)], c, self._v(0, 1), k)
            x = q[-1][0]
        if s1 - x > 0.02: self.quad(x, s1, z0, z1, d, c, k, pz=pz)

    def fenetre(self, s, w, z0, zs, za, d, c=VERRE, k=1.0, n=3):
        """Baie plate, 6 cm devant le mur : pour ce qu'on ne voit que de loin."""
        q = [(s + x, z) for x, z in ogive(w, z0, zs, za, n)]; m = (s, z0)
        for a, b in zip(q[:-1], q[1:]):
            if a[0] != b[0] or a[0] != s: self.R.plan([self.P(m[0], d + 0.06, m[1]), self.P(a[0], d + 0.06, a[1]), self.P(b[0], d + 0.06, b[1])], c, self._v(0, 1), k)

    def disque(self, s, z, r, d, c, n=16, k=1.0):
        q = [(s + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
        for i in range(1, n - 1): self.R.plan([self.P(p[0], d, p[1]) for p in (q[0], q[i], q[i + 1])], c, self._v(0, 1), k)

    def anneau(self, s, z, r0, r1, d0, d1, c, n=16, k=1.0):
        """Couronne de `r0` (au plan `d0`) à `r1` (au plan `d1`) : plate, ou en creux quand r0 = r1."""
        P = lambda r, i: (s + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n))
        for i in range(n):
            a, b, e, f = P(r0, i), P(r0, i + 1), P(r1, i + 1), P(r1, i); t = 2 * math.pi * (i + 0.5) / n
            v = self._v(0, 1) if abs(r0 - r1) > 1e-3 else self._v(-math.cos(t), 0, -math.sin(t))
            self.R.plan([self.P(a[0], d0, a[1]), self.P(b[0], d0, b[1]), self.P(e[0], d1, e[1]), self.P(f[0], d1, f[1])], c, v, k)

    def rose(self, s, z, r, d, prof, rais=12, n=24):
        """La rose en attendant son remplage : ébrasement, verre sombre, rais et deux couronnes de pierre."""
        self.anneau(s, z, r + 0.55, r + 0.55, d, d - prof * 0.4, PIERRE, n, 0.88); self.anneau(s, z, r + 0.55, r, d - prof * 0.4, d - prof * 0.4, PIERRE, n, 0.95); self.anneau(s, z, r, r, d - prof * 0.4, d - prof, PIERRE, n, 0.8)
        e = d - prof; self.disque(s, z, r, e, VERRE, n); self.anneau(s, z, r * 0.52, r * 0.6, e + 0.08, e + 0.08, TYMPAN, n, 0.8); self.anneau(s, z, r * 0.13, r * 0.21, e + 0.08, e + 0.08, TYMPAN, 12, 0.8)
        for i in range(rais * 2):
            t = math.pi * i / rais; a, b, h = (r * 0.2 if i % 2 == 0 else r * 0.58), r, 0.07; c_, s_ = math.cos(t), math.sin(t)
            self.R.plan([self.P(s + q * c_ - g * s_, e + 0.07, z + q * s_ + g * c_) for q, g in ((a, -h), (b, -h * 1.6), (b, h * 1.6), (a, h))], TYMPAN, self._v(0, 1), 0.8)
        n4 = n // 4; return [[(s + (r + 0.55) * math.cos(math.pi * (1 - i / (2 * n4))), z + (r + 0.55) * math.sin(math.pi * (1 - i / (2 * n4)))) for i in range(2 * n4 + 1)], [(s + (r + 0.55) * math.cos(math.pi * (1 + i / (2 * n4))), z + (r + 0.55) * math.sin(math.pi * (1 + i / (2 * n4)))) for i in range(2 * n4 + 1)]]

    def mur_rose(self, s0, s1, z0, z1, d, q, c=PIERRE, k=1.0):
        """Mur autour du cercle rendu par `rose`."""
        h, b = q; self.quad(s0, h[0][0], z0, z1, d, c, k); self.quad(h[-1][0], s1, z0, z1, d, c, k)
        for t, z in ((h, z1), (b, z0)):
            for a, e in zip(t, t[1:]): self.R.plan([self.P(a[0], d, a[1]), self.P(e[0], d, e[1]), self.P(e[0], d, z), self.P(a[0], d, z)], c, self._v(0, 1), k)

    def balustrade(self, s0, s1, z0, z1, d, pas=1.1, c=PIERRE):
        """Claire-voie simple : deux lisses et des potelets ; le vide laisse voir le ciel."""
        for a, b in ((z0, z0 + 0.22), (z1 - 0.24, z1)): self.quad(s0, s1, a, b, d, c)
        n = max(2, round((s1 - s0) / pas)); w = 0.2
        for i in range(n + 1): x = s0 + w + (s1 - s0 - 2 * w) * i / n; self.quad(x - w, x + w, z0 + 0.22, z1 - 0.24, d, c, 0.95)

    def arcade(self, s0, s1, z0, z1, d, n, r=0.15):
        """Haute galerie : colonnettes et bande d'arcs brisés."""
        p = (s1 - s0) / n; zc = z1 - 2.6
        for i in range(n + 1):
            x = s0 + p * i; e = r * (1.5 if i % 2 == 0 else 1.0); self.quad(x - e, x + e, z0, zc, d + e, PIERRE, 1.0, pz=9); self.cote(x - e, d - e, d + e, z0, zc, -1, k=0.9, pz=9); self.cote(x + e, d - e, d + e, z0, zc, 1, k=0.9, pz=9)
            self.quad(x - e * 1.5, x + e * 1.5, zc - 0.35, zc, d + e * 1.6)
        for i in range(n):
            q = [(s0 + p * (i + 0.5) + x, z) for x, z in ogive(p, zc, zc, zc + p * 0.85, 2)][1:-1]
            for a, b in zip(q, q[1:]): self.R.plan([self.P(a[0], d + 0.1, a[1]), self.P(b[0], d + 0.1, b[1]), self.P(b[0], d + 0.1, z1), self.P(a[0], d + 0.1, z1)], PIERRE, self._v(0, 1), 0.97)


class Cathedrale:
    """`M` reçoit la pierre, `V` le plomb (couleurs de sommet du lieu), `O` les occulteurs, (x, y, rot) la pose de (u, v) = (0, 0)."""
    # travées : contreforts de la nef et du chœur, au sud puis au nord (relevé)
    NEF = ([22.0, 28.0, 34.1, 39.7, 45.3, 50.8, 56.5], [22.0, 28.0, 34.0, 39.7, 45.2, 50.8, 56.5]); CHOEUR = ([86.6, 92.2, 97.8, 103.3, 108.4], [85.4, 90.6, 96.0, 101.0, 106.4])
    HAUT = 45.0; EGOUT = 33.0

    def __init__(self, M, V, O, x, y, rot):
        self.M, self.V, self.O, self.pose = M, V, O, (x, y, rot); self.R, self.L = Repere(M, x, y, rot), Repere(V, x, y, rot); self.occulteurs()

    def batir(self): self.ouest(); [self.tour(*b) for b in ((-20.8, -6.6, -1), (5.7, 20.9, 1))]; self.flancs_ouest(); self.vaisseau(); self.transept(); self.chevet(); self.toits(); self.fleche(); self.annexes()

    def ombre(self, u0, v0, u1, v1, z0, z1, e=0.12):
        q = [self.R.p(*p) for p in ((u0 + e, v0 + e), (u1 - e, v0 + e), (u1 - e, v1 - e), (u0 + e, v1 - e))]; xs, ys = zip(*q)
        dx, dy = (max(xs) - min(xs) - (v1 - v0 - 2 * e)) / 2, (max(ys) - min(ys) - (u1 - u0 - 2 * e)) / 2; self.O.boite(min(xs) + dx, min(ys) + dy, max(xs) - dx, max(ys) - dy, z0, z1)

    def occulteurs(self):
        """Ce qui porte ombre, un peu en dedans des murs ; la face ouest s'arrête derrière ses creux : le soleil d'ouest y entre."""
        B = self.ombre; B(4.6, -20.6, 17, 20.8, 0, 35.6); B(1.2, -20.4, 4.8, 20.6, 15.8, 16.4); B(4.0, -20.6, 17, -6.8, 35, 45.4); B(4.0, 5.9, 17, 20.7, 35, 45.4)
        for a, b in ((-20.6, -6.8), (5.9, 20.7)): B(5.6, a + 0.6, 15.6, b - 0.6, 45, 67.5); B(3.9, a, 17.1, b, 64.5, 68)
        for s in (-19.8, -7.5, 6.7, 19.9): B(0, s - 1, 3.8, s + 1, 0, 22); B(1.1, s - 1, 3.8, s + 1, 22, 35)
        for g in (-1, 1):
            for u in (4.7, 15.8): a, b = sorted((g * 20.8, g * 24.4)); B(u - 1.1, a, u + 1.1, b, 0, 34)
        B(17, -24.2, 112, 23.8, 0, 10.5); B(17, -14, 111, 13.9, 10, 19.5); B(17, -8.5, 111.5, 7.7, 18, 34); B(17, -5, 109, 4.5, 34, 38.5); B(62.3, -26, 80.2, 25.5, 0, 33); B(66, -24.5, 75.5, 24.5, 33, 38.5)
        for z, r in ((10.5, 16.5), (19.5, 9.9), (34, 5.9)): B(111, -r, 111 + r, r, 0, z)
        B(111, -10, 133, 10, 0, 10.5); B(68.8, -2, 72.8, 1.4, 38, 58); B(96, -52.6, 106.4, -37, 0, 18); B(90, -45.3, 111.3, -34.3, 0, 12); B(21.5, -46.8, 41.5, -33.4, 0, 12.5)
        for s, (N, C) in ((-1, (self.NEF[0], self.CHOEUR[0])), (1, (self.NEF[1], self.CHOEUR[1]))):
            for us, h in ((N, 25), (C, 29)):
                for u in us: a, b = sorted((s * 21.0, s * 24.4)); B(u - 0.8, a, u + 0.8, b, 10, h, 0.05)

    def emprises(self):
        """Contours et hauteurs pour l'ombre au sol."""
        B = [(0, -24.6, 21, 24.6, 34), (0, -20.7, 21, 20.9, 45), (3.7, -20.7, 17, -6.7, 69), (3.7, 5.8, 17, 20.8, 69), (17, -24.4, 112, 24, 10.5), (17, -14, 111, 14, 20), (17, -8.4, 112, 7.7, 34), (17, -4, 110, 3.4, 40), (62.3, -26, 80, 25.6, 33), (66, -25, 76, 24.6, 39), (68, -3, 74, 2.6, 58), (70, -1.4, 72, 0.6, 80), (96, -52.6, 106.4, -37, 18), (90, -45.3, 111.2, -34.2, 12.5), (81.4, -45.2, 87, -26, 7)]
        r = [([self.R.p(*p) for p in ((a, b), (c, b), (c, d), (a, d))], h) for a, b, c, d, h in B]
        for R, h in ((24, 10.5), (14, 20), (8, 34)): r.append(([self.R.p(111 + R * math.sin(math.pi * i / 10), -0.4 - R * math.cos(math.pi * i / 10)) for i in range(11)], h))
        for g, us in ((-1, self.NEF[0]), (1, self.NEF[1]), (-1, self.CHOEUR[0]), (1, self.CHOEUR[1])): r += [([self.R.p(u + a, g * b) for a, b in ((-0.8, 21), (0.8, 21), (0.8, 24.5), (-0.8, 24.5))], 26 if u < 60 else 32) for u in us]
        return r

    # ------------------------------------------------------------------ face ouest
    def ouest(self):
        F = Face(self.R, 0, 0, 0, 1, -1, 0); TE = (-19.8, -7.5, 6.7, 19.9); BA = ((-13.6, 9.6, 7.4, 14.2), (-0.4, 12.0, 7.0, 15.6), (13.3, 9.4, 7.4, 13.6)); NU = -0.75
        # portails : quatre voussures en retrait, tympan clair, deux vantaux et un trumeau (la sculpture viendra)
        trous = []
        for s, w, zs, za in BA:
            r = (w - (5.7 if w > 11 else 5.3)) / 8; trous.append(F.baie(s, w, 0.0, zs, za, NU, [(r, 0.75), (r, 0.7), (r, 0.7), (r, 0.7), (0, 0.45)], TYMPAN, n=5, kf=0.8)); e = F.fond + 0.05; m = 2.85 if w > 11 else 2.65
            for a, b in ((s - m + 0.1, s - 0.42), (s + 0.42, s + m - 0.1)): F.quad(a, b, 0, 5.6, e, PORTE, 0.8)
            F.bloc(s - 0.42, s + 0.42, F.fond, e + 0.3, 0, 5.6, 'agd', k=0.85); F.bloc(s - m, s + m, F.fond, e + 0.2, 5.6, 6.5, 'ab', k=0.9)
        for i in range(3): F.perce(TE[i] + 1.05, TE[i + 1] - 1.05, 0, 16.0, NU, [trous[i]], pz=99)
        for s in TE:
            F.contrefort(s, 2.1, NU, [(0.32, 6.4), (0.22, 16.0)]); F.bloc(s - 0.62, s + 0.62, 0.2, 0.3, 6.9, 11.2, 'a', TYMPAN, 0.72)
        # galerie des rois : creux continu, colonnettes ; balustrade de la Vierge
        A, Z = -20.9, 21.0; F.bloc(A, Z, NU, 0.45, 15.95, 16.55, 'agdb'); F.quad(A, Z, 16.55, 20.6, -1.35, PIERRE, 0.42, ps=7); F.plat(A, Z, -1.35, 0.25, 20.6, -1, k=0.6); F.plat(A, Z, -1.35, 0.4, 16.55, 1)
        for i in range(29): x = A + 0.3 + (Z - A - 0.6) * i / 28; F.bloc(x - 0.15, x + 0.15, -0.2, 0.1, 16.55, 20.6, 'agd'); F.quad(x - 0.3, x + 0.3, 20.0, 20.6, 0.16)
        for i in range(28): x = A + 0.3 + (Z - A - 0.6) * (i + 0.5) / 28; F.bloc(x - 0.36, x + 0.36, -1.2, -0.55, 16.9, 19.6, 'a', TYMPAN, 0.72)
        F.bloc(A, Z, -1.35, 0.45, 20.6, 21.15, 'agdbh'); F.balustrade(A, Z, 21.15, 22.7, 0.2, 0.95)
        # étage de la rose, haute galerie : le mur est 3 m en arrière
        NR = -3.6; q = F.rose(-0.4, 27.7, 4.75, NR, 1.1); F.mur_rose(TE[1] + 1.05, TE[2] - 1.05, 21.15, 35.3, NR, q)
        q = [(-0.4 + x, z) for x, z in ogive(12.0, 21.2, 28.0, 34.6, 6)]; p = [(-0.4 + x, z) for x, z in ogive(11.0, 21.2, 28.0, 34.0, 6)]; F.bande(q, p, NR + 0.28, NR + 0.28, PIERRE, lambda *_: F._v(0, 1), 1.03); F.bande(q, q, NR, NR + 0.28, PIERRE, lambda x, z, ds, dz: F._v(-dz, 0, ds), 0.95)
        for s in (-13.6, 13.3):
            t = [F.baie(s + e, 3.5, 21.3, 26.2, 29.0, NR, [(0.32, 0.35), (0.32, 0.35), (0, 0.5)], VERRE, n=3) for e in (-2.15, 2.15)]; a, b = (TE[0], TE[1]) if s < 0 else (TE[2], TE[3]); F.perce(a + 1.05, b - 1.05, 21.15, 35.3, NR, t)
            F.anneau(s, 30.8, 1.75, 1.4, NR + 0.1, NR + 0.1, PIERRE, 12, 1.03); F.disque(s, 30.8, 1.4, NR + 0.06, TYMPAN, 12, 0.5); q = [(s + x, z) for x, z in ogive(9.3, 24.5, 26.6, 33.4, 5)]; p = [(s + x, z) for x, z in ogive(8.6, 24.5, 26.6, 33.0, 5)]; F.bande(q, p, NR + 0.22, NR + 0.22, PIERRE, lambda *_: F._v(0, 1), 1.03); F.bande(q, q, NR, NR + 0.22, PIERRE, lambda x, z, ds, dz: F._v(-dz, 0, ds), 0.95)
        for s in TE:
            for d0, z0, z1 in ((-0.55, 21.15, 26.0), (-1.05, 26.0, 31.5), (-1.45, 31.5, 35.3)): F.bloc(s - 1.05, s + 1.05, NR, d0, z0, z1, 'agd')
            F.R.plan([F.P(s - 1.05, -0.55, 26.0), F.P(s + 1.05, -0.55, 26.0), F.P(s, -1.05, 28.1)], PIERRE, F._v(0, 1, 0.4)); F.plat(s - 1.05, s + 1.05, -1.45, -1.05, 31.9, 1, z1=31.5)
        F.bloc(A, Z, NR, -0.75, 35.3, 36.1, 'agdb')
        for s in TE: F.bloc(s - 1.0, s + 1.0, NR, -1.15, 36.1, 44.6, 'agd', k=0.98, pz=9); [F.bloc(s + e - 0.13, s + e + 0.13, -1.15, -0.9, 36.1, 42.0, 'agd') for e in (-0.72, 0, 0.72)]
        for i, n in enumerate((8, 10, 8)):
            F.arcade(TE[i] + 1.0, TE[i + 1] - 1.0, 36.1, 44.6, -1.6, n)
            if i != 1: F.quad(TE[i] + 1.0, TE[i + 1] - 1.0, 36.1, 44.6, NR - 0.2, PIERRE, 0.62); m = (TE[i] + TE[i + 1]) / 2; [F.fenetre(m + e, 1.1, 37.4, 41.5, 42.6, NR - 0.2, NOIR) for e in (-2.4, 2.4)]
        F.bloc(A, Z, -3.0, -0.55, 44.6, 45.2, 'agdb'); F.balustrade(A, Z, 45.2, 46.5, -0.7, 1.0)

    # ------------------------------------------------------------------ tours
    def tour(self, v0, v1, g):
        """Beffroi : deux hautes baies jumelles par face, contreforts d'angle, corniche et parapet à pans."""
        u0, u1 = 3.7, 17.0; L = (Face(self.R, u0, 0, 0, 1, -1, 0), v0, v1), (Face(self.R, u1, 0, 0, 1, 1, 0), v0, v1), (Face(self.R, 0, v0, 1, 0, 0, -1), u0, u1), (Face(self.R, 0, v1, 1, 0, 0, 1), u0, u1)
        for i, (F, a, b) in enumerate(L):
            m = (a + b) / 2; z0 = (45.2, 33.5, 45.0 if g < 0 else 36.1, 45.0 if g > 0 else 36.1)[i]
            t = []
            for e in (-2.3, 2.3):
                t.append(F.baie(m + e, 4.15, 46.4, 57.8, 63.6, 0, [(0.5, 0.6), (0, 1.1)], NOIR, n=3)); f = F.fond
                for z in (48.8, 51.8, 54.8, 57.8): F.plat(m + e - 1.35, m + e + 1.35, f + 0.02, f + 0.6, z + 0.75, 1, (92, 84, 74), 0.6, z)
            F.perce(a, b, z0, 65.4, 0, t, pz=10)
            for s in (a + 1.05, b - 1.05):
                F.bloc(s - 1.0, s + 1.0, 0, 2.2, 45, 53.5, 'agd'); F.bloc(s - 1.0, s + 1.0, 0, 1.75, 53.5, 61.0, 'agd'); F.plat(s - 1.0, s + 1.0, 1.75, 2.2, 54.0, 1, z1=53.5)
                for x, q in ((s - 1.0, -1), (s + 1.0, 1)): F.R.plan([F.P(x, 0, 61.0), F.P(x, 1.75, 61.0), F.P(s, 0.5, 64.2), F.P(s, 0, 64.2)], PIERRE, F._v(q, 0, 0.6), 0.97)
                F.R.plan([F.P(s - 1.0, 1.75, 61.0), F.P(s + 1.0, 1.75, 61.0), F.P(s, 0.5, 64.2)], PIERRE, F._v(0, 1, 0.3))
        for e, z0, z1 in ((0.25, 65.2, 66.2), (0.85, 66.2, 66.9), (0.65, 66.9, 69.0)): self.pans(u0 - e, v0 - e, u1 + e, v1 + e, 2.3, z0, z1, e > 0.8)
        x, y = 14.6, (v0 + 2.0 if g < 0 else v1 - 2.0); self.R.prisme(x, y, 1.15, 1.1, 68.5, 71.2, 8, PIERRE); self.R.prisme(x, y, 1.35, 0.0, 71.2, 74.4, 8, PIERRE)

    def pans(self, u0, v0, u1, v1, ch, z0, z1, dessous=False, c=PIERRE, k=1.0):
        """Anneau à angles coupés de `ch` mètres."""
        q = [(u0 + ch, v0), (u1 - ch, v0), (u1, v0 + ch), (u1, v1 - ch), (u1 - ch, v1), (u0 + ch, v1), (u0, v1 - ch), (u0, v0 + ch)]; m = ((u0 + u1) / 2, (v0 + v1) / 2)
        for a, b in zip(q, q[1:] + q[:1]):
            n = (b[1] - a[1], a[0] - b[0]); self.R.plan([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], c, (*n, 0), k)
            if dessous: l = math.hypot(*n); i = [(p[0] - n[0] / l * 0.7, p[1] - n[1] / l * 0.7) for p in (a, b)]; self.R.plan([(*a, z0), (*b, z0), (*i[1], z0), (*i[0], z0)], c, (0, 0, -1), k * 0.7)

    def flancs_ouest(self):
        """Côtés sud et nord du massif des tours : contreforts, tourelle d'escalier à pans, une baie, les cordons de la façade."""
        for g, v in ((-1, -20.7), (1, 20.9)):
            F = Face(self.R, 0, v, 1, 0, 0, g); t = F.baie(7.0, 2.6, 23.5, 30.0, 32.6, 0, [(0.3, 0.4), (0, 0.6)], VERRE, n=3); F.perce(0.8, 21.2, 0, 45, 0, [t], k=0.98)
            for u in (4.7, 15.8): F.contrefort(u, 2.3, 0, [(3.9, 16.0), (3.3, 27.0), (2.4, 36.0), (1.6, 44.0)])
            q = [(8.0, 0), (8.0, 1.6), (9.5, 3.0), (11.7, 3.0), (13.3, 1.6), (13.3, 0)]
            for a, b in zip(q, q[1:]):
                n = (-(b[1] - a[1]), b[0] - a[0]); [F.R.plan([F.P(*a, z0), F.P(*b, z0), F.P(*b, z1), F.P(*a, z1)], PIERRE, F._v(*n), 0.97) for z0, z1 in ((0, 11), (11, 22), (22, 33))]; F.R.plan([F.P(*a, 33), F.P(*b, 33), F.P(10.6, 0.8, 39)], PIERRE, F._v(*n, 0.4))
            for z0, z1, d in ((15.95, 16.55, 0.4), (20.6, 21.15, 0.4), (35.3, 36.1, 0.45), (44.6, 45.2, 0.7)): F.bloc(0.8, 21.2, 0, d, z0, z1, 'ab')
            F.balustrade(0.8, 21.2, 45.2, 46.5, 0.5, 1.1)
        F = Face(self.R, 21.2, 0, 0, 1, 1, 0)
        for a, b in ((-20.7, -8.6), (7.7, 20.9)): F.quad(a, b, 10.5, 45, 0, k=0.95); F.balustrade(a, b, 45.2, 46.5, 0.1, 1.2)

    # ------------------------------------------------------------------ nef, chœur
    def arc(self, u, v0, v1, z0, z1, ep=0.6, dv=None):
        """Arc-boutant : du mur du haut vaisseau (`v0`, dessus à `z0`) à sa culée (`v1`, `z1`), l'intrados en quart de cercle. `dv` : direction (chevet)."""
        n = 4; t = [i / n for i in range(n + 1)]; H = [z0 + (z1 - z0) * q for q in t]; B = [z0 - 1.5 + (z1 - 3.6 - (z0 - 1.5)) * (1 - math.sqrt(max(0.0, 1 - q * q))) for q in t]
        a, b = dv or (0.0, 1.0); P = lambda q, e, z: (u + a * (v0 + (v1 - v0) * q) - b * e if dv else u + e, (b * (v0 + (v1 - v0) * q) + a * e + (-0.3 if dv else 0)) if dv else v0 + (v1 - v0) * q, z)
        for i in range(n):
            for e in (-1, 1):
                w = P(0, e, 0); o = P(0, 0, 0); self.R.plan([P(t[i], e * ep / 2, B[i]), P(t[i + 1], e * ep / 2, B[i + 1]), P(t[i + 1], e * ep / 2, H[i + 1]), P(t[i], e * ep / 2, H[i])], PIERRE, (w[0] - o[0], w[1] - o[1], 0), 0.98)
            self.R.plan([P(t[i], -ep / 2, B[i]), P(t[i], ep / 2, B[i]), P(t[i + 1], ep / 2, B[i + 1]), P(t[i + 1], -ep / 2, B[i + 1])], PIERRE, (0, 0, -1), 0.8)
        self.R.plan([P(0, -ep / 2, z0), P(0, ep / 2, z0), P(1, ep / 2, z1), P(1, -ep / 2, z1)], PIERRE, (0, 0, 1))

    def culee(self, F, s, w, d0, d1, z1, fleche):
        """Culée : pile large, retraite aux deux tiers, pinacle."""
        zm = z1 * 0.62; F.bloc(s - w / 2, s + w / 2, d0, d1, 0, zm, 'agd', pz=11); F.bloc(s - w / 2, s + w / 2, d0, d1 - 0.8, zm, z1, 'agd', pz=11); F.plat(s - w / 2, s + w / 2, d1 - 0.8, d1, zm + 0.8, 1, z1=zm)
        m = (d0 + d1 - 0.8) / 2; h = (d1 - 0.8 - d0) / 2; e = [(s - w / 2, d0), (s + w / 2, d0), (s + w / 2, d1 - 0.8), (s - w / 2, d1 - 0.8)]
        for a, b in zip(e, e[1:] + e[:1]): F.R.plan([F.P(*a, z1), F.P(*b, z1), F.P(s, m + h * 0.3, z1 + fleche)], PIERRE, F._v((a[0] + b[0]) / 2 - s, (a[1] + b[1]) / 2 - m, 0.5))
        F.bloc(s - w / 2 - 0.12, s + w / 2 + 0.12, d0, d1 - 0.65, z1 - 0.35, z1, 'agd')

    def vaisseau(self):
        """Nef et chœur : chapelles (10,5 m), tribunes (19,5 m), haut vaisseau (33 m), et leurs arcs-boutants."""
        for g, cote in ((-1, 0), (1, 1)):
            for us, u0, u1, v1, zc, zp in ((self.NEF[cote], 21.2, 62.0, (24.35, 24.1)[cote], 25.0, 4.0), (self.CHOEUR[cote], 80.4, 111.0, (24.6, 23.6)[cote], 29.0, 5.5)):
                F = Face(self.R, 0, 0, 1, 0, 0, g); T = [u0, *us, u1]; vt, vh = (14.1, 13.9)[cote], (8.55, 7.65)[cote]; trous = []
                for a, b in zip(T, T[1:]):
                    if b - a < 3.0: continue
                    m = (a + b) / 2; w = min(3.4, b - a - 1.9)
                    trous.append(F.baie(m, w, 2.6, 6.6, 9.4, v1, [(0, 0.7)], VERRE, n=2)); F.fenetre(m, w * 0.62, 13.4, 16.2, 17.9, vt, NOIR); F.fenetre(m, w * 0.92, 23.4, 29.0, 31.7, vh)
                F.perce(u0, u1, 0, 10.5, v1, trous, pz=11); F.bloc(u0, u1, v1, v1 + 0.3, 10.1, 10.6, 'ab'); F.balustrade(u0, u1, 10.6, 11.7, v1 + 0.1, 3.0)
                F.quad(u0, u1, 11.5, 19.5, vt, ps=12, k=0.97); F.bloc(u0, u1, vt, vt + 0.35, 19.1, 19.7, 'ab'); F.quad(u0, u1, 21.8, 33.0, vh, ps=12); F.bloc(u0, u1, vh, vh + 0.45, 32.5, 33.2, 'ab'); F.balustrade(u0, u1, 33.2, 34.4, vh + 0.3, 3.0)
                for a, b, za, zb in ((v1, vt, 10.7, 12.4), (vt, vh, 19.6, 22.6)): self.L.plan([(u0, g * a, za), (u1, g * a, za), (u1, g * b, zb), (u0, g * b, zb)], PLOMB, (0, 0, 1))
                for u in us: self.culee(F, u, 1.5, 21.1, v1 + 0.65, zc, zp); self.arc(u, g * vh, g * 21.4, 31.0, 20.5 if zc < 28 else 22.5)

    # ------------------------------------------------------------------ transept
    def transept(self):
        for g, v in ((-1, -26.1), (1, 25.7)):
            F = Face(self.R, 0, v, 1, 0, 0, g); m = 71.0; t = F.baie(m, 6.4, 0, 6.2, 10.6, 0, [(0.45, 0.4), (0.45, 0.4), (0, 0.4)], TYMPAN, n=4, kf=0.75); f = F.fond + 0.05; [F.quad(a, b, 0, 4.4, f, PORTE, 0.8) for a, b in ((m - 2.2, m - 0.15), (m + 0.15, m + 2.2))]
            F.perce(64.4, 77.6, 0, 13.6, 0, [t]); F.quad(64.4, 77.6, 13.6, 16.8, -0.5, VERRE); [F.bloc(64.4 + 13.2 * i / 14 - 0.12, 64.4 + 13.2 * i / 14 + 0.12, -0.5, 0, 13.6, 16.8, 'agd') for i in range(15)]; F.bloc(64.4, 77.6, 0, 0.35, 13.2, 13.7, 'ab')
            q = [(m - 4.0, 9.9), (m, 14.6), (m + 4.0, 9.9)]; p = [(m - 3.3, 9.9), (m, 13.7), (m + 3.3, 9.9)]; F.bande(q, p, 0.4, 0.4, PIERRE, lambda *_: F._v(0, 1), 1.02)
            c = F.rose(m, 23.7, 5.9, 0, 0.9, 8, 16); F.mur_rose(64.4, 77.6, 16.8, 33.0, 0, c); F.bloc(62.2, 80.0, 0, 0.45, 32.6, 33.3, 'ab'); F.balustrade(64.4, 77.6, 33.3, 34.4, 0.3, 1.3)
            F.R.plan([F.P(63.4, -1.4, 33), F.P(78.7, -1.4, 33), F.P(m, -1.4, 45.6)], PIERRE, F._v(0, 1)); F.anneau(m, 37.6, 2.1, 1.7, -1.3, -1.3, PIERRE, 12); F.disque(m, 37.6, 1.7, -1.32, VERRE, 12)
            for s in (63.3, 78.7): F.contrefort(s, 2.2, -1.5, [(0.7, 14.0), (0.45, 24.0), (0.2, 33.5)]); u, w = s, v - g * 0.6; self.R.prisme(u, w, 1.5, 1.3, 33.3, 36.6, 8, PIERRE); self.R.prisme(u, w, 1.6, 0.0, 36.6, 42.5, 8, PIERRE)
            for u, n in ((62.2, -1), (80.0, 1)):                                   # côtés du bras, au-dessus des chapelles
                E = Face(self.R, u, 0, 0, 1, n, 0); a, b = sorted((g * 8.0, g * 25.6)); E.quad(a, b, 11, 33, 0, k=0.96, ps=9); E.balustrade(a, b, 33.2, 34.4, 0.2, 3.0); [E.fenetre(g * q, 2.6, 23.4, 29, 31.4, 0) for q in (11.4, 16.8)]
                [E.fenetre(g * 18.5, 2.0, 13.4, 16.2, 17.9, 0, NOIR)]

    # ------------------------------------------------------------------ chevet
    def chevet(self):
        """Demi-rond : chapelles, tribunes, haut vaisseau, quatre grands arcs rayonnants (relevé)."""
        cu, cv = 111.0, -0.4
        for r, n, z0, z1, baie, rb, zb in ((24.0, 11, 0, 10.5, (3.2, 2.6, 6.6, 9.4), 14.0, 12.4), (14.0, 9, 11.5, 19.5, (1.9, 13.4, 16.2, 17.9), 8.1, 22.6), (8.1, 7, 21.8, 33.0, (2.3, 23.4, 29.0, 31.7), 0, 0)):
            p = [(cu + r * math.sin(math.pi * i / n), cv - r * math.cos(math.pi * i / n)) for i in range(n + 1)]
            for i, (a, b) in enumerate(zip(p, p[1:])):
                l = math.dist(a, b); t = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); F = Face(self.R, *a, *t, t[1], -t[0]); w, *z = baie
                if r > 20: F.perce(0, l, z0, z1, 0, [F.baie(l / 2, w, *z, 0, [(0, 0.7)], VERRE, n=2)]); F.bloc(-0.55, 0.55, 0, 0.75, 0, 11.6, 'agdh') if i else None; F.R.plan([F.P(l / 2 - 2.4, 0.08, 9.3), F.P(l / 2 + 2.4, 0.08, 9.3), F.P(l / 2, 0.08, 13.0)], PIERRE, F._v(0, 1))
                else: F.quad(0, l, z0, z1, 0); F.fenetre(l / 2, w, *z, 0, NOIR if r > 10 else VERRE)
                F.bloc(0, l, 0, 0.35, z1 - 0.4, z1 + 0.15, 'ab'); F.balustrade(0, l, z1 + 0.15, z1 + 1.3, 0.15, 2.4) if r != 14.0 else None
                if rb: q = [(cu + rb * math.sin(math.pi * k / n), cv - rb * math.cos(math.pi * k / n)) for k in (i, i + 1)]; self.L.plan([(*a, z1 + 0.2), (*b, z1 + 0.2), (*q[1], zb), (*q[0], zb)], PLOMB, (0, 0, 1))
        for ang in (-62, -19.4, 26, 66):
            t = math.radians(ang); d = (math.cos(t), math.sin(t)); F = Face(self.R, cu, cv, -d[1], d[0], *d); self.culee(F, 0, 1.6, 20.4, 24.9, 29.0, 5.5); self.arc(cu, 7.8, 20.8, 31.0, 22.5, dv=d)

    # ------------------------------------------------------------------ plomb
    def toits(self):
        """Grand comble de plomb, faîte à 45 m (relevé) : longs pans coupés par travée pour l'ombre, joints debout en léger relief de ton."""
        L, za, zb = self.L, 33.4, self.HAUT
        def pan(a, b, c, d, n, vers):
            for i in range(n): m = lambda p, q, t: tuple(p[j] + (q[j] - p[j]) * t for j in range(3)); L.plan([m(a, b, i / n), m(a, b, (i + 1) / n), m(d, c, (i + 1) / n), m(d, c, i / n)], PLOMB, vers, (1.0, 0.94, 1.04, 0.97)[i % 4])
        for g, v in ((-1, -8.2), (1, 7.4)):
            pan((17.6, v, za), (110.5, v, za), (110.5, -0.4, zb), (17.6, -0.4, zb), 23, (0, g, 0.6)); w = (-25.0, 24.6)[g > 0]
            for n, u in ((-1, 63.0), (1, 79.2)): pan((u, g * 6, za), (u, w, za), (71.0, w, zb), (71.0, g * 6, zb), 5, (n, 0, 0.6))
        n = 7; p = [(110.5 + 8.2 * math.sin(math.pi * i / n), -0.4 - 7.8 * math.cos(math.pi * i / n), za) for i in range(n + 1)]
        for a, b in zip(p, p[1:]): L.plan([a, b, (110.5, -0.4, zb)], PLOMB, (b[1] - a[1], a[0] - b[0], 5))
        F = Face(self.R, 17.6, 0, 0, 1, -1, 0); F.R.plan([F.P(-8.2, 0, 33), F.P(7.4, 0, 33), F.P(-0.4, 0, 45.8)], PIERRE, F._v(0, 1)); F.quad(-8.2, 7.4, 20, 33, 0)

    def fleche(self):
        """La flèche refaite : deux étages ajourés à huit pans, gâbles et pinacles, puis l'aiguille ; 96 m avec le coq (relevé)."""
        L, x, y, r8 = self.L, 71.0, -0.4, math.pi / 8; P = lambda r, z0, z1, r1=None, c=FLECHE, n=8: L.prisme(x, y, r, r if r1 is None else r1, z0, z1, n, c, False, r8)
        P(4.0, 40.0, 46.2, 3.2); P(3.3, 46.2, 46.8); P(2.55, 46.8, 58.6)
        for z0, z1, r, w in ((47.4, 52.2, 2.62, 1.25), (53.6, 58.0, 2.62, 1.2)):      # vides sombres des deux étages
            for i in range(8): t = math.pi / 4 * i; F = Face(L, x, y, -math.sin(t), math.cos(t), math.cos(t), math.sin(t)); F.fenetre(0, w, z0, z1 - 1.3, z1, r * math.cos(r8) - 0.02, (30, 31, 33), n=2)
        P(2.95, 52.5, 53.3); P(2.9, 58.6, 59.3)
        for i in range(8):
            t = math.pi / 4 * i; F = Face(L, x, y, -math.sin(t), math.cos(t), math.cos(t), math.sin(t)); L.plan([F.P(-1.05, 2.6, 59.3), F.P(1.05, 2.6, 59.3), F.P(0, 1.9, 62.8)], FLECHE, F._v(0, 1, 0.2)); q = t + r8; a, b = x + 2.85 * math.cos(q), y + 2.85 * math.sin(q); L.prisme(a, b, 0.34, 0.0, 58.6, 65.0, 4, FLECHE); L.prisme(a, b, 0.3, 0.3, 46.8, 58.6, 4, FLECHE)
        P(2.15, 59.3, 90.5, 0.16)
        for z in (66, 71, 76, 81, 86): r = 2.15 - (z - 59.3) / 31.2 * 1.99; P(r + 0.22, z, z + 0.4, r + 0.1)       # crochets, lus de loin en anneaux
        L.prisme(x, y, 0.16, 0.05, 90.5, 95.0, 4, FLECHE); L.bloc(x - 0.07, y - 0.75, x + 0.07, y + 0.75, 93.2, 93.4, FLECHE); L.prisme(x, y, 0.28, 0.0, 95.0, 96.0, 4, (176, 142, 62))

    # ------------------------------------------------------------------ sacristie, presbytère
    def annexes(self):
        """Sacristie au sud du chœur : volumes simples du relevé, percés plats ; hauteurs du relevé."""
        def corps(u0, v0, u1, v1, h, toit, pas, baie, c=PIERRE, couv=PLOMB):
            for F, a, b in ((Face(self.R, 0, v0, 1, 0, 0, -1), u0, u1), (Face(self.R, 0, v1, 1, 0, 0, 1), u0, u1), (Face(self.R, u0, 0, 0, 1, -1, 0), v0, v1), (Face(self.R, u1, 0, 0, 1, 1, 0), v0, v1)):
                F.quad(a, b, 0, h, 0, c, ps=8); F.bloc(a, b, 0, 0.3, h - 0.4, h, 'ab', c); n = max(1, round((b - a) / pas))
                for i in range(n):
                    for w, *z in baie: F.fenetre(a + (b - a) * (i + 0.5) / n, w, *z, 0, VERRE, 0.9, 2)
            e = min(u1 - u0, v1 - v0) / 2; q = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]; A, B = ((u0 + e, (v0 + v1) / 2), (u1 - e, (v0 + v1) / 2)) if u1 - u0 > v1 - v0 else (((u0 + u1) / 2, v0 + e), ((u0 + u1) / 2, v1 - e)); H = (A, A, B, B) if u1 - u0 <= v1 - v0 else (A, B, B, A)
            for i in range(4): a, b, m, k = q[i], q[(i + 1) % 4], H[(i + 1) % 4], H[i]; self.L.plan([(*a, h), (*b, h), (*m, h + toit)] + ([(*k, h + toit)] if m != k else []), couv, (b[1] - a[1], a[0] - b[0], 0.7 * math.dist(a, b)))
        S = (2.2, 5.0, 9.0, 11.4); corps(96.0, -52.6, 106.4, -37.0, 18.0, 8.0, 5.2, [S, (1.6, 13.0, 15.0, 16.4)]); corps(90.0, -45.3, 111.2, -34.2, 12.0, 2.0, 5.3, [(1.8, 3.0, 7.0, 9.0)]); corps(81.4, -45.2, 87.0, -26.0, 6.5, 1.5, 5.0, [(1.8, 1.6, 3.6, 5.0)]); corps(105.4, -34.3, 110.6, -24.8, 6.5, 1.5, 5.0, [(1.8, 1.6, 3.6, 5.0)])

    def poses(self): x, y, a = self.pose; return [x, Z0, -y, a, ECH]


def modele(M, x, y, a):
    """Le maillage du jeu dans le repère du modèle posé en (x, y, a) : rendu = pose × ECH × modèle."""
    m = Maille(M.attrs, M.fixes); m.idx = list(M.idx); c, s = math.cos(a), math.sin(a)
    P = np.asarray(M.a['position'], float).reshape(-1, 3); X, Y = P[:, 0] - x, -P[:, 2] - y; m.a['position'] = (np.round(np.stack([X * c + Y * s, P[:, 1] - Z0, X * s - Y * c], 1) / ECH * 2048) / 2048).reshape(-1).tolist()
    N = np.asarray(M.a['normal'], float).reshape(-1, 3); m.a['normal'] = (np.round(np.stack([N[:, 0] * c - N[:, 2] * s, N[:, 1], N[:, 0] * s + N[:, 2] * c], 1) * 128) / 128).reshape(-1).tolist(); m.a['color'] = list(M.a['color']); return m
