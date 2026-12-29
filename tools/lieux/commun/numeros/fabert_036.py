"""36, rue Fabert (lieu `esplanade`, T785) : Le Nusa, petit indépendant, sous son vrai nom. `qui_est_la.py` : DESSINER (OpenStreetMap du 24 sept. 2026).
Photos Panoramax du 18 septembre 2024, regardées seulement. Mètres depuis le bord gauche vu de la rue et depuis le trottoir ; façade de 9 m.

Le Nusa (`nusa`)
  police : « LE NUSA » en capitales grasses étroites à empattements (pleins épais, déliés fins), blanc cassé, au milieu de la banne au-dessus de la porte, aux 3/5 de sa hauteur ;
           « BISTRONOMIE INDONÉSIENNE » de part et d'autre, petites capitales fines très espacées ; « LE NUSA » peint en brun rouge sur le trumeau à gauche de la porte, sa petite ligne dessous
  couleurs : banne rouge vif sous un caisson blanc, mur crème, menuiseries presque noires
  forme en gros : longue banne sur toute la largeur ; fenêtre, trumeau, porte double au milieu, trumeau, fenêtre, symétriques, un trumeau à chaque bout ; impostes au-dessus des trois baies, appuis clairs
  enseigne sur la rue : aucune potence, la banne
  signes distinctifs : trois cartes blanches à photos sous cadre sur les trumeaux, deux masques argentés, la petite pancarte sur la porte"""
import numpy as np

from devantures_outils import Panneau, aplat, uni
from enseignes_rue import ecrire, large
import boutiques as BO

LIEU = 'esplanade'
CREME, BOIS, VITRE, ROUGE, BLANC, ENCRE = (226, 207, 174), (34, 27, 22), (58, 50, 42), (192, 30, 36), (240, 236, 224), (96, 34, 30)
CAISSON, ARGENT = (226, 224, 216), (150, 146, 134)

# « LE NUSA » à nous : capitales étroites, hauteur 1, (largeur, polygones) ; pleins de 0,2, déliés de 0,08, empattements en coin
def _r(x0, y0, x1, y1): return ((x0, y0), (x1, y0), (x1, y1), (x0, y1))


def _pied(a, b, haut=False): return ((a - 0.06, 1), (b + 0.06, 1), (b, 0.9), (a, 0.9)) if haut else ((a - 0.06, 0), (b + 0.06, 0), (b, 0.1), (a, 0.1))


LETTRES = {
    'L': (0.52, [_r(0.06, 0, 0.27, 1), _pied(0.06, 0.27, True), _r(0.0, 0, 0.5, 0.09), ((0.38, 0.09), (0.5, 0.0), (0.5, 0.34), (0.46, 0.34))]),
    'E': (0.54, [_r(0.06, 0, 0.27, 1), _r(0.0, 0.91, 0.5, 1), _r(0.0, 0, 0.52, 0.09), _r(0.27, 0.47, 0.41, 0.55), ((0.4, 0.91), (0.5, 0.91), (0.5, 0.68), (0.47, 0.68)), ((0.4, 0.09), (0.52, 0.09), (0.52, 0.33), (0.48, 0.33)),
                 ((0.36, 0.37), (0.41, 0.37), (0.41, 0.65), (0.36, 0.65))]),
    'N': (0.72, [_r(0.06, 0, 0.14, 1), ((0.05, 1), (0.29, 1), (0.66, 0), (0.45, 0)), _r(0.58, 0, 0.66, 1), _pied(0.06, 0.14), _r(0.0, 0.92, 0.1, 1), _pied(0.58, 0.66, True)]),
    'U': (0.7, [_r(0.05, 0.28, 0.26, 1), _r(0.56, 0.28, 0.64, 1), ((0.05, 0.3), (0.26, 0.3), (0.28, 0.12), (0.37, 0.08), (0.34, 0.0), (0.16, 0.03), (0.07, 0.14)),
                ((0.34, 0.0), (0.37, 0.08), (0.5, 0.11), (0.56, 0.3), (0.64, 0.3), (0.62, 0.13), (0.51, 0.02)), _pied(0.05, 0.26, True), _pied(0.56, 0.64, True)]),
    'S': (0.56, [((0.5, 0.72), (0.5, 1.0), (0.45, 1.0), (0.42, 0.95), (0.29, 1.01), (0.13, 0.97), (0.04, 0.83), (0.04, 0.7), (0.12, 0.57), (0.33, 0.46), (0.34, 0.35), (0.52, 0.34), (0.5, 0.45), (0.42, 0.54), (0.24, 0.66), (0.19, 0.76), (0.22, 0.89), (0.31, 0.93), (0.42, 0.86)),
                 ((0.52, 0.34), (0.52, 0.18), (0.42, 0.03), (0.25, -0.01), (0.13, 0.05), (0.09, 0.0), (0.04, 0.0), (0.04, 0.29), (0.11, 0.29), (0.15, 0.13), (0.27, 0.07), (0.34, 0.12), (0.36, 0.22), (0.34, 0.35))]),
    'A': (0.7, [((0.06, 0), (0.14, 0), (0.37, 0.92), (0.33, 1.0)), ((0.25, 1.0), (0.44, 1.0), (0.68, 0), (0.46, 0)), _r(0.18, 0.27, 0.5, 0.34), _pied(0.06, 0.14), _pied(0.46, 0.68)]),
    ' ': (0.25, [])}


def nom(t, x, z, h, largeur, c, air=0.04):
    """« LE NUSA » pied en `z`, capitales de `h`, sur `largeur`, centré sur `x`."""
    texte = 'LE NUSA'; L = sum(LETTRES[q][0] + air for q in texte) - air; k = largeur / L; x -= largeur / 2
    for q in texte:
        for f in LETTRES[q][1]: t.d.polygon([t.P(x + u * k, z + v * h) for u, v in f], fill=c)
        x += (LETTRES[q][0] + air) * k


def ligne(t, x, z, h, largeur, texte, c, e):
    """Petites capitales très espacées, sur `largeur`, centrées sur `x` ; l'accent du É est ajouté à la main."""
    nu = texte.replace('É', 'E'); esp = (largeur / h - large(nu, 0.0, e)) / (len(nu) - 1); x -= largeur / 2
    ecrire(t.d, *t.P(x, z), h * t.k, nu, c, e, esp, 'plume')
    for i, q in enumerate(texte):
        if q != 'É': continue
        u = x + (large(nu[:i], esp, e) + esp + e * 0.8) * h
        t.d.line([t.P(u + 0.18 * h, z + 1.12 * h), t.P(u + 0.46 * h, z + 1.38 * h)], fill=c, width=round(e * h * t.k))


def images():
    r = {'fabert036-' + n: uni(c) for n, c in (('creme', CREME), ('bois', BOIS), ('vitre', VITRE), ('toile', ROUGE), ('blanc', CAISSON), ('argent', ARGENT))}
    t = Panneau(2.0, 0.6, 140, ROUGE); nom(t, 1.0, 0.11, 0.37, 1.86, BLANC); r['fabert036-banne'] = t.fini()
    t = Panneau(3.4, 0.6, 130, ROUGE); ligne(t, 0.78, 0.21, 0.17, 1.46, 'BISTRONOMIE', BLANC, 0.15); ligne(t, 2.55, 0.21, 0.17, 1.6, 'INDONÉSIENNE', BLANC, 0.15); r['fabert036-bistro'] = t.fini()
    t = Panneau(1.24, 0.56, 150, CREME); nom(t, 0.62, 0.17, 0.33, 1.18, ENCRE, 0.12)
    ligne(t, 0.34, 0.05, 0.05, 0.5, 'BISTRONOMIE', ENCRE, 0.16); ligne(t, 0.9, 0.05, 0.05, 0.52, 'INDONÉSIENNE', ENCRE, 0.16); r['fabert036-trumeau'] = t.fini()
    t = Panneau(0.72, 0.8, 80, (244, 242, 236)); nom(t, 0.36, 0.68, 0.085, 0.4, ENCRE)
    for k, (x, z, c) in enumerate(((0.07, 0.44, (150, 40, 30)), (0.07, 0.3, (170, 90, 40)), (0.5, 0.36, (140, 36, 30)), (0.07, 0.09, (60, 80, 40)), (0.5, 0.09, (180, 100, 40)))):
        t.rect(x, z, x + 0.15, z + (0.11 if k < 2 else 0.19), c)
    for k in range(5): t.rect(0.27, 0.14 + 0.085 * k, 0.45, 0.165 + 0.085 * k, (150, 140, 134))
    r['fabert036-carte'] = t.fini()
    return r


def interieur(F, a, b, vitrines, zs, zh):
    """La pièce de la boutique telle qu'elle était (fond, sol, joues, objets) : on ne la redessine pas."""
    q = BO.BOUTIQUES['nusa']; fond, sol, mur, P = BO.garnir(q); prof = BO.PROF[q['rang']]; F.boite(a, b, 0.05, zh, prof, fond, sol, mur)
    k = 0
    for x, y in vitrines: k = F.etaler(x, y, zs, prof, P, q['rang'], k)


def nusa(F, s0, s1, H):
    """Mur crème, deux fenêtres et une porte presque noires à imposte, longue banne rouge à caisson blanc."""
    k = (s1 - s0) / 9.0; X = lambda m: s0 + m * k
    def a(x0, x1, z0, z1, d, teinte): aplat(F, X(x0), X(x1), z0, z1, d, 'fabert036-' + teinte)
    zs, zi, zh = 0.95, 2.3, min(3.0, H - 0.5)                                     # appui, traverse d'imposte, haut des baies
    V = ((1.2, 2.58), (6.42, 7.8)); P0, P1 = 3.82, 5.18
    interieur(F, X(1.2), X(7.8), [(X(x), X(y)) for x, y in V], zs, zh)
    # le mur : trumeaux du sol au linteau, allèges, bandeau
    for x0, x1 in ((0, 1.2), (2.58, P0), (P1, 6.42), (7.8, 9.0)): a(x0, x1, 0, zh, 0.09, 'creme')
    a(0, 9.0, zh, H, 0.09, 'creme')
    for x0, x1 in V:
        F.verre(X(x0), X(x1), zs, zh, 0.0, False); a(x0, x1, 0, zs, 0.07, 'creme')
        F.bloc(X(x0 - 0.1), X(x1 + 0.1), 0.07, 0.19, zs - 0.11, zs, (214, 200, 172), 'fgdh')
        m = (x0 + x1) / 2
        for u, v, z0, z1 in ((x0, x0 + 0.1, zs, zh), (x1 - 0.1, x1, zs, zh), (m - 0.05, m + 0.05, zs, zi)): a(u, v, z0, z1, 0.03, 'bois')
        for z0, z1 in ((zs, zs + 0.1), (zi, zi + 0.14), (zh - 0.08, zh), (1.62, 1.67)): a(x0 + 0.1, x1 - 0.1, z0, z1, 0.035, 'bois')
    # la porte double : pleine et sombre, ses carreaux à peine plus clairs
    a(P0, P1, 0.02, zh, 0.02, 'bois')
    for x0, x1 in ((P0 + 0.13, 4.45), (4.55, P1 - 0.13)):
        for z0, z1 in ((0.2, 0.68), (0.8, 1.28), (1.36, 1.76), (1.84, 2.18)): a(x0, x1, z0, z1, 0.028, 'vitre')
    a(P0 + 0.13, P1 - 0.13, zi + 0.18, zh - 0.1, 0.028, 'vitre')
    a(4.0, 4.34, 1.52, 1.7, 0.035, 'blanc'); a(4.56, 4.62, 1.0, 1.22, 0.04, 'argent')
    # le nom peint à gauche de la porte, les trois cartes, les deux masques
    F.mur(X(2.58), X(3.82), 1.05, 1.61, 0.095, 'fabert036-trumeau')
    for x in (0.28, 5.44, 8.04): a(x - 0.02, x + 0.7, 1.18, 1.96, 0.095, 'bois'); F.mur(X(x), X(x + 0.68), 1.2, 1.94, 0.1, 'fabert036-carte')
    for x in (1.02, 5.3): F.bloc(X(x), X(x + 0.12), 0.09, 0.17, 2.18, 2.45, ARGENT, 'fgdh'); F.bloc(X(x + 0.03), X(x + 0.09), 0.09, 0.14, 2.45, 2.62, ARGENT, 'fgd')
    # la banne : la toile portant les noms, sa pente vers le mur, le caisson blanc
    zb, zt, d = zh - 0.05, zh + 0.55, 0.85
    for x0, x1, n in ((0.1, 3.5, 'bistro'), (3.5, 5.5, 'banne'), (5.5, 8.9, 'bistro')): F.mur(X(x0), X(x1), zb, zt, d, 'fabert036-' + n)
    for x0, x1 in ((0.02, 0.1), (8.9, 8.98)): a(x0, x1, zb, zt, d, 'toile')
    F.plat(X(0.02), X(8.98), 0.09, d, zt + 0.02, ROUGE, False, z1=zt)
    F.plat(X(0.02), X(8.98), 0.09, d, zt + 0.02, ROUGE, True, z1=zt)
    for x, sens in ((0.02, -1), (8.98, 1)): F.joue(X(x), 0.09, d, zt - 0.12, zt, ROUGE, sens)
    F.bloc(X(0), X(9.0), 0.09, d + 0.03, zt, zt + 0.15, CAISSON, 'fh')


FACADES = {'nusa': nusa}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'nusa': ((0.0, 2.9, 0.0, (120, 104, 84)), (2.9, 3.6, 0.02, ROUGE), (3.6, None, 0.02, CREME))}
