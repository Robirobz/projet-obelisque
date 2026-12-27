"""Le Rond-Point des Champs-Élysées (T612) : le brouillon `boulevard`, plus ses bassins, la fontaine du Cirque et le théâtre du
Rond-Point à l'emprise du relevé. Le théâtre Marigny est dessiné par `champs` : ici son emprise reste vide. Cotes :
docs/details-rondpoint.md. Constructeur `rondpoint`."""
import json
import math
import os

import brouillon as B
import facades as FC
import jardins_champs as JC
import raccord as RA
from repere import Repere, dedans, oreilles
from zones_outils import ReliefRenvoi

MARIGNY, THEATRE = (-638.0, 84.0), (-782.0, -101.0)                              # un point dans chaque emprise du relevé
PIERRE, VITRE, ZINC = (208, 198, 176), (58, 66, 72), (124, 134, 142)


def construire(nom, fiche):
    f = os.path.join(B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    return RondPoint(nom, fiche, json.load(open(f, encoding='utf-8'))).rendre()


class RondPoint(B.Brouillon):
    def __init__(self, nom, fiche, d):
        d = {**d, 'bancs': d['bancs'][::3], 'lampes': d['lampes'][::2]}           # premier jet : sous les budgets
        super().__init__(nom, fiche, d)
        self.a_part = {k: i for k, pt in (('marigny', MARIGNY), ('theatre', THEATRE)) for i, (c, _) in enumerate(self.p.immeubles) if dedans(c, *pt)}
        self.p.exclus = set(self.a_part.values()); self.rangs = self.p.rangees()

    PAS_ARBRES = 11.0

    def arbres_releve(self, x0, x1, y0, y1):
        """Un arbre du relevé sur plusieurs : à moins de `PAS_ARBRES` d'un autre, il est laissé (les 811 passent quatre fois le budget)."""
        pris, garde = {}, []
        for a in sorted(self.d['ville']['arbres'], key=lambda a: (a['p'][1], a['p'][0])):
            x, y = a['p']; k = (int(x // self.PAS_ARBRES), int(y // self.PAS_ARBRES))
            if any(math.dist((x, y), q) < self.PAS_ARBRES for i in (-1, 0, 1) for j in (-1, 0, 1) for q in pris.get((k[0] + i, k[1] + j), ())): continue
            pris.setdefault(k, []).append((x, y)); garde.append(a)
        tous, self.d['ville']['arbres'] = self.d['ville']['arbres'], garde
        super().arbres_releve(x0, x1, y0, y1); self.d['ville']['arbres'] = tous

    def immeubles_pierre(self):
        super().immeubles_pierre()
        self.theatre(self.p.immeubles[self.a_part['theatre']][0])
        for q in self.p.bassins:
            xs, ys = [v[0] for v in q], [v[1] for v in q]; w, h = max(xs) - min(xs), max(ys) - min(ys)
            if max(w, h) > 1.5 * min(w, h): self.solide((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, w / 2 - 1.0, h / 2 + 0.7, 'zone-bassin', 0.45)     # le bassin long : ses bouts restaient à portée de pied
            elif len(q) > 16: q = q[::len(q) // 16]
            ext, (cx, cy, zw) = self.EA.bassin(q, 0.45, 0.4, 0.13); self.EA.clore(ext, 0.45, 2.4); self.EA.jet_eau(cx, cy, zw, 3.4)
            if math.dist((cx, cy), (-709, 87)) < 3: JC.vasque(Repere(self.F, cx, cy, 0.0, self.solide))

    def theatre(self, c, mur=13.0, faite=19.0):
        """Premier jet : deux étages de baies cintrées, corniche, comble de zinc bas. À reprendre d'après photos (notables.json)."""
        T = self.F; mx, my = sum(p[0] for p in c) / len(c), sum(p[1] for p in c) / len(c)
        haut = [(mx + (x - mx) * 0.6, my + (y - my) * 0.6) for x, y in c]
        for i, (a, b) in enumerate(zip(c, c[1:] + c[:1])):
            L = math.dist(a, b)
            if L < 0.3: continue
            ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; n = (uy, -ux); q = lambda s, d, z: (a[0] + ux * s + n[0] * d, a[1] + uy * s + n[1] * d, z)
            for z0, z1, d, k in ((0, 1.0, 0.12, 0.9), (1.0, mur - 0.8, 0.0, 1.0), (mur - 0.8, mur, 0.4, 1.05)): T.plan([q(0, d, z0), q(L, d, z0), q(L, d, z1), q(0, d, z1)], PIERRE, (*n, 0), k)
            T.plan([q(0, 0.4, mur - 0.8), q(L, 0.4, mur - 0.8), q(L, 0, mur - 0.8), q(0, 0, mur - 0.8)], PIERRE, (0, 0, -1), 0.85)
            T.plan([q(0, 0.4, mur), q(L, 0.4, mur), q(L, 0, mur), q(0, 0, mur)], PIERRE, (0, 0, 1))
            nb = int(L / 4.0)
            for k in range(nb):
                s, r = L * (k + 0.5) / nb, min(1.2, L / nb * 0.32)
                for z0, z1 in ((1.0, 4.2), (6.4, 9.6)):
                    arc = [q(s + r * math.cos(math.pi * j / 6), 0.04, z1 + r * math.sin(math.pi * j / 6)) for j in range(7)]
                    T.plan([q(s - r, 0.04, z0), q(s + r, 0.04, z0), *arc], VITRE, (*n, 0))
            j = (i + 1) % len(c); T.plan([(*c[i], mur), (*c[j], mur), (*haut[j], faite), (*haut[i], faite)], ZINC, (*n, 0.8))
            self.solide((a[0] + b[0]) / 2 - n[0] * 0.4, (a[1] + b[1]) / 2 - n[1] * 0.4, L / 2, 0.45, 'zone-pavillon', mur, ux, uy)
        for t in oreilles(haut): T.plan([(*haut[i], faite) for i in t], ZINC, (0, 0, 1), 1.05)
        self.remplir(c, mur); self.ombre_poly(c, mur); self.dessines.append(c)

    def _bacs(self, a, b, n):
        """Ce qui barre une rue au bord du cadre : un seul bac et sa haie sur toute la longueur (408 bacs de 3 m coûtaient 9 000 triangles)."""
        L = math.dist(a, b); F, s, _ = self.boite(math.atan2(b[1] - a[1], b[0] - a[0]) - math.pi / 2)((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        F.bloc(-0.45, -L / 2, 0.45, L / 2, 0, 0.72, (186, 180, 168), 'hsnoe'); F.bloc(-0.36, -L / 2 + 0.09, 0.36, L / 2 - 0.09, 0.72, 1.45, (70, 104, 54), 'hsnoe'); s(0.0, 0.0, 0.45, L / 2, 'zone-jardiniere', 1.5)

    def rendre(self):
        sim, vie, mailles, *reste = super().rendre()
        x, y, g = self.s['x'], self.s['y'], self.s['gorge']
        F = ReliefRenvoi(self.O, (1, 1, 1), FC.RENVOI, 0.4)
        RA.barriere(Repere(F, x + 3.45, y, math.pi / 2), -g, g, 0.0); mailles.append(dict(nom='porte', mat='vcFlat', m=F, plans=1))
        B_ = ReliefRenvoi(self.O, (1, 1, 1), FC.RENVOI, 0.4)                     # hors de la porte, le bord vers `champs` est barré
        for a, b in self.bord_est():
            for u, v in ((a, min(b, y - g)), (max(a, y + g), b)):
                if v - u > 1: B_.bloc(x - 6.0, u, x - 5.7, v, 0.0, 0.9, PIERRE, 'hsnoe'); self.solide(x - 5.85, (u + v) / 2, 0.15, (v - u) / 2, 'zone-borne', 0.9)
        mailles.append(dict(nom=self.nom + '-bord', mat='vcFlat', m=B_, plans=1))
        return (sim, vie, mailles, *reste)

    def bord_est(self):
        """Les tronçons (y) où l'aire touche son bord du côté de `champs` (x -606)."""
        r = []
        for a, b in sorted((b[1], b[3]) for b in self.aire if abs(b[2] - (self.s['x'] - 6)) < 1.0):
            if r and a <= r[-1][1]: r[-1][1] = max(r[-1][1], b)
            else: r.append([a, b])
        return r

    def faire_aire(self):
        super().faire_aire()
        x, y, g = self.s['x'], self.s['y'], self.s['gorge']
        for b in self.aire: b[2] = min(b[2], x - 6.0)                           # un seul bord du côté de `champs` ; on n'en sort que par la porte
        self.aire.append([x - 15.0, y - g, x + 3.0, y + g])                      # jusqu'à la porte, 3 m dans `champs`
