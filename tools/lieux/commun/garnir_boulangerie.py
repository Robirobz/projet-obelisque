"""Boulangeries posées toutes seules (T1030). Contrat : `garnitures.py`."""
from garnitures import SOL, file, rampes, salle

COMMERCES = {'pain': 'pain'}

# Une vitrine : (largeur, [(pièce, ds, d, dz, angle)]), le haut derrière, le bas devant. Chaque variante ouvre sur autre chose : le pain, la pâtisserie, la viennoiserie, le goûter.
PANIER = lambda k, a=0: (0.46, [('baguettes-%d' % k, 0, -0.5, 0, a)])
MICHES, VIENNOIS = (0.86, [('gradin-miches', 0, -0.45, 0, 0)]), (1.5, [('gradin-viennoiseries', 0, -0.47, 0, 0)])
PIECE = lambda k: (0.5, [('gateaux-%d' % k, 0, -0.48, 0, 20 * k)])
TARTES = (1.06, [('tarte-framboise', -0.36, -0.28, 0, 0), ('tarte-citron', 0, -0.32, 0, 0), ('tarte-chocolat', 0.36, -0.28, 0, 0), ('miche', -0.2, -0.72, 0, 15), ('miche', 0.17, -0.74, 0, -20)])
CROISSANTS = (0.66, [('corbeille-croissants', -0.17, -0.3, 0, 0), ('corbeille-croissants', 0.17, -0.62, 0, 40)])
FOURNEE = (0.62, [('miche', -0.16, -0.26, 0, 20), ('miche', 0.15, -0.3, 0, -12), ('miche', 0.0, -0.62, 0, 70)])
DUO = (0.7, [('tarte-citron', -0.17, -0.28, 0, 0), ('tarte-framboise', 0.18, -0.34, 0, 0), ('corbeille-croissants', 0.0, -0.7, 0, 0)])
VITRINES = (
    [PANIER(1), MICHES, PIECE(1), CROISSANTS, PANIER(2, 30), FOURNEE, TARTES],
    [TARTES, PIECE(2), CROISSANTS, PIECE(1), VIENNOIS, PANIER(1, 40)],
    [VIENNOIS, PANIER(2), FOURNEE, DUO, PIECE(2), MICHES],
    [PIECE(1), CROISSANTS, MICHES, DUO, PANIER(1, 60), VIENNOIS])
NU = (3.55, 7.62)                                                                    # les deux pans de brique nue du mur peint (m) : l'ardoise va sur l'un d'eux, jamais sur les rayons


def franc(d, a, b, pas):
    """Le départ `d` d'un mur peint, décalé d'un centième de millimètre s'il le faut : `salle` avance par pas flottants, et un pas qui tombe un cheveu avant la fin du motif ne l'avance plus (elle tournerait sans fin, B1490)."""
    for k in range(50):
        s, q = a, d + k * 1e-5
        while s < b - 1e-6:
            l = min(pas - (q + s - a) % pas, b - s)
            if s + l == s: break
            s += l
        else: return q
    raise SystemExit('aucun départ franc pour un mur de %.2f m' % (b - a))


def garnir(P):
    import metier_boulangerie as M
    L, v, C = P.L, P.v, M.COMPTOIR; liste = VITRINES[v % 4]
    a, b = bar = P.comptoir(min(4.4, max(1.4, L * (0.5, 0.42, 0.56, 0.46)[v % 4])), 0.3 if L < 5 else 0.55)
    # le comptoir : la caisse du côté de la porte, le reste en corbeilles et en miches ; une ardoise et une seule (son texte ne se lit pas deux fois), au-dessus de lui
    g = 1 if P.axe > (a + b) / 2 else -1; bout = b if g > 0 else a; P.met('caisse', bout - g * 0.36, -1.9, C)
    pose = ('miche', 'corbeille-comptoir') if v % 2 else ('corbeille-comptoir', 'miche', 'miche')
    for k, s in enumerate(file(*sorted((bout - g * 0.75, (a + b) - bout + g * 0.1)), 0.32, 0.16)): P.met(pose[k % len(pose)], s, -1.88, C, 25 * k % 70)
    m = min(L - 0.75, max(0.75, (a + b) / 2 + (-0.35, 0.0, 0.3, 0.0)[v % 4] * P.sens)); ardoise = (m - 0.54, m + 0.54, 1.36, 2.48)
    # les globes : au-dessus du passage, jamais devant l'ardoise
    for x, y in P.libres([(m - 0.72, m + 0.72)], 0.45):
        for s in file(x, y, 0.3, (1.3, 0.8, 1.6, 1.1)[v % 4])[:5]: P.met('suspension', s, -1.15, 2.2)
    P.vitrines(liste, P.Z, 0.92, (0.2, 0.14, 0.17, 0.22)[v % 4], 0.14)
    return M, lambda A: salle(A, M.salle, (), bar, (ardoise,), franc((NU[v // 2 % 2] - m + 0.06) % (2 * M.MUR), 0.06, L - 0.06, M.MUR)), rampes(L, (-1.15, 2.35, 1.5, 1.7), (-2.2, 2.7, 1.3, 2.4), (-0.3, 2.5, 0.55, 1.7)), 'bois'
