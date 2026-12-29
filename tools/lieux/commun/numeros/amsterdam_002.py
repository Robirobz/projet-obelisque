"""2, rue d'Amsterdam, angle 106, rue Saint-Lazare (lieux `havre` et `amsterdam`, T776). `qui_est_la.py` : l’enseigne reste (OpenStreetMap du 14 déc. 2026).
Vu sur les photos Panoramax du 15 oct. 2026, regardées seulement. Jeu : « BURGER KINQ » (table des marques) ; lettres, emblème et affiches à nous.
Deux faces d'une même enseigne : `marquis` rue Saint-Lazare (11 m, l'angle à gauche), `am-marquisam` rue d'Amsterdam (6,2 m, l'angle à droite).

Saint-Lazare (`marquis`)
  police : « BURGER KINQ. » capitales très grasses et rondes, blanc chaud, au milieu du panneau brun au-dessus de l'entrée
  couleurs : panneaux et menuiseries brun chocolat sourd, piles de pierre crème, pain orange, affiches rouges
  forme en gros : trois baies entre de larges piles de pierre : vitrine à affiche, entrée vitrée sous le nom, vitrine
  enseigne sur la rue : aucune sur cette face
  signes distinctifs : le grand emblème en pain rond sur un panneau brun près de l'angle, l'affiche de burgers collée sur la glace

Amsterdam (`am-marquisam`)
  police : la même, « BURGER KINQ. » ; « Click & collect » et « Vente à emporter » en blanc à empattements
  couleurs : brun, pierre crème, rouge et grenat des panneaux, frise couleur bois
  forme en gros : deux baies : le nom sur une frise de bois gravée ; les panneaux « Click & collect » et « Vente à emporter » avec un petit guichet
  enseigne sur la rue : petit emblème carré sur la pile du milieu (dessiné à plat)
  signes distinctifs : la frise brun clair, la flèche blanche"""
import math

import boutiques as BO
from devantures_outils import Panneau, aplat, uni
from enseignes_rue import ecrire, glyphe, large

LIEU = {'havre': ('marquis',), 'amsterdam': ('am-marquisam',)}

BRUN, PIERRE, CREME, BLANC = (62, 46, 44), (216, 202, 176), (246, 236, 216), (236, 234, 230)
ORANGE, ROUGE, GRENAT, BOIS, TRAIT = (232, 142, 40), (190, 34, 36), (120, 38, 40), (162, 116, 72), (92, 60, 36)


def gras(t, x, z, h, texte, c, l, e=0.27, esp=0.37):
    """Capitales très grasses et rondes : les squelettes de `glyphe` au gros trait à bouts ronds, `texte` centré sur `x`, serré ou étiré à la largeur `l`."""
    g = [glyphe(q) if q not in ' .' else ((0.12, []) if q == ' ' else (0.02, [[(0.01, 0.02), (0.01, 0.03)]])) for q in texte]
    total = sum(w + esp for w, _ in g) - esp; kx = (l - e * h) / total; x -= l / 2 - e * h / 2; r = e * h * t.k
    for w, traits in g:
        for Q in traits:
            R = [t.P(x + u * kx, z + e * h / 2 + v * h * (1 - e)) for u, v in Q]
            t.d.line(R, fill=c, width=round(r), joint='curve'); [t.d.ellipse([a - r / 2, b - r / 2, a + r / 2, b + r / 2], fill=c) for a, b in R]
        x += (w + esp) * kx


def serif(t, x, z, h, texte, c, e=0.18, l=None):
    """`texte` à empattements centré sur `x` ; `l` : sa largeur au plus."""
    if l: h = min(h, l / large(texte, 0.24, e))
    ecrire(t.d, *t.P(x - large(texte, 0.24, e) * h / 2, z), h * t.k, texte, c, e, 0.24, 'plume')


def pain(t, x, z, l, h):
    """Un burger vu de face : pain du haut bombé à graines, salade, fromage, viande, pain du bas."""
    X = lambda u: x + u * l; Z = lambda v: z + v * h
    t.d.pieslice([*t.P(X(-0.5), Z(1.0)), *t.P(X(0.5), Z(0.2))], 180, 360, fill=ORANGE)
    for u, v in ((-0.22, 0.82), (0.0, 0.9), (0.21, 0.8), (-0.05, 0.74)): t.d.ellipse([*t.P(X(u - 0.025), Z(v + 0.025)), *t.P(X(u + 0.025), Z(v - 0.01))], fill=CREME)
    for v0, v1, a, c in ((0.48, 0.6, 0.53, (96, 150, 50)), (0.38, 0.48, 0.5, (250, 196, 40)), (0.21, 0.38, 0.49, (110, 56, 30)), (0.0, 0.2, 0.47, ORANGE)):
        t.d.rounded_rectangle([*t.P(X(-a), Z(v1)), *t.P(X(a), Z(v0))], h * 0.05 * t.k, fill=c)


def embleme(l, h, px, fond):
    """Notre emblème : le nom sur deux lignes entre deux pains."""
    t = Panneau(l, h, px, fond); m = l / 2
    t.d.pieslice([*t.P(0.08 * l, 0.97 * h), *t.P(0.92 * l, 0.47 * h)], 180, 360, fill=ORANGE)
    for u, v in ((0.33, 0.85), (0.5, 0.9), (0.68, 0.84)): t.d.ellipse([*t.P(u * l - 0.02 * l, v * h + 0.018 * h), *t.P(u * l + 0.02 * l, v * h - 0.01 * h)], fill=CREME)
    t.d.rounded_rectangle([*t.P(0.04 * l, 0.72 * h), *t.P(0.96 * l, 0.2 * h)], 0.05 * h * t.k, fill=CREME)
    gras(t, m, 0.47 * h, 0.19 * h, 'BURGER', ROUGE, 0.78 * l, 0.23); gras(t, m, 0.22 * h, 0.22 * h, 'KINQ', ROUGE, 0.74 * l, 0.25)
    t.d.rounded_rectangle([*t.P(0.08 * l, 0.17 * h), *t.P(0.92 * l, 0.04 * h)], 0.06 * h * t.k, fill=ORANGE)
    return t.fini()


def enseigne(l, h):
    t = Panneau(l, h, 96, BRUN); cap = min(h * 0.54, l * 0.13)
    gras(t, l / 2, h / 2 - cap / 2, cap, 'BURGER KINQ.', CREME, l * 0.86)
    return t.fini()


def images():
    r = {'amsterdam002-' + n: uni(c) for n, c in (('brun', BRUN), ('pierre', PIERRE), ('ombre', (178, 164, 142)))}
    r['amsterdam002-nom-sl'] = enseigne(4.0, 0.7); r['amsterdam002-nom-am'] = enseigne(3.0, 0.7)
    r['amsterdam002-rond'] = embleme(1.0, 0.9, 110, BRUN)
    r['amsterdam002-patte'] = embleme(0.5, 0.5, 110, GRENAT)
    a = Panneau(1.5, 1.8, 62, (244, 208, 144))                                        # l'affiche collée sur la glace, à nous
    a.rect(0, 1.26, 1.5, 1.8, ROUGE); gras(a, 0.75, 1.55, 0.18, 'DOUBLE', CREME, 1.2); gras(a, 0.75, 1.32, 0.18, 'FROMAGE', CREME, 1.3)
    pain(a, 0.45, 0.55, 0.72, 0.62); pain(a, 1.02, 0.14, 0.82, 0.7); r['amsterdam002-affiche'] = a.fini()
    k = Panneau(0.62, 2.43, 100, ROUGE)                                               # « Click & collect »
    serif(k, 0.31, 2.08, 0.18, 'Click &', BLANC, 0.25, l=0.54); gras(k, 0.31, 1.84, 0.13, 'COLLECT', BLANC, 0.54, 0.22)
    k.rect(0.3, 1.14, 0.54, 1.4, BLANC)
    for i in range(12): k.rect(0.33 + 0.05 * (i % 4), 1.17 + 0.06 * (i // 4) + 0.02 * (i % 3), 0.36 + 0.05 * (i % 4), 1.2 + 0.06 * (i // 4) + 0.02 * (i % 3), GRENAT)
    pain(k, 0.31, 0.3, 0.5, 0.46); r['amsterdam002-click'] = k.fini()
    v = Panneau(0.72, 2.43, 100, GRENAT)
    serif(v, 0.36, 2.06, 0.18, 'Vente à', BLANC, 0.25, l=0.64); serif(v, 0.36, 1.8, 0.18, 'emporter', BLANC, 0.25, l=0.66)
    v.rect(0.14, 1.41, 0.44, 1.5, BLANC); v.d.polygon([v.P(0.4, 1.6), v.P(0.6, 1.455), v.P(0.4, 1.31)], fill=BLANC); r['amsterdam002-vente'] = v.fini()
    g = Panneau(0.68, 0.93, 100, BRUN)
    serif(g, 0.34, 0.55, 0.16, 'VENTE À', BLANC, 0.22, 0.6); serif(g, 0.34, 0.24, 0.16, 'EMPORTER', BLANC, 0.22, 0.63); r['amsterdam002-guichet'] = g.fini()
    f = Panneau(3.0, 2.43, 38, BOIS)                                                   # la frise de bois gravée : cadres, pains, flammes
    for i in range(1, 4): f.rect(0.75 * i - 0.015, 0, 0.75 * i + 0.015, 2.4, TRAIT)
    for i in range(4):
        for j in range(4):
            x, z = 0.375 + 0.75 * i, 0.3 + 0.6 * j
            if (i + j) % 3 == 0: f.d.polygon([f.P(x - 0.2, z - 0.18), f.P(x - 0.1, z + 0.12), f.P(x, z - 0.02), f.P(x + 0.07, z + 0.23), f.P(x + 0.22, z - 0.18)], fill=TRAIT)
            elif (i + j) % 3 == 1: f.d.pieslice([*f.P(x - 0.25, z + 0.2), *f.P(x + 0.25, z - 0.14)], 180, 360, fill=TRAIT); f.rect(x - 0.25, z - 0.15, x + 0.25, z - 0.07, TRAIT)
            else: gras(f, x, z - 0.04, 0.14, 'BRAISE', TRAIT, 0.6, 0.2)
    r['amsterdam002-frise'] = f.fini()
    return r


def piece(F, cle, a, b, vitres, zs, zh):
    """La pièce de la boutique telle qu'elle était (fond, sol, joues, objets) : on ne la redessine pas."""
    q = BO.BOUTIQUES[cle]; fond, sol, mur, P = BO.garnir(q); prof = BO.PROF[q['rang']]; F.boite(a, b, 0.05, zh, prof, fond, sol, mur)
    k = 0
    for x, y in vitres: k = F.etaler(x, y, zs, prof, P, q['rang'], k)


ZH, ZF = 2.55, 3.25                                                                # haut des glaces, haut du panneau du nom
brun = lambda F, a, b, z0, z1, d: aplat(F, a, b, z0, z1, d, 'amsterdam002-brun')


def pile(F, a, b, H):
    aplat(F, a, b, 0.0, H, 0.12, 'amsterdam002-pierre')
    aplat(F, a, b, 0.0, 0.3, 0.125, 'amsterdam002-ombre')
    for x, g in ((a, -1), (b, 1)): F.joue(x, -0.02, 0.12, 0.0, H, (170, 156, 134), g)


def corniche(F, a, b, H):
    """Au-dessus du panneau : la pierre jusqu'à l'entablement (3,6 m ici : la fenêtre d'entresol de la photo n'y tient pas)."""
    aplat(F, a, b, ZF, H, 0.09, 'amsterdam002-pierre')


def vitre(F, a, b, zs=0.45):
    brun(F, a, b, 0.0, zs, 0.06); F.verre(a, b, zs, ZH, 0.0, False)
    for x in (a, b - 0.08): brun(F, x, x + 0.08, zs, ZH, 0.05)


def porte(F, a, b):
    """Entrée vitrée à deux battants."""
    m = (a + b) / 2; F.verre(a, b, 0.12, ZH, 0.0, False); brun(F, a, b, 0.0, 0.12, 0.06)
    for x0, x1 in ((a, a + 0.1), (m - 0.06, m + 0.06), (b - 0.1, b)): brun(F, x0, x1, 0.12, ZH, 0.05)
    brun(F, a, b, 2.25, 2.33, 0.05)


def baie(F, a, b, H, panneau):
    """Le panneau sur une baie (`panneau` : son image, ou None pour le brun uni), sa tablette et la pierre au-dessus."""
    if panneau: F.mur(a, b, ZH, ZF, 0.11, panneau)
    else: brun(F, a, b, ZH, ZF, 0.11)
    F.bloc(a, b, 0.0, 0.11, ZH - 0.02, ZH, BRUN, 'b'); corniche(F, a, b, H)


def saint_lazare(F, s0, s1, H):
    k = (s1 - s0) / 11.0; X = lambda m: s0 + m * k
    A, B, C = (0.45, 3.0), (3.75, 7.75), (8.5, 10.7)
    piece(F, 'marquis', X(A[0]), X(C[1]), ((X(A[0]), X(A[1])), (X(C[0]), X(C[1]))), 0.45, ZH)
    for a, b in ((0, A[0]), (A[1], B[0]), (B[1], C[0]), (C[1], 11.0)): pile(F, X(a), X(b), H)
    vitre(F, X(A[0]), X(A[1])); F.mur(X(1.0), X(2.5), 0.5, 2.3, 0.02, 'amsterdam002-affiche')
    baie(F, X(A[0]), X(A[1]), H, None); F.mur(X(1.22), X(2.22), ZH - 0.02, ZH + 0.88, 0.16, 'amsterdam002-rond')
    porte(F, X(B[0] + 0.9), X(B[1] - 0.9)); vitre(F, X(B[0]), X(B[0] + 0.9)); vitre(F, X(B[1] - 0.9), X(B[1])); baie(F, X(B[0]), X(B[1]), H, 'amsterdam002-nom-sl')
    vitre(F, X(C[0]), X(C[1])); baie(F, X(C[0]), X(C[1]), H, None)


def amsterdam(F, s0, s1, H):
    k = (s1 - s0) / 6.2; X = lambda m: s0 + m * k
    A, B = (0.25, 3.25), (3.85, 5.95)
    piece(F, 'am-marquisam', X(B[0] + 1.42), X(B[1]), (), 0.9, ZH)              # seul le guichet a une glace : le reste est couvert
    for a, b in ((0, A[0]), (A[1], B[0]), (B[1], 6.2)): pile(F, X(a), X(b), H)
    F.mur(X(A[0]), X(A[1]), 0.12, ZH, 0.02, 'amsterdam002-frise'); brun(F, X(A[0]), X(A[1]), 0.0, 0.12, 0.06)
    for x in (A[0], A[1] - 0.09): brun(F, X(x), X(x + 0.09), 0.12, ZH, 0.05)
    baie(F, X(A[0]), X(A[1]), H, 'amsterdam002-nom-am')
    b0 = B[0]; F.mur(X(b0), X(b0 + 0.62), 0.12, ZH, 0.03, 'amsterdam002-click'); F.mur(X(b0 + 0.66), X(b0 + 1.38), 0.12, ZH, 0.04, 'amsterdam002-vente')
    brun(F, X(b0), X(B[1]), 0.0, 0.12, 0.06); F.mur(X(b0 + 1.42), X(B[1]), 1.62, ZH, 0.05, 'amsterdam002-guichet')
    F.verre(X(b0 + 1.42), X(B[1]), 0.9, 1.55, 0.02, False); brun(F, X(b0 + 1.42), X(B[1]), 0.12, 0.9, 0.04); brun(F, X(b0 + 1.42), X(B[1]), 1.55, 1.62, 0.05)
    baie(F, X(B[0]), X(B[1]), H, None)
    F.mur(X(3.3), X(3.8), 2.62, 3.12, 0.14, 'amsterdam002-patte')                 # le petit emblème carré, à plat sur la pile : de la chaussée, une potence ne se voyait que de chant


FACADES = {'marquis': saint_lazare, 'am-marquisam': amsterdam}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
_loin = ((0.0, ZH, -0.02, (90, 74, 66)), (ZH, ZF, 0.05, BRUN), (ZF, None, 0.04, (170, 158, 140)))
LOIN = {'marquis': _loin, 'am-marquisam': _loin}
