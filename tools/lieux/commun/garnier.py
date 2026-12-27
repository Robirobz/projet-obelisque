"""T620 : le palais Garnier en volumes simples, aux cotes du relevé (emprise et `building:part` d'OpenStreetMap : corps, coupole, rotondes,
lanterne) ; l'arrière (administration, cour, cage de scène) vient d'`opera.py`. La façade du sud n'a que ses masses : sept arcades, loggia
à colonnes jumelées, attique, deux groupes dorés. Le détail sculpté est une autre tâche (T623). Cotes : docs/details-garnier.md."""
import math

import fermetures as FR
import opera as OP
import plan_lieu as PLN
from repere import Repere
from zones_outils import Maille

PIERRE, ATTIQUE, CREUX, VERRE, CUIVRE, ZINC, DORE, BRONZE, GLOBE = (214, 203, 180), (205, 192, 166), (92, 84, 72), (58, 60, 64), (126, 160, 142), (132, 142, 138), (204, 166, 72), (52, 62, 54), (238, 232, 214)
H_BAS, H_CORPS = 26.0, 31.0                                                     # terrasses basses et corniche de l'attique (relevé)
FOND = 56.0                                                                     # au-delà (repère d'`opera.py`), les murs sont ceux-ci


def _aire(c): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(c, c[1:] + c[:1])) / 2


def _murs(V, c, z0, z1, coul, garde=lambda a, b: True):
    """Murs debout du contour `c`, vus de dehors ; rend les côtés dessinés."""
    sg = 1 if _aire(c) > 0 else -1; r = []
    for a, b in zip(c, c[1:] + c[:1]):
        L = math.dist(a, b)
        if L < 0.05 or not garde(a, b): continue
        n = (sg * (b[1] - a[1]) / L, -sg * (b[0] - a[0]) / L); V.plan([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], coul, (*n, 0)); r.append((a, b, n))
    return r


def _coiffe(V, c, z0, h, forme, coul):
    """Toit d'une partie : `dome` (quatre assises), `pyramidal`, sinon comble à quatre pentes tronqué ou terrasse."""
    m = (sum(p[0] for p in c) / len(c), sum(p[1] for p in c) / len(c)); A = lambda k, z: [(m[0] + (p[0] - m[0]) * k, m[1] + (p[1] - m[1]) * k, z) for p in c]
    N = [1.0, 0.0] if forme == 'pyramidal' else [math.cos(math.pi / 2 * i / 4) for i in range(5)] if forme == 'dome' else [1.0, 0.72] if h else [1.0]
    Z = [z0, z0 + h] if forme != 'dome' else [z0 + h * math.sin(math.pi / 2 * i / 4) for i in range(5)]
    for (k0, za), (k1, zb) in zip(zip(N, Z), zip(N[1:], Z[1:])):
        P, Q = A(k0, za), A(max(k1, 0.0), zb)
        for i in range(len(c)):
            j = (i + 1) % len(c); vers = (P[i][0] + P[j][0] - 2 * m[0], P[i][1] + P[j][1] - 2 * m[1], 1.0)
            V.plan([P[i], P[j], Q[j], Q[i]] if k1 > 0.02 else [P[i], P[j], (*m, zb)], coul, vers)
    if N[-1] > 0.02:
        P = A(N[-1], Z[-1])
        for i in range(len(c)): V.plan([P[i], P[(i + 1) % len(c)], (*m, Z[-1])], coul, (0, 0, 1))


def _facade(V, a, b, n):
    """Le front du sud, de `a` à `b` (normale `n`) : avant-corps aux bouts, sept arcades, loggia à seize colonnes jumelées, attique, groupes dorés."""
    L = math.dist(a, b); R = Repere(V, *a, math.atan2(b[1] - a[1], b[0] - a[0])); sg = 1 if (-(b[1] - a[1]) * n[0] + (b[0] - a[0]) * n[1]) > 0 else -1
    Q = lambda s0, s1, z0, z1, d, c: R.plan([(s0, sg * d, z0), (s1, sg * d, z0), (s1, sg * d, z1), (s0, sg * d, z1)], c, (0, sg, 0))
    bout = 9.6; pas = (L - 2 * bout) / 7
    def arc(s, l, z0, z1, d, c):
        Q(s - l / 2, s + l / 2, z0, z1 - l / 2, d, c)
        for k in range(3):
            u, w = math.pi / 2 * k / 3, math.pi / 2 * (k + 1) / 3; R.plan([(s - l / 2 * math.cos(u), sg * d, z1 - l / 2 + l / 2 * math.sin(u)), (s + l / 2 * math.cos(u), sg * d, z1 - l / 2 + l / 2 * math.sin(u)), (s + l / 2 * math.cos(w), sg * d, z1 - l / 2 + l / 2 * math.sin(w)), (s - l / 2 * math.cos(w), sg * d, z1 - l / 2 + l / 2 * math.sin(w))][:4 if k < 2 else 3], c, (0, sg, 0))
    for s0 in (0.0, L - bout):                                                   # avant-corps : porte cintrée, baie à fronton courbe, groupe doré
        R.bloc(s0, min(0, sg * 1.1), s0 + bout, max(0, sg * 1.1), 0, H_CORPS + 1.5, PIERRE, 'hsnoe'); arc(s0 + bout / 2, 3.4, 1.6, 8.2, 1.14, CREUX); arc(s0 + bout / 2, 3.0, 11.6, 19.6, 1.14, VERRE)
        arc(s0 + bout / 2, 6.4, 20.6, 26.4, 1.14, ATTIQUE); R.prisme(s0 + bout / 2, sg * 0.2, 2.1, 1.5, H_CORPS + 1.5, H_CORPS + 3.0, 6, PIERRE, True); R.prisme(s0 + bout / 2, sg * 0.2, 1.5, 0.3, H_CORPS + 3.0, H_CORPS + 8.5, 6, DORE)
    for i in range(7):
        s = bout + pas * (i + 0.5); arc(s, 4.0, 1.6, 8.6, 0.06, CREUX); Q(s - 2.3, s + 2.3, 11.4, 20.4, 0.06, CREUX); Q(s - 1.5, s + 1.5, 11.9, 17.2, 0.1, VERRE); R.prisme(s, sg * 0.3, 0.55, 0.55, 17.6, 18.7, 6, DORE, True)
    for i in range(8):                                                           # colonnes jumelées, sur leur stylobate
        for d in (-0.75, 0.75): R.prisme(bout + pas * i + d, sg * 0.75, 0.5, 0.44, 11.2, 20.6, 8, PIERRE)
    R.bloc(bout, min(0, sg * 1.3), L - bout, max(0, sg * 1.3), 9.6, 11.2, PIERRE, 'hsnoe'); R.bloc(bout, min(0, sg * 1.3), L - bout, max(0, sg * 1.3), 20.6, 23.4, PIERRE, 'hbsnoe')
    Q(bout, L - bout, 23.4, H_CORPS - 0.5, 0.05, ATTIQUE); R.bloc(bout, min(0, sg * 0.5), L - bout, max(0, sg * 0.5), H_CORPS - 0.5, H_CORPS, DORE, 'hbsnoe')
    for k in range(8): R.prisme(bout + pas * k if 0 < k < 7 else bout + pas * k + (0.9 if k == 0 else -0.9), sg * 0.4, 0.5, 0.5, 26.0, 27.6, 4, DORE, True)


def batir(B, v, c):
    """Le palais dans le brouillon `B`, à l'emprise `c` du relevé ; rend les pieds de murs [(x0, y0, x1, y1, nx, ny)]."""
    V = B.V; O = B.OP = OP.Opera(Maille(B.FA.soleil.attrs, B.FA.soleil.fixes), *v['axe']); R = O.R
    G = O.administration(); O.scene(); O.cour(); pieds = [(*R.p(*a), *R.p(*b)) for a, b in zip(G, G[1:])] + [(*R.p(-9.9, -24.5), *R.p(9.9, -24.5))]
    pieds = [(*q, (q[3] - q[1]) / math.dist(q[:2], q[2:]), -(q[2] - q[0]) / math.dist(q[:2], q[2:])) for q in pieds]
    yo = lambda p: -(p[0] - R.x) * R.s + (p[1] - R.y) * R.c; devant = lambda a, b: (yo(a) + yo(b)) / 2 > FOND
    pieds += [(*a, *b, *n) for a, b, n in _murs(V, c, 0.0, H_BAS, PIERRE, devant)]
    Rp = Repere(V, R.x, R.y, R.rot)                                              # pignon de la cage de scène côté salle, que l'arrière ne montre pas
    Rp.plan([(-28.2, 60.9, H_BAS), (28.2, 60.9, H_BAS), (28.2, 60.9, 45.2), (-28.2, 60.9, 45.2)], PIERRE, (0, 1, 0)); Rp.plan([(-28.2, 60.9, 45.2), (28.2, 60.9, 45.2), (0, 60.9, 57.9)], PIERRE, (0, 1, 0))
    front = None
    for p in B.d.get('parties', []):
        s = [tuple(q) for q in p['s']]; s = s[:-1] if s[0] == s[-1] else s; h, z0, hr, forme = float(p['height']), float(p.get('min_height', 0)), float(p.get('roof:height', 0)), p.get('roof:shape', '')
        if not any(math.dist(q, c[0]) < 200 and yo(q) > 0 for q in s) or h <= H_BAS or forme == 'gabled': continue
        coul = DORE if z0 >= 50 else CUIVRE if forme == 'dome' and h > 45 else ZINC
        M = _murs(V, s, max(z0, H_BAS), h - hr, DORE if z0 >= 50 else PIERRE, devant if z0 < 1 else lambda a, b: True); _coiffe(V, s, h - hr, hr, forme, coul)
        if z0 < 1 and abs(h - 35) < 0.1: front = max(M, key=lambda m: yo(m[0]) + yo(m[1]) + 0.2 * math.dist(m[0], m[1]))
    if front: _facade(V, *front)
    return pieds


def ceinture(B, u, w):
    """La balustrade de pierre qui ceint le palais, ses dés et ses candélabres de bronze, de `u` à `w` ; barrière de ville sur la chaussée."""
    L = math.dist(u, w); m = max(1, round(L / 0.5)); P = lambda s: (u[0] + (w[0] - u[0]) * s / L, u[1] + (w[1] - u[1]) * s / L); r = [bool(B.p.lire(B.p.chaussee, *P(L * (i + 0.5) / m))) for i in range(m)]; deb = 0
    for i in range(1, m + 1):
        if i < m and r[i] == r[deb]: continue
        a, b = P(L * deb / m), P(L * i / m); l = math.dist(a, b); route = r[deb]; deb = i
        if route: FR.fermer(B.F, B.solide, lambda x, y: True, a, b, lambda x, y: None, B.FERMETURE_LEGERE); continue
        R = Repere(B.V, *a, math.atan2(b[1] - a[1], b[0] - a[0])); R.bloc(0, -0.22, l, 0.22, 0.0, 0.24, PIERRE, 'hsnoe'); R.bloc(0, -0.14, l, 0.14, 0.24, 0.92, ATTIQUE, 'sn'); R.bloc(0, -0.24, l, 0.24, 0.92, 1.08, PIERRE, 'hbsnoe')
        for k in range(max(1, round(l / 6.5))):
            s = l * (k + 0.5) / max(1, round(l / 6.5))
            if l < 1.2 or any(PLN.dans_boite(q, *R.p(s + i, j)) for q in B.aire for i in (-0.5, 0.5) for j in (-0.5, 0.5)): continue      # jamais un dé dans le passage
            R.bloc(s - 0.42, -0.42, s + 0.42, 0.42, 0.0, 1.5, PIERRE, 'hsnoe'); R.prisme(s, 0, 0.16, 0.07, 1.5, 3.9, 6, BRONZE); R.prisme(s, 0, 0.3, 0.3, 3.9, 4.5, 6, GLOBE, True)
