"""T826, `notredame` : le brouillon, plus les volumes de genre `masses` de la fiche (la cathédrale en masses nues, cotes du relevé, en attendant
ses pièces). Tout y est en repère du jeu : `blocs` [x0, y0, x1, y1, z0, z1, teinte], `toits` [x0, y0, x1, y1, z0, faîte, sens `x` ou `y`, teinte],
`pans` [x, y, r0, r1, z0, z1, côtés, teinte] (chevet, flèche), `disques` [x, y, z, rayon, teinte] (face ouest : la rose)."""
import json, math, os

import brouillon as B
import caches as CA
from repere import Repere


class NotreDame(B.Brouillon):
    def volume_nu(self, v):
        if v['genre'] != 'masses': return super().volume_nu(v)
        d = Repere(self.F, *self.rl.lieu(0.0, 0.0), -self.rl.a); C = v['teintes']
        for x0, y0, x1, y1, z0, z1, c in v['blocs']:
            d.bloc(x0, y0, x1, y1, z0, z1, C[c])
            coins = [self.rl.lieu(*q) for q in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; xs, ys = zip(*coins)
            if z0 == 0: self.O.boite(min(xs), min(ys), max(xs), max(ys), 0, z1); self.ombre_poly(coins, z1)
        for x0, y0, x1, y1, z0, z1, sens, c in v.get('toits', []):
            if sens == 'x': a, b, e, f, g, h = (x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)
            else: a, b, e, f, g, h = (x1, y0), (x1, y1), (x0, y1), (x0, y0), ((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)
            P = lambda q, z=z0: (q[0], q[1], z)
            for pts in ([P(a), P(b), P(h, z1), P(g, z1)], [P(e), P(f), P(g, z1), P(h, z1)]): d.plan(pts, C[c], (0, 0, 1))
            for pts, vers in (([P(a), P(f), P(g, z1)], (g[0] - h[0], g[1] - h[1], 0)), ([P(b), P(e), P(h, z1)], (h[0] - g[0], h[1] - g[1], 0))): d.plan(pts, C['pierre'], vers)
        for x, y, r0, r1, z0, z1, n, c in v.get('pans', []): d.prisme(x, y, r0, r1, z0, z1, n, C[c], True, math.pi / n)
        for x, y, z, r, c in v.get('disques', []):
            q = [(x, y + r * math.cos(i * math.pi / 8), z + r * math.sin(i * math.pi / 8)) for i in range(16)]
            for i in range(1, 15): d.plan([q[0], q[i], q[i + 1]], C[c], (-1, 0, 0))


def construire(nom, fiche):
    f = os.path.join(B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    sim, vie, mailles, *reste = NotreDame(nom, fiche, json.load(open(f, encoding='utf-8'))).rendre(); return (sim, vie, CA.retirer(nom, mailles), *reste)
