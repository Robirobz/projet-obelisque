"""Place de l'Étoile (T615) : une croisée de rues ronde. En plus : l'Arc (T617, `arc_etoile.py`), la tombe et la flamme, la couronne de bornes à chaînes et les grilles des jardins des hôtels. Constructeur `etoile`."""
import json, math, os

import arc_etoile as AE
import augustin as A
import croisee as C
from repere import Repere

BRONZE, FEU, GRANIT, DALLE = (70, 66, 56), (255, 150, 50), (120, 112, 104), (86, 82, 80)


def construire(nom, fiche):
    f = os.path.join(C.B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    return Etoile(nom, fiche, json.load(open(f, encoding='utf-8'))).rendre()


class Etoile(C.Croisee):
    _grille, p_grille = A.Augustin._grille, A.Augustin.p_grille

    def clore(self):
        """Les grilles d'abord : là où elles passent, rien d'autre ne ferme."""
        for q in self.st.get('pieces', []):
            if q['genre'] == 'grille': self.p_grille(q)
        self.st = {**self.st, 'pieces': [q for q in self.st.get('pieces', []) if q['genre'] != 'grille']}; super().clore()

    def mailler_sol(self):
        """Les boîtes tournées de l'anneau mordent par endroits sur un front : là, le mur arrête comme un solide."""
        for x0, y0, x1, y1, *_ in self.murs_sol:
            L = math.dist((x0, y0), (x1, y1))
            if L < 0.3: continue
            dedans = [s / L for s in (k * 0.5 for k in range(int(L / 0.5) + 2)) if s <= L and any(C.B.PLN.dans_boite(b, x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L, 0.2) for b in self.aire)]
            if not dedans: continue
            a, b = max(0.0, dedans[0] - 0.5 / L), min(1.0, dedans[-1] + 0.5 / L)
            Repere(None, x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, math.atan2(y1 - y0, x1 - x0), self.solide).solide((b - a) * L / 2, 0, (b - a) * L / 2, 0.15, 'zone-pavillon', 3.0)
        return super().mailler_sol()

    def le_long(self, pas, retrait, dec=0.0, mini=14.0, principal=True):
        """Douze avenues et deux anneaux de bordures : le mobilier de rue est espacé, l'Arc et ses reliefs prendront les triangles."""
        # un candélabre debout dans l'aire mais hors du sol jouable du plan serait dessiné sans arrêter : il n'est pas posé
        J = self.p.elargir(self.p.jouable, 0.5)
        return [q for q in super().le_long(pas * 3.0, retrait, dec, mini, principal) if self.p.lire(J, q[0], q[1]) or not any(C.B.PLN.dans_boite(b, q[0], q[1], -0.4) for b in self.aire)]

    def p_arc(self, q):
        """L'Arc (`arc_etoile.py`) : ses deux maillages sur l'atlas, piles et piédestaux solides où la caméra n'entre pas (`zone-palais`)."""
        x, y = q['x'], q['y']; AE.occulteurs(self.O, x, y); self.arc = AE.construire(AE.Arc(self.O, x, y)); R = Repere(self.V, x, y, 0.0, self.solide)
        for a, b, w, d, z in AE.solides():
            R.solide(a, b, w, d, 'zone-palais', z)
            if z > 30: self.ombre_poly([R.p(a - w, b - d), R.p(a + w, b - d), R.p(a + w, b + d), R.p(a - w, b + d)], 40.0)
        for a in range(-21, 22, 7):
            for b in (-6, 6): self.prendre(x + a, y + b, 7.0)

    def _matieres(self, mailles, textures, mats, copies):
        super()._matieres(mailles, textures, mats, copies)
        if getattr(self, 'arc', None): mailles += [dict(nom=self.nom + '-arc', mat='z-arc', m=self.arc.soleil), dict(nom=self.nom + '-arc-dos', mat='z-arc-dos', m=self.arc.dos)]; textures += AE.textures(); mats += AE.mats()

    def p_tombe(self, q):
        """La dalle du Soldat inconnu, bordée de bronze, le bouclier de bronze et la flamme : basses, on marche autour et dessus."""
        R = Repere(self.V, q['x'], q['y'], 0.0, self.solide)

        def dalle(x0, y0, x1, y1, z0, z, c):
            R.plan([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], c, (0, 0, 1))
            for p, r, n in (((x0, y0), (x1, y0), (0, -1)), ((x1, y0), (x1, y1), (1, 0)), ((x1, y1), (x0, y1), (0, 1)), ((x0, y1), (x0, y0), (-1, 0))): R.plan([(*p, z0), (*r, z0), (*r, z), (*p, z)], c, (*n, 0))
        dalle(-2.3, -1.3, 2.3, 1.3, 0, 0.08, BRONZE); dalle(-2.15, -1.15, 2.15, 1.15, 0.08, 0.14, DALLE)
        for k in range(3): dalle(-1.5 + 0.2 * k, 0.5 - 0.42 * k, 1.5 - 0.2 * k, 0.62 - 0.42 * k, 0.14, 0.155, BRONZE)
        C = [(0.85 * math.cos(math.pi * k / 6), -2.6 + 0.85 * math.sin(math.pi * k / 6)) for k in range(12)]; R.plan([(*p, 0.16) for p in C], BRONZE, (0, 0, 1))
        for a, b in zip(C, C[1:] + C[:1]): R.plan([(*a, 0), (*b, 0), (*b, 0.16), (*a, 0.16)], BRONZE, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 2.6, 0))
        dalle(-0.22, -2.82, 0.22, -2.38, 0.16, 0.3, BRONZE)
        for dx, dy in ((0.2, 0.0), (0.0, 0.2)):
            for s in (-1, 1): R.plan([(-dx, -2.6 - dy, 0.3), (dx, -2.6 + dy, 0.3), (dx * 0.5, -2.6 + dy * 0.5, 0.62), (0, -2.6, 0.86), (-dx * 0.5, -2.6 - dy * 0.5, 0.62)], FEU, (s * dy, -s * dx, 0))
        self.prendre(q['x'], q['y'], 3.6)

    def p_bornes(self, q):
        """Bornes de granit reliées de chaînes autour du terre-plein, ouvertes devant chaque axe de `trous` (degrés) pour les piétons."""
        x, y, r = q['x'], q['y'], q['ray']; n = int(2 * math.pi * r / q['pas']); demi = q['ouvre'] / 2 / r
        pts = []
        for k in range(n):
            a = 2 * math.pi * k / n; libre = any(abs((a - math.radians(t) + math.pi) % (2 * math.pi) - math.pi) < demi for t in q['trous'])
            pts.append(None if libre else (x + r * math.cos(a), y + r * math.sin(a)))
        for p, s in zip(pts, pts[1:] + pts[:1]):
            if p is None: continue
            R = Repere(self.F, *p, math.atan2(p[1] - y, p[0] - x), self.solide)
            for a, b, m in (((-0.2, -0.2), (0.2, -0.2), (0, -1)), ((0.2, -0.2), (0.2, 0.2), (1, 0)), ((0.2, 0.2), (-0.2, 0.2), (0, 1)), ((-0.2, 0.2), (-0.2, -0.2), (-1, 0))):
                R.plan([(*a, 0), (*b, 0), (*b, 0.8), (*a, 0.8)], GRANIT, (*m, 0))
            R.plan([(-0.2, -0.2, 0.8), (0.2, -0.2, 0.8), (0.2, 0.2, 0.8), (-0.2, 0.2, 0.8)], GRANIT, (0, 0, 1)); R.solide(0, 0, 0.22, 0.22, 'zone-borne', 0.9)
            if s is None: continue
            L = math.dist(p, s); R = Repere(self.F, *p, math.atan2(s[1] - p[1], s[0] - p[0]), self.solide)
            for v in (-1, 1): R.plan([(0, 0, 0.55), (L, 0, 0.55), (L, 0, 0.62), (0, 0, 0.62)], A.FER, (0, v, 0))
            R.solide(L / 2, 0, L / 2, 0.05, 'zone-borne', 0.7)
