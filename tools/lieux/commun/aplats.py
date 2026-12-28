"""T709 : les commerces d'un voisin, vus de l'autre côté d'une porte fermée : panneau, glace et bandeau en aplats de la couleur de la vraie devanture,
à sa place et à sa largeur ; entre eux, au besoin, un rez-de-chaussée de pierre à croisées. Aucune texture, six triangles par commerce ; ils partent avec le
bout fermé quand le voisin se montre."""
import math

import fiches
import raccord as RA
from repere import RepereLieu

GLACE, NEUTRE, PIERRE, CROISEE = (44, 50, 56), (72, 66, 60), (250, 240, 218), (54, 62, 76)
GLACES = {'europe': (52, 46, 92), 'oyshana-v': (92, 28, 62), 'starbrick': (150, 104, 74), 'seze': (148, 128, 100)}       # les vitrines qui font tache de loin


def couleurs():
    """La teinte de chaque devanture de `vignon` : son caisson, sinon son store."""
    import boutiques_vignon as BV
    return {q[3]: q[8].get('c') or q[8].get('st') or NEUTRE for q in reversed(BV.LISTE) if q[4] is not None}


def poser(F, nom, boites):
    """Dans `F`, les devantures du lieu `nom` dont le milieu tombe dans une des `boites` [x0, y0, x1, y1] (repère du jeu), sur le front du relevé le plus proche."""
    st = fiches.fiches()[nom]['paquet']['style']; R = RepereLieu(*st['repere']); C = couleurs(); fronts = [q[:6] for q in RA.lire(nom)['rangees']]; n = 0
    for (lx, ly), large, cle, *_ in st['commerces']:
        x, y = R.jeu(lx, ly)
        if not any(a <= x <= c and b <= y <= d for a, b, c, d in boites): continue
        def ecart(q):
            L = math.dist(q[:2], q[2:4]); s = ((x - q[0]) * (q[2] - q[0]) + (y - q[1]) * (q[3] - q[1])) / L; return math.hypot(x - q[0] - (q[2] - q[0]) * min(L, max(0, s)) / L, y - q[1] - (q[3] - q[1]) * min(L, max(0, s)) / L)
        x0, y0, x1, y1, nx, ny = q = min(fronts, key=ecart)
        if ecart(q) > 1.5: continue
        L = math.dist((x0, y0), (x1, y1)); tx, ty = (x1 - x0) / L, (y1 - y0) / L; s = (x - x0) * tx + (y - y0) * ty; a, b = max(0.1, s - large / 2), min(L - 0.1, s + large / 2); c = C.get(cle, NEUTRE)
        def pan(sa, sb, z0, z1, pr, teinte): F.plan([(x0 + tx * v + nx * pr, y0 + ty * v + ny * pr, z) for v, z in ((sa, z0), (sb, z0), (sb, z1), (sa, z1))], teinte, (nx, ny, 0))
        pan(a, b, 0.02, 4.0, 0.12, c); pan(a + 0.35, b - 0.35, 0.5, 2.95, 0.15, GLACES.get(cle, GLACE)); pan(a + 0.25, b - 0.25, 3.15, 3.8, 0.15, tuple(min(255, round(v * 1.18 + 10)) for v in c)); n += 1
    return n


def rez(F, x0, y0, x1, y1, nx, ny, pas=3.4):
    """Le rez-de-chaussée de pierre d'un front, à croisées ; les commerces de `poser` passent devant."""
    L = math.dist((x0, y0), (x1, y1)); tx, ty = (x1 - x0) / L, (y1 - y0) / L; n = max(1, round(L / pas))
    def pan(sa, sb, z0, z1, pr, teinte): F.plan([(x0 + tx * v + nx * pr, y0 + ty * v + ny * pr, z) for v, z in ((sa, z0), (sb, z0), (sb, z1), (sa, z1))], teinte, (nx, ny, 0))
    pan(0.02, L - 0.02, 0.02, 4.0, 0.08, PIERRE)
    for i in range(n): m = L * (i + 0.5) / n; pan(m - 0.62, m + 0.62, 1.1, 3.2, 0.1, CROISEE)


def vitre(F, x, y, l, teinte):
    """Une devanture sans nom sur un front tourné au sud, de `x` à `x + l`."""
    for a, b, z0, z1, pr, c in ((0, l, 0.02, 3.9, 0.12, teinte), (0.3, l - 0.3, 0.7, 3.2, 0.15, GLACE)): F.plan([(x + v, y - pr, z) for v, z in ((a, z0), (b, z0), (b, z1), (a, z1))], c, (0, -1, 0))
