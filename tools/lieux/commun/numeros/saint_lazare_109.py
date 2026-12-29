"""109, rue Saint-Lazare et 14, place du Havre (lieu `havre`, T776). Vu sur les photos Panoramax du 15 octobre 2026, regardées seulement.
Mètres depuis le bord gauche vu de la rue et depuis le trottoir.

Fnak, le pan coupé (`frenac`) : deux baies à affiches
  police : « fnak » en bas de casse grasses, rondes, blanches, au milieu de chaque bandeau, un tiers de sa largeur
  couleurs : bandeau noir, pierre beige, verrière vert d'eau, grande affiche bleu ciel à droite, vitre sombre à affiche rouge à gauche
  forme en gros : deux baies larges séparées par un pilier de pierre ; bandeau haut de 0,70 m ; glace jusqu'au sol
  enseigne sur la rue : aucune
  signes distinctifs : la marquise de verre au-dessus de chaque bandeau et ses tirants

Fnak, rue Saint-Lazare (`frenac2`) : l'entrée
  police : la même ; au-dessus de l'entrée, les quatre lettres en grand, blanches, à même la pierre
  couleurs : noir, pierre beige, blanc, verrière vert d'eau
  forme en gros : trois baies ; au milieu les portes de verre de l'entrée ; piliers de pierre
  enseigne sur la rue : aucune
  signes distinctifs : le grand nom sur la façade

Tamarin, au bout de la rue du Havre (`tamarin`, ajoutée), entre la pierre d'angle et le passage
  police : « Tamarin » blanc, rond et gras, grand T à longue barre qui coiffe le a
  couleurs : bandeau et cadre noirs, montants blancs derrière la glace non repris, imposte vert très pâle sur la porte
  forme en gros : bandeau sur toute la largeur ; glace, porte au milieu, glace
  enseigne sur la rue : petite, carrée, noire, à son bout gauche
  signes distinctifs : l'imposte claire

Néox, rue Saint-Lazare (`geodix`), à côté du passage (photo Panoramax du 23 juillet 2025)
  police : « NÉOX » en capitales blanches larges et grasses, au milieu
  couleurs : bandeau noir, pierre beige, coffre gris clair sur la porte
  forme en gros : bandeau sur toute la largeur ; glace à gauche, porte, glace étroite
  enseigne sur la rue : aucune
  signes distinctifs : le coffre gris au-dessus de la porte"""
from devantures_outils import Panneau, aplat, boite, creux, drapeau, souple, uni
from enseignes import arc
from zones_outils import SLAB_H

LIEU = 'havre'
LIGNES = {'tamarin': dict(place=[[8.98, 112.55], 4.1], metier='chaussures', rang='T')}

NOIR, BLANC, CADRE, VERRIERE = (24, 22, 24), (244, 244, 242), (30, 30, 32), (132, 168, 158)
PIERRE, GRIS, FOND = (196, 178, 150), (150, 150, 146), (24, 24, 26)
ZH, ZF = 2.85, 3.55                                                                 # haut des glaces, haut du bandeau noir


def images():
    r = {n: uni(c) for n, c in (('stl109-blanc', BLANC), ('stl109-noir', NOIR), ('stl109-ombre', (84, 76, 66)), ('stl109-metal', (150, 154, 154)))}
    # la pierre des piliers, à refends comme le mur
    p = Panneau(0.6, 3.6, 40, (214, 196, 166))
    for k in range(9): p.rect(0, 0.4 * k, 0.6, 0.4 * k + 0.035, (150, 134, 110))
    r['stl109-pierre'] = p.fini()
    # le nom : un tiers d'un bandeau de 5 m sur 0,70
    b = Panneau(5.0, 0.7, 56, NOIR); b.baton(1.63, 3.37, 0.09, 0.53, 'fnak', BLANC, 0.21, 0.0, 0.2); r['stl109-bandeau'] = b.fini()
    # affiche bleu ciel : une silhouette sombre, un titre en traits, aucun vrai texte
    a = Panneau(3.0, 2.4, 30, (148, 204, 224))
    for x0, x1 in ((0.55, 0.95), (1.02, 1.18), (1.27, 2.0), (2.08, 2.45)): a.rect(x0, 2.0, x1, 2.14, (30, 44, 62))
    a.d.ellipse([*a.P(1.42, 1.85), *a.P(1.78, 1.45)], fill=(58, 46, 44)); a.d.polygon([a.P(*q) for q in ((1.45, 1.5), (1.78, 1.5), (2.12, 0.95), (2.0, 0.0), (1.2, 0.0), (1.12, 0.9))], fill=(24, 34, 44))
    a.rect(1.1, 0.3, 2.1, 0.46, (214, 70, 60)); r['stl109-affiche-bleue'] = a.fini()
    g = Panneau(3.0, 2.4, 24, (52, 98, 96)); g.rect(0.25, 0.3, 1.35, 1.95, (196, 46, 52))
    for k, c in enumerate(((240, 236, 230), (240, 236, 230), (232, 190, 70))): g.rect(0.36, 1.55 - 0.32 * k, 1.22 - 0.1 * k, 1.72 - 0.32 * k, c)
    r['stl109-affiche-rouge'] = g.fini()
    # Tamarin : lettres rondes au trait égal, grand T dont la barre coiffe le « a »
    t = Panneau(4.1, 0.7, 70, NOIR); h = 0.27; z = 0.17; x = 1.42

    def trait(Q, e=0.085):
        R = [t.P(*q) for q in Q]; w = e * t.k; t.d.line(R, fill=BLANC, width=round(w), joint='curve')
        for X, Y in (R[0], R[-1]): t.d.ellipse([X - w / 2, Y - w / 2, X + w / 2, Y + w / 2], fill=BLANC)

    trait(souple([(0.9, 0.46), (1.02, 0.56), (1.25, 0.57), (1.55, 0.54), (1.83, 0.56)]), 0.1); trait(souple([(1.27, 0.55), (1.26, 0.34), (1.2, 0.2), (1.08, 0.17)]), 0.11)
    for q in 'amarin':
        if q == 'a': trait([(x + 0.1 + 0.1 * px, z + h / 2 + h / 2 * pz) for px, pz in ((0.707, 0.707), (0, 1), (-0.707, 0.707), (-1, 0), (-0.707, -0.707), (0, -1), (0.707, -0.707), (1, -0.25))]); trait([(x + 0.21, z + h), (x + 0.21, z)]); x += 0.33
        elif q == 'm': trait([(x, z + h), (x, z)]); [trait(souple([(x + a, z + h * 0.62), (x + a + 0.04, z + h * 0.96), (x + a + 0.11, z + h * 0.92), (x + a + 0.135, z + h * 0.6), (x + a + 0.135, z)])) for a in (0.0, 0.135)]; x += 0.39
        elif q == 'r': trait([(x, z + h), (x, z)]); trait(souple([(x, z + h * 0.6), (x + 0.05, z + h * 0.94), (x + 0.13, z + h * 0.97)])); x += 0.23
        elif q == 'i': trait([(x, z + h), (x, z)]); trait([(x, z + h + 0.1), (x, z + h + 0.105)], 0.1); x += 0.12
        else: trait([(x, z + h), (x, z)]); trait(souple([(x, z + h * 0.62), (x + 0.05, z + h * 0.96), (x + 0.14, z + h * 0.92), (x + 0.17, z + h * 0.6), (x + 0.17, z)])); x += 0.29
    r['stl109-tamarin'] = t.fini()
    # Néox : capitales blanches larges et grasses, au milieu d'un bandeau noir
    n = Panneau(4.5, 0.7, 56, NOIR); n.baton(1.35, 3.15, 0.15, 0.36, 'NÉOX', BLANC, 0.22, 0.0, 0.22); r['stl109-neox'] = n.fini()
    d = Panneau(0.6, 0.6, 60, NOIR); d.baton(0.06, 0.54, 0.22, 0.18, 'Tamarin', BLANC, 0.19, 0.0, 0.18); r['stl109-drapeau'] = d.fini()
    return r


def P(F, a, b, z0, z1, d, nom='stl109-noir'): aplat(F, a, b, z0, z1, d, nom)


def pierre(F, a, b, H): F.mur(a, b, 0.0, H, 0.1, 'stl109-pierre', (0.0, min(1.0, (b - a) / 0.6)))


def marquise(F, a, b):
    """La verrière vert d'eau et ses tirants."""
    F.plat(a, b, 0.1, 0.85, ZF + 0.1, VERRIERE, False, 1.6); F.pan(a, b, ZF + 0.02, ZF + 0.12, 0.85, VERRIERE)
    for x in (a + 0.45, b - 0.45): F.joue(x, 0.1, 0.5, ZF + 0.12, ZF + 0.34, (170, 172, 170), 1)


def bandeau(F, a, b):
    """Le nom au milieu d'un bandeau noir ; la plaque est de 5 m, rognée ou bordée de noir."""
    m, l = (a + b) / 2, min(5.0, b - a); c = (5.0 - l) / 10.0; F.mur(m - l / 2, m + l / 2, ZH, ZF, 0.12, 'stl109-bandeau', (c, 1 - c))
    if b - a > 5.02: P(F, a, m - 2.5, ZH, ZF, 0.12); P(F, m + 2.5, b, ZH, ZF, 0.12)
    F.plat(a, b, 0.0, 0.12, ZH, CADRE, False)


def vitrine(F, a, b, z0, cle):
    """La glace et la pièce déjà en place derrière elle (`boutiques.garnir`) ; les montants sont devant."""
    import boutiques as BO
    q = BO.BOUTIQUES[cle]; fond, sol, mur, pieces = BO.garnir(q); prof = BO.PROF[q['rang']]
    F.boite(a, b, z0, ZH, prof, fond, sol, mur); F.etaler(a, b, z0, prof, pieces, q['rang'], 0); F.verre(a, b, z0, ZH, 0.0, False, prof)
    F.pan(a, b, 0.0, z0, 0.06, CADRE)
    for x, y in ((a, a + 0.07), (b - 0.07, b)): P(F, x, y, z0, ZH, 0.05)


def angle(F, s0, s1, H):
    """Le pan coupé : deux baies à grande affiche, un pilier de pierre entre elles."""
    L = s1 - s0; X = lambda m: s0 + m * L / 12.6
    for a, b in ((0.0, 0.65), (5.85, 6.75), (11.95, 12.6)): pierre(F, X(a), X(b), H)
    for a, b, nom, g, d in ((0.65, 5.85, 'stl109-affiche-rouge', 0.3, 2.9), (6.75, 11.95, 'stl109-affiche-bleue', 0.55, 4.85)):
        a, b = X(a), X(b); vitrine(F, a, b, 0.12, 'frenac'); F.mur(a + g, a + d, 0.3, ZH - 0.15, 0.03, nom); P(F, (a + b) / 2 - 0.03, (a + b) / 2 + 0.03, 0.12, ZH, 0.045)
        bandeau(F, a, b); pierre_haute(F, a, b, H); marquise(F, a, b)


def pierre_haute(F, a, b, H): F.mur(a, b, ZF, H, 0.09, 'stl109-pierre', (0.0, 1.0), (0.93, 0.93 + 0.001))


# le grand nom, à même la façade : traits droits, case de 1 de haut
GRAND = (([(0.34, 0.98), (0.2, 1.0), (0.11, 0.9), (0.11, 0.0)], [(0.0, 0.62), (0.3, 0.62)]),
         ([(0.55, 0.62), (0.55, 0.0)], [(0.55, 0.46), (0.68, 0.62), (0.84, 0.62), (0.96, 0.46), (0.96, 0.0)]),
         ([(1.2, 0.55), (1.4, 0.63), (1.55, 0.54), (1.58, 0.0)], [(1.58, 0.36), (1.3, 0.33), (1.17, 0.2), (1.25, 0.03), (1.42, 0.0), (1.58, 0.12)]),
         ([(1.82, 1.0), (1.82, 0.0)], [(2.18, 0.62), (1.82, 0.27)], [(1.95, 0.4), (2.22, 0.0)]))


def grand_nom(F, m, z, h):
    """Quatre lettres blanches sans plaque, sur leur ombre : chaque trait est un rectangle penché peint d'une teinte unie de la feuille."""
    W = 0.16 * h
    for nom, dx, dz, d in (('stl109-ombre', 0.07, -0.06, 0.13), ('stl109-blanc', 0.0, 0.0, 0.16)):
        a, b, c, e = F.R.uv(nom, 0.3, 0.7, 0.3, 0.7); uv = [(a, c), (b, c), (b, e), (a, e)]
        for lettre in GRAND:
            for Q in lettre:
                for (x0, y0), (x1, y1) in zip(Q, Q[1:]):
                    p, q = (m + dx + (x0 - 1.11) * h, z + dz + y0 * h), (m + dx + (x1 - 1.11) * h, z + dz + y1 * h); l = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5; u, v = (q[0] - p[0]) / l * W / 2, (q[1] - p[1]) / l * W / 2
                    F.E._verser(F.E.rasant, [F.q(p[0] - u + v, d, p[1] - v - u), F.q(q[0] + u + v, d, q[1] + v - u), F.q(q[0] + u - v, d, q[1] + v + u), F.q(p[0] - u - v, d, p[1] - v + u)], (*F.jour, 0), None, uv=uv)


def entree(F, s0, s1, H):
    """Rue Saint-Lazare : une baie, l'entrée aux portes de verre sous le grand nom, une baie."""
    L = s1 - s0; X = lambda m: s0 + m * L / 15.4
    for a, b in ((0.0, 0.4), (4.9, 5.5), (10.1, 10.7), (15.0, 15.4)): pierre(F, X(a), X(b), H)
    for a, b in ((0.4, 4.9), (10.7, 15.0)):
        a, b = X(a), X(b); vitrine(F, a, b, 0.35, 'frenac2'); P(F, (a + b) / 2 - 0.035, (a + b) / 2 + 0.035, 0.35, ZH, 0.045); bandeau(F, a, b); pierre_haute(F, a, b, H); marquise(F, a, b)
    a, b = X(5.5), X(10.1); creux(F, a, b, SLAB_H, ZH, 0.5, CADRE, FOND); F.verre(a, b, SLAB_H, ZH, -0.05, False)
    for x in (a, a + 1.05, (a + b) / 2 - 0.04, b - 1.15, b - 0.08): P(F, x, x + 0.08, SLAB_H, 2.45, -0.03, 'stl109-metal')
    P(F, a, b, 2.4, 2.52, -0.02, 'stl109-metal'); bandeau(F, a, b); pierre_haute(F, a, b, H); marquise(F, a, b)
    grand_nom(F, (a + b) / 2, H + 0.1, 1.1)


def tamarin(F, s0, s1, H):
    """Bandeau noir au nom rond, porte au milieu entre deux glaces, imposte pâle."""
    m = (s0 + s1) / 2; L = s1 - s0; zh, zf = 2.75, 3.45
    P(F, s0, s0 + 0.16, 0.0, zh, 0.1); P(F, s1 - 0.16, s1, 0.0, zh, 0.1)
    F.mur(s0, s1, zh, zf, 0.12, 'stl109-tamarin', (0.5 - L / 8.2, 0.5 + L / 8.2)); F.plat(s0, s1, 0.0, 0.12, zh, CADRE, False); pierre_haute(F, s0, s1, H) if H > zf else None
    a, b = s0 + 0.16, s1 - 0.16; creux(F, a, b, SLAB_H, zh, 0.55, CADRE, (34, 32, 32)); F.verre(a, b, 0.4, zh, 0.0, False)
    for x in (m - 0.66, m + 0.58): P(F, x, x + 0.08, SLAB_H, zh, 0.04)
    for x, y in ((a, m - 0.66), (m + 0.66, b)): P(F, x, y, 0.0, 0.4, 0.04)
    F.pan(m - 0.58, m + 0.58, 2.3, zh - 0.06, 0.02, (196, 218, 206)); P(F, m - 0.58, m + 0.58, 2.22, 2.3, 0.03); P(F, m + 0.3, m + 0.34, 0.9, 1.5, 0.03)
    drapeau(F, s0 + 0.08, ZF, 'stl109-drapeau', 0.5, 0.5, NOIR, 0.2, NOIR)


def neox(F, s0, s1, H):
    """Bandeau noir au nom blanc sur toute la largeur ; glace à gauche, porte sous son coffre gris, glace étroite à droite."""
    L = s1 - s0; X = lambda m: s0 + m * L / 9.0
    pierre(F, s0, X(0.35), H); pierre(F, X(8.65), s1, H)
    a, b = X(0.35), X(8.65); vitrine(F, a, b, 0.3, 'geodix')
    for x, y in ((3.45, 3.57), (6.55, 6.67)): P(F, X(x), X(y), 0.3, ZH, 0.05)
    F.pan(X(3.57), X(6.55), 2.3, ZH, 0.055, GRIS)
    m = (a + b) / 2; F.mur(m - 2.25, m + 2.25, ZH, ZF, 0.12, 'stl109-neox'); P(F, a, m - 2.25, ZH, ZF, 0.12); P(F, m + 2.25, b, ZH, ZF, 0.12)
    F.plat(a, b, 0.0, 0.12, ZH, CADRE, False); pierre_haute(F, a, b, H)


FACADES = {'frenac': angle, 'frenac2': entree, 'tamarin': tamarin, 'geodix': neox}
LOIN = {c: () for c in FACADES}
