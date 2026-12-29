"""113-115, rue Saint-Lazare (lieu `havre`, T776) : la brasserie 1900, sous son nom de jeu (`docs/lieux/commerces.md`).
Vu sur les photos Panoramax du 18 mai 2018, les seules à 360° là, regardées seulement. Mètres depuis le bord gauche vu de la rue et depuis le trottoir.

Brasserie Morillard (`morillard`)
  police : une grosse lettre bâton au néon blanc bleuté par caisson, sur la marquise ; sur le bandeau, « MORILLARD » doré en lettres 1900 à panses rondes, « SALON DE THE » en petit à droite
  couleurs : brun-noir et bronze, caissons brun-rouge sombre, filet violet le long de la marquise, lettres blanches et or
  forme en gros : marquise saillante sur toute la largeur, frise ajourée ; dessous le bandeau sombre, des glaces à montants fins, l'entrée en retrait à droite
  enseigne sur la rue : neuf caissons en dièdre dressés sur la marquise, la même lettre sur leurs deux pans (lue de l'amont comme de l'aval)
  signes distinctifs : les caissons, le filet violet, la frise, les cartes blanches collées aux glaces"""
import numpy as np

import boutiques as BO
from devantures_outils import Panneau, aplat, creux, uni

LIEU = 'havre'
NOM = 'MORILLARD'
BRUN, BRONZE, NOIR, FOND = (34, 28, 25), (112, 90, 56), (22, 19, 18), (12, 11, 11)
OR, BLANC, CAISSON, VIOLET = (232, 200, 128), (240, 250, 255), (74, 36, 34), (168, 120, 255)
TUBE = (176, 214, 236)                                                            # l'âme bleutée du néon
PAN, H_C, DEMI, AVANCE = 0.5, 0.82, 0.41, 0.29                                       # un pan de caisson (largeur, hauteur), sa demi-ouverture et sa pointe
PX_C, L_M, H_B = 66, 2.9, 0.4                                                       # texels par mètre des caissons ; le mot du bandeau ; hauteur du bandeau
SAILLIE, H_F, L_F = 1.0, 0.42, 11.4 / 8                                              # la marquise : avancée, hauteur de la frise, son motif


def arc(x, y, rx, ry, a0, a1, n=12):
    return [(float(x + rx * np.cos(np.radians(a0 + (a1 - a0) * k / n))), float(y + ry * np.sin(np.radians(a0 + (a1 - a0) * k / n)))) for k in range(n + 1)]


# nos lettres 1900, case de 1 de haut : (avance, chemins) ; le M à deux arches, les barres basses ou hautes, les jambes qui s'évasent
ART = {
    'M': (1.12, [arc(0.28, 0.6, 0.22, 0.38, 180, 0) + [(0.5, 0.04)], arc(0.72, 0.6, 0.22, 0.38, 180, 0) + [(0.96, 0.18), (1.04, 0.04)], [(0.06, 0.62), (0.05, 0.2), (-0.03, 0.02)]]),
    'O': (0.84, [arc(0.36, 0.5, 0.31, 0.49, 0, 360, 24)]),
    'R': (0.82, [[(0.1, 0.02), (0.1, 0.98)], [(0.02, 0.98), (0.36, 0.98)] + arc(0.36, 0.72, 0.28, 0.26, 90, -90) + [(0.1, 0.46)], [(0.34, 0.46), (0.52, 0.22), (0.6, 0.04), (0.74, 0.08)]]),
    'I': (0.38, [[(0.16, 0.02), (0.16, 0.98)], [(0.05, 0.98), (0.27, 0.98)], [(0.05, 0.02), (0.27, 0.02)]]),
    'L': (0.66, [[(0.02, 0.98), (0.14, 0.95), (0.13, 0.03)], [(0.03, 0.02), (0.38, 0.02), (0.54, 0.08), (0.58, 0.28)]]),
    'A': (0.86, [[(0.0, 0.02), (0.13, 0.12), (0.25, 0.64), (0.4, 0.98), (0.5, 0.98), (0.61, 0.64), (0.67, 0.12), (0.8, 0.02)], [(0.18, 0.32), (0.64, 0.32)]]),
    'D': (0.86, [[(0.1, 0.02), (0.1, 0.98)], [(0.0, 0.98), (0.32, 0.98)] + arc(0.32, 0.5, 0.42, 0.48, 90, -90, 16) + [(0.0, 0.02)]])}


def images():
    r = {}
    for c in sorted(set(NOM)):                                                       # un pan par lettre : grosse bâton blanche, âme bleutée (le tube au néon)
        p = Panneau(PAN, H_C, PX_C, CAISSON); p.rect(0, 0, PAN, 0.022, BRONZE); p.rect(0, H_C - 0.022, PAN, H_C, BRONZE)
        a, b = {'M': (0.035, 0.465)}.get(c, (0.065, 0.435))
        if c == 'I': p.rect(0.2, 0.08, 0.3, 0.72, BLANC); p.rect(0.234, 0.113, 0.266, 0.687, TUBE)
        else: p.baton(a, b, 0.08, 0.64, c, BLANC, 0.155); p.baton(a + 0.033, b - 0.033, 0.113, 0.574, c, TUBE, 0.04)
        r['113-c' + c] = p.fini()
    m = Panneau(L_M, H_B, 80, BRUN); m.rect(0, 0.018, L_M, 0.036, OR); m.rect(0, H_B - 0.036, L_M, H_B - 0.018, OR)
    for dx, c, e in ((0.012, (10, 8, 6), 0.13), (0.0, OR, 0.13)): m.plume(0.08 + dx, L_M - 0.11 + dx, 0.075 - dx, 0.27, NOM, c, e, 0.0, ART)
    r['113-mot'] = m.fini()
    s = Panneau(1.3, H_B, 68, BRUN); s.rect(0, 0.018, 1.3, 0.036, OR); s.rect(0, H_B - 0.036, 1.3, H_B - 0.018, OR); s.baton(0.08, 1.22, 0.11, 0.14, 'SALON DE THE', (206, 180, 120), 0.14); r['113-salon'] = s.fini()
    h = Panneau(1.0, H_B, 40, BRUN); h.rect(0, 0.018, 1.0, 0.036, OR); h.rect(0, H_B - 0.036, 1.0, H_B - 0.018, OR)
    for k in range(10): h.rect(0.06 + 0.09 * k, 0.09, 0.1 + 0.09 * k, H_B - 0.09, (184, 152, 92))
    r['113-peigne'] = h.fini()
    f = Panneau(L_F, H_F, 48, (40, 34, 30)); c, t = (168, 148, 108), f.k                 # la frise ajourée : cadres et volutes
    f.rect(0, 0, L_F, 0.035, c); f.rect(0, H_F - 0.035, L_F, H_F, c)
    for i in range(3):
        x = L_F / 3 * i; f.rect(x, 0, x + 0.04, H_F, c)
        for cx, cz, a0 in ((0.14, 0.14, 0), (0.34, 0.28, 180), (0.14, 0.29, 90), (0.34, 0.13, 270)):
            f.d.line([f.P(x + u, v) for u, v in arc(cx, cz, 0.085, 0.085, a0, a0 + 300)], fill=c, width=round(0.028 * t))
    r['113-frise'] = f.fini()
    v = Panneau(L_F, SAILLIE, 26, (30, 29, 30))                                       # sous la marquise : la verrière sombre et ses fers
    for k in range(4): v.rect(L_F / 4 * k, 0, L_F / 4 * k + 0.06, SAILLIE, (96, 80, 54))
    v.rect(0, SAILLIE * 0.45, L_F, SAILLIE * 0.52, (96, 80, 54)); r['113-verriere'] = v.fini()
    q = Panneau(0.36, 0.5, 40, (232, 228, 216))
    for k in range(8): q.rect(0.05, 0.06 + 0.048 * k, 0.31 - 0.03 * (k % 3), 0.08 + 0.048 * k, (90, 80, 72))
    q.rect(0.09, 0.42, 0.27, 0.46, (60, 40, 30)); r['113-carte'] = q.fini()
    r['113-violet'], r['113-bronze'], r['113-brun'] = uni(VIOLET), uni(BRONZE), uni(BRUN)
    return r


def pose(F, P, n, nom, u=(0, 1), v=(0, 1)):
    """Une face quelconque sur la feuille : `P` [(s, d, z)] bas gauche, bas droit, haut droit, haut gauche ; `n` (le long du mur, vers la rue)."""
    a, b, c, e = F.R.uv(nom, *u, *v); N = (F.t[0] * n[0] + F.n[0] * n[1], F.t[1] * n[0] + F.n[1] * n[1], 0)
    F.E._verser(F.E.rasant, [F.q(*p) for p in P], N, None, uv=[(a, c), (b, c), (b, e), (a, e)])


def morillard(F, s0, s1, H):
    """Marquise à frise et filet violet sur toute la largeur, neuf caissons à néon dessus ; bandeau doré, glaces à montants fins, entrée à droite."""
    L = s1 - s0; X = lambda m: s0 + m * L / 11.4
    q = BO.BOUTIQUES['morillard']; fond, sol, mur, P = BO.garnir(q); prof = BO.PROF[q['rang']]
    zs, zh = 0.68, 2.36                                                               # soubassement, haut des glaces
    zb, zm = zh, min(3.45, H - 0.45)                                                   # bandeau puis, au-dessus d'un noir de verrière, la marquise
    # soubassement, piles
    F.pan(X(0.2), X(9.35), 0.0, zs, 0.06, NOIR); F.plat(X(0.2), X(9.35), 0.0, 0.06, zs, BRONZE)
    for a, b in ((0.0, 0.2), (9.35, 9.55), (11.2, 11.4)): F.pan(X(a), X(b), 0.0, zh, 0.09, NOIR)
    F.joue(s0, -0.03, 0.09, 0.0, H, NOIR, -1); F.joue(s1, -0.03, 0.09, 0.0, H, NOIR, 1)
    # les glaces : la salle déjà là, puis les montants de bronze, l'imposte et les cartes
    a, b = X(0.2), X(9.35); F.boite(a, b, zs, zh, prof, fond, sol, mur); F.etaler(a, b, zs, prof, P, q['rang'], 0); F.verre(a, b, zs, zh, 0.0, False)
    for m in (1.5, 2.8, 4.1, 5.45, 6.75, 8.05): F.pan(X(m) - 0.06, X(m) + 0.06, zs, zh, 0.04, (60, 48, 34))
    aplat(F, a, b, 1.95, zh, 0.032, '113-brun'); F.pan(a, b, 1.92, 1.98, 0.037, (96, 76, 46))
    for m in (1.0, 4.62, 7.3, 8.72): F.mur(X(m) - 0.18, X(m) + 0.18, 1.08, 1.58, 0.045, '113-carte')
    # l'entrée en retrait, à droite
    creux(F, X(9.55), X(11.2), 0.0, zh, 0.55, BRUN, FOND)
    for m in (9.62, 10.34, 11.07): F.pan(X(m), X(m) + 0.06, 0.0, 2.3, -0.53, BRONZE)
    F.pan(X(9.62), X(11.13), 2.3, 2.36, -0.52, BRONZE)
    # bandeau : le mot deux fois, des peignes dorés entre eux, « salon de thé » à droite
    x = 0.0
    for nom, l in (('113-peigne', 0.3), ('113-mot', L_M), ('113-peigne', 1.1), ('113-mot', L_M), ('113-peigne', 0.9), ('113-salon', 2.2), ('113-peigne', 1.1)):
        if nom == '113-salon': aplat(F, X(x), X(x + 0.45), zb, zb + H_B, 0.11, '113-brun'); F.mur(X(x + 0.45), X(x + 1.75), zb, zb + H_B, 0.11, nom); aplat(F, X(x + 1.75), X(x + l), zb, zb + H_B, 0.11, '113-brun')
        else: F.mur(X(x), X(x + l), zb, zb + H_B, 0.11, nom)
        x += l
    F.plat(s0, s1, 0.0, 0.11, zb, NOIR, False)
    F.pan(s0, s1, zb + H_B, H, 0.05, NOIR)
    # la marquise : dessous en verrière, frise de face, filet violet, dessus, joues
    d, z1, z2 = SAILLIE, zm, zm + H_F
    for k in range(8):
        a, b = s0 + L * k / 8, s0 + L * (k + 1) / 8
        pose(F, [(a, d, z1), (b, d, z1), (b, 0.05, z1), (a, 0.05, z1)], (0, 1), '113-verriere')
        F.mur(a, b, z1, z2, d, '113-frise')
    F.plat(s0, s1, 0.05, d + 0.04, z2 + 0.07, BRUN)
    aplat(F, s0, s1, z2, z2 + 0.05, d + 0.04, '113-violet'); aplat(F, s0, s1, z2 + 0.05, z2 + 0.07, d + 0.04, '113-brun')
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, 0.05, d, z1, z2 + 0.07, BRUN, g)
    # les caissons : un dièdre pointé vers la rue, la lettre sur ses deux pans
    z = z2 + 0.07; dos = d - 0.3
    for k, c in enumerate(NOM):
        m = X(0.6 + 1.275 * k); g, p, r = (m - DEMI, dos), (m, dos + AVANCE), (m + DEMI, dos)
        for (sa, da), (sb, db) in ((g, p), (p, r)):
            pose(F, [(sa, da, z), (sb, db, z), (sb, db, z + H_C), (sa, da, z + H_C)], (da - db, sb - sa), '113-c' + c)
        a, b, u, v = F.R.uv('113-bronze', 0.25, 0.75, 0.25, 0.75)
        F.E._verser(F.E.rasant, [F.q(*g, z + H_C), F.q(*p, z + H_C), F.q(*r, z + H_C)], (0, 0, 1), None, uv=[(a, u), (b, u), (b, v)])


FACADES = {'morillard': morillard}
LOIN = {'morillard': ()}
