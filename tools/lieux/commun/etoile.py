"""Place de l'Étoile (T615) : une croisée de rues ronde. En plus : l'Arc en volume simple aux cotes de docs/details-arc.md (percé de ses deux
arches, quatre piles solides), la tombe et la flamme, la couronne de bornes à chaînes et les grilles des jardins des hôtels. Constructeur `etoile`."""
import json, math, os

import augustin as A
import croisee as C
from repere import Repere

PIERRE, CREUX, BRONZE, FEU, GRANIT = (214, 200, 170), (188, 174, 146), (70, 66, 56), (255, 150, 50), (120, 112, 104)
# demi-largeur, demi-profondeur, demi-ouvertures, clefs (docs/details-arc.md)
L2, P2, G2, K2, HG, HK = 22.41, 11.105, 7.31, 4.22, 29.19, 18.68
PAS = 12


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
        return [q for q in super().le_long(pas * 2.4, retrait, dec, mini, principal) if self.p.lire(J, q[0], q[1]) or not any(C.B.PLN.dans_boite(b, q[0], q[1], -0.4) for b in self.aire)]

    def p_arc(self, q):
        R = Repere(self.V, q['x'], q['y'], 0.0, self.solide)

        def face(pts, vers, c=PIERRE): R.plan(pts, c, vers)

        def baie(point, vers, bord, demi, clef, haut):
            """Une face percée : deux jambages de `demi` à `bord`, l'écoinçon au-dessus du cintre jusqu'à `haut`. `point(u, z)` la place."""
            z = clef - demi
            for s in (-1, 1): face([point(s * demi, 0), point(s * bord, 0), point(s * bord, z), point(s * demi, z)], vers)
            arc = [(-demi * math.cos(math.pi * k / PAS), z + demi * math.sin(math.pi * k / PAS)) for k in range(PAS + 1)]
            for (u, a), (v, b) in zip(arc, arc[1:]): face([point(u, a), point(v, b), point(v, haut), point(u, haut)], vers)
            for s in (-1, 1): face([point(s * demi, z), point(s * bord, z), point(s * bord, haut), point(s * demi, haut)], vers)
            return arc

        def voute(point, arc, a, b):
            """L'intrados d'un cintre, de `a` à `b` dans la profondeur."""
            for (u, z), (v, w) in zip(arc, arc[1:]):
                m = (u + v) / 2; face([point(u, z, a), point(v, w, a), point(v, w, b), point(u, z, b)], (-m, 0, -1), CREUX)
            for u, z in (arc[0], arc[-1]): face([point(u, 0, a), point(u, 0, b), point(u, z, b), point(u, z, a)], (-u, 0, 0), CREUX)

        for s in (-1, 1):
            arc = baie(lambda u, z: (u, s * P2, z), (0, s, 0), L2, G2, HG, 32.0)
        for (u, z), (v, w) in zip(arc, arc[1:]): face([(u, -P2, z), (v, -P2, w), (v, P2, w), (u, P2, z)], (-(u + v) / 2, 0, -1), CREUX)
        for s in (-1, 1):
            petit = baie(lambda u, z: (s * L2, u, z), (s, 0, 0), P2, K2, HK, 32.0)
            baie(lambda u, z: (s * G2, u, z), (-s, 0, 0), P2, K2, HK, HG - G2)
            voute(lambda u, z, t: (s * t, u, z), petit, G2, L2)

        def bloc(hx, hy, z0, z1, c=PIERRE, dessous=False):
            for s in (-1, 1):
                face([(-hx, s * hy, z0), (hx, s * hy, z0), (hx, s * hy, z1), (-hx, s * hy, z1)], (0, s, 0), c)
                face([(s * hx, -hy, z0), (s * hx, hy, z0), (s * hx, hy, z1), (s * hx, -hy, z1)], (s, 0, 0), c)
            face([(-hx, -hy, z1), (hx, -hy, z1), (hx, hy, z1), (-hx, hy, z1)], (0, 0, 1), c)
            if dessous:
                for s in (-1, 1):
                    face([(-hx, s * P2, z0), (hx, s * P2, z0), (hx, s * hy, z0), (-hx, s * hy, z0)], (0, 0, -1), CREUX)
                    face([(s * L2, -P2, z0), (s * hx, -P2, z0), (s * hx, P2, z0), (s * L2, P2, z0)], (0, 0, -1), CREUX)
        # architrave et frise, grande corniche, attique, corniche du sommet
        bloc(L2 + 0.25, P2 + 0.25, 32.0, 35.0, CREUX, True); bloc(L2, P2, 35.0, 38.0); bloc(L2 + 1.3, P2 + 1.3, 38.0, 40.0, PIERRE, True)
        bloc(L2 - 0.4, P2 - 0.4, 40.0, 47.0); bloc(L2 + 0.5, P2 + 0.5, 47.0, 48.4, PIERRE); bloc(L2 - 1.2, P2 - 1.2, 48.4, 49.54)

        w, d = (L2 - G2) / 2, (P2 - K2) / 2
        for sx in (-1, 1):
            for sy in (-1, 1):
                x, y = sx * (G2 + w), sy * (K2 + d); R.solide(x, y, w, d, 'zone-pavillon', 32.0); self.O.boite(q['x'] + x - w, q['y'] + y - d, q['x'] + x + w, q['y'] + y + d, 0, 32.0)
                self.ombre_poly([R.p(x - w, y - d), R.p(x + w, y - d), R.p(x + w, y + d), R.p(x - w, y + d)], 40.0)
        self.O.boite(q['x'] - L2, q['y'] - P2, q['x'] + L2, q['y'] + P2, 32.0, 49.5)
        for x in range(-21, 22, 7):
            for y in (-6, 6): self.prendre(q['x'] + x, q['y'] + y, 7.0)

    def p_tombe(self, q):
        """La dalle du Soldat inconnu et la flamme : basses, on marche autour et dessus."""
        R = Repere(self.V, q['x'], q['y'], 0.0, self.solide)
        for x0, y0, x1, y1, z, c in ((-1.6, -0.8, 1.6, 0.8, 0.12, GRANIT), (-0.5, -2.4, 0.5, -1.4, 0.18, BRONZE), (-0.12, -2.02, 0.12, -1.78, 0.42, FEU)):
            R.plan([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], c, (0, 0, 1))
            for p, r, n in (((x0, y0), (x1, y0), (0, -1)), ((x1, y0), (x1, y1), (1, 0)), ((x1, y1), (x0, y1), (0, 1)), ((x0, y1), (x0, y0), (-1, 0))):
                R.plan([(*p, 0), (*r, 0), (*r, z), (*p, z)], c, (*n, 0))
        self.prendre(q['x'], q['y'], 3.0)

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
