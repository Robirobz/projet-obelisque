"""T826, étape 1 : les masses qui bordent le parvis de `notredame` (Hôtel-Dieu, préfecture, presbytère), genre `masse` de `style.volumes`.

Le mur suit le contour du relevé, arête par arête, donc le solide du joueur ; `parties` donne à chaque corps son égout et son faîte
(OpenCities), `niveaux` ses rangs de fenêtres. Fenêtres à plat, cadre clair et verre sombre : leur dessin vrai vient à une étape suivante.
La pierre va dans le maillage de la cathédrale (même tuile, même appel), l'ardoise dans les couleurs de sommet du lieu."""
import math

from cathedrale import Face
from repere import bandes

ARDOISE, VERRE, LINTEAU = (92, 96, 104), (92, 94, 96), (40, 40, 42)


def aire_signee(c): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(c, c[1:] + c[:1])) / 2


class Masse:
    """`P` reçoit la pierre, `V` l'ardoise, `O` les occulteurs ; `rl` passe du jeu au lieu ; `v` : l'entrée de `style.volumes`."""
    def __init__(self, P, V, O, plan, rl, v):
        self.P, self.V, self.O, self.plan, self.rl, self.v = P, V, O, plan, rl, v
        self.teinte = tuple(v.get('teinte', (208, 199, 181)))
        self.parties = [(self.boite(q[:4]), *q[4:]) for q in v['parties']]; self.murs = []

    def boite(self, q):
        a, b = self.rl.lieu(*q[:2]), self.rl.lieu(*q[2:]); return min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])

    def egout(self, x, y): return next((h for (a, b, c, d), h, *_ in self.parties if a <= x <= c and b <= y <= d), self.v['haut'])

    def batir(self, contours):
        """Rend les emprises à ombrer au sol ; `self.murs` : les arêtes vues, à donner à `murs_sol`."""
        r = []
        for c in contours:
            if aire_signee(c) < 0: c = c[::-1]
            for a, b in zip(c, c[1:] + c[:1]): self.mur(a, b)
            xs = [q[0] for q in c]
            for xm, a, b in bandes(c, 4.0, min(xs), max(xs)):
                # par tranches de 6 m, à l'égout de leur corps ; en dedans du mur : une façade en biais se serait ombrée elle-même
                n = max(1, round((b - a) / 6))
                for i in range(n):
                    u, w = a + 0.4 + (b - a - 0.8) * i / n, a + 0.4 + (b - a - 0.8) * (i + 1) / n
                    self.O.boite(max(xm - 2, min(xs) + 0.4), u, min(xm + 2, max(xs) - 0.4), w, 0, self.egout(xm, (u + w) / 2))
            r.append((c, self.v['haut']))
        for q in self.parties: r += self.corps(*q)
        return r

    def mur(self, a, b):
        L = math.dist(a, b)
        if L < 0.15: return
        t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (t[1], -t[0])
        if not self.plan.se_voit((*a, *b, *n)): return
        self.murs.append((*a, *b, *n)); h = self.egout((a[0] + b[0]) / 2 - n[0] * 0.7, (a[1] + b[1]) / 2 - n[1] * 0.7); F = Face(self.P, *a, *t, *n); T = self.teinte
        F.quad(0, L, 0, h, 0, T, ps=14, pz=9)
        if L < 1.2: return
        F.bloc(0, L, 0, 0.45, h - 0.55, h, 'ab', T, 1.03); F.bloc(0, L, 0, 0.12, 0, 1.0, 'ah', T, 0.9)
        for z in self.v.get('cordons', []):
            if z < h - 2: F.bloc(0, L, 0, 0.2, z, z + 0.35, 'ab', T, 1.02)
        X, Y = self.rl.jeu((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); q = self.v.get('pres'); pres = not q or q[0] <= X <= q[2] and q[1] <= Y <= q[3]      # au-delà, on ne les voit que de loin : sans cadre, sans cintre
        n_ = int(L / self.v.get('pas', 3.8) + 0.3)
        for i in range(n_):
            s = L * (i + 0.5) / n_
            for z0, z1, w, cintre in self.v['niveaux']:
                if z1 > h - 0.8: continue
                if pres: F.quad(s - w / 2 - 0.22, s + w / 2 + 0.22, z0 - 0.25, z1 + 0.25, 0.05, T, 1.08)
                if cintre and pres: F.fenetre(s, w, z0, z1 - w / 2, z1, 0.05, VERRE, 0.9, 2)
                else: F.quad(s - w / 2, s + w / 2, z0, z1, 0.12, VERRE, 0.9)
                if pres:                                                          # l'ombre du linteau sur le verre, un montant et une traverse : sans eux la fenêtre se lit comme un trou noir
                    h_ = z1 - w / 2 if cintre else z1; F.quad(s - w / 2, s + w / 2, h_ - 0.45, h_, 0.15, LINTEAU); F.quad(s - 0.05, s + 0.05, z0, h_, 0.18, T, 0.9); F.quad(s - w / 2, s + w / 2, z0 + 0.55 * (h_ - z0), z0 + 0.55 * (h_ - z0) + 0.1, 0.18, T, 0.9)

    def corps(self, q, egout, faite, retrait):
        """Un corps : ses murs au-dessus des voisins plus bas, puis son toit d'ardoise à quatre pans, en retrait de `retrait` à son faîte."""
        x0, y0, x1, y1 = q; bas = self.v['haut']; T = self.teinte; E = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; e = min(retrait, (x1 - x0) / 2, (y1 - y0) / 2); H = [(x0 + e, y0 + e), (x1 - e, y0 + e), (x1 - e, y1 - e), (x0 + e, y1 - e)]
        for i in range(4):
            a, b, c, d = E[i], E[(i + 1) % 4], H[(i + 1) % 4], H[i]; n = (b[1] - a[1], a[0] - b[0])
            if egout > bas: self.P.plan([(*a, bas - 0.5), (*b, bas - 0.5), (*b, egout), (*a, egout)], T, (*n, 0), 0.97)
            L = math.dist(a, b); m = max(1, round(L / 16)); P = lambda u, w, k: (u[0] + (w[0] - u[0]) * k, u[1] + (w[1] - u[1]) * k)
            for j in range(m):
                p = [P(a, b, j / m), P(a, b, (j + 1) / m), P(d, c, (j + 1) / m), P(d, c, j / m)]; k = (1.0, 0.95, 1.03)[(i + j) % 3]
                self.V.plan([(*p[0], egout), (*p[1], egout), (*p[2], faite)] + ([(*p[3], faite)] if math.dist(p[2], p[3]) > 0.05 else []), ARDOISE, (*n, L * 0.6), k)
        if e < min(x1 - x0, y1 - y0) / 2 - 0.05: self.V.plan([(*c, faite) for c in H], ARDOISE, (0, 0, 1))
        self.O.boite(x0 + e, y0 + e, x1 - e, y1 - e, egout - 1, faite)
        return [(E, egout), (H, faite)]
