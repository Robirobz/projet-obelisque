"""Ce qui meuble la rue de Rivoli (T502, étape 2), d'après les photos de mai 2025 et d'octobre 2026 : lampadaires à deux lanternes, entrées de métro à tiges de
fonte, arrêts de bus, vélos en libre service, bornes et chaînes de Jeanne d'Arc, drapeaux de l'hôtel, trémie de l'avenue, colonne au bout de Castiglione."""
import math

import boutiques as BO
import enseignes_rue as ER
import mobilier_rue as MR
from repere import Repere
from silhouettes import teinte
from zones_outils import SLAB_H

FONTE, VERT_M, GRANIT, PIERRE, VERRE = (40, 46, 46), (58, 104, 78), (176, 166, 146), (206, 198, 178), (236, 230, 206)
ER.RUE['metro'] = ER.E('MÉTROPOLITAIN', (226, 206, 120), (44, 92, 62), 'plume', 0.2, 0.16); ER.RUE['bus'] = ER.E('BUS', (24, 96, 140), ER.BLANC, 'baton', 0.3, 0.3)
FER = ((20.0, 64.0), (20.0, 78.5))                                           # entrées de la station, au ras de la grille du jardin (OpenStreetMap)
ARRETS = {'rivoli': ((0.55, -192.6),), 'rohan': ((0.55, 185.0),)}
TREMIE = (25.6, 217.0, 38.5, 231.6)                                          # chaussée ouverte devant la terrasse : x0, y0, x1, y1
PENTE = 0.26


def candelabre(m, loin=False):
    """Lampadaire de la rue (photo) : haut socle à huit pans mouluré, fût cannelé, deux bras en volute et leurs lanternes à couronne ; 5,6 m. Les bras sont en y."""
    p = lambda x, y, r0, r1, z0, z1, n=6, c=FONTE: m.prisme(x, y, r0, r1, z0, z1, n, c)
    if loin:
        p(0, 0, 0.24, 0.18, 0, 1.7, 4); p(0, 0, 0.09, 0.05, 1.7, 4.9, 3)
        for s in (-1, 1): m.bloc(-0.03, min(0, s * 0.62), 0.03, max(0, s * 0.62), 4.16, 4.24, FONTE, 'hoe'); p(0, s * 0.62, 0.12, 0.24, 4.3, 4.88, 4, VERRE); p(0, s * 0.62, 0.29, 0.0, 4.88, 5.35, 4)
        return
    for r0, r1, z0, z1, n in ((0.34, 0.34, 0, 0.16, 8), (0.3, 0.24, 0.16, 0.36, 8), (0.21, 0.19, 0.36, 1.3, 8), (0.27, 0.27, 1.3, 1.42, 8), (0.2, 0.1, 1.42, 1.7, 8), (0.1, 0.18, 1.7, 1.94, 8), (0.18, 0.08, 1.94, 2.2, 8), (0.075, 0.055, 2.2, 4.4, 6), (0.1, 0.1, 3.3, 3.38, 6), (0.055, 0.02, 4.4, 5.15, 5), (0.07, 0.0, 5.15, 5.4, 4)): p(0, 0, r0, r1, z0, z1, n)
    for s in (-1, 1):
        A = [(0.05, 3.55), (0.26, 3.72), (0.46, 3.95), (0.62, 4.22)]
        for (a, u), (b, v) in zip(A, A[1:]): m.plan([(-0.028, s * a, u), (-0.028, s * b, v), (-0.028, s * b, v + 0.06), (-0.028, s * a, u + 0.06)], FONTE, (-1, 0, 0)); m.plan([(0.028, s * a, u), (0.028, s * b, v), (0.028, s * b, v + 0.06), (0.028, s * a, u + 0.06)], FONTE, (1, 0, 0)); m.plan([(-0.028, s * a, u + 0.06), (0.028, s * a, u + 0.06), (0.028, s * b, v + 0.06), (-0.028, s * b, v + 0.06)], FONTE, (0, 0, 1))
        m.bloc(-0.02, min(0, s * 0.5), 0.02, max(0, s * 0.5), 4.3, 4.34, FONTE, 'hboe'); y = s * 0.62; p(0, y, 0.05, 0.14, 4.18, 4.3, 5); p(0, y, 0.12, 0.24, 4.3, 4.86, 6, VERRE); p(0, y, 0.29, 0.25, 4.86, 4.94); p(0, y, 0.24, 0.1, 4.94, 5.14); p(0, y, 0.09, 0.0, 5.14, 5.36, 4)


def metro(R, x, y, long=4.2, large=1.75):
    """Entrée à tiges de fonte verte : balustrade à cartouches, deux tiges à lampe rouge, l'enseigne entre elles ; l'escalier s'enfonce en marches de plus en plus sombres."""
    F, Z = R.F, SLAB_H; x0, x1, y0, y1 = x - large / 2, x + large / 2, y - long / 2, y + long / 2
    F.bloc(x0 - 0.12, y0, x0, y1, 0, 0.42, GRANIT); F.bloc(x1, y0, x1 + 0.12, y1, 0, 0.42, GRANIT); F.bloc(x0 - 0.12, y1, x1 + 0.12, y1 + 0.12, 0, 0.42, GRANIT)
    for k in range(9): F.plan([(x0, y0 + k * long / 9, Z + 0.012), (x1, y0 + k * long / 9, Z + 0.012), (x1, y0 + (k + 0.72) * long / 9, Z + 0.012), (x0, y0 + (k + 0.72) * long / 9, Z + 0.012)], teinte((150, 146, 138), max(0.1, 0.95 - 0.13 * k)), (0, 0, 1)); F.plan([(x0, y0 + (k + 0.72) * long / 9, Z + 0.012), (x1, y0 + (k + 0.72) * long / 9, Z + 0.012), (x1, y0 + (k + 1) * long / 9, Z + 0.012), (x0, y0 + (k + 1) * long / 9, Z + 0.012)], (28, 28, 28), (0, 0, 1))
    def garde(a, b, n):
        for i in range(n):
            p, q = ([a[j] + (b[j] - a[j]) * (i + e) / n for j in (0, 1)] for e in (0.06, 0.94)); nx, ny = b[1] - a[1], a[0] - b[0]; l = math.hypot(nx, ny); N = (nx / l, ny / l, 0)
            for g in (1, -1): e = 0.02 * g; f = [(p[0] + N[0] * e, p[1] + N[1] * e), (q[0] + N[0] * e, q[1] + N[1] * e)]; F.plan([(*f[0], 0.62), (*f[1], 0.62), (*f[1], 1.0), (*f[0], 1.0)], VERT_M if i % 2 == 0 else teinte(VERT_M, 0.8), (N[0] * g, N[1] * g, 0)); [F.plan([(*f[0], z), (*f[1], z), (*f[1], z + 0.05), (*f[0], z + 0.05)], VERT_M, (N[0] * g, N[1] * g, 0)) for z in (0.48, 1.1)]
            F.prisme(*p, 0.035, 0.035, 0.42, 1.18, 4, VERT_M)
    garde((x0 - 0.06, y0), (x0 - 0.06, y1), 5); garde((x1 + 0.06, y0), (x1 + 0.06, y1), 5); garde((x0, y1 + 0.06), (x1, y1 + 0.06), 2)
    for s, u in ((1, x0 - 0.06), (-1, x1 + 0.06)):
        T = [(u, y0, 0.0), (u, y0, 1.6), (u - s * 0.08, y0, 2.9), (u + s * 0.02, y0 - 0.1, 3.6), (u + s * 0.22, y0 - 0.32, 3.85)]
        for k, (a, b) in enumerate(zip(T, T[1:])):
            w = (0.09, 0.06, 0.05, 0.035)[k]
            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)): px, py = -dy, dx; F.plan([(a[0] + (dx + px) * w, a[1] + (dy + py) * w, a[2]), (a[0] + (dx - px) * w, a[1] + (dy - py) * w, a[2]), (b[0] + (dx - px) * w * 0.8, b[1] + (dy - py) * w * 0.8, b[2]), (b[0] + (dx + px) * w * 0.8, b[1] + (dy + py) * w * 0.8, b[2])], VERT_M, (dx, dy, 0))
        F.prisme(u + s * 0.22, y0 - 0.34, 0.05, 0.15, 3.42, 3.62, 6, (226, 92, 40)); F.prisme(u + s * 0.22, y0 - 0.34, 0.15, 0.05, 3.62, 3.86, 6, (240, 130, 60))
    for g in (1, -1): D = BO.Devanture(R.BO.E[-1], *(((x1, y0), (x0, y0)) if g > 0 else ((x0, y0), (x1, y0))), R.BO); D.mur(0.04, large - 0.04, 2.5, 2.98, 0.03, 'ens-metro')
    F.bloc(x0, y0 - 0.02, x1, y0 + 0.02, 2.98, 3.03, VERT_M, 'hsnb'); F.bloc(x0, y0 - 0.02, x1, y0 + 0.02, 2.45, 2.5, VERT_M, 'hsnb'); R.solide(x, y, large / 2 + 0.15, long / 2 + 0.1, 'zone-edicule', 1.2)


def arret(R, x, y):
    """Arrêt de bus : mât gris, disque de ligne et plan ; le trottoir du nord n'a qu'un mètre, il n'y tient pas d'abri."""
    F = R.F; F.prisme(x, y, 0.045, 0.045, 0, 2.9, 5, (70, 76, 80)); F.bloc(x - 0.05, y + 0.05, x + 0.05, y + 0.5, 1.0, 2.0, (232, 232, 226)); F.bloc(x - 0.055, y + 0.08, x + 0.055, y + 0.47, 1.06, 1.5, (196, 210, 216), 'oe')
    for a, b in (((x + 0.05, y - 0.02), (x + 0.05, y + 0.62)), ((x - 0.05, y + 0.62), (x - 0.05, y - 0.02))): BO.Devanture(R.BO.E[-1], a, b, R.BO).mur(0, 0.64, 2.4, 2.75, 0.0, 'ens-bus')
    F.bloc(x - 0.045, y - 0.02, x + 0.045, y + 0.62, 2.36, 2.4, (24, 96, 140), 'hbsnoe'); F.bloc(x - 0.045, y - 0.02, x + 0.045, y + 0.62, 2.75, 2.79, (24, 96, 140), 'hbsnoe'); R.solide(x, y + 0.25, 0.08, 0.32, 'zone-arret', 2.9)


def lettres(R, x, y, texte='BUS', h=1.7, l=0.62):
    """Mot peint sur la chaussée, lu en remontant la voie vers l'ouest : `h` m le long de la rue."""
    G = {'B': [((0, 0), (0, 1)), ((0, 1), (0.8, 0.95)), ((0.8, 0.95), (0.8, 0.58)), ((0, 0.52), (0.85, 0.52)), ((0.9, 0.48), (0.9, 0.05)), ((0, 0), (0.88, 0.02))], 'U': [((0, 1), (0, 0.12)), ((0, 0.04), (0.9, 0.04)), ((0.9, 0.12), (0.9, 1))], 'S': [((0.9, 0.96), (0, 0.96)), ((0, 0.92), (0, 0.55)), ((0, 0.5), (0.9, 0.5)), ((0.9, 0.46), (0.9, 0.08)), ((0.9, 0.04), (0, 0.04))]}
    for i, c in enumerate(texte):
        for a, b in G[c]: p = lambda q: (x - (i - (len(texte) - 1) / 2) * (l + 0.24) + l / 2 - q[0] * l, y - q[1] * h); R.traits.append((p(a), p(b), 0.075, False))


def velos(R, x, y0, n, c=((70, 150, 130), (60, 130, 170))):
    """Station de vélos : bornettes basses et cycles rangés de biais, sans marque."""
    D = MR.deux_roues(R.F)
    for i in range(n): y = y0 + i * 1.1; R.F.bloc(x - 0.95, y - 0.09, x - 0.72, y + 0.09, 0, 0.74, (92, 98, 100)); D.velo(x, y, False, c[i % 3 == 0])
    R.solide(x, y0 + (n - 1) * 0.55, 1.1, (n - 1) * 0.55 + 0.35, 'zone-velos', 1.0)


def drapeaux(R, F, S, z=6.6):
    """Drapeaux d'une façade d'hôtel sur `F`, aux abscisses `S` : hampe inclinée, toile pendante à trois bandes."""
    T = Repere(R.F, *F.a, math.atan2(F.t[1], F.t[0])); g = -1 if F.n[0] * -F.t[1] + F.n[1] * F.t[0] < 0 else 1
    for i, s in enumerate(S):
        C = (((40, 60, 130), (238, 236, 230), (196, 42, 48)), ((44, 74, 150),) * 3, ((60, 120, 90), (238, 236, 230), (196, 42, 48)))[i % 3]; T.bloc(s - 0.03, min(0.3 * g, 1.9 * g), s + 0.03, max(0.3 * g, 1.9 * g), z + 1.0, z + 1.07, (222, 214, 196), 'hbsnoe')
        for k in range(3): a, b = sorted(((0.5 + 0.45 * k) * g, (0.95 + 0.45 * k) * g)); T.bloc(s - 0.02, a, s + 0.02, b, z - 0.35 + 0.05 * k, z + 1.0, C[k], 'oe')


def fleurs(R, F, S, z=6.35):
    """Jardinières de géraniums posées au pied du garde-corps."""
    T = Repere(R.F, *F.a, math.atan2(F.t[1], F.t[0])); g = -1 if F.n[0] * -F.t[1] + F.n[1] * F.t[0] < 0 else 1
    for s in S: a, b = sorted((0.82 * g, 1.02 * g)); T.bloc(s - 0.6, a, s + 0.6, b, z, z + 0.2, (70, 84, 60), 'bsnoe'); T.bloc(s - 0.62, a - 0.05, s + 0.62, b + 0.05, z + 0.2, z + 0.46, (196, 48, 58), 'hsnoe')


def chaines(R, cx, cy):
    """Bornes de granit et chaînes autour du refuge de la statue."""
    F = R.F; Q = [(cx + sx * 3.9, cy + sy * 1.95) for sx, sy in ((-1, -1), (-0.33, -1), (0.33, -1), (1, -1), (1, 1), (0.33, 1), (-0.33, 1), (-1, 1))]
    for (x, y), (u, v) in zip(Q, Q[1:] + Q[:1]):
        F.prisme(x, y, 0.13, 0.11, 0, 0.72, 6, GRANIT); F.prisme(x, y, 0.11, 0.0, 0.72, 0.84, 6, GRANIT); P = [(x + (u - x) * k / 4, y + (v - y) * k / 4, 0.62 - 0.9 * (k / 4) * (1 - k / 4)) for k in range(5)]; L = math.dist((x, y), (u, v)); n = ((v - y) / L, -(u - x) / L, 0)
        for a, b in zip(P, P[1:]): [F.plan([(*a[:2], a[2] - 0.03), (*b[:2], b[2] - 0.03), (*b[:2], b[2] + 0.03), (*a[:2], a[2] + 0.03)], (54, 52, 50), tuple(g * w for w in n)) for g in (1, -1)]


def tremie(R):
    """L'avenue qui plonge sous la terrasse : vraie rampe sous le niveau du sol, murs de soutènement, garde-corps, bouche noire et son linteau."""
    F = R.F; x0, y0, x1, y1 = TREMIE; X = x1 + 9.0; z = lambda x: -(x - x0) * PENTE; n = 5
    for i in range(n):
        a, b = x0 + (X - x0) * i / n, x0 + (X - x0) * (i + 1) / n; k = 1 if b < x1 else 0.45 if a < x1 + 3 else 0.2
        F.plan([(a, y0, z(a)), (b, y0, z(b)), (b, y1, z(b)), (a, y1, z(a))], teinte((96, 96, 98), k), (0, 0, 1)); h = 0.0 if a < x1 else -0.2
        for y, s in ((y0, 1), (y1, -1)): F.plan([(a, y, z(a)), (b, y, z(b)), (b, y, h), (a, y, h)], teinte((168, 160, 142), k), (0, s, 0))
        F.plan([(a + 0.6, (y0 + y1) / 2 - 0.07, z(a + 0.6) + 0.02), (b - 0.6, (y0 + y1) / 2 - 0.07, z(b - 0.6) + 0.02), (b - 0.6, (y0 + y1) / 2 + 0.07, z(b - 0.6) + 0.02), (a + 0.6, (y0 + y1) / 2 + 0.07, z(a + 0.6) + 0.02)], teinte((226, 224, 214), k), (0, 0, 1))
    F.plan([(X, y0, z(X)), (X, y1, z(X)), (X, y1, 0.2), (X, y0, 0.2)], (14, 14, 15), (-1, 0, 0)); F.plan([(x1, y0, -0.02), (X, y0, -0.02), (X, y1, -0.02), (x1, y1, -0.02)], (40, 38, 36), (0, 0, -1))
    F.bloc(x1 - 0.5, y0 - 0.5, x1 + 0.1, y1 + 0.5, -0.35, 1.0, PIERRE, 'ohbsn'); F.bloc(x1 - 0.62, y0 - 0.6, x1 + 0.1, y1 + 0.6, 1.0, 1.18, (214, 207, 188), 'ohb')
    for y, s in ((y0, -1), (y1, 1)): F.bloc(x0 + 0.4, min(y, y + s * 0.3), x1, max(y, y + s * 0.3), 0, 0.42, PIERRE, 'ohsn'); R.G.bande((x0 + 0.4, y + s * 0.15), (x1, y + s * 0.15), 0.42, 1.42, 'balcon', [0.9] * 3, dos=[0.8] * 3)


def colonne(m, x, y, z=0.0):
    """La colonne de bronze de la place voisine, vue au bout de la rue de Castiglione : piédestal, fût à spirale, statue ; 44 m."""
    V, C = (88, 108, 98), (104, 122, 108); m.bloc(x - 2.9, y - 2.9, x + 2.9, y + 2.9, 0, 6.0, V); m.bloc(x - 3.2, y - 3.2, x + 3.2, y + 3.2, 6.0, 6.7, C)
    for k in range(10): m.prisme(x, y, 1.95 - 0.03 * k, 1.93 - 0.03 * k, 6.7 + 2.9 * k, 9.3 + 2.9 * k, 10, V if k % 2 else C); m.prisme(x, y, 2.05 - 0.03 * k, 2.05 - 0.03 * k, 9.3 + 2.9 * k, 9.6 + 2.9 * k, 10, teinte(V, 0.8))
    m.bloc(x - 2.4, y - 2.4, x + 2.4, y + 2.4, 35.7, 36.7, C); m.prisme(x, y, 1.3, 1.2, 36.7, 39.6, 8, V); m.prisme(x, y, 1.2, 0.3, 39.6, 40.6, 8, V); m.prisme(x, y, 0.55, 0.62, 40.6, 42.6, 6, V); m.prisme(x, y, 0.6, 0.25, 42.6, 43.4, 6, V); m.prisme(x, y, 0.24, 0.2, 43.4, 44.0, 5, V)


def eglise(m, x, y0, y1):
    """Façade à deux ordres et fronton de l'église du bout de la rue Saint-Roch, tournée vers la Seine."""
    c = (212, 202, 180); L = y1 - y0; m.bloc(x - 1.2, y0, x, y1, 0, 12.5, c, 'esn'); m.bloc(x - 1.2, y0, x + 0.5, y1, 12.5, 13.6, teinte(c, 1.05), 'esnhb'); m.bloc(x - 1.2, y0 + 3, x, y1 - 3, 13.6, 22.5, c, 'esn'); m.bloc(x - 1.2, y0 + 3, x + 0.5, y1 - 3, 22.5, 23.4, teinte(c, 1.05), 'esnhb')
    m.plan([(x + 0.3, y0 + 3, 23.4), (x + 0.3, y1 - 3, 23.4), (x + 0.3, (y0 + y1) / 2, 27.4)], c, (1, 0, 0)); m.plan([(x + 0.02, (y0 + y1) / 2 - 1.5, 1.5), (x + 0.02, (y0 + y1) / 2 + 1.5, 1.5), (x + 0.02, (y0 + y1) / 2 + 1.5, 7.5), (x + 0.02, (y0 + y1) / 2 - 1.5, 7.5)], (60, 48, 38), (1, 0, 0))
    for k in range(6): y = y0 + 1 + (L - 2) * k / 5; m.prisme(x + 0.25, y, 0.5, 0.45, 1.5, 12.5, 6, teinte(c, 1.05))
    for k in range(4): y = y0 + 4 + (L - 8) * k / 3; m.prisme(x + 0.25, y, 0.42, 0.38, 13.6, 22.5, 6, teinte(c, 1.05))
