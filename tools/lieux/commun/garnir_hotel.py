"""Les halls d'hôtel posés tout seuls (T995). Contrat : `garnitures.py`."""
from garnitures import SOL, rampes, salle

COMMERCES = {'hotel': 'salon'}


def garnir(P):
    import metier_hotel as M
    L, v, F, T, C, x = P.L, P.v, M.FOND, M.TAPIS, M.COMPTOIR, P.axe; palace = v % 2 == 1 and L > 6; w = min(2.4, max(1.15, L * 0.24))
    p0, p1 = P.porte or (x, x); droite = (L - p1 >= p0) != (v // 2 % 2 == 1 and min(p0, L - p1) > w + 0.8); a = p1 + 0.15 if droite else p0 - 0.15 - w; a = min(max(a, 0.35), L - 0.35 - w); bar = (a, a + w); c = a + w / 2
    P.met('casier', c, F, 1.45 if palace else 1.5); P.met('reception', c - 0.1, -2.15, C); w > 1.4 and P.met('lampe-or' if palace else 'lampe-terre', bar[1] - 0.24 if droite else bar[0] + 0.24, -2.22, C)
    tapis, k = [], 0; coins = P.libres([(bar[0] - 0.25, bar[1] + 0.25), (p0 - 0.1, p1 + 0.1)], 0.15); coins.sort(key=lambda q: q[0] - q[1])
    if P.porte and not (bar[0] - 0.7 < x < bar[1] + 0.7): P.met('ascenseur', x, F, SOL)
    for a, b in coins:
        m, l = (a + b) / 2, b - a; g = 1 if m < x else -1                            # le salon s'ouvre vers la porte
        if l > 2.3:
            t = (max(a, m - 1.3), min(b, m + 1.3), -2.3, -0.4); tapis.append(t); canape = ('canape', 'canape-rouge')[(palace + k) % 2]
            P.groupe([(canape, 0, -1.8, T, 0), ('table-basse', 0, -0.9, T, 10)], m - 0.1 * g, 0); P.met('club' if not palace else 'bergere', m + 0.88 * g, -0.88, T, -62 * g); P.met('suspension', m - 0.1 * g, -0.9, 2.1); l > 2.9 and P.met('lampadaire', a + 0.3 if g > 0 else b - 0.3, -2.5, SOL); k += 1
        elif l > 1.5: P.groupe([('gueridon', 0, -1.5, SOL, 0), ('grand-bouquet', 0, -1.5, M.TABLE, 0)], m, 0) if k % 2 == 0 and palace else P.met('bergere', m, -1.5, SOL, -20 * g); k += 1
        elif l > 0.7: P.met(('plante', 'palmier')[palace and l > 0.95], m, -1.9, SOL)
    if palace: P.met('lustre', x, -1.2, 2.2)
    for s, a, n in ((0.062, 90, 'tableau-jardin'), (L - 0.062, -90, 'tableau-formes')): P.met(n, s, -1.0, 1.4, a)
    for s in ((0.42, L - 0.42) if min(p0, L - p1) > 1.0 else ()): P.met('plante', s, -0.5, SOL, 40 * v)
    return M, lambda A: salle(A, M.salle, 'palace' if palace else 'charme', (bar,), tuple(tapis), depart=1.45 * v), rampes(L, (-0.45, 2.6, 0.9, 1.6), (-1.5, 2.5, 1.2, 2.0), (-2.35, 2.7, 0.9, 1.8)), None
