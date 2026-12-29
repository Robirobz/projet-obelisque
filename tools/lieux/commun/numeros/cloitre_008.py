"""8, rue du Cloître-Notre-Dame (lieu `notredame`, T826). Vu sur les photos Panoramax du 25 juillet 2025, regardées seulement.
La Rosace à l'ouest de la porte du 8, Au Jongleur de Notre Dame à l'est (les deux d'OpenStreetMap, noms réels de petits indépendants).

La Rosace (`rosace`)
  police : « LA ROSACE » en grandes capitales en relief à empattements fourchus, gris pierre cernées de sombre, sur 0,61 de la largeur, décalées à gauche, au-dessus de la corniche ;
    sur le lambrequin « CAFÉ » (petit, bord gauche), « LA ROSACE », « SANDWICHES » en capitales grasses à empattements, blanc cassé ; sur les joues « CAFÉ / SANDWICHES » et « GLACES CRÊPES »
  couleurs : store rouge sombre, corniche et devanture noires, lettres claires
  forme en gros : lettres, corniche noire, store à joues débordant, devanture toute vitrée et noire, panneau marbré à droite
  enseigne sur la rue : les joues du store, lisibles des deux bouts
  signes distinctifs : trois petites lampes grises sous le store, panneau marbré gris

Au Jongleur de Notre Dame (`jongleur`)
  police : « Souvenirs » (à gauche) et « Au Jongleur de Notre Dame » en gothique de livre (textura), crème, sur le lambrequin
  couleurs : store rouge vif, liseré clair festonné ; grille sombre ; bandeau de vitrine pâle
  forme en gros : store sur toute la largeur, rampe de quatre carrés blancs, vitrine haute pâle, grille en losanges en trois pans entre deux miroirs, vitrine métal à gauche
  enseigne sur la rue : joues du store « Souvenirs »
  signes distinctifs : losanges de la grille, carrés blancs des lampes
  Non dessiné : les maillots et les figurines derrière les glaces (intérieur)."""
import math

import numpy as np

from devantures_outils import Panneau, aplat, boite, uni
from enseignes_rue import ecrire, large
from zones_outils import SLAB_H

LIEU = 'notredame'
PIERRE_JEU = (214, 200, 166)                                                        # le mur derrière les lettres : réglé sur la capture du jeu
NOIR, ROUGE_R, ROUGE_J, CREME, BLANC = (22, 22, 24), (132, 24, 32), (196, 30, 32), (238, 228, 208), (240, 238, 232)
LL_R, LL_J = 6.6, 5.4                                                               # largeur des deux boutiques, donc des lambrequins peints
JOUE_R, JOUE_J = (1.05, 0.62), (0.9, 0.72)                                          # les joues : de la saillie 0,1 au lambrequin, hauteur

# Gothique de livre (textura), à nous : traits droits à la plume large, hauteur d'œil 0,66, hampes à 1,0. (avance, traits)
_h, _o = 0.66, 0.11


def _jambe(x, haut=_h, bas=0.0):
    return [[(x - 0.09, haut - 0.11), (x + 0.02, haut)], [(x + 0.02, haut), (x + 0.02, bas + 0.09)], [(x + 0.02, bas + 0.09), (x + 0.13, bas)]]


def _boucle(x, l):
    return [[(x, 0.54), (x, 0.11)], [(x, 0.54), (x + l / 2, _h)], [(x + l / 2, _h), (x + l, 0.55)], [(x + l, 0.55), (x + l, 0.11)], [(x, 0.11), (x + l / 2, 0.0)], [(x + l / 2, 0.0), (x + l, 0.11)]]


def _deux(a, b):
    return [[a, b]]


TEXTURA = {
    ' ': (0.3, []),
    'o': (0.46, _boucle(0.04, 0.3)),
    'u': (0.54, _jambe(0.09) + _jambe(0.34)),
    'n': (0.54, _jambe(0.09) + _jambe(0.34) + _deux((0.11, 0.54), (0.36, 0.66))),
    'm': (0.88, _jambe(0.09) + _jambe(0.39) + _jambe(0.69) + _deux((0.11, 0.56), (0.41, 0.66)) + _deux((0.41, 0.56), (0.71, 0.66))),
    'i': (0.29, _jambe(0.09) + _deux((0.06, 0.82), (0.16, 0.92))),
    'r': (0.4, _jambe(0.09) + _deux((0.11, 0.52), (0.24, 0.66)) + _deux((0.24, 0.66), (0.33, 0.58))),
    'v': (0.52, _jambe(0.09) + [[(0.36, 0.66), (0.4, 0.56)], [(0.4, 0.56), (0.38, 0.1)], [(0.38, 0.1), (0.2, 0.0)]]),
    'e': (0.45, [[(0.06, 0.55), (0.06, 0.1)], [(0.06, 0.55), (0.21, 0.66)], [(0.21, 0.66), (0.35, 0.53)], [(0.35, 0.53), (0.35, 0.44)], [(0.35, 0.44), (0.08, 0.27)], [(0.06, 0.1), (0.18, 0.0)], [(0.18, 0.0), (0.34, 0.13)]]),
    's': (0.45, [[(0.34, 0.54), (0.2, 0.66)], [(0.2, 0.66), (0.06, 0.53)], [(0.06, 0.53), (0.33, 0.24)], [(0.33, 0.24), (0.33, 0.12)], [(0.33, 0.12), (0.18, 0.0)], [(0.18, 0.0), (0.04, 0.12)]]),
    'g': (0.52, _boucle(0.04, 0.3)[:4] + [[(0.04, 0.11), (0.2, 0.02)], [(0.34, 0.58), (0.34, -0.16)], [(0.34, -0.16), (0.2, -0.27)], [(0.2, -0.27), (0.05, -0.2)]]),
    'l': (0.3, _jambe(0.09, 0.98)),
    'd': (0.52, [[(0.05, 0.5), (0.05, 0.11)], [(0.05, 0.11), (0.2, 0.0)], [(0.2, 0.0), (0.36, 0.12)], [(0.36, 0.12), (0.36, 0.5)], [(0.36, 0.5), (0.2, 0.66)], [(0.2, 0.66), (0.05, 0.5)], [(0.36, 0.5), (0.34, 0.74)], [(0.34, 0.74), (0.1, 0.98)]]),
    't': (0.36, [[(0.09, 0.84), (0.09, 0.1)], [(0.09, 0.1), (0.22, 0.0)], [(0.0, 0.66), (0.3, 0.66)]]),
    'a': (0.5, [[(0.08, 0.57), (0.22, 0.66)], [(0.22, 0.66), (0.33, 0.55)], [(0.33, 0.55), (0.33, 0.08)], [(0.33, 0.08), (0.43, 0.0)], [(0.33, 0.4), (0.05, 0.24)], [(0.05, 0.24), (0.05, 0.1)], [(0.05, 0.1), (0.17, 0.0)], [(0.17, 0.0), (0.33, 0.12)]]),
    'S': (0.72, [[(0.58, 0.88), (0.36, 1.0)], [(0.36, 1.0), (0.08, 0.8)], [(0.08, 0.8), (0.12, 0.66)], [(0.12, 0.66), (0.54, 0.4)], [(0.54, 0.4), (0.58, 0.2)], [(0.58, 0.2), (0.32, 0.0)], [(0.32, 0.0), (0.04, 0.14)], [(0.32, 0.86), (0.32, 0.6)], [(0.32, 0.4), (0.32, 0.14)]]),
    'A': (0.86, [[(0.06, 0.05), (0.2, 0.0)], [(0.2, 0.0), (0.26, 0.55)], [(0.26, 0.55), (0.42, 0.96)], [(0.3, 0.9), (0.62, 1.02)], [(0.54, 0.98), (0.6, 0.12)], [(0.6, 0.12), (0.76, 0.0)], [(0.24, 0.4), (0.58, 0.4)]]),
    'J': (0.64, [[(0.08, 0.96), (0.56, 0.96)], [(0.4, 0.96), (0.4, 0.1)], [(0.4, 0.1), (0.24, -0.08)], [(0.24, -0.08), (0.06, 0.08)]]),
    'D': (0.86, [[(0.14, 0.9), (0.22, 0.8)], [(0.22, 0.8), (0.2, 0.06)], [(0.06, 0.0), (0.46, 0.02)], [(0.46, 0.02), (0.7, 0.3)], [(0.7, 0.3), (0.7, 0.7)], [(0.7, 0.7), (0.42, 1.0)], [(0.42, 1.0), (0.04, 0.9)], [(0.45, 0.76), (0.45, 0.24)]]),
    'N': (0.88, [[(0.04, 0.82), (0.18, 0.98)], [(0.18, 0.98), (0.2, 0.06)], [(0.2, 0.06), (0.04, 0.0)], [(0.2, 0.92), (0.62, 0.08)], [(0.62, 0.02), (0.64, 0.92)], [(0.64, 0.92), (0.8, 1.02)], [(0.4, 0.36), (0.4, 0.14)]])}


def _textura(t, x0, z, h, texte, c, l=None):
    """`texte` de `x0`, sur `l` mètres (sinon à sa largeur naturelle) ; le trait suit la plume large."""
    L = sum(TEXTURA[q][0] for q in texte); l = l or L * h; k = l / L; x = x0
    for q in texte:
        w, Q = TEXTURA[q]
        if Q: t.plume(x + 0.03 * h, x + (w - 0.05) * k, z, h, q, c, 0.135, 0.0, {q: (w - 0.05, Q)}) if q != ' ' else None
        x += w * k


def _lettres(t, x0, x1, z, h, texte, c, e=0.2, genre='plume'):
    """Capitales grasses à empattements de `x0` à `x1` : l'interlettre fait la largeur."""
    n = max(1, len(texte) - 1); brut = large(texte, 0.0, e) * h; esp = ((x1 - x0) - brut) / n / h
    ecrire(t.d, *t.P(x0, z), h * t.k, texte, c, e, max(-0.06, esp), genre)


def _relief(t, x0, x1, z, h):
    """« LA ROSACE » : capitales fourchues à nœud au milieu, ombre sombre puis face pierre, comme des lettres en relief."""
    texte = 'LA ROSACE'; e = 0.24; n = len(texte) - 1; esp = ((x1 - x0) / h - large(texte, 0.0, e)) / n
    for c, d, ep in (((34, 32, 30), 0.0, e + 0.11), ((150, 148, 138), 0.008, e)):
        x = x0
        from enseignes_rue import glyphe
        for ch in texte:
            w, Q = glyphe(ch)
            ecrire(t.d, *t.P(x + d, z + d), h * t.k, ch, c, ep, 0.0, 'baton')
            r = ep * h * 0.66
            for Qs in Q:
                for a, b in ((Qs[0], Qs[1]), (Qs[-1], Qs[-2])):
                    px, pz = x + d + a[0] * h, z + d + a[1] * h
                    if a[1] in (0, 1):                                             # empattement fourchu : deux pointes en biais
                        s = -1 if a[1] == 0 else 1
                        for g in (-1, 1): t.d.polygon([t.P(px, pz), t.P(px + g * r * 2.1, pz + s * r * 0.5), t.P(px + g * r * 1.1, pz - s * r * 0.6)], fill=c)
                if len(Qs) == 2 and abs(Qs[0][0] - Qs[1][0]) < 0.02:                 # nœud au milieu du fût
                    px, pz = x + d + Qs[0][0] * h, z + d + 0.5 * h
                    t.d.polygon([t.P(px - r * 1.7, pz), t.P(px, pz + r * 0.9), t.P(px + r * 1.7, pz), t.P(px, pz - r * 0.9)], fill=c)
            x += (w + esp + e * 0.8) * h


def _feston(t, l, z, c, pas=0.16, creux=0.03):
    """Le liseré festonné en bas d'un lambrequin."""
    k = 0
    while k * pas < l:
        Q = [(k * pas + pas * i / 8, z + creux * (1 - math.sin(math.pi * i / 8))) for i in range(9)]
        t.d.line([t.P(*q) for q in Q], fill=c, width=max(1, round(0.018 * t.k))); k += 1


def images():
    """Les plaques des deux devantures."""
    r = {}
    r['cloitre008-rouge-r'], r['cloitre008-rouge-j'] = uni(ROUGE_R), uni(ROUGE_J)
    r['cloitre008-noir'] = uni(NOIR); r['cloitre008-pierre'] = uni(PIERRE_JEU)
    t = Panneau(LL_R, 0.62, 82, PIERRE_JEU); [t.rect(0, z, LL_R, z + 0.016, (168, 156, 130)) for z in (0.16, 0.46)]; _relief(t, 0.6, 4.65, 0.07, 0.48); r['cloitre008-rosace'] = t.fini()
    # lambrequin de La Rosace
    t = Panneau(LL_R, 0.42, 94, ROUGE_R); _feston(t, LL_R, 0.01, (168, 60, 62))
    for a, b, n, h in ((0.42, 1.08, 'CAFÉ', 0.17), (1.25, 2.95, 'LA ROSACE', 0.2), (4.05, 6.3, 'SANDWICHES', 0.2)): _lettres(t, a, b, 0.12, h, n, CREME)
    r['cloitre008-lambr-r'] = t.fini()
    # joue du store de La Rosace : « CAFÉ / SANDWICHES », un rouleau sombre, « GLACES CRÊPES »
    t = Panneau(*JOUE_R, 100, ROUGE_R)
    t.rect(0, 0.19, 1.05, 0.25, (46, 34, 34))
    _lettres(t, 0.3, 0.75, 0.46, 0.105, 'CAFÉ', CREME); _lettres(t, 0.08, 0.97, 0.3, 0.105, 'SANDWICHES', CREME, 0.17)
    _lettres(t, 0.04, 0.47, 0.05, 0.09, 'GLACES', CREME, 0.17); _lettres(t, 0.57, 1.01, 0.05, 0.09, 'CRÊPES', CREME, 0.17)
    r['cloitre008-joue-r'] = t.fini()
    # devanture de La Rosace : bois noir, glaces sombres, poignées, panneau marbré, lampes
    W, H = LL_R, 2.5
    t = Panneau(W, H, 40, NOIR)
    for a, b in ((0.22, 1.16), (1.26, 2.14), (2.22, 3.1), (3.21, 4.23), (5.81, 6.38)):
        t.rect(a, 0.12, b, 2.3, (32, 36, 40)); t.d.polygon([t.P(a + 0.02, 0.5), t.P(a + 0.3, 2.28), t.P(a + 0.45, 2.28), t.P(a + 0.02, 0.9)], fill=(46, 52, 58))
        t.rect(a, 1.84, b, 1.9, NOIR)
    for x in (2.04, 2.31): t.rect(x, 0.7, x + 0.035, 1.45, (168, 166, 160))
    t.rect(4.35, 0.2, 5.66, 1.92, (150, 154, 158))
    g = np.random.default_rng(8)
    for _ in range(70):
        x, z = g.uniform(4.38, 5.63), g.uniform(0.24, 1.86)
        q = [(x, z)]
        for _ in range(3): q.append((min(5.63, max(4.38, q[-1][0] + g.uniform(-0.12, 0.12))), min(1.88, max(0.24, q[-1][1] + g.uniform(-0.12, 0.12)))))
        t.d.line([t.P(*p) for p in q], fill=((96, 100, 108), (204, 206, 206), (118, 116, 120))[int(g.integers(3))], width=max(2, round(0.03 * t.k)))
    for x in (1.0, 2.8, 5.0): t.rect(x - 0.22, 2.12, x + 0.22, 2.24, (132, 134, 132)); t.rect(x - 0.18, 2.14, x + 0.18, 2.17, (60, 62, 62))
    r['cloitre008-front-r'] = t.fini()
    # lambrequin du Jongleur : la gothique, liseré clair festonné
    t = Panneau(LL_J, 0.56, 118, ROUGE_J); _feston(t, LL_J, 0.012, CREME, 0.15, 0.035)
    _textura(t, 0.3, 0.14, 0.33, 'Souvenirs', CREME, 1.2)
    _textura(t, 1.66, 0.14, 0.35, 'Au Jongleur de Notre Dame', CREME, 3.64)
    r['cloitre008-lambr-j'] = t.fini()
    t = Panneau(*JOUE_J, 118, ROUGE_J); _feston(t, 0.9, 0.012, CREME, 0.15, 0.035); _textura(t, 0.05, 0.16, 0.26, 'Souvenirs', CREME, 0.8)
    r['cloitre008-joue-j'] = t.fini()
    # devanture du Jongleur : rampe, quatre carrés blancs, vitrine haute pâle, grille en losanges entre deux miroirs, vitrine métal
    W, H = 5.4, 2.5
    t = Panneau(W, H, 46, (24, 22, 22))
    for x in (0.55, 1.95, 3.6, 4.8): t.rect(x - 0.17, 2.29, x + 0.17, 2.46, BLANC)
    t.rect(0.06, 1.5, W - 0.06, 2.18, (92, 86, 76)); t.rect(0.11, 1.55, W - 0.11, 2.13, (182, 178, 166))
    for x in (1.45, 2.3, 3.2, 4.3): t.rect(x, 1.55, x + 0.035, 2.13, (110, 104, 94))
    for a in (0.5, 2.6, 3.9):
        t.d.polygon([t.P(a, 1.55), t.P(a + 0.28, 2.13), t.P(a + 0.5, 2.13), t.P(a + 0.22, 1.55)], fill=(212, 210, 200))
    # la grille
    t.rect(1.2, 0.04, W - 0.08, 1.46, (26, 24, 22))
    pas = 0.17
    for k in range(-12, 40):
        x = 1.2 + k * pas
        for s in (1, -1):
            x0, x1 = x, x + s * 1.42
            z0, z1 = 0.04, 1.46
            if max(x0, x1) < 1.2 or min(x0, x1) > W - 0.08: continue
            pts = [(x0 + (x1 - x0) * i / 40, z0 + (z1 - z0) * i / 40) for i in range(41)]
            pts = [p for p in pts if 1.2 <= p[0] <= W - 0.08]
            if len(pts) > 1: t.d.line([t.P(*pts[0]), t.P(*pts[-1])], fill=(128, 116, 94), width=max(2, round(0.022 * t.k)))
    for x in (2.3, 3.85):
        t.rect(x, 0.04, x + 0.34, 1.5, (60, 56, 50)); t.rect(x + 0.03, 0.04, x + 0.31, 1.46, (194, 192, 182)); t.rect(x + 0.03, 0.04, x + 0.31, 0.5, (118, 118, 116)); t.rect(x + 0.03, 0.54, x + 0.31, 0.74, (56, 56, 58))
    for x in (1.2, W - 0.12): t.rect(x, 0.04, x + 0.05, 1.46, (90, 84, 72))
    # la vitrine métal, à gauche
    t.rect(0.12, 0.08, 1.08, 1.46, (150, 150, 144)); t.rect(0.18, 0.14, 1.02, 1.4, (36, 40, 42))
    for z in (0.58, 1.0): t.rect(0.18, z, 1.02, z + 0.025, (150, 150, 144))
    t.d.polygon([t.P(0.22, 0.2), t.P(0.62, 1.36), t.P(0.76, 1.36), t.P(0.36, 0.2)], fill=(64, 70, 72))
    r['cloitre008-front-j'] = t.fini()
    return r


def _quad(F, nom, pts, normale, uv01=((0, 0), (1, 0), (1, 1), (0, 1))):
    """Un quadrilatère texturé libre : quatre points (s, d, z), la face vue du côté de `normale` ; `uv01` : le coin de la plaque de chacun."""
    a, b, c, e = F.R.uv(nom, 0, 1, 0, 1)
    F.E._verser(F.E.rasant, [F.q(*p) for p in pts], normale, None, uv=[(a + (b - a) * u, c + (e - c) * v) for u, v in uv01])


def _store(F, s0, s1, zt, zl, d, lambr, joue, rouge, hl):
    """Store : pan incliné, lambrequin de `hl` à la saillie `d`, joues écrites des deux bouts."""
    t = F.t; n = F.n; zb = zl + hl
    _quad(F, rouge, [(s0, 0.1, zt), (s0, d, zb), (s1, d, zb), (s1, 0.1, zt)][::-1], (n[0] * 0.4, n[1] * 0.4, 1))
    F.mur(s0, s1, zl, zb, d, lambr)
    haut = zt - zl
    for s, g in ((s0, -1), (s1, 1)):
        P = [(s, 0.1, zl), (s, d, zl), (s, d, zb), (s, 0.1, zt)]; U = [(0, 0), (1, 0), (1, hl / haut), (0, 1)]
        if g > 0: P = [(s, d, zl), (s, 0.1, zl), (s, 0.1, zt), (s, d, zb)]; U = [(0, 0), (1, 0), (1, 1), (0, hl / haut)]
        _quad(F, joue, P, (t[0] * g, t[1] * g, 0), U)


def rosace(F, s0, s1, H):
    """Grandes lettres en relief, corniche noire, store rouge sombre, devanture noire toute vitrée."""
    zc = H - 0.66                                                                   # dessous de la corniche
    F.mur(s0, s1, H - 0.56, H + 0.06, 0.1, 'cloitre008-rosace')
    F.bloc(s0, s1, 0.0, 0.26, zc, zc + 0.1, (24, 24, 24), 'fgdh')
    F.mur(s0, s1, SLAB_H, zc, 0.04, 'cloitre008-front-r')
    for s, g in ((s0, 1), (s1, -1)): F.joue(s, -0.02, 0.1, 0, zc, NOIR, g)
    _store(F, s0 + 0.03, s1 - 0.03, zc, zc - 0.62, 1.15, 'cloitre008-lambr-r', 'cloitre008-joue-r', 'cloitre008-rouge-r', 0.42)


def jongleur(F, s0, s1, H):
    """Long store rouge à la gothique, rampe de carrés blancs, vitrine haute pâle et grille en losanges."""
    zc = H - 0.3
    F.mur(s0, s1, SLAB_H, zc - 0.62, 0.05, 'cloitre008-front-j')
    aplat(F, s0, s1, zc - 0.62, zc, 0.04, 'cloitre008-noir')
    F.bloc(s0, s1, 0.0, 0.16, zc, zc + 0.1, (120, 24, 30), 'fgdh')
    aplat(F, s0, s1, zc + 0.1, H + 0.02, 0.03, 'cloitre008-pierre')
    for s, g in ((s0, 1), (s1, -1)): F.joue(s, -0.02, 0.1, 0, zc, (60, 54, 46), g)
    _store(F, s0 + 0.02, s1 - 0.02, zc, zc - 0.72, 1.0, 'cloitre008-lambr-j', 'cloitre008-joue-j', 'cloitre008-rouge-j', 0.56)


FACADES = {'rosace': rosace, 'jongleur': jongleur}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'rosace': ((0.0, 2.3, -0.05, NOIR), (2.3, 2.9, 0.4, ROUGE_R), (2.9, None, 0.02, NOIR)),
        'jongleur': ((0.0, 2.3, -0.05, (60, 54, 46)), (2.3, 3.0, 0.4, ROUGE_J), (3.0, None, 0.02, (60, 54, 46)))}
