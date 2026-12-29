"""11, boulevard des Capucines (lieu `capucines`, T863). `qui_est_la.py` : Maty, bijouterie (OpenStreetMap d'octobre 2026) ; `commerces.md` le nomme « Mati ».
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement. Mètres depuis le bord gauche vu de la rue (le côté opposé à l'angle) et depuis le trottoir.

Mati (`cap11-bijouterie`)
  police : « MATI » en capitales fines à empattements, blanc argenté, très espacées, au milieu de chaque grande imposte ; petit « MATI » d'or sur la frise noire ; aucune ligne secondaire
  couleurs : bois verni noir-vert, or (cadres, arcs, guirlandes), impostes de verre aux reflets brun-olive
  forme en gros : trois travées entre des piles noires à pendeloques d'or ; en haut une imposte encadrée d'or par travée, sous elle une frise noire, puis des vitrines à arcs dorés
  enseigne sur la rue : aucune
  signes distinctifs : les arcs dorés, les guirlandes d'or, une affiche noire à montre dans la vitre de droite (son nom de marque n'est pas repris)"""
import numpy as np

import boutiques as BO
from devantures_outils import Panneau
from zones_outils import SLAB_H

LIEU = 'capucines'
CLE = 'cap11-bijouterie'
NOIR, NOIR2, OR = (28, 34, 24), (48, 56, 42), (206, 168, 88)        # bois verni noir-vert, sa moulure claire, l'or
OR2, ARGENT, VERRE = (150, 118, 58), (240, 240, 234), (96, 90, 66)  # or dans l'ombre, lettres, reflet des impostes
PILE, BAIE = 0.46, 4.946666666666666                                 # largeur d'une pile et d'une travée entre deux piles (16,4 m en tout)
ZF, ZI, ZH = 2.52, 2.86, 3.46                                       # bas de la frise, de l'imposte, de la corniche
ZA = 1.82                                                           # naissance des arcs

# capitales fines à empattements, case de 1 de haut : (avance, [(plein, chemin)])
FINES = {
    'M': (1.1, [(False, [(0.12, 0), (0.17, 1)]), (True, [(0.17, 1), (0.53, 0.04)]), (False, [(0.53, 0.04), (0.9, 1)]), (True, [(0.9, 1), (0.97, 0)]), (False, [(0, 0), (0.25, 0)]), (False, [(0.84, 0), (1.1, 0)]), (False, [(0.04, 1), (0.18, 1)]), (False, [(0.9, 1), (1.05, 1)])]),
    'A': (0.9, [(False, [(0.1, 0), (0.45, 1.02)]), (True, [(0.45, 1.02), (0.8, 0)]), (False, [(0.23, 0.33), (0.66, 0.33)]), (False, [(0, 0), (0.22, 0)]), (False, [(0.66, 0), (0.92, 0)])]),
    'T': (0.82, [(False, [(0.03, 0.97), (0.79, 0.97)]), (True, [(0.41, 0.97), (0.41, 0)]), (False, [(0.04, 0.97), (0.04, 0.78)]), (False, [(0.78, 0.97), (0.78, 0.78)]), (False, [(0.27, 0), (0.55, 0)])]),
    'I': (0.3, [(True, [(0.15, 0), (0.15, 1)]), (False, [(0, 0), (0.3, 0)]), (False, [(0, 1), (0.3, 1)])])}


def nom(t, x0, x1, z, h, c, gras=1.0, esp=0.62):
    """« MATI » de `x0` à `x1`, pied en `z`."""
    L = sum(FINES[q][0] + esp for q in 'MATI') - esp; kx = (x1 - x0) / L; x = x0
    for q in 'MATI':
        a, T = FINES[q]
        for plein, Q in T: t.d.line([t.P(x + u * kx, z + v * h) for u, v in Q], fill=c, width=max(1, round((0.13 if plein else 0.075) * gras * h * t.k)))
        x += (a + esp) * kx


def images():
    """Le haut d'une travée (la même plaque pour les trois), la pile, l'affiche."""
    r = {}; t = Panneau(BAIE, ZH - ZA, 40, NOIR)                      # une seule plaque par travée, des arcs à la corniche : imposte, frise, arcs
    zi, zf, h = ZI - ZA, ZF - ZA, ZH - ZA
    t.rect(0.02, zi + 0.03, BAIE - 0.02, h - 0.03, OR); t.rect(0.075, zi + 0.08, BAIE - 0.075, h - 0.08, VERRE)
    g = np.random.default_rng(11)                                    # les reflets du feuillage, en taches
    for k in range(9):
        x, z = g.uniform(0.09, BAIE - 0.3), zi + g.uniform(0.09, h - zi - 0.2)
        t.rect(x, z, x + g.uniform(0.08, 0.22), z + g.uniform(0.05, 0.1), ((74, 70, 50), (116, 106, 76), (134, 124, 90))[k % 3])
    for x in (0.52, 0.95, BAIE - 0.95, BAIE - 0.52): t.rect(x - 0.022, zi + 0.08, x + 0.022, h - 0.08, OR)
    for c, d in (((34, 32, 24), 0.022), (ARGENT, 0.0)): nom(t, 1.36 + d, 3.59 + d, zi + 0.155 - d, 0.3, c)
    t.rect(0, zf + 0.29, BAIE, zi, OR2); t.rect(0, zf, BAIE, zf + 0.04, OR)
    for x0, x1 in ((0.1, 1.85), (BAIE - 1.85, BAIE - 0.1)):          # guirlandes d'or en feston
        Q = [(x0 + (x1 - x0) * i / 36, zf + 0.23 - 0.09 * abs(np.sin(i / 36 * 3 * np.pi))) for i in range(37)]
        t.d.line([t.P(*q) for q in Q], fill=OR, width=round(0.035 * t.k))
    nom(t, BAIE / 2 - 0.46, BAIE / 2 + 0.46, zf + 0.09, 0.17, OR, 1.3, 0.3)
    # les arcs des vitrines : un petit, un grand surbaissé, un petit, sur le reflet de la glace
    for x0, x1 in ((0.08, 1.05), (1.17, BAIE - 1.17), (BAIE - 1.05, BAIE - 0.08)):
        Q = [((x0 + x1) / 2 - (x1 - x0) / 2 * np.cos(i * np.pi / 24), (zf - 0.09) * np.sin(i * np.pi / 24) ** 0.55) for i in range(25)]
        t.d.polygon([t.P(*q) for q in Q], fill=(76, 82, 78)); t.d.line([t.P(*q) for q in Q], fill=OR, width=round(0.11 * t.k))
        t.d.line([t.P((x0 + x1) / 2, 0), t.P((x0 + x1) / 2, zf - 0.12)], fill=OR2, width=round(0.03 * t.k))
    t.rect(0, zf - 0.035, BAIE, zf, OR2); r['cap011-travee'] = t.fini()
    p = Panneau(PILE, ZH, 22, NOIR); p.rect(0.04, 0, 0.065, ZH, NOIR2); p.rect(PILE - 0.065, 0, PILE - 0.04, ZH, NOIR2)
    p.rect(0.09, 0.1, PILE - 0.09, 0.5, OR2); p.rect(0.12, 0.13, PILE - 0.12, 0.47, NOIR)
    for z, l in ((2.34, 0.13), (2.19, 0.07), (2.05, 0.09), (1.9, 0.06), (1.76, 0.07), (1.63, 0.04)): p.d.ellipse([*p.P(PILE / 2 - l / 2 - 0.02, z + 0.06), *p.P(PILE / 2 + l / 2 + 0.02, z - 0.06)], fill=OR)
    p.rect(0.04, 2.44, PILE - 0.04, 2.52, OR); p.rect(0.08, 2.95, PILE - 0.08, 3.35, OR2); p.rect(0.11, 2.98, PILE - 0.11, 3.32, NOIR); p.rect(0.19, 3.05, PILE - 0.19, 3.25, OR)
    r['cap011-pile'] = p.fini()
    m = Panneau(0.8, 0.96, 22, (20, 20, 22)); m.d.ellipse([*m.P(0.17, 0.66), *m.P(0.63, 0.2)], fill=(214, 214, 210)); m.d.ellipse([*m.P(0.25, 0.58), *m.P(0.55, 0.28)], fill=(52, 54, 60))
    m.rect(0.31, 0.66, 0.49, 0.74, (150, 150, 148)); m.rect(0.31, 0.11, 0.49, 0.2, (150, 150, 148)); m.rect(0.19, 0.82, 0.61, 0.86, (224, 224, 220)); r['cap011-affiche'] = m.fini()
    return r


def mati(F, s0, s1, H):
    """Bois noir-vert et or : trois travées (piles, imposte au nom, frise, vitrines à arcs) ; derrière la glace, la boutique ordinaire, inchangée."""
    b = BO.BOUTIQUES[CLE]; fond, sol, mur, P = BO.garnir(b); prof, zs, zh = BO.PROF[b['rang']], b['bas'], ZF + 0.06
    i0, i1, lp = s0 + 0.2, s1 - 0.2, 1.3; p0 = i0 + (i1 - i0 - lp) * b['porte']; k = b['rang0']; k0 = 0
    F.porte(p0, p0 + lp, zh, NOIR, fond, sol, mur)
    for x, y in ((i0, p0 - 0.1), (p0 + lp + 0.1, i1)):
        F.boite(x, y, zs, zh, prof, fond, sol, mur); F.verre(x, y, zs, zh, 0.0, False, prof); k0 = F.etaler(x, y, zs, prof, P, b['rang'], k0)
        F.pan(x, y, 0.0, zs, 0.08, NOIR); F.plat(x, y, 0.0, 0.08, zs, OR)
    pas = BAIE + PILE; l = (s1 - s0) / (4 * PILE + 3 * BAIE)         # les travées suivent la largeur donnée
    for n in range(4): u = s0 + n * pas * l; F.mur(u, u + PILE * l, 0.0, ZH, 0.14, 'cap011-pile')
    for n in range(3):
        u = s0 + (PILE + n * pas) * l; v = u + BAIE * l
        F.mur(u, v, ZA, ZH, 0.1, 'cap011-travee')
        for x in (u + 1.11 * l, v - 1.11 * l):                     # les montants dorés, au pied des arcs
            if not p0 - 0.05 < x < p0 + lp + 0.05: F.pan(x - 0.04, x + 0.04, zs, ZA, 0.05, OR)
    F.mur(s1 - 1.55, s1 - 0.75, 0.7, 1.66, 0.03, 'cap011-affiche')
    F.bloc(s0, s1, 0.0, 0.26, ZH, H, NOIR2, 'fhb')
    F.joue(s0, -0.03, 0.14, 0.0, H, NOIR, -1); F.joue(s1, -0.03, 0.14, 0.0, H, NOIR, 1)


FACADES = {CLE: mati}
# vue d'un lieu voisin : bois noir, la bande des impostes, la corniche
LOIN = {CLE: ((0.0, ZI, -0.05, NOIR), (ZI, ZH, 0.02, (138, 118, 72)), (ZH, None, 0.02, NOIR))}
