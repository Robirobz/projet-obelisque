"""100, rue Saint-Lazare (lieu `havre`, T776). Vu sur les photos Panoramax du 23 juillet 2025 (et du 17 juillet 2024), regardées seulement.
Mètres depuis le bord gauche vu de la rue (l'ouest) et depuis le trottoir. Banque sans nom propre en jeu (`enseignes.md`) : « BANQUE », notre emblème.

Banque (`banque2`)
  police : capitales bâtons grasses et serrées, brun-rouge très sombre, posées sur la pierre du linteau au-dessus de l'entrée, soulignées d'un filet rouge-orangé ; à droite
  couleurs : pierre crème très claire, grand panneau gris clair mat, rouge-orangé des carrés et du filet, cadres gris foncé
  forme en gros : à gauche un grand panneau gris plein (porte dessinée, distributeur) sous une grille d'aération à lames ; pilier ; baie étroite et haute ;
                  pierre ; à droite l'entrée vitrée en retrait sous son linteau
  enseigne sur la rue : un carré rouge-orangé en potence sur le pilier, petite plaque de même teinte dessous ; un second carré à plat devant la grille
  signes distinctifs : les deux carrés rouges à signe blanc (le nôtre : une pièce au-dessus d'une fente), la grille rayée, le mur presque aveugle"""
from devantures_outils import Panneau, aplat, uni

LIEU = 'havre'

PIERRE, GRIS, ROUGE = (240, 232, 214), (184, 187, 190), (246, 100, 42)
CADRE, ENCRE, BLANC_B, GLACE = (78, 80, 84), (62, 30, 30), (255, 255, 255), (128, 140, 138)


def images():
    r = {'stl100-' + n: uni(c) for n, c in (('pierre', PIERRE), ('gris', GRIS), ('rouge', ROUGE), ('cadre', CADRE), ('glace', GLACE))}
    # le nom et son filet, peints sur la pierre
    a = Panneau(2.5, 0.56, 64, PIERRE)
    a.baton(0.08, 2.42, 0.13, 0.4, 'BANQUE', ENCRE, 0.27, 0.0, 0.2); a.rect(0.04, 0.02, 2.46, 0.09, ROUGE); r['stl100-nom'] = a.fini()
    # notre signe : une pièce blanche qui tombe dans la fente d'une tirelire, sur le rouge
    e = Panneau(0.6, 0.6, 62, ROUGE)
    e.d.ellipse([*e.P(0.17, 0.53), *e.P(0.43, 0.27)], outline=BLANC_B, width=round(0.065 * e.k))
    e.rect(0.09, 0.14, 0.51, 0.21, BLANC_B)
    r['stl100-signe'] = e.fini()
    # la grille : des lames horizontales, une bande étroite étirée en largeur
    g = Panneau(0.2, 0.8, 40, (150, 146, 138))
    for i in range(8): g.rect(0.0, 0.1 * i + 0.01, 0.2, 0.1 * i + 0.055, (60, 58, 56))
    r['stl100-grille'] = g.fini()
    # le distributeur : encadrement clair, écran sombre, clavier
    t = Panneau(0.6, 0.8, 24, (150, 152, 156)); t.rect(0.08, 0.36, 0.52, 0.72, (40, 44, 52)); t.rect(0.14, 0.14, 0.46, 0.26, (96, 98, 102)); r['stl100-dab'] = t.fini()
    return r


def vif(F, P, nom):
    """Un carré rouge-orangé tourné vers le ciel pour la lumière : de face, il sortait brique (mesuré en jeu : 166, 54, 8)."""
    u0, u1, v0, v1 = F.R.uv(nom, 0, 1, 0, 1)
    F.E._verser(F.E.rasant, [F.q(*p) for p in P], (F.jour[0] * 0.5, F.jour[1] * 0.5, 0.87), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def potence(F, s, z, nom, l, h):
    """Comme `drapeau` de `devantures_outils`, ses deux faces éclairées par `vif` ; chant et patte."""
    d0, e = 0.16, 0.05
    for g in (1, -1): x, y = (d0 + l, d0) if g > 0 else (d0, d0 + l); vif(F, [(s + g * e, x, z), (s + g * e, y, z), (s + g * e, y, z + h), (s + g * e, x, z + h)], nom)
    F.bloc(s - e, s + e, d0, d0 + l, z, z + h, ROUGE, 'fhb'); F.bloc(s - 0.03, s + 0.03, 0.0, d0, z + h * 0.36, z + h * 0.64, CADRE, 'gdb')


def banque(F, s0, s1, H):
    """Mur de pierre claire presque aveugle : panneau gris sous sa grille, pilier à la potence rouge, baie étroite, entrée sous « BANQUE »."""
    import boutiques as BO
    k = (s1 - s0) / 12.0; X = lambda m: s0 + m * k
    P = lambda a, b, z0, z1, d, n: aplat(F, a, b, z0, z1, d, 'stl100-' + n)
    zh = 2.72; zg = H - 0.06
    # la pierre : piliers, linteaux et bandeau
    for a, b in ((0.0, 0.4), (5.2, 6.45), (7.45, 8.6), (11.55, 12.0)): P(X(a), X(b), 0.0, zg, 0.09, 'pierre')
    P(s0, s1, zg, H, 0.09, 'pierre')
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.03, 0.09, 0.0, H, PIERRE, g)
    # le grand panneau gris : cadre foncé, porte dessinée par ses joints, poignée, distributeur ; la grille au-dessus
    P(X(0.4), X(5.2), 0.0, zh, 0.04, 'cadre'); P(X(0.48), X(5.12), 0.07, zh - 0.07, 0.05, 'gris')
    for a in (1.0, 2.25): P(X(a), X(a) + 0.03, 0.07, 2.15, 0.055, 'cadre')
    P(X(1.0), X(2.25), 2.15, 2.18, 0.055, 'cadre'); P(X(1.15), X(1.45), 1.02, 1.09, 0.065, 'cadre')
    F.mur(X(3.9), X(4.75), 0.75, 1.75, 0.065, 'stl100-dab')
    F.mur(X(0.6), X(5.0), zh + 0.06, zg, 0.06, 'stl100-grille'); P(X(0.4), X(0.6), zh, zg, 0.06, 'pierre'); P(X(5.0), X(5.2), zh, zg, 0.06, 'pierre'); P(X(0.4), X(5.2), zh, zh + 0.06, 0.06, 'pierre')
    a, b = X(3.05), X(3.95); vif(F, [(a, 0.11, H - 0.92), (b, 0.11, H - 0.92), (b, 0.11, H - 0.02), (a, 0.11, H - 0.02)], 'stl100-signe')
    # le pilier : potence carrée et sa petite plaque
    potence(F, X(5.8), 2.55, 'stl100-signe', 0.82, 0.82)
    potence(F, X(5.8), 2.22, 'stl100-rouge', 0.82, 0.24)
    # la baie étroite, à verre dépoli
    P(X(6.45), X(7.45), 0.0, zg, 0.02, 'cadre'); P(X(6.52), X(7.38), 0.12, zg - 0.08, 0.03, 'glace')
    # l'entrée : linteau au nom, joues, porte vitrée en retrait ; la pièce du lieu derrière elle
    a, b = X(8.6), X(11.55); zp = 2.55
    P(a, b, zp, zg, 0.09, 'pierre'); m = (a + b) / 2; F.mur(m - 1.25, m + 1.25, zp + 0.08, zp + 0.64, 0.1, 'stl100-nom')
    r = -0.35
    F.joue(a, r, 0.09, 0.0, zp, PIERRE, 1); F.joue(b, r, 0.09, 0.0, zp, PIERRE, -1); F.plat(a, b, r, 0.09, zp, CADRE, False)
    q = BO.BOUTIQUES['banque2']; fond, sol, mur, pieces = BO.garnir(q); prof = 0.9                                      # 50 cm au moins derrière la glace en retrait
    F.boite(a, b, 0.05, zp, prof, fond, sol, mur); F.etaler(a, b, 0.05, prof, pieces, q['rang'], 0); F.verre(a, b, 0.05, zp, r, False, prof)
    for x in (a, m - 0.04, b - 0.07): P(x, x + 0.07, 0.0, zp, r + 0.02, 'cadre')
    P(a, b, zp - 0.08, zp, r + 0.02, 'cadre'); P(a, b, 0.0, 0.1, r + 0.02, 'cadre')


FACADES = {'banque2': banque}
LOIN = {'banque2': ()}
