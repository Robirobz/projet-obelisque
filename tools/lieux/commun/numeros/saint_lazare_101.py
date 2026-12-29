"""101, rue Saint-Lazare (lieu `havre`, T776). Vu sur les photos Panoramax du 13 août et du 23 juillet 2025, regardées seulement.
Mètres depuis le bord gauche vu de la rue et depuis le trottoir.

Flan's, à gauche (`flambelle`) : la brasserie de tartes flambées
  police : « Flan's » en script rond et gras, penché, blanc ; sur le store et sur la marquise noire qui le surmonte
  couleurs : store ocre-jaune, marquise et cadres noirs, lettres blanches
  forme en gros : glaces et porte sur 4 m, store en pente sur toute la largeur, marquise au-dessus
  enseigne sur la rue : la marquise noire
  signes distinctifs : le store jaune, les étiquettes blanches collées sur la vitre sombre

Cinéma 5 Caumartin, à droite (même clef) : nom réel, salle indépendante
  police : « CINEMA » en grandes capitales étroites et grasses, bleu dur sur blanc ; « 5 Caumartin » en néon orange fin ; « 5 CAUMARTIN » une lettre par case blanche sur noir
  couleurs : blanc, bleu, orange, façade noire
  forme en gros : rangée d'affiches en haut, hall sombre ouvert en bas, pilastre de pierre à droite
  enseigne sur la rue : le grand panneau « CINEMA » en avant de la façade
  signes distinctifs : les quatre affiches, le chevalet devant l'entrée

Frée, après la porte de l'immeuble (`libre`, ajoutée) : le téléphone
  police : « frée » en bas de casse penchées, grasses et rondes, orange, à même la pierre, grand f qui descend
  couleurs : orange, pierre crème, vitrine et cadre noirs
  forme en gros : grande glace à affiche à gauche, entrée sous un panneau noir à droite
  enseigne sur la rue : aucune
  signes distinctifs : le grand mot orange sur la pierre claire, l'affiche d'un téléphone bleuté"""
from PIL import ImageDraw

from devantures_outils import Panneau, aplat, creux, souple
from enseignes_rue import SUR, ecrire, large
from zones_outils import SLAB_H

LIEU = 'havre'
LIGNES = {'libre': dict(place=[[94.3, 138.8], 6.4], metier='telephones', rang='T')}

NOIR, BLANC, OCRE, PIERRE = (22, 20, 22), (244, 243, 238), (218, 154, 50), (214, 196, 166)
BLEU, NEON, ORANGE, CADRE = (28, 44, 170), (255, 126, 46), (238, 112, 28), (30, 28, 30)
# une seule plaque de teintes : chaque aplat y lit sa case
TEINTES = ('noir', 'blanc', 'ocre', 'pierre', 'sombre', 'gris', 'bleu', 'ombre')
COULEURS = (NOIR, BLANC, OCRE, PIERRE, (46, 36, 34), (140, 140, 142), BLEU, (168, 116, 40))

# le script de l'enseigne et celui du mot orange : traits à nous, x-hauteur 0,6, capitale 1
SCRIPT = {
    'F': (0.62, [[(0.02, 0.86), (0.2, 1.0), (0.45, 0.94), (0.68, 1.0)], [(0.34, 0.95), (0.27, 0.45), (0.15, 0.04), (0.0, 0.05)], [(0.14, 0.5), (0.34, 0.52), (0.48, 0.56)]]),
    'l': (0.3, [[(0.0, 0.3), (0.2, 0.65), (0.28, 0.95), (0.19, 0.98), (0.12, 0.6), (0.11, 0.1), (0.18, 0.01), (0.28, 0.12)]]),
    'a': (0.52, [[(0.42, 0.45), (0.3, 0.6), (0.12, 0.5), (0.03, 0.2), (0.12, 0.02), (0.3, 0.12), (0.42, 0.55)], [(0.42, 0.55), (0.36, 0.12), (0.42, 0.01), (0.54, 0.13)]]),
    'n': (0.56, [[(0.08, 0.6), (0.01, 0.0)], [(0.04, 0.35), (0.22, 0.6), (0.38, 0.54), (0.36, 0.14), (0.42, 0.01), (0.54, 0.14)]]),
    "'": (0.18, [[(0.16, 0.98), (0.08, 0.74)]]),
    's': (0.42, [[(0.36, 0.52), (0.25, 0.6), (0.12, 0.48), (0.2, 0.32), (0.3, 0.18), (0.18, 0.02), (0.0, 0.08)]]),
    'f': (0.44, [[(0.5, 0.94), (0.36, 1.0), (0.25, 0.82), (0.17, 0.3), (0.06, -0.25), (-0.06, -0.34)], [(0.05, 0.55), (0.42, 0.58)]]),
    'r': (0.42, [[(0.13, 0.62), (0.03, 0.0)], [(0.09, 0.34), (0.22, 0.57), (0.4, 0.57)]]),
    'e': (0.52, [[(0.08, 0.3), (0.42, 0.36), (0.42, 0.54), (0.28, 0.62), (0.12, 0.5), (0.04, 0.22), (0.14, 0.02), (0.3, 0.02), (0.44, 0.12)]]),
}


def script(p, x0, x1, z, h, texte, c, e=0.14, pente=0.12, accent=None):
    """`texte` de `x0` à `x1`, pied en `z`, à traits ronds ; `accent` : rang de la lettre qui porte un aigu."""
    kx = (x1 - x0) / sum(SCRIPT[q][0] + 0.06 for q in texte); x = x0; w = e * h * p.k

    def trait(Q):
        R = [p.P(x + s * kx + pente * v * h, z + v * h) for s, v in Q]; p.d.line(R, fill=c, width=round(w), joint='curve')
        for X, Y in R: p.d.ellipse([X - w / 2, Y - w / 2, X + w / 2, Y + w / 2], fill=c)

    for i, q in enumerate(texte):
        for Q in SCRIPT[q][1]: trait(souple(Q) if len(Q) > 2 else Q)
        if i == accent: trait([(0.22, 0.77), (0.38, 0.96)])
        x += (SCRIPT[q][0] + 0.06) * kx


def mot(p, x0, x1, z, h, texte, c, e=0.14, esp=0.22, pente=0.0):
    """`texte` au trait égal, serré ou étiré pour tenir de `x0` à `x1`."""
    d = ImageDraw.Draw(p.im); n = large(texte, esp, e) * h
    from PIL import Image
    s = Image.new('L', (round((n + h * (e + pente + 0.2)) * p.k), round(h * 1.5 * p.k)), 0)
    ecrire(ImageDraw.Draw(s), (h * e / 2 + 0.02) * p.k, h * 1.2 * p.k, h * p.k, texte, 255, e=e, esp=esp, pente=pente)
    s = s.crop(s.getbbox()); X0, Y1 = p.P(x0, z); X1, Y0 = p.P(x1, z + h)
    s = s.resize((round(X1 - X0), round(Y1 - Y0)), Image.LANCZOS); p.im.paste(c, (round(X0), round(Y0)), s)


def images():
    t = Panneau(1.6, 0.2, 20, NOIR)
    for k, c in enumerate(COULEURS): t.rect(0.2 * k, 0, 0.2 * k + 0.2, 0.2, c)
    r = {'stl101-teintes': t.fini()}
    # « Flan's » : blanc sur ocre (le store), blanc sur noir (la marquise)
    for nom, fond in (('stl101-store', OCRE), ('stl101-marquise', NOIR)):
        p = Panneau(1.7, 0.5, 40, fond); script(p, 0.16, 1.5, 0.07, 0.36, "Flan's", BLANC, 0.15); r[nom] = p.fini()
    # « 5 CAUMARTIN » : une case blanche par lettre
    p = Panneau(2.0, 0.6, 40, NOIR)
    for x, z, q in [(0.91, 0.32, '5'), *((0.1 + 0.2 * k, 0.04, q) for k, q in enumerate('CAUMARTIN'))]:
        p.rect(x, z, x + 0.18, z + 0.24, BLANC); mot(p, x + (0.06 if q == 'I' else 0.03), x + (0.12 if q == 'I' else 0.15), z + 0.04, 0.16, q, NOIR, 0.2)
    r['stl101-caumartin'] = p.fini()
    # le néon orange, sur sa marquise de verre sombre
    p = Panneau(2.2, 0.66, 34, (44, 40, 42))
    for k in range(7): p.d.line([p.P(0.34 * k, 0.0), p.P(0.34 * k + 0.2, 0.66)], fill=(96, 96, 100), width=round(0.025 * p.k))
    mot(p, 0.1, 2.1, 0.17, 0.34, '5 Caumartin', NEON, 0.11, 0.2, 0.18)
    r['stl101-neon'] = p.fini()
    p = Panneau(2.7, 1.45, 24, BLANC); mot(p, 0.14, 2.56, 0.14, 1.17, 'CINEMA', BLEU, 0.19, 0.12); r['stl101-cinema'] = p.fini()
    # quatre affiches sans un mot : taches et silhouettes
    p = Panneau(4.3, 1.2, 12, NOIR)
    for k, (fond, a, b) in enumerate((((168, 190, 206), (120, 86, 66), (226, 226, 220)), ((206, 200, 188), (150, 140, 130), (232, 230, 222)), ((132, 80, 60), (44, 40, 46), (218, 196, 164)), ((222, 184, 130), (170, 66, 38), (90, 62, 40)))):
        x = 0.08 + 1.06 * k; p.rect(x, 0.06, x + 0.94, 1.14, fond); p.d.ellipse([*p.P(x + 0.2, 0.92), *p.P(x + 0.7, 0.42)], fill=a); p.rect(x + 0.12, 0.2, x + 0.82, 0.32, b); p.rect(x + 0.22, 0.1, x + 0.7, 0.16, a)
    r['stl101-affiches'] = p.fini()
    p = Panneau(1.7, 0.9, 42, PIERRE); script(p, 0.2, 1.5, 0.3, 0.55, 'free', ORANGE, 0.17, 0.3, accent=2); r['stl101-free'] = p.fini()
    # l'affiche de la glace : un téléphone pliant bleuté, sans marque
    p = Panneau(2.6, 2.4, 10, (26, 30, 40))
    p.d.polygon([p.P(*q) for q in ((0.2, 0.7), (0.85, 1.65), (1.5, 1.25), (1.0, 0.25))], fill=(146, 180, 204)); p.d.polygon([p.P(*q) for q in ((0.85, 1.65), (1.45, 2.05), (1.5, 1.25))], fill=(70, 96, 134))
    p.d.polygon([p.P(*q) for q in ((1.15, 0.9), (2.35, 0.65), (2.25, 0.2), (1.1, 0.45))], fill=(124, 160, 192))
    for x in (1.35, 1.65): p.d.ellipse([*p.P(x, 0.86), *p.P(x + 0.22, 0.64)], fill=(20, 24, 34))
    p.rect(1.45, 1.6, 2.35, 1.72, BLANC); p.rect(1.6, 1.4, 2.2, 1.47, (190, 200, 214)); p.rect(0.2, 2.12, 0.8, 2.22, BLANC); p.rect(1.9, 2.08, 2.4, 2.26, (80, 140, 220))
    r['stl101-telephone'] = p.fini()
    return r


def teinte(c):
    k = TEINTES.index(c); return ('stl101-teintes', ((k + 0.25) / 8, (k + 0.75) / 8), (0.25, 0.75))


def P(F, a, b, z0, z1, d, c='noir'): aplat(F, a, b, z0, z1, d, teinte(c))


def pente(F, a, b, d0, z0, d1, z1, c):
    """Un pan incliné, du mur (`d0`, `z0`) à son bord (`d1`, `z1`), d'une teinte peinte."""
    nom, u, v = teinte(c); A, B, C, E = F.R.uv(nom, *u, *v)
    F.E._verser(F.E.rasant, [F.q(a, d1, z1), F.q(b, d1, z1), F.q(b, d0, z0), F.q(a, d0, z0)], (*F.jour, 0), None, uv=[(A, C), (B, C), (B, E), (A, E)])


def cinema_flans(F, s0, s1, H):
    """Flan's et son store jaune à gauche, le cinéma et ses affiches à droite, un pilastre."""
    import boutiques as BO
    X = lambda m: s0 + m * (s1 - s0) / 9.0
    q = BO.BOUTIQUES['flambelle']; fond, sol, mur, pieces = BO.garnir(q); prof = BO.PROF[q['rang']]
    # Flan's : la salle derrière la porte vitrée, puis la vitre sombre à étiquettes
    a, b = X(0.12), X(2.2)
    F.boite(a, b, SLAB_H, 2.5, prof, fond, sol, mur); F.etaler(a, b, SLAB_H, prof, pieces, q['rang'], 0); F.verre(a, b, SLAB_H, 2.5, 0.0, False, prof)
    P(F, X(2.32), X(3.92), 0.45, 2.5, 0.02, 'sombre')
    for x, z, l in ((2.7, 1.9, 0.7), (2.95, 1.6, 0.6), (2.45, 1.35, 0.55), (3.0, 1.1, 0.6), (2.5, 0.85, 0.75)): P(F, X(x), X(x + l), z, z + 0.13, 0.04, 'blanc')   # les étiquettes; P(F, X(2.32), X(3.92), 0.0, 0.45, 0.03)
    for x in (0.0, 1.12, 2.2, 3.92): P(F, X(x), X(x) + 0.12, 0.0, 2.5, 0.05)
    P(F, s0, X(4.1), 2.5, 3.6, 0.02)
    # le store en pente et son lambrequin
    pente(F, s0, X(4.1), 0.03, 3.05, 0.85, 2.76, 'ocre')
    F.mur(X(2.2), X(3.9), 2.26, 2.76, 0.85, 'stl101-store'); P(F, s0, X(2.2), 2.26, 2.76, 0.85, 'ocre'); P(F, X(3.9), X(4.1), 2.26, 2.76, 0.85, 'ocre')
    # la marquise noire, en avant
    F.plat(s0, X(2.3), 0.0, 0.7, 3.62, CADRE, False); F.mur(X(0.2), X(2.1), 3.62, 4.16, 0.7, 'stl101-marquise')
    P(F, s0, X(0.2), 3.62, 4.16, 0.7); P(F, X(2.1), X(2.3), 3.62, 4.16, 0.7)
    F.joue(X(2.3), 0.0, 0.7, 3.62, 4.16, CADRE, 1); F.joue(s0, 0.0, 0.7, 3.62, 4.16, CADRE, -1)
    # le cinéma : façade noire, affiches, hall ouvert
    a, b = X(4.1), X(8.55)
    P(F, a, b, 2.2, 3.55, 0.02); F.mur(a + 0.06, b - 0.06, 2.3, 3.45, 0.04, 'stl101-affiches')
    creux(F, X(4.45), X(8.3), SLAB_H, 2.2, 0.6, CADRE, (40, 30, 30))
    F.mur(X(4.7), X(6.5), 0.75, 1.8, -0.57, 'stl101-affiches', (0.5, 1.0)); F.mur(X(6.8), X(7.8), 0.55, 1.85, -0.57, 'stl101-affiches', (0.25, 0.5))
    for x, y in ((a, X(4.45)), (X(8.3), b)): P(F, x, y, 0.0, 2.2, 0.03)
    P(F, X(5.3), X(5.9), 0.3, 1.25, 0.45, 'blanc'); P(F, X(5.38), X(5.82), 0.65, 1.15, 0.46, 'ocre')     # le chevalet
    # les trois noms du cinéma
    F.mur(X(2.35), X(4.35), 2.98, 3.58, 0.9, 'stl101-caumartin')
    F.mur(X(3.55), X(5.95), 3.6, 4.32, 0.45, 'stl101-neon')
    F.mur(X(5.95), X(8.65), 3.12, 4.57, 0.55, 'stl101-cinema'); F.plat(X(5.95), X(8.65), 0.02, 0.55, 3.12, CADRE, False)
    P(F, b, s1, 0.0, H, 0.12, 'pierre')


def telephone(F, s0, s1, H):
    """La pierre crème et son mot orange ; une grande glace à affiche, puis l'entrée sous un panneau noir."""
    X = lambda m: s0 + m * (s1 - s0) / 6.4
    P(F, s0, X(0.3), 0.0, H, 0.08, 'pierre'); P(F, X(6.1), s1, 0.0, H, 0.08, 'pierre')
    a, m, b = X(0.3), X(3.3), X(6.1)
    P(F, a, m, 3.0, H, 0.08, 'pierre'); P(F, a, m, 0.0, 0.3, 0.06, 'pierre'); P(F, a, m, 0.3, 3.0, 0.02)
    F.mur(X(0.42), X(3.18), 0.4, 2.9, 0.03, 'stl101-telephone'); F.verre(X(0.42), X(3.18), 0.4, 2.9, 0.05, False)
    creux(F, m + 0.1, b - 0.1, SLAB_H, 2.5, 0.5, CADRE, (58, 52, 50)); F.verre(m + 0.1, b - 0.1, SLAB_H, 2.5, -0.06, False)
    for x in (m, (m + b) / 2 - 0.04, b - 0.1): P(F, x, x + 0.09, 0.0, 2.5, 0.04)
    P(F, m, b, 2.5, 3.3, 0.05)
    F.mur(X(3.05), X(4.75), 3.08, 3.98, 0.1, 'stl101-free')                              # le mot, à cheval sur le panneau
    P(F, m, X(3.05), 3.3, H, 0.08, 'pierre'); P(F, X(4.75), b, 3.3, H, 0.08, 'pierre')
    if H > 3.98: P(F, X(3.05), X(4.75), 3.98, H, 0.08, 'pierre')


FACADES = {'flambelle': cinema_flans, 'libre': telephone}
LOIN = {c: () for c in FACADES}
