"""Pièces de vitrine par métier (T553), pour les boutiques de toutes les rues (`boutiques.py`) : mannequins, objets sur leur socle, décors de fond.
Même « théâtre de papier » que les grands magasins (`silhouettes.py`) : peint par le code, découpé en polygone, posé opaque. Tout est inventé :
ni marque, ni produit copié. Une pièce de plus : une fonction qui rend une `Toile`, une ligne dans `PIECES`. `METIERS` : ce que montre chaque
métier. `python3 pieces_vitrine.py planche.png` les dessine toutes."""
import functools
import math
import random

from PIL import Image, ImageDraw

import silhouettes as SI
from silhouettes import ENCRE, IVOIRE, OR, courbe, teinte

PX, PX_FOND, PX_UNI = 48, 32, 18                                                            # texels par mètre d'une pièce, d'un fond garni, d'un fond uni
PEAU, BOIS, LAITON, BLANC = (232, 206, 180), (176, 128, 84), (206, 166, 92), (250, 248, 242)
Toile = functools.partial(SI.Toile, px=PX)


# ------------------------------------------------------------------ mannequins : 1 m de large, les pieds au sol
TORSE = [(0.96, 0.165), (1.14, 0.125), (1.32, 0.165), (1.44, 0.195), (1.5, 0.15), (1.54, 0.06)]


def demi(z):
    """Demi-largeur du buste à la hauteur z."""
    for (a, u), (b, v) in zip(TORSE, TORSE[1:]):
        if a <= z <= b: return u + (v - u) * (z - a) / (b - a)
    return TORSE[0][1] if z < TORSE[0][0] else TORSE[-1][1]


def corps(t, tete=True, x=0.5):
    """Pied de laiton, tige, cou et tête lisse sans visage."""
    t.ell(x, 0.035, 0.2, 0.035, LAITON); t.rect(x - 0.012, 0.04, x + 0.012, 1.0, LAITON); t.rect(x - 0.045, 1.46, x + 0.045, 1.64, PEAU)
    if tete: t.ell(x, 1.77, 0.088, 0.125, PEAU)
    else: t.ell(x, 1.64, 0.05, 0.018, LAITON)


def buste(t, c, bas=0.96, haut=1.52, plus=0.0, x=0.5):
    Z = [bas + (haut - bas) * k / 14 for k in range(15)]; t.poly([(x - demi(z) - plus, z) for z in Z] + [(x + demi(z) + plus, z) for z in Z[::-1]], c)


def bras(t, c, e, gauche, droit, main=True, x=0.5):
    """Deux bras [(épaule), coude, poignet] ; les manches de la couleur `c`."""
    for q in (gauche, droit):
        if q: Q = [(x + u, z) for u, z in q]; t.ligne(Q, c, e); t.ell(*Q[-1], 0.03, 0.04, PEAU) if main else None


HANCHE, POCHE, BAS = [(-0.17, 1.42), (-0.31, 1.18), (-0.15, 1.04)], [(0.17, 1.42), (0.27, 1.16), (0.19, 0.94)], [(-0.17, 1.42), (-0.25, 1.16), (-0.24, 0.9)]
LEVE = [(0.17, 1.42), (0.32, 1.3), (0.38, 1.52)]


def pantalon(t, c, large=0.075, evase=0.0, ourlet=0.09, x=0.5):
    for g in (-1, 1): t.poly([(x + g * 0.01, 1.0), (x + g * 0.17, 1.0), (x + g * (0.1 + large + evase), ourlet), (x + g * (0.09 - large * 0.5 - evase * 0.3), ourlet)], c); t.ligne([(x + g * 0.1, 0.95), (x + g * (0.11 + evase * 0.3), ourlet + 0.04)], teinte(c, 0.84), 0.012); t.ell(x + g * 0.13, 0.07, 0.075, 0.035, ENCRE)


def jambes(t, x=0.5):
    for g in (-1, 1): t.poly([(x + g * 0.03, 0.95), (x + g * 0.15, 0.95), (x + g * 0.1, 0.1), (x + g * 0.05, 0.1)], PEAU); t.ell(x + g * 0.09, 0.07, 0.07, 0.035, ENCRE)


def jupe(t, c, bas, large, plis=5, x=0.5):
    t.poly(courbe([(x - 0.125, 1.15), (x - 0.18, 0.95), (x - large, bas + 0.1), (x - large, bas)]) + courbe([(x + large, bas), (x + large, bas + 0.1), (x + 0.18, 0.95), (x + 0.125, 1.15)]), c)
    for k in range(plis): u = (k + 0.5) / plis * 2 - 1; t.ligne([(x + u * 0.1, 1.06), (x + u * large * 0.92, bas + 0.02)], teinte(c, 0.82 if k % 2 else 1.12), 0.014)


def rayures(t, c, z0, z1, pas=0.055, e=0.02, x=0.5):
    z = z0
    while z < z1: t.rect(x - demi(z) + 0.005, z, x + demi(z) - 0.005, z + e, c); z += pas


def manteau(c, d, sac=None):
    t = Toile(1.0, 1.92); corps(t); pantalon(t, d); t.poly([(0.33, 1.42), (0.375, 1.14), (0.26, 0.42), (0.74, 0.42), (0.625, 1.14), (0.67, 1.42), (0.58, 1.53), (0.42, 1.53)], c); t.poly([(0.44, 1.52), (0.5, 1.2), (0.56, 1.52)], IVOIRE)
    for g in (-1, 1): t.poly([(0.5 + g * 0.02, 1.16), (0.5 + g * 0.15, 1.42), (0.5 + g * 0.08, 1.55)], teinte(c, 0.84)); t.rect(0.5 + g * 0.14 - 0.05, 0.86, 0.5 + g * 0.14 + 0.05, 0.89, teinte(c, 0.76))
    t.ligne([(0.5, 1.12), (0.5, 0.42)], teinte(c, 0.74), 0.016); t.rect(0.36, 1.1, 0.64, 1.16, teinte(c, 0.7), 0.01); bras(t, teinte(c, 0.94), 0.1, HANCHE, POCHE)
    if sac: t.rect(0.62, 0.56, 0.9, 0.8, sac, 0.03); t.trait([(0.66, 0.79), (0.69, 0.95), (0.83, 0.95), (0.86, 0.79)], teinte(sac, 0.7), 0.02); t.rect(0.73, 0.72, 0.79, 0.75, OR)
    return t


def tailleur(c, chemise, homme=False):
    t = Toile(1.0, 1.92); corps(t); pantalon(t, c, 0.07 if homme else 0.085, 0.0 if homme else 0.05); buste(t, chemise); t.poly([(0.335, 1.44), (0.36, 1.14), (0.31, 0.84), (0.49, 0.84), (0.5, 1.16), (0.43, 1.52)], c); t.poly([(0.665, 1.44), (0.64, 1.14), (0.69, 0.84), (0.51, 0.84), (0.5, 1.16), (0.57, 1.52)], c)
    for g in (-1, 1): t.poly([(0.5 + g * 0.01, 1.14), (0.5 + g * 0.13, 1.4), (0.5 + g * 0.06, 1.53)], teinte(c, 1.35))
    if homme: t.poly([(0.485, 1.5), (0.515, 1.5), (0.53, 1.22), (0.5, 1.16), (0.47, 1.22)], (150, 40, 48))
    bras(t, teinte(c, 0.92), 0.09, BAS, POCHE); [t.ell(0.5, z, 0.012, 0.012, OR) for z in (1.08, 0.98)]; return t


def robe(c, d, bas=0.5, large=0.3, motif=0, manches=False):
    t = Toile(1.0, 1.92); corps(t); jambes(t); jupe(t, c, bas, large); buste(t, c, 1.1, 1.46); t.poly([(0.42, 1.47), (0.5, 1.33), (0.58, 1.47)], PEAU); t.rect(0.37, 1.1, 0.63, 1.15, d, 0.01)
    if motif:
        r = random.Random(motif)
        for _ in range(46):
            z = bas + 0.03 + r.random() * (1.38 - bas); w = demi(z) if z > 1.0 else 0.15 + (large - 0.17) * (1.0 - z) / (1.0 - bas); x = 0.5 + (r.random() * 2 - 1) * w * 0.88; t.ell(x, z, 0.02, 0.02, d)
    bras(t, c if manches else PEAU, 0.075 if manches else 0.052, HANCHE, LEVE if motif else POCHE); return t


def maille(c, j, col=True):
    """Gros pull à côtes et longue jupe."""
    t = Toile(1.0, 1.92); corps(t); jambes(t); jupe(t, j, 0.3, 0.24, 7); buste(t, c, 0.93, 1.5, 0.03); bras(t, teinte(c, 0.95), 0.115, HANCHE, POCHE); t.rect(0.42, 1.48, 0.58, 1.6, c, 0.03) if col else None
    for k in range(-3, 4): t.ligne([(0.5 + k * 0.042, 0.97), (0.5 + k * 0.045, 1.42)], teinte(c, 0.86 if k % 2 else 1.1), 0.012)
    t.rect(0.31, 0.92, 0.69, 0.97, teinte(c, 0.82), 0.01); return t


def marin(c, r, bas):
    t = Toile(1.0, 1.92); corps(t); pantalon(t, bas, 0.085, 0.03, 0.2); buste(t, c, 0.94, 1.48, 0.012); rayures(t, r, 0.99, 1.4); bras(t, c, 0.095, HANCHE, POCHE); [t.ligne([(0.5 + g * (0.2 + 0.09 * k), 1.36 - 0.17 * k), (0.5 + g * (0.27 + 0.05 * k), 1.32 - 0.17 * k)], r, 0.02) for g in (-1, 1) for k in (0, 1)]
    t.ell(0.5, 1.88, 0.1, 0.03, r); t.rect(0.41, 1.83, 0.59, 1.88, r, 0.02); return t


def chemise(c, cravate, rayee=None):
    """Buste d'homme sans tête, sur son pied de bois : chemise à col."""
    t = Toile(0.62, 1.5); x = 0.31; t.ell(x, 0.04, 0.17, 0.04, BOIS); t.rect(x - 0.02, 0.04, x + 0.02, 0.66, BOIS); t.poly([(x - 0.24, 1.3), (x - 0.19, 0.62), (x + 0.19, 0.62), (x + 0.24, 1.3), (x + 0.08, 1.42), (x - 0.08, 1.42)], c)
    if rayee: [t.ligne([(x + k * 0.045, 0.64), (x + k * 0.05, 1.32)], rayee, 0.012) for k in range(-4, 5)]
    for g in (-1, 1): t.ligne([(x + g * 0.22, 1.26), (x + g * 0.27, 0.98), (x + g * 0.24, 0.72)], teinte(c, 0.93), 0.1); t.poly([(x, 1.32), (x + g * 0.12, 1.36), (x + g * 0.07, 1.47), (x, 1.42)], teinte(c, 1.05))
    if cravate: t.poly([(x - 0.03, 1.36), (x + 0.03, 1.36), (x + 0.045, 0.86), (x, 0.79), (x - 0.045, 0.86)], cravate)
    else: [t.ell(x, 0.74 + 0.12 * k, 0.01, 0.01, teinte(c, 0.6)) for k in range(5)]
    return t


def bain(c, d, deux=False):
    t = Toile(1.0, 1.92); corps(t); jambes(t); buste(t, PEAU)
    if deux: t.poly([(0.33, 1.06), (0.67, 1.06), (0.76, 0.42), (0.6, 0.5), (0.36, 0.72)], d); t.ell(0.44, 1.32, 0.075, 0.07, c); t.ell(0.56, 1.32, 0.075, 0.07, c)
    else: buste(t, c, 0.98, 1.38); t.poly([(0.34, 1.0), (0.66, 1.0), (0.54, 0.86), (0.46, 0.86)], c); t.rect(0.37, 1.12, 0.63, 1.17, d)
    [t.ligne([(0.5 + g * 0.08, 1.36), (0.5 + g * 0.1, 1.5)], c, 0.018) for g in (-1, 1)]; bras(t, PEAU, 0.05, HANCHE, LEVE); t.ell(0.5, 1.84, 0.26, 0.04, (232, 206, 150)); t.ell(0.5, 1.87, 0.11, 0.05, (240, 218, 166)); t.rect(0.39, 1.835, 0.61, 1.86, d); return t


def mariee(voile):
    t = Toile(1.45 if voile else 1.1, 1.95); x = 0.5; c = (252, 249, 242); o = (216, 208, 198)
    if voile: t.poly(courbe([(x, 1.9), (x + 0.42, 1.5), (x + 0.6, 0.5), (1.42, 0.03)]) + [(x, 0.03)], (232, 232, 234))
    corps(t); w = 0.42 if voile else 0.24; t.poly(courbe([(x - 0.12, 1.16), (x - 0.18, 0.95), (x - w * 0.7, 0.4), (x - w, 0.02)]) + courbe([(x + w + (0.36 if voile else 0.2), 0.02), (x + w * 0.8, 0.4), (x + 0.18, 0.95), (x + 0.12, 1.16)]), c)
    for k in range(6): u = k / 2.5 - 1; t.ligne([(x + u * 0.09, 1.08), (x + u * w * 0.96 + (0.12 if u > 0 else 0), 0.05)], o, 0.012)
    buste(t, c, 1.12, 1.4); t.rect(x - 0.13, 1.12, x + 0.13, 1.16, o, 0.01); r = random.Random(4); [t.ell(x + (r.random() * 2 - 1) * 0.13, 1.18 + r.random() * 0.2, 0.012, 0.012, o) for _ in range(26)]
    bras(t, PEAU, 0.05, HANCHE, [(0.17, 1.4), (0.22, 1.16), (0.06, 1.06)]); [t.ell(x + 0.04 + dx, 1.05 + dz, 0.055, 0.055, q) for dx, dz, q in ((0, 0, (240, 196, 190)), (0.07, 0.03, (250, 236, 220)), (-0.06, 0.03, (222, 150, 150)), (0.01, 0.07, BLANC), (0.02, -0.07, (112, 146, 98)))]; t.ell(x, 1.88, 0.1, 0.022, (236, 220, 180)); return t


def enfant(haut, bas, d, sorte):
    """Mannequin d'enfant, 1,15 m."""
    t = Toile(0.72, 1.24); x = 0.36; t.ell(x, 0.03, 0.17, 0.03, LAITON); t.ell(x, 1.05, 0.095, 0.115, PEAU); t.rect(x - 0.03, 0.88, x + 0.03, 0.98, PEAU)
    for g in (-1, 1): t.rect(x + g * 0.065 - 0.035, 0.06, x + g * 0.065 + 0.035, 0.5, PEAU if bas is None else bas, 0.01); t.rect(x + g * 0.075 - 0.055, 0.02, x + g * 0.075 + 0.055, 0.2 if sorte == 'cire' else 0.08, d, 0.02)
    if sorte == 'robe': t.poly([(x - 0.1, 0.88), (x + 0.1, 0.88), (x + 0.11, 0.7), (x + 0.24, 0.32), (x - 0.24, 0.32), (x - 0.11, 0.7)], haut); r = random.Random(3); [t.ell(x + (r.random() * 2 - 1) * 0.15, 0.35 + r.random() * 0.45, 0.016, 0.016, d) for _ in range(22)]; t.poly([(x - 0.08, 0.92), (x + 0.08, 0.92), (x + 0.1, 0.84), (x - 0.1, 0.84)], BLANC)
    elif sorte == 'cire':
        t.poly([(x - 0.13, 0.88), (x + 0.13, 0.88), (x + 0.21, 0.36), (x - 0.21, 0.36)], haut); t.ligne([(x, 0.86), (x, 0.37)], teinte(haut, 0.74), 0.016); [t.ell(x + 0.035, 0.46 + 0.12 * k, 0.014, 0.014, d) for k in range(4)]; t.ell(x, 1.08, 0.135, 0.145, haut); t.ell(x, 1.03, 0.085, 0.1, PEAU); [t.rect(x + g * 0.11 - 0.04, 0.48, x + g * 0.11 + 0.04, 0.55, teinte(haut, 0.84)) for g in (-1, 1)]
    else:
        t.poly([(x - 0.13, 0.88), (x + 0.13, 0.88), (x + 0.14, 0.48), (x - 0.14, 0.48)], haut)
        if sorte == 'marin': [t.rect(x - 0.13, 0.53 + 0.055 * k, x + 0.13, 0.55 + 0.055 * k, d) for k in range(6)]
        if sorte == 'pierrot': [t.ell(x, 0.56 + 0.11 * k, 0.028, 0.028, d) for k in range(3)]; t.ell(x, 0.89, 0.17, 0.045, BLANC); t.poly([(x - 0.09, 1.12), (x + 0.09, 1.12), (x, 1.24)], d)
        if sorte == 'pull': t.poly([(x - 0.05, 0.62), (x + 0.05, 0.62), (x, 0.74)], d); t.rect(x - 0.14, 0.48, x + 0.14, 0.52, teinte(haut, 0.8))
    for g in (-1, 1): t.ligne([(x + g * 0.12, 0.84), (x + g * 0.21, 0.68), (x + g * (0.2 if g < 0 else 0.27), 0.54 if g < 0 else 0.8)], haut if sorte != 'robe' else PEAU, 0.07 if sorte != 'robe' else 0.045)
    return t


# ------------------------------------------------------------------ lingerie, bas, sous-vêtements
def dessous(c, d):
    """Buste d'atelier sur pied tourné : un ensemble bordé de dentelle."""
    t = Toile(0.6, 1.5); x = 0.3; t.ell(x, 0.04, 0.17, 0.04, LAITON); t.rect(x - 0.016, 0.04, x + 0.016, 0.62, LAITON); t.poly(courbe([(x - 0.15, 0.6), (x - 0.24, 0.8), (x - 0.06, 0.98), (x - 0.21, 1.22), (x - 0.16, 1.38)]) + courbe([(x + 0.16, 1.38), (x + 0.21, 1.22), (x + 0.06, 0.98), (x + 0.24, 0.8), (x + 0.15, 0.6)]), PEAU)
    t.poly([(x - 0.175, 0.82), (x + 0.175, 0.82), (x + 0.15, 0.68), (x + 0.04, 0.6), (x - 0.04, 0.6), (x - 0.15, 0.68)], c); t.rect(x - 0.175, 0.8, x + 0.175, 0.83, d)
    for g in (-1, 1): t.ell(x + g * 0.075, 1.13, 0.085, 0.08, c); t.ligne([(x + g * 0.09, 1.18), (x + g * 0.11, 1.38)], c, 0.016); [t.ell(x + g * (0.02 + 0.035 * k), 1.19 - 0.01 * abs(k - 2), 0.014, 0.014, d) for k in range(5)]
    t.rect(x - 0.14, 1.04, x + 0.14, 1.07, d); t.ell(x, 1.4, 0.055, 0.02, LAITON); return t


def portant(C, longs):
    """Portant de laiton, une pièce de soie par cintre."""
    t = Toile(1.15, 1.55); [t.rect(x, 0.0, x + 0.025, 1.45, LAITON) for x in (0.04, 1.085)]; t.rect(0.04, 1.42, 1.11, 1.45, LAITON); [t.rect(x - 0.05, 0.0, x + 0.09, 0.025, LAITON) for x in (0.04, 1.08)]
    for k, c in enumerate(C):
        x = 0.18 + k * 0.8 / (len(C) - 1); b = longs[k % len(longs)]; t.ligne([(x, 1.43), (x, 1.36)], ENCRE, 0.012); t.poly([(x - 0.075, 1.32), (x, 1.37), (x + 0.075, 1.32), (x + 0.1, b), (x - 0.1, b)], c); t.ligne([(x - 0.03, 1.28), (x - 0.045, b + 0.02)], teinte(c, 1.18), 0.014); t.rect(x - 0.1, b, x + 0.1, b + 0.03, teinte(c, 0.74))
    return t


def calecons(M):
    """Six caleçons à motifs pendus à deux fils, sur un cadre de bois."""
    t = Toile(1.3, 1.6); [t.rect(x, 0.0, x + 0.05, 1.58, BOIS) for x in (0.0, 1.25)]; [t.rect(0.0, z, 1.3, z + 0.03, teinte(BOIS, 0.8)) for z in (1.52, 0.78)]
    for i, (c, d, m) in enumerate(M):
        x, z = 0.25 + (i % 3) * 0.4, 1.48 - (i // 3) * 0.75; t.poly([(x - 0.15, z), (x + 0.15, z), (x + 0.19, z - 0.42), (x + 0.03, z - 0.42), (x, z - 0.2), (x - 0.03, z - 0.42), (x - 0.19, z - 0.42)], c); t.rect(x - 0.15, z - 0.055, x + 0.15, z, teinte(d, 0.9))
        P = [(-0.1, 0.12), (0.0, 0.12), (0.1, 0.12), (-0.13, 0.24), (-0.05, 0.22), (0.05, 0.22), (0.13, 0.24), (-0.12, 0.35), (0.12, 0.35)]
        for u, v in P:
            if m == 'pois': t.ell(x + u, z - v, 0.02, 0.02, d)
            elif m == 'ancre': t.ligne([(x + u, z - v - 0.025), (x + u, z - v + 0.025)], d, 0.012); t.ligne([(x + u - 0.02, z - v - 0.015), (x + u + 0.02, z - v - 0.015)], d, 0.012)
            else: t.rect(x + u - 0.02, z - v - 0.05, x + u + 0.02, z - v + 0.05, d)
    return t


def bas(C):
    """Jambes de vitrine, chacune dans son collant ou sa chaussette."""
    t = Toile(1.05, 1.05); t.rect(0.02, 0.0, 1.03, 0.12, BLANC, 0.02)
    for k, (c, h) in enumerate(C):
        x = 0.16 + k * 0.2; t.poly(courbe([(x - 0.07, 0.98), (x - 0.06, 0.6), (x - 0.085, 0.42), (x - 0.03, 0.22)]) + [(x + 0.09, 0.14), (x + 0.1, 0.18)] + courbe([(x + 0.04, 0.24), (x + 0.075, 0.45), (x + 0.05, 0.62), (x + 0.075, 0.98)]), PEAU if h < 0.9 else c)
        if h < 0.9: t.poly(courbe([(x - 0.075, h), (x - 0.085, 0.4), (x - 0.03, 0.22)]) + [(x + 0.09, 0.14), (x + 0.1, 0.18)] + courbe([(x + 0.04, 0.24), (x + 0.08, 0.42), (x + 0.07, h)]), c); [t.ligne([(x - 0.055, z), (x + 0.055, z)], teinte(c, 0.7), 0.018) for z in (h - 0.04, h - 0.1)]
    return t


# ------------------------------------------------------------------ objets, chacun sur son socle
def socle(t, x0, x1, z, c): t.rect(x0, 0.0, x1, z, c, 0.01); t.rect(x0 - 0.02, z - 0.04, x1 + 0.02, z, teinte(c, 1.12), 0.01); t.rect(x1 - 0.05, 0.0, x1, z - 0.04, teinte(c, 0.86))


def escarpin(t, x, z, c, g=1, k=1.0):
    P = lambda L: [(x + g * u * k, z + v * k) for u, v in L]
    t.poly(P([(-0.12, 0.13), (-0.13, 0.0), (-0.105, 0.0), (-0.09, 0.07), (0.02, 0.012), (0.15, 0.0), (0.17, 0.03), (0.06, 0.07), (0.0, 0.085), (-0.05, 0.12)]), c); t.trait(P([(-0.1, 0.12), (-0.05, 0.075), (0.04, 0.08)]), teinte(c, 1.3), 0.012)


def bottine(t, x, z, c): t.poly([(x - 0.08, z + 0.26), (x + 0.04, z + 0.26), (x + 0.05, z + 0.11), (x + 0.16, z + 0.05), (x + 0.16, z), (x - 0.02, z), (x - 0.03, z + 0.02), (x - 0.05, z), (x - 0.1, z)], c); t.ligne([(x - 0.02, z + 0.24), (x + 0.01, z + 0.12)], teinte(c, 0.6), 0.016); t.rect(x - 0.1, z - 0.005, x + 0.16, z + 0.02, teinte(c, 0.55))


def souliers(C, s):
    t = Toile(1.15, 1.2); [socle(t, a, b, h, s) for a, b, h in ((0.04, 0.42, 0.62), (0.42, 0.76, 0.86), (0.76, 1.1, 0.42))]
    escarpin(t, 0.24, 0.62, C[0]); escarpin(t, 0.6, 0.86, C[1], -1, 1.05); bottine(t, 0.9, 0.42, C[2]); return t


def cuir(t, x, z, l, h, c, anse=0.12): t.poly([(x - l * 0.44, z + h), (x + l * 0.44, z + h), (x + l * 0.5, z), (x - l * 0.5, z)], c); t.trait([(x - l * 0.26, z + h), (x - l * 0.24, z + h + anse * 1.4), (x + l * 0.24, z + h + anse * 1.4), (x + l * 0.26, z + h)], teinte(c, 0.7), 0.022); t.poly([(x - l * 0.44, z + h), (x + l * 0.44, z + h), (x + l * 0.36, z + h * 0.58), (x - l * 0.36, z + h * 0.58)], teinte(c, 1.18)); t.rect(x - 0.02, z + h * 0.5, x + 0.02, z + h * 0.64, OR)


def sacs(C, s):
    """Étagère à deux tablettes, quatre sacs."""
    t = Toile(1.15, 1.5); [t.rect(x, 0.0, x + 0.03, 1.46, s) for x in (0.02, 1.1)]; [t.rect(0.02, z, 1.13, z + 0.045, s) for z in (0.02, 0.5, 1.0)]
    for (x, z, l, h), c in zip(((0.3, 0.545, 0.36, 0.26), (0.83, 0.545, 0.3, 0.3), (0.32, 1.045, 0.32, 0.24), (0.82, 1.045, 0.4, 0.26)), C): cuir(t, x, z, l, h, c)
    t.rect(0.2, 0.065, 0.95, 0.4, teinte(C[0], 0.72), 0.04); [t.rect(x, 0.065, x + 0.05, 0.4, OR, 0.01) for x in (0.32, 0.78)]; t.rect(0.5, 0.36, 0.66, 0.42, ENCRE, 0.02); return t


def cocottes(C):
    """Pyramide de cocottes de fonte, de la plus grande à la plus petite."""
    t = Toile(1.5, 1.45); g = (222, 214, 200); t.rect(0.02, 0.0, 1.48, 0.16, g, 0.01); t.rect(0.3, 0.1, 1.24, 0.56, teinte(g, 0.9)); t.rect(0.56, 0.5, 0.98, 0.93, teinte(g, 0.82))
    for x, z, k, c in ((0.3, 0.16, 1.0, C[0]), (0.78, 0.16, 1.0, C[1]), (1.22, 0.16, 0.9, C[2]), (0.54, 0.56, 0.92, C[2]), (1.0, 0.56, 0.86, C[3]), (0.77, 0.93, 0.78, C[4])):
        w, h = 0.21 * k, 0.24 * k; t.rect(x - w, z, x + w, z + h, c, 0.06); [t.rect(x + g * w - 0.04, z + h * 0.62, x + g * w + 0.04, z + h * 0.8, teinte(c, 0.84), 0.015) for g in (-1, 1)]; t.ell(x, z + h, w * 1.04, 0.075 * k, teinte(c, 1.14)); t.rect(x - w * 1.04, z + h - 0.03 * k, x + w * 1.04, z + h, teinte(c, 0.78), 0.01); t.rect(x - 0.03, z + h + 0.06 * k, x + 0.03, z + h + 0.11 * k, OR, 0.012); t.ligne([(x - w * 0.6, z + h * 0.2), (x - w * 0.6, z + h * 0.7)], teinte(c, 1.4), 0.02)
    return t


def canape(c, d):
    t = Toile(1.9, 0.95); t.rect(0.12, 0.3, 1.78, 0.88, c, 0.1); t.rect(0.04, 0.14, 0.3, 0.64, teinte(c, 0.88), 0.09); t.rect(1.6, 0.14, 1.86, 0.64, teinte(c, 0.88), 0.09); t.rect(0.26, 0.16, 0.95, 0.46, teinte(c, 1.1), 0.05); t.rect(0.95, 0.16, 1.64, 0.46, teinte(c, 1.05), 0.05)
    [t.rect(x, 0.0, x + 0.05, 0.15, BOIS) for x in (0.14, 1.7)]; [t.poly([(x, 0.44), (x + 0.36, 0.48), (x + 0.32, 0.8), (x - 0.02, 0.77)], q) for x, q in ((0.4, d), (1.14, IVOIRE))]; t.ligne([(1.15, 0.6), (1.46, 0.64)], d, 0.03); return t


def lampe(c, pied=LAITON):
    t = Toile(0.6, 1.75); t.ell(0.3, 0.03, 0.17, 0.03, pied); t.rect(0.287, 0.03, 0.313, 1.3, pied); t.poly([(0.12, 1.72), (0.48, 1.72), (0.58, 1.28), (0.02, 1.28)], c); t.poly([(0.22, 1.7), (0.38, 1.7), (0.42, 1.3), (0.18, 1.3)], teinte(c, 1.16)); return t


def fauteuil(c):
    t = Toile(0.95, 1.05); [t.ligne([(x, 0.3), (y, 0.0)], BOIS, 0.045) for x, y in ((0.2, 0.1), (0.74, 0.84))]; t.poly(courbe([(0.16, 0.4), (0.0, 0.95), (0.3, 1.04), (0.5, 1.02)]) + courbe([(0.5, 1.02), (0.92, 1.0), (0.86, 0.5), (0.8, 0.3)]), c); t.rect(0.12, 0.26, 0.86, 0.48, teinte(c, 1.14), 0.08); t.ell(0.12, 0.5, 0.09, 0.09, teinte(c, 0.86)); t.ell(0.85, 0.5, 0.09, 0.09, teinte(c, 0.86)); return t


def tissus(C):
    """Rouleaux de toile dressés, un drapé qui tombe."""
    t = Toile(1.15, 1.45); t.rect(0.02, 0.0, 1.13, 0.14, BOIS)
    for k, c in enumerate(C): x = 0.13 + k * 0.18; h = 1.12 + 0.24 * ((k * 5) % 3) / 2; t.rect(x - 0.075, 0.12, x + 0.075, h, c, 0.03); t.rect(x - 0.05, 0.14, x - 0.02, h - 0.03, teinte(c, 1.22)); t.ell(x, h, 0.075, 0.03, teinte(c, 0.8)); t.ell(x, h, 0.025, 0.012, IVOIRE)
    c = C[1]; t.poly(courbe([(0.75, 0.96), (0.7, 0.4), (0.62, 0.1), (0.5, 0.0)]) + [(1.15, 0.0), (1.1, 0.96)], c); [t.ligne([(0.8 + 0.08 * k, 0.92), (0.66 + 0.13 * k, 0.03)], teinte(c, 0.8 if k % 2 else 1.18), 0.02) for k in range(4)]; return t


def bijoux(v, p):
    """Socle de velours, buste à collier, bagues et bracelets."""
    t = Toile(1.0, 1.35); socle(t, 0.05, 0.95, 0.52, v); t.poly(courbe([(0.16, 0.52), (0.2, 0.86), (0.36, 0.96), (0.37, 1.22)]) + courbe([(0.47, 1.22), (0.48, 0.96), (0.64, 0.86), (0.68, 0.52)]), p); t.trait([(0.31, 0.98), (0.36, 0.74), (0.48, 0.74), (0.53, 0.98)], OR, 0.028); t.ell(0.42, 0.76, 0.045, 0.05, (90, 190, 200)); [t.ell(0.42 + g * 0.06, 0.8, 0.02, 0.02, BLANC) for g in (-1, 1)]
    t.rect(0.7, 0.52, 0.92, 0.6, p, 0.02); t.ell(0.81, 0.68, 0.065, 0.075, OR); t.ell(0.81, 0.68, 0.042, 0.052, v); t.ell(0.81, 0.76, 0.03, 0.025, BLANC); return t


def montres(v, B):
    t = Toile(1.1, 1.25); [socle(t, a, b, h, v) for a, b, h in ((0.03, 0.36, 0.56), (0.38, 0.72, 0.74), (0.74, 1.07, 0.5))]
    for x, z, c in ((0.2, 0.56, B[0]), (0.55, 0.74, B[1]), (0.9, 0.5, B[2])): t.ell(x, z + 0.17, 0.115, 0.17, teinte(v, 1.7)); t.rect(x - 0.045, z + 0.0, x + 0.045, z + 0.36, c, 0.02); t.ell(x, z + 0.18, 0.09, 0.09, OR); t.ell(x, z + 0.18, 0.068, 0.068, BLANC); t.ligne([(x, z + 0.235), (x, z + 0.18), (x + 0.035, z + 0.165)], ENCRE, 0.014)
    return t


def coffrets(C, r):
    """Pyramide de coffrets à ruban, bol de chocolats ou de feuilles au sommet."""
    t = Toile(1.2, 1.35); t.rect(0.02, 0.0, 1.18, 0.3, (92, 62, 46), 0.01); t.rect(0.0, 0.27, 1.2, 0.32, (124, 86, 62), 0.01)
    for (x, z, w), c in zip(((0.23, 0.32, 0.38), (0.62, 0.32, 0.36), (1.0, 0.32, 0.34), (0.42, 0.58, 0.36), (0.81, 0.58, 0.34)), C): t.rect(x - w / 2, z, x + w / 2, z + 0.25, c, 0.01); t.rect(x - w / 2, z + 0.18, x + w / 2, z + 0.25, teinte(c, 1.2), 0.01); t.rect(x - 0.02, z, x + 0.02, z + 0.25, r); t.ell(x - 0.035, z + 0.26, 0.035, 0.022, r); t.ell(x + 0.035, z + 0.26, 0.035, 0.022, r)
    t.poly(courbe([(0.42, 1.04), (0.45, 0.86), (0.78, 0.86), (0.81, 1.04)]), BLANC); [t.ell(0.62 + u, 1.06 + v, 0.05, 0.045, q) for u, v, q in ((-0.13, 0, (96, 56, 38)), (-0.04, 0.01, (70, 40, 30)), (0.05, 0, (110, 66, 42)), (0.13, 0, (76, 44, 32)), (-0.08, 0.065, (120, 74, 48)), (0.01, 0.07, (84, 50, 36)), (0.09, 0.06, (232, 214, 184)), (0.0, 0.13, (92, 54, 38)))]; return t


def macarons(C):
    """Cône de macarons sur son présentoir : pâtissiers et confiseurs."""
    t = Toile(0.85, 1.4); t.ell(0.425, 0.03, 0.2, 0.03, LAITON); t.rect(0.4, 0.03, 0.45, 0.44, LAITON); t.rect(0.04, 0.42, 0.81, 0.47, BLANC, 0.02)
    for j in range(8):
        n = 5 - (j + 1) // 2; w = 0.145
        for i in range(n): x, z, c = 0.425 + (i - (n - 1) / 2) * w, 0.47 + j * 0.108, C[(i + j * 2) % len(C)]; t.rect(x - 0.066, z, x + 0.066, z + 0.042, c, 0.02); t.rect(x - 0.056, z + 0.04, x + 0.056, z + 0.062, IVOIRE); t.rect(x - 0.066, z + 0.06, x + 0.066, z + 0.102, teinte(c, 1.1), 0.02)
    return t


def boites(C):
    """Boîtes à thé rondes, en pile, étiquette claire."""
    t = Toile(1.2, 1.5); t.rect(0.02, 0.0, 1.18, 0.4, (70, 46, 36), 0.01)
    for i, (x, z) in enumerate(((0.18, 0.4), (0.46, 0.4), (0.74, 0.4), (1.02, 0.4), (0.32, 0.73), (0.6, 0.73), (0.88, 0.73), (0.46, 1.06), (0.74, 1.06))): c = C[i % len(C)]; t.rect(x - 0.12, z, x + 0.12, z + 0.31, c, 0.015); t.rect(x - 0.125, z + 0.25, x + 0.125, z + 0.32, teinte(c, 1.3), 0.02); t.rect(x - 0.075, z + 0.08, x + 0.075, z + 0.19, IVOIRE, 0.01); t.rect(x - 0.05, z + 0.125, x + 0.05, z + 0.14, OR)
    return t


def pains():
    """Panier de baguettes, miches et croissants : boulangers."""
    t = Toile(1.25, 1.4); t.rect(0.02, 0.0, 1.23, 0.46, BOIS, 0.01); [t.rect(0.02, 0.1 + 0.12 * k, 1.23, 0.12 + 0.12 * k, teinte(BOIS, 0.8)) for k in range(3)]; g = (214, 150, 82)
    for k in range(5): x = 0.16 + 0.085 * k; t.ligne([(x, 0.5), (x - 0.05 + 0.03 * k, 1.3)], teinte(g, 0.94 + 0.05 * (k % 2)), 0.085); [t.ligne([(x - 0.03 + 0.012 * k * j / 3, 0.72 + 0.17 * j), (x + 0.02, 0.77 + 0.17 * j)], (244, 206, 150), 0.02) for j in range(3)]
    t.poly([(0.06, 0.78), (0.62, 0.78), (0.56, 0.46), (0.12, 0.46)], (150, 104, 62)); [t.ell(x, z, 0.15, 0.1, q) for x, z, q in ((0.82, 0.54, (190, 122, 62)), (1.06, 0.54, (206, 140, 76)), (0.94, 0.68, (180, 112, 56)))]; [t.trait([(x - 0.07, z), (x, z + 0.06), (x + 0.07, z)], (240, 206, 156), 0.018) for x, z in ((0.82, 0.57), (1.06, 0.57), (0.94, 0.71))]
    for x in (0.8, 1.02): t.trait([(x - 0.09, 0.8), (x - 0.02, 0.96), (x + 0.06, 0.96), (x + 0.12, 0.8)], (222, 156, 84), 0.075)
    return t


def flacons(C, s):
    t = Toile(1.15, 1.35); [socle(t, a, b, h, s) for a, b, h in ((0.03, 0.4, 0.5), (0.4, 0.76, 0.72), (0.76, 1.12, 0.42))]
    for (x, z, w, h), c in zip(((0.215, 0.5, 0.25, 0.32), (0.58, 0.72, 0.22, 0.38), (0.94, 0.42, 0.27, 0.27)), C): t.rect(x - w / 2, z, x + w / 2, z + h, c, 0.03); t.rect(x - w / 2 + 0.03, z + 0.03, x - w / 2 + 0.06, z + h - 0.04, teinte(c, 1.35)); t.rect(x - 0.045, z + h, x + 0.045, z + h + 0.1, LAITON, 0.01); t.rect(x - w * 0.28, z + h * 0.3, x + w * 0.28, z + h * 0.6, IVOIRE); t.rect(x - w * 0.2, z + h * 0.43, x + w * 0.2, z + h * 0.48, ENCRE)
    return t


def bocaux():
    """Savons à la coupe et boules de bain dans leurs bocaux."""
    t = Toile(1.15, 1.4); t.rect(0.02, 0.0, 1.13, 0.5, (150, 112, 78), 0.01); t.rect(0.0, 0.46, 1.15, 0.52, (180, 140, 100), 0.01); P = [(240, 170, 176), (250, 226, 150), (160, 206, 196), (196, 176, 220)]
    for x, c in ((0.2, P[0]), (0.94, P[2])): t.rect(x - 0.15, 0.52, x + 0.15, 0.98, (222, 232, 230), 0.04); [t.ell(x - 0.09 + 0.09 * (k % 3), 0.58 + 0.095 * (k // 3), 0.046, 0.046, P[(k + int(x)) % 4] if k % 2 else c) for k in range(12)]; t.rect(x - 0.12, 0.98, x + 0.12, 1.03, LAITON, 0.01); t.ell(x, 1.06, 0.035, 0.035, LAITON)
    for k, c in enumerate(P): t.rect(0.41, 0.52 + 0.13 * k, 0.73, 0.64 + 0.13 * k, c, 0.01); t.ligne([(0.44, 0.6 + 0.13 * k), (0.7, 0.57 + 0.13 * k)], teinte(c, 1.14), 0.018)
    return t


def coiffes(C):
    """Têtes à postiches."""
    t = Toile(1.15, 1.2); t.rect(0.02, 0.0, 1.13, 0.44, BLANC, 0.01); t.rect(0.02, 0.36, 1.13, 0.4, (64, 190, 186))
    for k, c in enumerate(C): x = 0.21 + k * 0.365; z = 0.44 + 0.1 * (k % 2); t.rect(x - 0.02, 0.44, x + 0.02, z + 0.12, LAITON); t.ell(x, z + 0.4, 0.17, 0.2, c); t.rect(x - 0.17, z + 0.12, x + 0.17, z + 0.4, c, 0.06); t.ell(x, z + 0.33, 0.095, 0.15, PEAU); t.rect(x - 0.04, z + 0.1, x + 0.04, z + 0.22, PEAU); t.trait([(x - 0.1, z + 0.4), (x, z + 0.52), (x + 0.1, z + 0.4)], teinte(c, 1.2), 0.05)
    return t


def lunettes(C, s):
    t = Toile(1.1, 1.45); t.rect(0.08, 0.0, 1.02, 0.12, s); t.rect(0.05, 0.1, 1.05, 1.42, s, 0.02); t.rect(0.1, 0.15, 1.0, 1.37, teinte(s, 1.25), 0.01)
    for i, c in enumerate(C):
        x, z = 0.33 + (i % 2) * 0.44, 1.2 - (i // 2) * 0.29
        for g in (-1, 1): t.ell(x + g * 0.088, z, 0.078, 0.066, c); t.ell(x + g * 0.088, z, 0.052, 0.042, (206, 222, 226) if i % 3 else (96, 84, 78))
        t.rect(x - 0.03, z + 0.01, x + 0.03, z + 0.03, c)
    return t


def lames():
    """Panneau de couteaux, manches de bois et de corne, en éventail."""
    t = Toile(1.15, 1.45); t.rect(0.04, 0.0, 1.11, 1.42, (84, 32, 34), 0.02); t.rect(0.08, 0.04, 1.07, 1.38, (116, 40, 42), 0.01)
    for k in range(7): a = math.radians(24 + 22 * k); u, v = math.cos(a), math.sin(a); X = lambda r, e=0.0: (0.575 + u * r - v * e, 0.42 + v * r + u * e); t.poly([X(0.3, -0.022), X(0.62, -0.01), X(0.68, 0.0), X(0.6, 0.024), X(0.3, 0.024)], (222, 226, 228)); t.ligne([X(0.12), X(0.29)], (BOIS, (60, 42, 34), (232, 220, 196))[k % 3], 0.05); t.ell(*X(0.3), 0.02, 0.02, OR)
    for k in range(4): x = 0.2 + 0.25 * k; t.rect(x - 0.08, 0.16, x + 0.08, 0.2, (216, 220, 222), 0.01); t.rect(x - 0.02, 0.1, x + 0.1, 0.15, BOIS, 0.01)
    return t


def berceau():
    t = Toile(1.2, 1.5); b = (240, 236, 226); t.trait([(0.1, 0.1), (0.6, -0.04), (1.1, 0.1)], BOIS, 0.05); t.poly([(0.08, 0.66), (1.12, 0.66), (1.0, 0.16), (0.2, 0.16)], b); [t.rect(0.2 + 0.13 * k, 0.2, 0.225 + 0.13 * k, 0.62, (206, 200, 188)) for k in range(7)]; t.rect(0.04, 0.62, 1.16, 0.69, b, 0.02); t.poly(courbe([(0.16, 0.69), (0.4, 0.86), (0.8, 0.84), (1.04, 0.69)]), (176, 206, 214)); t.poly(courbe([(0.02, 0.6), (0.0, 1.1), (0.14, 1.42), (0.2, 1.48)]) + courbe([(0.2, 1.48), (0.36, 1.36), (0.52, 1.0), (0.56, 0.68)]), (250, 240, 236)); [t.ligne([(0.2, 1.44), (x, 0.7)], (226, 212, 210), 0.012) for x in (0.12, 0.26, 0.4)]; t.ell(0.2, 1.46, 0.045, 0.03, OR)
    t.ell(0.86, 0.86, 0.09, 0.09, (206, 160, 110)); [t.ell(0.86 + g * 0.07, 0.94, 0.035, 0.035, (206, 160, 110)) for g in (-1, 1)]; [t.ell(0.86 + g * 0.03, 0.87, 0.011, 0.011, ENCRE) for g in (-1, 1)]; return t


def comptoir(pat):
    """Comptoir de café : machine de laiton, cloche à gâteaux, tasses."""
    t = Toile(1.5, 1.45); t.rect(0.02, 0.0, 1.48, 0.66, pat, 0.01); [t.rect(0.08 + 0.35 * k, 0.08, 0.38 + 0.35 * k, 0.56, teinte(pat, 1.2), 0.01) for k in range(4)]; t.rect(0.0, 0.63, 1.5, 0.7, (214, 206, 192), 0.01)
    t.rect(0.12, 0.7, 0.68, 1.12, LAITON, 0.05); t.rect(0.18, 0.76, 0.62, 0.94, (70, 56, 46), 0.02); [t.rect(x, 0.86, x + 0.05, 0.95, (222, 222, 220)) for x in (0.28, 0.46)]; [t.ell(x, 0.79, 0.045, 0.035, BLANC) for x in (0.3, 0.49)]; [t.ell(0.2 + 0.1 * k, 1.15, 0.045, 0.035, BLANC) for k in range(5)]
    t.rect(0.84, 0.7, 1.4, 0.74, BLANC, 0.01); t.poly(courbe([(0.86, 0.74), (0.88, 1.2), (1.36, 1.2), (1.38, 0.74)]), (222, 230, 228)); t.ell(1.12, 1.1, 0.03, 0.03, LAITON); t.rect(0.94, 0.75, 1.3, 0.88, (132, 78, 48), 0.02); t.rect(0.94, 0.86, 1.3, 0.92, (250, 236, 220), 0.02); [t.ell(0.99 + 0.085 * k, 0.94, 0.022, 0.022, (206, 48, 54)) for k in range(4)]; return t


def image(c, s):
    """Grande image encadrée : `drap`, un drapé en noir et blanc ; `or`, un sac d'écus ; `volute`, une vapeur ; `louer`, une affiche unie."""
    t = SI.Toile(1.4, 1.9, 34); t.rect(0.02, 0.0, 1.38, 1.88, teinte(c, 0.5)); t.rect(0.07, 0.05, 1.33, 1.83, c)
    if s == 'drap':
        for k in range(9): a = 0.12 + 0.13 * k; q = (0.35, 0.95, 1.25, 0.7)[k % 4]; t.trait([(a, 1.78), (a + 0.22, 1.2), (a - 0.12, 0.7), (min(1.25, a + 0.18), 0.1)], teinte((150, 148, 146), q), 0.09)
        t.poly(courbe([(0.42, 1.7), (0.7, 1.4), (0.52, 1.0), (0.78, 0.6), (0.6, 0.12)]) + courbe([(0.86, 0.12), (1.06, 0.6), (0.84, 1.0), (1.0, 1.4), (0.74, 1.72)]), (236, 233, 230)); t.trait([(0.62, 1.6), (0.82, 1.2), (0.66, 0.9), (0.86, 0.5)], (196, 193, 190), 0.03)
    elif s == 'or': [t.ell(0.7 + u, z, 0.17, 0.06, q) for u, z, q in ((-0.26, 0.4, OR), (0.24, 0.4, OR), (-0.26, 0.5, (250, 214, 120)), (0.24, 0.5, (250, 214, 120)), (0.0, 0.62, OR), (0.0, 0.72, (252, 222, 136)))]; t.ell(0.7, 1.24, 0.28, 0.28, OR); t.ell(0.7, 1.24, 0.22, 0.22, (250, 216, 126)); t.poly([(0.7 + (0.15 if k % 2 == 0 else 0.065) * math.sin(k * math.pi / 5), 1.24 + (0.15 if k % 2 == 0 else 0.065) * math.cos(k * math.pi / 5)) for k in range(10)], (196, 144, 60))
    elif s == 'volute': [t.trait([(0.4 + 0.2 * k, 0.2), (0.1 + 0.3 * k, 0.8), (1.1 - 0.2 * k, 1.1), (0.5 + 0.2 * k, 1.7)], q, 0.07) for k, q in enumerate(((90, 220, 214), (236, 120, 190), (150, 150, 250)))]
    else: t.rect(0.2, 1.2, 1.2, 1.5, IVOIRE); t.rect(0.2, 0.3, 1.2, 1.05, teinte(c, 1.3)); [t.rect(0.3, z, 0.3 + w, z + 0.05, IVOIRE) for z, w in ((0.85, 0.7), (0.7, 0.55), (0.55, 0.62))]; t.rect(0.32, 1.3, 1.08, 1.4, teinte(c, 0.7))
    return t


B, K, R, V, J, O_ = (46, 62, 108), (40, 38, 44), (188, 48, 52), (64, 104, 84), (240, 194, 74), (232, 120, 50)
PIECES = {
    'manteau1': lambda: manteau((200, 156, 104), (58, 56, 64), (120, 56, 44)), 'manteau2': lambda: manteau((72, 92, 86), (214, 202, 184)), 'tailleur1': lambda: tailleur((58, 66, 96), BLANC), 'tailleur2': lambda: tailleur((196, 184, 166), (250, 240, 226)), 'costume': lambda: tailleur((70, 72, 80), (226, 234, 244), True),
    'robe1': lambda: robe((222, 92, 76), (250, 226, 180), 0.5, 0.31, 7), 'robe2': lambda: robe((38, 36, 44), (196, 160, 96), 0.62, 0.2), 'robe3': lambda: robe((92, 132, 112), (240, 232, 208), 0.24, 0.3, 3, True), 'maille1': lambda: maille((240, 230, 210), (166, 84, 54)), 'maille2': lambda: maille((178, 62, 58), (72, 70, 80), False),
    'marin1': lambda: marin(BLANC, B, B), 'marin2': lambda: marin(B, BLANC, (226, 214, 192)), 'chemise1': lambda: chemise((178, 204, 230), None, BLANC), 'chemise2': lambda: chemise(BLANC, B), 'chemise3': lambda: chemise((236, 176, 180), None),
    'bain1': lambda: bain((236, 92, 74), (250, 214, 90)), 'bain2': lambda: bain((44, 160, 166), (250, 232, 206), True), 'bain3': lambda: bain(K, (220, 214, 204)), 'mariee1': lambda: mariee(True), 'mariee2': lambda: mariee(False),
    'enfant1': lambda: enfant(J, None, B, 'cire'), 'enfant2': lambda: enfant(BLANC, B, B, 'marin'), 'enfant3': lambda: enfant((190, 208, 226), None, (176, 74, 78), 'robe'), 'enfant4': lambda: enfant(BLANC, BLANC, K, 'pierrot'), 'enfant5': lambda: enfant((196, 74, 60), (196, 170, 130), (250, 226, 170), 'pull'), 'enfant6': lambda: enfant((232, 150, 178), None, (250, 222, 120), 'robe'),
    'dessous1': lambda: dessous((250, 240, 226), (222, 196, 176)), 'dessous2': lambda: dessous((128, 40, 72), (226, 150, 164)), 'dessous3': lambda: dessous((36, 34, 42), (150, 146, 156)), 'soies': lambda: portant([(240, 208, 200), (132, 44, 74), (246, 236, 220), (44, 42, 56), (186, 200, 190)], [0.52, 0.7, 0.42]), 'penderie': lambda: portant([(64, 80, 128), (232, 222, 204), (196, 88, 66), (108, 128, 104), (56, 52, 58)], [0.62, 0.5, 0.7]),
    'calecons1': lambda: calecons([(B, BLANC, 'ancre'), ((240, 226, 190), R, 'pois'), (R, BLANC, 'raie'), ((116, 176, 190), BLANC, 'raie'), (V, J, 'pois'), (J, B, 'ancre')]), 'calecons2': lambda: calecons([(BLANC, B, 'raie'), (K, O_, 'pois'), ((214, 150, 170), BLANC, 'pois'), (O_, BLANC, 'ancre'), ((96, 120, 180), J, 'raie'), (V, BLANC, 'ancre')]),
    'bas': lambda: bas([(K, 1.0), ((150, 44, 60), 1.0), ((92, 128, 168), 0.56), ((222, 176, 84), 0.5), ((86, 112, 92), 0.6)]), 'souliers1': lambda: souliers([(196, 40, 46), (34, 32, 38), (150, 92, 56)], (236, 226, 210)), 'souliers2': lambda: souliers([(236, 196, 90), (44, 92, 120), (60, 44, 40)], (214, 164, 140)), 'sacs1': lambda: sacs([(150, 82, 46), (186, 48, 50), (52, 70, 104), (214, 176, 116)], BLANC), 'sacs2': lambda: sacs([(66, 96, 82), (228, 160, 70), (124, 52, 60), (60, 56, 62)], BOIS),
    'cocottes1': lambda: cocottes([(206, 60, 24), (228, 88, 32), (240, 116, 44), (248, 148, 62), (252, 186, 98)]), 'cocottes2': lambda: cocottes([(34, 84, 128), (62, 122, 160), (120, 168, 184), (196, 214, 206), (240, 226, 190)]), 'canape': lambda: canape((228, 176, 60), (52, 96, 112)), 'lampe1': lambda: lampe((252, 232, 190)), 'lampe2': lambda: lampe((222, 124, 78), K), 'fauteuil': lambda: fauteuil((92, 122, 110)), 'tissus': lambda: tissus([(200, 84, 60), (62, 104, 118), (236, 220, 188), (150, 108, 70), (120, 136, 92)]),
    'bijoux': lambda: bijoux((222, 214, 206), (246, 242, 236)), 'montres': lambda: montres((40, 40, 52), [(206, 70, 52), (56, 104, 168), (238, 234, 226)]), 'coffrets': lambda: coffrets([(132, 60, 44), (232, 214, 184), (64, 44, 40), (222, 158, 88), (150, 44, 52)], OR), 'macarons': lambda: macarons([(240, 176, 186), (186, 206, 150), (232, 190, 120), (176, 140, 110), (206, 186, 222)]), 'boites': lambda: boites([(38, 58, 110), (170, 50, 46), (48, 102, 82), (222, 164, 72)]), 'pains': pains,
    'flacons1': lambda: flacons([(244, 196, 130), (226, 140, 150), (150, 196, 206)], BLANC), 'flacons2': lambda: flacons([(92, 150, 116), (250, 224, 150), (176, 146, 196)], (70, 130, 96)), 'bocaux': bocaux, 'coiffes': lambda: coiffes([(74, 46, 34), (214, 168, 98), (150, 58, 40)]), 'lunettes': lambda: lunettes([K, (150, 92, 52), R, B, (206, 160, 90), V, (120, 64, 90), K], (96, 66, 46)), 'lames': lames, 'berceau': berceau, 'comptoir': lambda: comptoir((104, 58, 42)),
    'drap': lambda: image((58, 57, 58), 'drap'), 'ecus': lambda: image((36, 48, 92), 'or'), 'volute': lambda: image((40, 34, 72), 'volute'), 'louer1': lambda: image((176, 52, 48), 'louer'), 'louer2': lambda: image((52, 84, 128), 'louer'), 'voilier': SI.voilier}


# ------------------------------------------------------------------ fonds : 3,5 × 2,3 m
def spots(t, c=(255, 246, 222), n=3):
    """Nappes de lumière des lampes du plafond."""
    v = Image.new('RGBA', t.im.size, (*c, 0)); a = Image.new('L', t.im.size, 0); d = ImageDraw.Draw(a)
    for j in range(8):
        for k in range(n): x, u = 3.5 * (k + 0.5) / n, 0.03 + 0.05 * (8 - j) / 8; d.polygon([t.p(x - u, 2.3), t.p(x + u, 2.3), t.p(x + u + 0.05 * (8 - j), 0.9), t.p(x - u - 0.05 * (8 - j), 0.9)], fill=12 * (j + 1))
    v.putalpha(a); t.im.alpha_composite(v); t.d = ImageDraw.Draw(t.im)


def panneaux(c, n=4):
    def f(t):
        for k in range(n): x = 3.5 * k / n; t.rect(x + 0.08, 0.7, x + 3.5 / n - 0.08, 2.12, teinte(c, 0.88), 0.01); t.rect(x + 0.11, 0.73, x + 3.5 / n - 0.11, 2.09, teinte(c, 1.05), 0.01); t.rect(x + 0.08, 0.1, x + 3.5 / n - 0.08, 0.56, teinte(c, 0.88), 0.01); t.rect(x + 0.11, 0.13, x + 3.5 / n - 0.11, 0.53, teinte(c, 1.03), 0.01)
    return f


def velours(c):
    def f(t): [t.rect(3.5 * k / 22, 0, 3.5 * (k + 1) / 22, 2.3, teinte(c, (0.72, 0.92, 1.12, 0.94)[k % 4])) for k in range(22)]; t.rect(0, 2.16, 3.5, 2.3, teinte(c, 0.6))
    return f


def etagere(genre, bois, C, graine):
    """Quatre tablettes éclairées, garnies serré : boîtes, flacons, vêtements pliés, livres et bibelots."""
    def f(t):
        r = random.Random(graine)
        for z in (0.12, 0.66, 1.2, 1.74):
            t.rect(0.05, z, 3.45, z + 0.46, teinte(bois, 0.6)); x = 0.1
            while x < 3.3:
                c = C[r.randrange(len(C))]
                if genre == 'plis': w = 0.34; [t.rect(x, z + 0.075 * k, x + w - 0.04, z + 0.075 * k + 0.066, C[(r.randrange(len(C)))], 0.02) for k in range(4 + r.randrange(2))]
                elif genre == 'flacons': w, h = 0.1 + 0.07 * r.random(), 0.16 + 0.16 * r.random(); t.rect(x, z, x + w, z + h, c, 0.015); t.rect(x + w * 0.35, z + h, x + w * 0.65, z + h + 0.06, LAITON); w += 0.04
                else: w, h = 0.15 + 0.17 * r.random(), 0.17 + 0.2 * r.random(); t.rect(x, z, x + w, z + h, c); t.rect(x, z + h * 0.72, x + w, z + h, teinte(c, 1.18)); w += 0.03
                x += w
            t.rect(0, z - 0.05, 3.5, z, bois); t.rect(0, z - 0.065, 3.5, z - 0.05, teinte(bois, 0.6)); t.rect(0.05, z + 0.42, 3.45, z + 0.46, (255, 238, 196))
        [t.rect(x, 0, x + 0.05, 2.3, bois) for x in (0, 1.15, 2.3, 3.45)]
    return f


def f_penderie(t):
    r = random.Random(6); C = [(64, 80, 128), (232, 222, 204), (196, 88, 66), (108, 128, 104), (56, 52, 58), (214, 176, 116), (150, 60, 70)]; t.rect(0.1, 1.92, 3.4, 1.95, LAITON); x = 0.16
    while x < 3.3: w = 0.07 + 0.05 * r.random(); c = C[r.randrange(7)]; b = 0.75 + 0.5 * r.random(); t.poly([(x, 1.8), (x + w / 2, 1.9), (x + w, 1.8), (x + w, b), (x, b)], c); t.rect(x + w * 0.65, b, x + w, 1.8, teinte(c, 0.78)); x += w + 0.012
    t.rect(0, 0.0, 3.5, 0.5, (150, 118, 88)); t.rect(0, 0.46, 3.5, 0.5, (190, 156, 120)); [t.rect(0.15 + 0.42 * k, 0.5, 0.45 + 0.42 * k, 0.62, C[k % 7], 0.02) for k in range(8)]


def f_marine(t):
    t.rect(0, 0, 3.5, 0.85, (92, 158, 190)); [t.rect(0.35 * k, 0, 0.35 * k + 0.175, 0.3, (236, 240, 238)) for k in range(10)]; r = random.Random(2); [t.ligne([(x, z), (x + 0.22, z)], (190, 220, 228), 0.014) for x, z in ((r.random() * 3.2, 0.36 + r.random() * 0.45) for _ in range(20))]
    for x, k, c in ((0.6, 1.0, (250, 248, 240)), (1.75, 0.7, (240, 196, 80)), (2.8, 1.15, (222, 92, 76))): z = 0.8; t.poly([(x - 0.3 * k, z), (x + 0.3 * k, z), (x + 0.2 * k, z - 0.13 * k), (x - 0.22 * k, z - 0.13 * k)], (60, 78, 116)); t.poly([(x - 0.02, z + 0.04), (x - 0.02, z + 0.8 * k), (x - 0.32 * k, z + 0.04)], c); t.poly([(x + 0.03, z + 0.04), (x + 0.03, z + 0.6 * k), (x + 0.26 * k, z + 0.04)], teinte(c, 0.9))


def f_fete(t):
    """Chambre d'enfant : nuages de papier et fanions."""
    SI.nuages(t, ((0.6, 1.2, 1.1), (1.9, 1.5, 1.3), (3.0, 1.1, 1.0), (1.2, 0.7, 0.8), (2.5, 0.6, 0.9))); C = [(232, 112, 96), (246, 206, 110), (112, 170, 176), (238, 170, 180)]; t.trait([(0, 2.2), (1.75, 1.75), (3.5, 2.2)], BLANC, 0.012)
    for k, (x, z) in enumerate(courbe([(0, 2.2), (1.75, 1.75), (3.5, 2.2)], 15)): t.poly([(x - 0.09, z), (x + 0.09, z), (x, z - 0.2)], C[k % 4])


def f_rideaux(t):
    C = [(196, 84, 62), (236, 222, 194), (64, 108, 122), (222, 170, 76)]
    for i, c in enumerate(C):
        x = 0.05 + 0.86 * i
        for k in range(6): a = x + 0.13 * k; t.poly([(a, 2.2), (a + 0.14, 2.2), (a + 0.05 + 0.07 * abs(k - 2.5) + 0.1, 1.05), (a + 0.14, 0), (a, 0), (a + 0.02 + 0.06 * abs(k - 2.5), 1.05)], teinte(c, (0.82, 1.0, 1.16)[k % 3]))
        t.rect(x + 0.06, 1.0, x + 0.82, 1.08, OR, 0.03)
    t.rect(0, 2.18, 3.5, 2.24, LAITON)


def f_cuisine(t):
    for j in range(11):
        for i in range(17): t.rect(i * 0.21 + 0.006, j * 0.21 + 0.006, i * 0.21 + 0.2, j * 0.21 + 0.2, (238, 234, 222) if (i * 7 + j * 5) % 6 else (206, 220, 216))
    for z, C in ((1.3, ((224, 88, 34), (58, 118, 158), (240, 190, 80), (196, 44, 46), (112, 150, 104), (240, 130, 50))), (0.72, ((120, 168, 184), (232, 110, 40), (250, 236, 206), (70, 110, 90), (246, 160, 70), (180, 50, 52)))):
        t.rect(0, z - 0.06, 3.5, z, BOIS); t.rect(0, z - 0.09, 3.5, z - 0.06, teinte(BOIS, 0.6))
        for k, c in enumerate(C): x = 0.3 + 0.58 * k; t.rect(x - 0.19, z, x + 0.19, z + 0.22, c, 0.04); t.ell(x, z + 0.22, 0.2, 0.055, teinte(c, 1.16)); t.ell(x, z + 0.29, 0.03, 0.03, OR)


def f_bistro(t):
    t.rect(0, 0, 3.5, 0.85, (124, 40, 38)); [t.rect(0.5 * k + 0.02, 0.06, 0.5 * k + 0.48, 0.78, (158, 52, 46), 0.03) for k in range(7)]; t.rect(0, 0.82, 3.5, 0.9, LAITON)
    for k in range(3): x = 0.12 + 1.14 * k; t.rect(x, 1.0, x + 1.0, 2.1, LAITON, 0.03); t.rect(x + 0.05, 1.05, x + 0.95, 2.05, (176, 158, 130), 0.02); t.poly([(x + 0.2, 1.05), (x + 0.45, 1.05), (x + 0.8, 2.05), (x + 0.6, 2.05)], (206, 192, 164)); r = random.Random(k); [t.rect(x + 0.1 + 0.1 * j, 1.06, x + 0.155 + 0.1 * j, 1.26 + 0.14 * r.random(), ((60, 92, 66), (150, 84, 44), (190, 160, 90))[r.randrange(3)], 0.01) for j in range(8)]
    [(t.ell(x, 1.95, 0.13, 0.13, (255, 240, 200)), t.rect(x - 0.01, 2.06, x + 0.01, 2.3, LAITON)) for x in (0.05, 1.18, 2.32, 3.45)]


def f_hall(t):
    [t.rect(3.5 * k / 7, 0, 3.5 * k / 7 + 0.02, 2.3, (196, 178, 148)) for k in range(8)]; t.rect(0, 0, 3.5, 0.5, (120, 82, 56)); t.rect(1.05, 0, 2.45, 0.95, (92, 58, 42), 0.02); t.rect(1.0, 0.92, 2.5, 1.0, (222, 214, 200), 0.01); [t.rect(1.25 + 0.25 * k, 1.35 + 0.2 * j, 1.42 + 0.25 * k, 1.5 + 0.2 * j, (150, 108, 70)) for k in range(4) for j in range(3)]
    for x in (0.5, 3.0): t.poly([(x - 0.13, 1.7), (x + 0.13, 1.7), (x + 0.2, 1.42), (x - 0.2, 1.42)], (255, 236, 186)); t.rect(x - 0.02, 1.1, x + 0.02, 1.42, LAITON); t.ell(x, 0.62, 0.24, 0.3, (76, 118, 78)); t.rect(x - 0.13, 0.1, x + 0.13, 0.42, (206, 196, 176), 0.02)


def f_noir(t): [t.rect(0.3 + 0.62 * k, 0.4, 0.34 + 0.62 * k, 2.3, (52, 50, 54)) for k in range(6)]; spots(t, (255, 236, 200), 4)


MODE = [(222, 206, 180), (90, 104, 140), (190, 96, 74), (236, 230, 218), (120, 132, 106), (60, 58, 66)]
FONDS = {'f-blanc': ((226, 222, 212), (200, 194, 182), panneaux((218, 213, 202))), 'f-sable': ((236, 218, 190), (214, 190, 158), spots), 'f-rose': ((250, 216, 210), (238, 186, 184), panneaux((246, 208, 204), 3)), 'f-prune': ((92, 34, 54), (60, 24, 40), velours((106, 38, 60))), 'f-nuit': ((40, 50, 88), (26, 32, 60), velours((46, 58, 100))), 'f-noir': ((40, 38, 42), (58, 54, 56), f_noir),
         'f-penderie': ((232, 222, 206), (214, 200, 180), f_penderie), 'f-plis': ((200, 170, 130), (170, 136, 98), etagere('plis', (196, 160, 118), MODE, 3)), 'f-boites': ((90, 60, 44), (70, 46, 34), etagere('boites', (112, 74, 50), [(222, 164, 72), (232, 214, 184), (150, 44, 52), (48, 102, 82), (38, 58, 110), (196, 110, 70)], 5)), 'f-flacons': ((240, 236, 228), (226, 220, 210), etagere('flacons', (232, 228, 220), [(244, 196, 130), (226, 140, 150), (150, 196, 206), (120, 170, 130), (190, 160, 206), (250, 230, 170)], 7)),
         'f-marine': ((206, 228, 238), (240, 244, 240), f_marine), 'f-fete': ((186, 216, 226), (228, 238, 236), f_fete), 'f-rideaux': ((240, 230, 212), (226, 212, 190), f_rideaux), 'f-cuisine': ((214, 210, 198), (206, 200, 188), f_cuisine), 'f-bistro': ((196, 176, 140), (170, 148, 112), f_bistro), 'f-hall': ((222, 206, 176), (206, 188, 156), f_hall)}

# métier : (fonds, sol, joues, pièces dans l'ordre où elles se suivent) ; une boutique part de son rang dans les deux listes, ou donne les siennes
METIERS = {
    'mode': (('f-penderie', 'f-sable', 'f-plis', 'f-blanc'), (190, 158, 124), (226, 214, 194), ('manteau1', 'robe1', 'tailleur1', 'maille1', 'robe3', 'manteau2', 'robe2', 'tailleur2')),
    'homme': (('f-plis', 'f-sable'), (150, 116, 84), (206, 184, 152), ('chemise1', 'costume', 'chemise2', 'chemise3')), 'maille': (('f-plis', 'f-sable'), (190, 158, 124), (222, 204, 176), ('maille1', 'maille2', 'manteau2')), 'marin': (('f-marine',), (206, 186, 152), (214, 230, 236), ('marin1', 'marin2', 'voilier')),
    'lingerie': (('f-rose', 'f-prune', 'f-noir'), (206, 170, 160), (238, 200, 196), ('dessous1', 'soies', 'dessous2', 'dessous3')), 'calecon': (('f-sable', 'f-plis'), (170, 126, 86), (226, 204, 170), ('calecons1', 'calecons2')), 'bas': (('f-blanc',), (196, 204, 210), (226, 230, 232), ('bas', 'dessous1')), 'bain': (('f-marine', 'f-sable'), (236, 214, 168), (206, 228, 234), ('bain1', 'bain2', 'bain3')),
    'enfant': (('f-fete', 'f-marine'), (222, 200, 164), (206, 226, 230), ('enfant1', 'enfant2', 'enfant3', 'voilier', 'enfant5')), 'costume-enfant': (('f-prune', 'f-fete'), (150, 84, 62), (120, 44, 60), ('enfant4', 'enfant6', 'enfant5')), 'bebe': (('f-fete',), (236, 226, 206), (222, 234, 236), ('berceau', 'enfant3')), 'mariee': (('f-blanc', 'f-rose'), (232, 224, 212), (240, 236, 228), ('mariee1', 'mariee2')),
    'chaussures': (('f-sable', 'f-blanc'), (214, 176, 150), (240, 216, 196), ('souliers1', 'souliers2')), 'sacs': (('f-blanc', 'f-sable'), (206, 184, 156), (236, 230, 220), ('sacs1', 'sacs2')), 'cuisine': (('f-cuisine',), (196, 160, 120), (232, 228, 216), ('cocottes1', 'cocottes2')), 'couteaux': (('f-noir', 'f-boites'), (120, 82, 58), (90, 66, 52), ('lames',)),
    'rideaux': (('f-rideaux',), (176, 128, 88), (236, 222, 196), ('canape', 'lampe1', 'tissus', 'fauteuil', 'lampe2')), 'meubles': (('f-blanc', 'f-sable'), (190, 160, 124), (232, 228, 218), ('fauteuil', 'lampe2', 'canape', 'lampe1')), 'bijoux': (('f-blanc', 'f-nuit'), (226, 220, 212), (236, 232, 226), ('bijoux',)), 'montres': (('f-nuit', 'f-noir'), (52, 54, 72), (44, 50, 80), ('montres',)),
    'chocolat': (('f-boites',), (120, 82, 58), (112, 74, 52), ('coffrets', 'macarons')), 'the': (('f-boites',), (110, 78, 56), (96, 66, 48), ('boites', 'coffrets')), 'pain': (('f-bistro',), (190, 150, 104), (206, 176, 130), ('pains', 'macarons')), 'beaute': (('f-flacons',), (232, 226, 216), (240, 236, 228), ('flacons1', 'flacons2')), 'savon': (('f-flacons',), (190, 156, 118), (222, 206, 180), ('bocaux', 'flacons1')),
    'coiffure': (('f-blanc',), (206, 226, 224), (226, 238, 236), ('coiffes',)), 'optique': (('f-flacons', 'f-sable'), (150, 112, 80), (206, 180, 146), ('lunettes',)), 'cafe': (('f-bistro',), (130, 86, 60), (170, 140, 104), ('comptoir',)), 'hotel': (('f-hall',), (150, 110, 78), (222, 206, 176), ()), 'ecran': (('f-nuit',), (60, 60, 84), (52, 58, 92), ('volute',)), 'or': (('f-nuit',), (60, 60, 84), (52, 58, 92), ('ecus',)), 'image': (('f-noir',), (80, 76, 78), (62, 60, 64), ('drap',)),
    'vide': (('f-blanc',), (170, 166, 158), (206, 202, 194), ('louer1', 'louer2'))}


def rogner(im, l, h, C):
    """La pièce sans son vide autour : un tiers de feuille en moins."""
    H, W = im.shape[:2]; x0, x1 = max(0, math.floor(min(a for a, _ in C) * W) - 1), min(W, math.ceil(max(a for a, _ in C) * W) + 1); z0, z1 = max(0, math.floor(min(b for _, b in C) * H) - 1), min(H, math.ceil(max(b for _, b in C) * H) + 1)
    return im[H - z1:H - z0, x0:x1], l * (x1 - x0) / W, h * (z1 - z0) / H, [((a * W - x0) / (x1 - x0), (b * H - z0) / (z1 - z0)) for a, b in C]


@functools.lru_cache(None)
def pieces():
    uni = ('f-blanc', 'f-sable', 'f-rose', 'f-prune', 'f-nuit', 'f-noir'); r = SI.decoupees(PIECES, {n: q for n, q in FONDS.items() if n not in uni}, PX_FOND); r.update(SI.decoupees({}, {n: FONDS[n] for n in uni}, PX_UNI))
    return {n: q if q[3] is None else rogner(*q) for n, q in r.items()}


if __name__ == '__main__':
    import sys
    P = pieces(); W = 1500; x = y = h = 0; S = Image.new('RGB', (W, 1800), (120, 120, 120)); d = ImageDraw.Draw(S)
    for n, (a, _, _, q) in P.items():
        if x + a.shape[1] > W: x = 0; y += h + 14; h = 0
        im = Image.fromarray(a); m = Image.new('L', im.size, 0 if q else 255); ImageDraw.Draw(m).polygon([(u * im.width, (1 - v) * im.height) for u, v in q], fill=255) if q else None
        S.paste(im, (x, y), m); d.text((x, y + im.height), n, fill=(255, 255, 255)); x += im.width + 6; h = max(h, im.height)
    S.crop((0, 0, W, y + h + 14)).save(sys.argv[1]); L = {n: len(q[3]) - 2 for n, q in P.items() if q[3]}; print(L, 'moyenne', sum(L.values()) / len(L), 'texels', sum(q[0].shape[0] * q[0].shape[1] for q in P.values()))
