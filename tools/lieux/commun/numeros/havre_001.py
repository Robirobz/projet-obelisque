"""1, rue du Havre (lieu `havre`, T776). Vu sur les photos Panoramax du 15 octobre 2026, regardées seulement.
Mètres depuis le bord gauche vu de la rue et depuis le trottoir.

Banque, à l'angle (`banque`) : SG
  police : grosses capitales blanches grasses, l'emblème rouge et noir à leur droite, puis deux petites lignes blanches
  couleurs : bandeau gris taupe, pierre claire autour, baie presque noire, rouge et noir
  forme en gros : bandeau long sur une grande baie sombre, entrée à gauche, deux distributeurs à droite
  enseigne sur la rue : un petit carré à l'emblème, en potence au bout droit du bandeau
  signes distinctifs : les deux distributeurs, le rouge et le noir sur le taupe

Esthète (`isaure`) : le cachemire
  police : capitales bâton maigres à demi-grasses, bleu nuit, très espacées ; « CACHEMIRE » deux fois plus petit dessous
  couleurs : panneau blanc cassé, lettres bleu nuit, vitrine aux montants noirs
  forme en gros : grand panneau clair plein sur une vitrine sombre, entrée à gauche
  enseigne sur la rue : un carré noir en potence, à gauche
  signes distinctifs : le nom sur deux lignes au milieu du panneau clair, les mannequins (intérieur gardé)

BRED, dans OpenStreetMap au 1 : sur l'immeuble d'en face de la rue transversale, sans mur dans ce lieu ; non dessinée."""
import devantures_outils as DV
from devantures_outils import Panneau, aplat, creux, drapeau
from enseignes_rue import ecrire, large
from zones_outils import SLAB_H

LIEU = 'havre'

# une seule plaque de teintes : chaque aplat y lit sa case
COULEURS = dict(taupe=(142, 126, 108), pierre=(206, 188, 160), noir=(16, 16, 18), creme=(234, 228, 216), rouge=(214, 30, 40), gris=(92, 92, 96), blanc=(244, 244, 240), ecran=(150, 186, 210))
TAUPE, NOIR, CREME, BLANC, ROUGE = (COULEURS[k] for k in ('taupe', 'noir', 'creme', 'blanc', 'rouge'))
NUIT = (26, 26, 62)
LB, HB = 2.7, 0.46                                                                  # le nom de la banque
LE, HE = 2.7, 0.73                                                                  # les deux lignes du cachemire


def ligne(p, x0, x1, z, h, texte, c, e, esp):
    """`texte` au bâton de `x0` à `x1`, capitales de `h`, pied en `z` : serré ou étiré d'un cinquième au plus par l'appelant."""
    from PIL import Image, ImageDraw
    hk = h * p.k; n = large(texte, esp, e) + e
    m = Image.new('L', (round(n * hk) + 4, round(hk * 1.6)), 0); ecrire(ImageDraw.Draw(m), e * hk / 2 + 2, hk * 1.35, hk, texte, 255, e, esp)
    X0, Y = p.P(x0, z); m = m.resize((round((x1 - x0) * p.k), m.height), Image.LANCZOS); p.im.paste(c, (round(X0), round(Y - hk * 1.35)), m)


def embleme(p, x, z, c):
    """Le nôtre : une barre rouge courte sur une barre noire longue, décalées, sur un liseré blanc."""
    p.rect(x, z, x + c * 1.16, z + c, BLANC)
    p.rect(x + 0.03, z + c * 0.54, x + c * 0.9, z + c - 0.03, ROUGE); p.rect(x + c * 0.26, z + 0.03, x + c * 1.16 - 0.03, z + c * 0.46, NOIR)


def images():
    r = {}
    t = Panneau(1.6, 0.2, 20, NOIR)
    for k, c in enumerate(COULEURS.values()): t.rect(0.2 * k, 0, 0.2 * k + 0.2, 0.2, c)
    r['hav001-teintes'] = t.fini()
    p = Panneau(LB, HB, 46, TAUPE)
    ligne(p, 0.03, 1.5, 0.07, 0.32, 'BANQUE', BLANC, 0.21, 0.14)
    embleme(p, 1.58, 0.06, 0.34)
    ligne(p, 2.07, 2.66, 0.25, 0.12, 'AGENCE', BLANC, 0.17, 0.2); ligne(p, 2.07, 2.66, 0.07, 0.12, 'HAVRE', BLANC, 0.17, 0.2)
    r['hav001-banque'] = p.fini()
    p = Panneau(0.5, 0.5, 32, TAUPE); embleme(p, 0.05, 0.08, 0.34); r['hav001-carre'] = p.fini()
    p = Panneau(LE, HE, 38, CREME)
    ligne(p, 0.08, 2.62, 0.33, 0.34, 'ESTHÈTE', NUIT, 0.15, 0.55); ligne(p, 0.46, 2.24, 0.07, 0.15, 'CACHEMIRE', NUIT, 0.17, 0.6)
    r['hav001-esthete'] = p.fini()
    p = Panneau(0.5, 0.5, 32, NOIR); ligne(p, 0.05, 0.45, 0.2, 0.1, 'ESTHÈTE', BLANC, 0.17, 0.3); r['hav001-potence'] = p.fini()
    return r


def P(F, a, b, z0, z1, d, c):
    k = list(COULEURS).index(c); aplat(F, a, b, z0, z1, d, ('hav001-teintes', ((k + 0.25) / 8, (k + 0.75) / 8), (0.25, 0.75)))


def salle(F, cle, a, b, z0, z1):
    """L'intérieur que la boutique avait, derrière sa glace."""
    import boutiques as BO
    q = BO.BOUTIQUES[cle]; fond, sol, mur, pieces = BO.garnir(q); prof = BO.PROF[q['rang']]
    F.boite(a, b, z0, z1, prof, fond, sol, mur); F.etaler(a, b, z0, prof, pieces, q['rang'], 0); F.verre(a, b, z0, z1, 0.0, False, prof)


def banque(F, s0, s1, H):
    """Le bandeau taupe et son nom, la baie noire, l'entrée à gauche, deux distributeurs à droite."""
    X = lambda m: s0 + m * (s1 - s0) / 6.6
    a, b, zb, zh = X(0.34), X(6.26), 2.66, min(3.34, H - 0.2)
    for x, y in ((s0, a), (b, s1)): P(F, x, y, 0.0, H, 0.09, 'pierre')
    P(F, a, b, zb, zh, 0.07, 'taupe'); P(F, a, b, zh, zh + 0.1, 0.11, 'noir')
    if H > zh + 0.1: P(F, a, b, zh + 0.1, H, 0.06, 'pierre')
    F.mur(X(0.75), X(0.75) + LB, zb + 0.11, zb + 0.11 + HB, 0.08, 'hav001-banque')
    drapeau(F, X(6.4), zb + 0.08, 'hav001-carre', 0.5, 0.5, TAUPE, 0.12)
    # l'entrée en retrait, puis la glace sur la salle
    creux(F, X(0.5), X(1.9), SLAB_H, zb, 0.4, NOIR, (30, 30, 34)); F.verre(X(0.5), X(1.9), SLAB_H, zb, -0.05, False)
    P(F, a, X(0.5), 0.0, zb, 0.03, 'noir'); P(F, X(1.17), X(1.23), 0.0, zb, -0.03, 'gris')
    P(F, X(1.9), b, 0.0, 0.42, 0.04, 'noir'); salle(F, 'banque', X(2.02), b, 0.42, zb)
    for x in (X(1.9), X(3.9), b - 0.08): P(F, x, x + 0.12, 0.42, zb, 0.04, 'noir')
    # les distributeurs : niche grise, écran, bandeau clair
    for m in (4.1, 5.2):
        P(F, X(m), X(m + 0.86), 0.42, 2.0, 0.05, 'gris'); P(F, X(m + 0.08), X(m + 0.78), 1.68, 1.92, 0.07, 'blanc')
        P(F, X(m + 0.17), X(m + 0.69), 1.12, 1.55, 0.07, 'ecran'); P(F, X(m + 0.17), X(m + 0.69), 0.86, 0.99, 0.1, 'noir')


def esthete(F, s0, s1, H):
    """Le panneau blanc cassé et son nom bleu nuit, la vitrine noire, l'entrée à gauche."""
    X = lambda m: s0 + m * (s1 - s0) / 4.1
    a, b, zb, zh = X(0.14), X(3.96), 2.48, min(3.62, H - 0.1)
    for x, y in ((s0, a), (b, s1)): P(F, x, y, 0.0, H, 0.08, 'pierre')
    P(F, a, b, zb, zh, 0.09, 'creme')
    if H > zh: P(F, a, b, zh, H, 0.07, 'pierre')
    l = min(LE, b - a - 0.1); h = min(HE, zh - zb - 0.1) ; z = min(zh - h - 0.06, 2.78)   # assez haut pour passer au-dessus de la barre du trottoir, vu de 8 m
    F.mur((a + b - l) / 2, (a + b + l) / 2, z, z + h, 0.1, 'hav001-esthete')
    drapeau(F, s0 + 0.05, zb + 0.3, 'hav001-potence', 0.5, 0.5, NOIR, 0.12)
    creux(F, X(0.24), X(1.24), SLAB_H, zb, 0.3, NOIR, (40, 36, 34)); F.verre(X(0.24), X(1.24), SLAB_H, zb, -0.05, False)
    P(F, X(1.34), b, 0.0, 0.34, 0.04, 'noir'); salle(F, 'isaure', X(1.34), b - 0.08, 0.34, zb)
    P(F, a, b, zb - 0.08, zb, 0.1, 'noir'); P(F, a, X(0.24), 0.0, zb, 0.04, 'noir')
    for x in (X(1.24), X(2.6), b - 0.1): P(F, x, x + 0.09, 0.0, zb, 0.045, 'noir')


FACADES = {'banque': banque, 'isaure': esthete}
LOIN = {c: () for c in FACADES}
