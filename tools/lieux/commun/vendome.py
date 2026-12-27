"""Place Vendôme (T658) : une place ordonnancée d'un seul tenant, pas une suite de maisons. L'octogone du relevé porte l'ordonnance de 1699
(arcades à refends et entresol dans l'arc, deux niveaux sous des pilastres géants, entablement, comble brisé d'ardoise à lucarnes), les
frontons des pans coupés et du milieu des grands côtés ; rue de Castiglione et départ de la rue de la Paix : fronts à arcades à la hauteur
de leur égout mesuré. Sol : pavés partout où l'on roule, emprise de la colonne (T660) et trémies du parking, fermées. Mesures et comptes :
docs/details-vendome.md. Le relief fin, les sculptures, les vitrines et les enseignes sont de T659 : tout passe par `Ordre`, travée par travée."""
import json, math, os

import brouillon as B
import croisee as CR
import facade_gare as FG
import gare as GA
from repere import Repere, dedans

# niveaux de l'ordonnance, en mètres : clef des arcades, bandeau, dessous de l'entablement, corniche, égout mesuré, hauteur du brisis
Z_ARC, Z_BAND, Z_ETAGE, Z_ENT, Z_COR, Z_EGOUT, H_BRISIS, RECUL = 6.3, 7.2, 12.7, 17.2, 19.5, 20.5, 4.3, 1.6
L_ARC, CREUX = 2.7, 0.4                                                            # ouverture d'une arcade, profondeur de son vitrage
TRAVEES = {'L': (11, 5, 11), 'C': (1, 3, 1), 'D': (9, 0, 0)}                       # grand côté, pan coupé, demi petit côté : aile, avant-corps, aile
SAILLIE = {'L': (0.8, 0.5), 'C': (0.0, 0.5), 'D': (0.0, 0.0)}                     # avant-corps, puis ses trois travées sous fronton
ARDOISE, GRANIT, TRAPPE, VITRE = (86, 82, 84), (150, 144, 136), (58, 56, 54), (66, 63, 62)


def construire(nom, fiche):
    f = os.path.join(B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    return Vendome(nom, fiche, json.load(open(f, encoding='utf-8'))).rendre()


def travees(genre):
    """Rangs (début, fin, saillie, à colonnes) des suites de travées d'un front, et leur nombre."""
    a, c, _ = TRAVEES[genre]; s5, s3 = SAILLIE[genre]; n = sum(TRAVEES[genre])
    if not c: return [(0, n, 0.0, False)], n
    m = (c - 3) // 2
    return [q for q in ((0, a, 0.0, False), (a, a + m, s5, False), (a + m, a + m + 3, s5 + s3, True), (a + m + 3, a + c, s5, False), (a + c, n, 0.0, False)) if q[1] > q[0]], n


def vitrage(R, m, l, haut, d, n, meneau=True):
    """Le fond d'une arcade large de `l` autour de `m`, à la profondeur `d` : verre sombre, traverse de l'entresol à la naissance de l'arc, meneau de la lunette."""
    r = l / 2; zs = haut - r; Q = [(m - r, 0.0)] + [(m - r * math.cos(math.pi * k / n), zs + r * math.sin(math.pi * k / n)) for k in range(n + 1)] + [(m + r, 0.0)]
    R.plan([(s, d, z) for s, z in Q], VITRE, (0, -1, 0)); R.plan([(m - r, d - 0.1, zs - 0.36), (m + r, d - 0.1, zs - 0.36), (m + r, d - 0.1, zs), (m - r, d - 0.1, zs)], FG.PIERRE, (0, -1, 0), 0.9)
    if meneau: R.plan([(m - 0.07, d - 0.06, zs), (m + 0.07, d - 0.06, zs), (m + 0.07, d - 0.06, haut - 0.04), (m - 0.07, d - 0.06, haut - 0.04)], FG.PIERRE, (0, -1, 0), 0.9)


class Ordre:
    """Un front de l'ordonnance dans un repère `R` (x le long du mur, la place vers -y), long de `L`, de genre `L`, `C` ou `D`."""
    def __init__(self, FA, R, L, genre, bouts, rang):
        self.D, self.R, self.L, self.genre, self.rang = FG.Dessin(FA, R, 1), R, L, genre, rang; self.suites, self.n = travees(genre); self.p = L / self.n
        self.onglets = [RECUL * (1.0 if b == 'r' else -math.tan(math.pi / 8)) for b in bouts]      # le comble file à l'angle de l'octogone, tourne en croupe à l'entrée d'une rue

    def batir(self):
        for a, b, av, col in self.suites: self.suite(a * self.p, b * self.p, b - a, -av, col)
        self.comble()
        return [(a * self.p, b * self.p, av) for a, b, av, _ in self.suites if av]

    def suite(self, x0, x1, nb, d, colonnes):
        D, R, k = self.D, self.R, self.rang
        D.trame(x0, x1, nb, 0.0, Z_BAND, d=d, mur=D.refend, l=L_ARC, seuil=0.0, haut=Z_ARC, q=None, creux=CREUX, rond=True, cadre=0.0, n=5, cle=False)
        for i in range(nb): vitrage(R, x0 + (x1 - x0) * (i + 0.5) / nb, L_ARC, Z_ARC, d + CREUX, 5)
        D.corniche(x0, x1, Z_BAND, 0.3, 0.22, d)
        q, v = FG.croisee((k * 3) % 16, True); D.trame(x0, x1, nb, Z_BAND + 0.3, Z_ETAGE, d=d, l=1.7, seuil=8.1, haut=11.9, q=q, v=v, creux=0.3, rond=False, cadre=0.0)
        q, v = FG.croisee((k * 3 + 5) % 16); D.trame(x0, x1, nb, Z_ETAGE, Z_ENT, d=d, l=1.6, seuil=13.4, haut=16.0, q=q, v=v, creux=0.0, rond=False, cadre=0.0)
        for i in range(nb + 1): self.support(x0 + (x1 - x0) * i / nb, d, colonnes)
        D.pan(x0, x1, Z_ENT, Z_COR, d=d); D.corniche(x0, x1, Z_COR, Z_EGOUT - Z_COR, 0.75, d, dents=True)
        if d: R.bloc(x0, d, x1, 0.0, 0.0, Z_EGOUT, FG.PIERRE, 'oe')
        if colonnes: self.fronton(x0, x1, d)

    def support(self, x, d, colonne, l=0.62, e=0.16):
        """Pilastre géant des deux étages, ou colonne engagée d'un avant-corps à fronton."""
        D, R, z0, z1 = self.D, self.R, Z_BAND + 0.3, Z_ENT
        if colonne: R.prisme(x, d - 0.3, 0.4, 0.34, z0, z1 - 0.7, 8, FG.CLAIR); l, e = 0.8, 0.66
        else:
            D.piece(x - l / 2, x + l / 2, z0, z1 - 0.7, FG.CANNELE, d - e)
            for s, sg in ((x - l / 2, -1), (x + l / 2, 1)): R.plan([(s, d - e, z0), (s, d, z0), (s, d, z1 - 0.7), (s, d - e, z1 - 0.7)], FG.PIERRE, (sg, 0, 0))
        R.bloc(x - l / 2 - 0.1, d - e - 0.1, x + l / 2 + 0.1, d, z1 - 0.7, z1, FG.CLAIR, 'bsoe')

    def fronton(self, x0, x1, d):
        """Fronton nu : le tympan sculpté est de T659."""
        R, m, z = self.R, (x0 + x1) / 2, Z_EGOUT; h = (x1 - x0) * 0.21; a, b, f = x0 - 0.5, x1 + 0.5, d - 0.6
        R.plan([(a, f, z), (b, f, z), (m, f, z + h)], FG.CLAIR, (0, -1, 0)); R.plan([(a + 1.6, f - 0.02, z + 0.3), (b - 1.6, f - 0.02, z + 0.3), (m, f - 0.02, z + h - 0.6)], FG.PIERRE, (0, -1, 0), 0.8)
        for s in (a, b): R.plan([(s, f - 0.05, z), (m, f - 0.05, z + h + 0.05), (m, RECUL, z + h + 0.05), (s, RECUL, z)], ARDOISE, (0.3 if s > m else -0.3, 0, 1))

    def comble(self):
        """Comble brisé : le brisis d'ardoise, le terrasson, une lucarne par travée (croisée cintrée et œil-de-bœuf alternés), aucune derrière un fronton."""
        D, R, L, z, (ka, kb) = self.D, self.R, self.L, Z_EGOUT, self.onglets; h = z + H_BRISIS
        R.plan([(0.0, 0.12, z), (L, 0.12, z), (L - kb, RECUL, h), (ka, RECUL, h)], ARDOISE, (0, -0.8, 0.6))
        R.plan([(ka, RECUL, h), (L - kb, RECUL, h), (L - kb - 3.0, RECUL + 7.0, h + 1.5), (ka + 3.0, RECUL + 7.0, h + 1.5)], ARDOISE, (0, 0, 1))
        caches = {i for a, b, _, col in self.suites if col for i in range(a, b)}
        for i in sorted(set(range(self.n)) - caches):
            x = (i + 0.5) * self.p; oeil = (i + self.rang) % 2; w, t = (0.6, 1.9) if oeil else (0.7, 2.5); f = 0.2
            R.bloc(x - w, f, x + w, f + 1.3, z + 0.3, z + 0.3 + t, FG.CLAIR, 'soe'); R.plan([(x - w - 0.1, f - 0.1, z + 0.3 + t), (x + w + 0.1, f - 0.1, z + 0.3 + t), (x + w + 0.1, f + 1.4, z + 0.42 + t), (x - w - 0.1, f + 1.4, z + 0.42 + t)], ARDOISE, (0, 0, 1))
            if oeil: R.plan([(x + 0.4 * math.cos(math.pi * j / 4), f - 0.03, z + 1.3 + 0.52 * math.sin(math.pi * j / 4)) for j in range(8)], VITRE, (0, -1, 0))
            else: q, v = FG.croisee((i * 3 + self.rang) % 16); D.piece(x - 0.44, x + 0.44, z + 0.6, z + 2.5, q, f - 0.03, v)


def front_de_rue(FA, R, L, haut, rang):
    """Front à arcades des deux rues de l'axe : arcades vitrées, bandeau, trois étages de croisées, corniche à l'égout `haut`, comble."""
    D = FG.Dessin(FA, R, 0); nb = max(2, round(L / 3.9)); zc = haut - 0.8; e = (zc - 6.4) / 3
    D.trame(0.0, L, nb, 0.0, 5.9, l=L_ARC, seuil=0.0, haut=5.3, q=None, creux=CREUX, rond=True, cadre=0.0, n=4, cle=False); D.corniche(0.0, L, 5.9, 0.5, 0.4)
    for i in range(nb): vitrage(R, L * (i + 0.5) / nb, L_ARC, 5.3, CREUX, 4, False)
    for k in range(3):
        z = 6.4 + k * e; q, v = FG.croisee((k * 7 + rang) % 16, k == 0); D.trame(0.0, L, nb, z, z + e, l=1.5, seuil=z + 0.55, haut=z + e - 0.85, q=q, v=v, creux=0.0, rond=False, cadre=0.0)
    D.corniche(0.0, L, zc, 0.8, 0.6, dents=True); D.ardoise(0.0, L, haut, 1.4, L - 1.4, 2.4, 3.4, 0.1)
    R.plan([(1.4, 2.4, haut + 3.4), (L - 1.4, 2.4, haut + 3.4), (L - 3.0, 8.0, haut + 4.2), (3.0, 8.0, haut + 4.2)], GA.ZINC, (0, 0, 1))


class Vendome(CR.Croisee):
    def __init__(self, nom, fiche, d):
        super().__init__(nom, fiche, d)
        for r in self.p.rues: r['surface'] = 'sett'                                # pavés de granit de façade à façade : aucune chaussée d'enrobé

    def immeubles_pierre(self):
        o, p = self.st['ordonnance'], self.p; cx, cy = o['centre']; F = [(q[:2], q[2:4], q[4], q[5]) for q in o['fronts']]
        gros = [(cx + (x - cx) * 1.05, cy + (y - cy) * 1.05) for a, b, g, _ in F for x, y in (a, b)]
        place = lambda r: dedans(gros, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
        axe = lambda r: abs(r[5]) < 0.3 and abs((r[0] + r[2]) / 2 - cx) < 15 and math.dist(r[:2], r[2:4]) > 6
        miens = [r for r in self.rangs if place(r) or axe(r)]; self.rangs = [r for r in self.rangs if r not in miens]
        super().immeubles_pierre()
        for q in sorted({q for r in miens for _, _, q in r[6]} - {q for r in self.rangs for _, _, q in r[6]}): self.masse(p.immeubles[q][0], (p.immeubles[q][1].get('egout') or Z_EGOUT) + 2.5)
        for k, (a, b, genre, bouts) in enumerate(F):
            R = GA.front(self.FA.P, a, b, self.solide); L = math.dist(a, b)
            for x0, x1, av in Ordre(self.FA, R, L, genre, bouts, k).batir(): R.solide((x0 + x1) / 2, -av / 2, (x1 - x0) / 2, av / 2, 'zone-pavillon', Z_EGOUT)
            self.murs_sol.append((*a, *b, *R.v(0, -1)))
        for k, r in enumerate(r for r in miens if not place(r)):
            a, b = r[:2], r[2:4]
            if (b[1] - a[1]) * r[4] - (b[0] - a[0]) * r[5] < 0: a, b = b, a           # la rue à droite du sens du front
            eg = sorted(p.immeubles[q][1].get('egout') or Z_EGOUT for _, _, q in r[6]) or [Z_EGOUT]
            front_de_rue(self.FA, GA.front(self.FA.P, a, b), math.dist(a, b), min(22.0, max(18.0, eg[len(eg) // 2])), k); self.murs_sol.append((*a, *b, r[4], r[5]))
        self.pieces_du_sol(o)

    def pieces_du_sol(self, o):
        """Emprise pleine de la colonne (T660 la dessine) et trémies du parking, fermées : des dalles basses, solides."""
        cx, cy = o['centre']; c = o['colonne']; self.F.bloc(cx - c, cy - c, cx + c, cy + c, 0.0, 0.45, GRANIT, 'hsnoe'); self.solide(cx, cy, c, c, 'zone-pavillon', 0.45); self.prendre(cx, cy, c * 1.5); self.ombre(cx, cy, c, c, 0.45)
        for x, y, hw, hh in o['rampes']:
            self.F.bloc(x - hw, y - hh, x + hw, y + hh, 0.0, 0.95, GRANIT, 'hsnoe'); self.F.plan([(x - hw + 0.3, y - hh + 0.3, 0.96), (x + hw - 0.3, y - hh + 0.3, 0.96), (x + hw - 0.3, y + hh - 0.3, 0.96), (x - hw + 0.3, y + hh - 0.3, 0.96)], TRAPPE, (0, 0, 1))
            self.solide(x, y, hw, hh, 'zone-pavillon', 0.95); self.prendre(x, y, max(hw, hh) + 1.0); self.ombre(x, y, hw, hh, 0.95)
