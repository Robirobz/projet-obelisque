"""1, boulevard des Italiens (lieu `montmartre`, T877). `qui_est_la.py` : Le Cardinal (bar), OpenStreetMap du 2026-08-30, rien de plus récent contre lui.
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement. Petit indépendant : son vrai nom (`enseignes.md`), lettres à nous.
Mètres depuis le bord gauche vu de la rue (le carrefour) et depuis le trottoir ; hauteurs en part de la devanture (H, sous l'entablement).

Le Cardinal (`mita1-cafe`)
  police : « LE CARDINAL » en capitales à empattements, pleins et déliés, très espacées, rouge de néon sur bandeau noir, à droite du milieu (il finit à 4 m du bout droit) ;
           « COCKTAILS », « LE CARDINAL », « CHAMPAGNE » en capitales maigres sombres sur le lambrequin du store
  couleurs : noir (bandeau, montants), store rayé rouge et crème à bandes étroites (0,16 m), lueurs chaudes derrière la glace
  forme en gros : long front bas, bandeau noir, grand store profond et incliné à lambrequin, toute la largeur en baies hautes à montants noirs, une porte ouverte à gauche
  enseigne sur la rue : aucune potence
  signes distinctifs : filet de néon rouge qui file de part et d'autre du nom ; petit auvent rouge à lambrequin rayé au bout droit, à la porte"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from devantures_outils import Panneau, aplat, uni
from enseignes_rue import ecrire, large
from zones_outils import DOS, VERS_SOLEIL

LIEU = 'montmartre'
NOIR, ROUGE, CREME, NEON = (24, 26, 30), (196, 50, 46), (230, 218, 200), (255, 100, 86)
ENCRE, FIL = (44, 26, 24), (58, 56, 58)
PAS = 0.16                                                                          # une paire de bandes du store
MOTS = (('cocktails', 'COCKTAILS'), ('nom2', 'LE CARDINAL'), ('champagne', 'CHAMPAGNE'))
MOT_L, MOT_H = 2.24, 0.44                                                           # quatorze paires de bandes, pour que les rayures se suivent
LETTRAGE = 3.4                                                                      # largeur de la plaque du nom ; sa hauteur suit la devanture

# capitales à empattements, à nous : hauteur 1, (avance, formes) ; r : rectangle, t : trait (points, épaisseur)
E_, F_ = 0.17, 0.075
LETTRES = {
    'L': (0.66, [('r', 0.07, 0.0, 0.07 + E_, 1.0), ('r', 0.0, 0.93, 0.34, 1.0), ('r', 0.0, 0.0, 0.62, F_), ('t', ((0.6, 0.02), (0.64, 0.27)), F_)]),
    'E': (0.68, [('r', 0.07, 0.0, 0.07 + E_, 1.0), ('r', 0.0, 1 - F_, 0.6, 1.0), ('r', 0.0, 0.0, 0.62, F_), ('r', 0.2, 0.48, 0.45, 0.48 + F_), ('t', ((0.58, 0.97), (0.61, 0.76)), F_), ('t', ((0.6, 0.03), (0.65, 0.28)), F_), ('t', ((0.43, 0.38), (0.43, 0.66)), F_)]),
    'C': (0.78, [('c',)]),
    'A': (0.8, [('t', ((0.08, 0.02), (0.37, 0.99)), F_), ('t', ((0.39, 0.97), (0.67, 0.03)), E_), ('r', 0.2, 0.3, 0.56, 0.3 + F_), ('r', 0.0, 0.0, 0.2, F_), ('r', 0.53, 0.0, 0.8, F_)]),
    'R': (0.76, [('r', 0.07, 0.0, 0.07 + E_, 1.0), ('r', 0.0, 0.0, 0.31, F_), ('t', ((0.1, 0.962), (0.42, 0.962), (0.6, 0.87), (0.62, 0.73), (0.52, 0.55), (0.34, 0.5), (0.2, 0.5)), F_ * 1.3), ('t', ((0.55, 0.9), (0.6, 0.72), (0.55, 0.6)), E_ * 0.8), ('t', ((0.34, 0.5), (0.66, 0.04)), E_), ('r', 0.6, 0.0, 0.78, F_)]),
    'D': (0.8, [('r', 0.07, 0.0, 0.07 + E_, 1.0), ('r', 0.0, 1 - F_, 0.35, 1.0), ('r', 0.0, 0.0, 0.35, F_), ('t', ((0.3, 0.962), (0.52, 0.9), (0.65, 0.73), (0.68, 0.5), (0.65, 0.27), (0.52, 0.1), (0.3, 0.038)), F_), ('t', ((0.62, 0.72), (0.66, 0.5), (0.62, 0.28)), E_ * 0.9)]),
    'I': (0.34, [('r', 0.09, 0.0, 0.09 + E_, 1.0), ('r', 0.0, 1 - F_, 0.34, 1.0), ('r', 0.0, 0.0, 0.34, F_)]),
    'N': (0.82, [('r', 0.09, 0.0, 0.09 + F_, 1.0), ('r', 0.68, 0.0, 0.68 + F_, 1.0), ('t', ((0.16, 0.97), (0.68, 0.04)), E_), ('r', 0.0, 1 - F_, 0.24, 1.0), ('r', 0.0, 0.0, 0.25, F_), ('r', 0.57, 1 - F_, 0.82, 1.0)])}


def capitales(t, x, z, h, texte, l, c):
    """`texte` de `x` à `x + l`, pied en `z`, capitale de `h` : les lettres gardent leur largeur, l'écart entre elles remplit `l`."""
    L = sum(LETTRES[q][0] if q != ' ' else 0.42 for q in texte) * h; jeu = (l - L) / (len(texte) - 1)
    for q in texte:
        if q == ' ': x += 0.42 * h + jeu; continue
        for f in LETTRES[q][1]:
            P = lambda u, v, x=x: t.P(x + u * h, z + v * h)
            if f[0] == 'r': t.d.rectangle([*P(f[1], f[4]), *P(f[3], f[2])], fill=c)
            elif f[0] == 't':
                w = f[2] * h * t.k; R = [P(*p) for p in f[1]]; t.d.line(R, fill=c, width=round(w), joint='curve'); [t.d.ellipse([u - w / 2, v - w / 2, u + w / 2, v + w / 2], fill=c) for u, v in (R[0], R[-1])]
            else:                                                                   # le C : panse plus grasse à gauche, ouverte à droite, deux becs
                m = Image.new('L', t.im.size, 0); d = ImageDraw.Draw(m); d.ellipse([*P(0.02, 1.01), *P(0.76, -0.01)], fill=255); d.ellipse([*P(0.02 + E_, 1.0 - F_ * 1.1), *P(0.68, F_ * 1.1)], fill=0)
                d.polygon([P(0.42, 0.5), P(0.9, 0.79), P(0.9, 0.21)], fill=0); d.rectangle([*P(0.64, 0.96), *P(0.71, 0.7)], fill=255); t.im.paste(c, (0, 0), m)
        x += LETTRES[q][0] * h + jeu


def fond_chaud():
    """Ce que la glace laisse voir : sombre et chaud, des lampes rondes et des abat-jour à des hauteurs inégales. Aucun meuble."""
    t = Panneau(4.0, 2.4, 9, (34, 24, 18))
    for k in range(10): z = 0.12 * k; t.rect(0, z, 4.0, z + 0.12, (34 + 3 * min(k, 9 - k), 24 + 2 * min(k, 9 - k), 17))
    lueur = Image.new('RGB', t.im.size, 0); d = ImageDraw.Draw(lueur)
    for x, z, r in ((0.3, 1.9, 0.3), (1.15, 2.15, 0.22), (1.5, 1.75, 0.18), (2.35, 2.0, 0.34), (3.05, 1.7, 0.16), (3.6, 2.1, 0.24), (0.8, 0.8, 0.3), (2.8, 0.9, 0.4)):
        c = (120, 66, 22) if z > 1.2 else (58, 36, 18); d.ellipse([*t.P(x - r, z + r), *t.P(x + r, z - r)], fill=c)
    lueur = lueur.filter(ImageFilter.GaussianBlur(0.09 * t.k)); t.im = Image.fromarray(np.minimum(255, np.asarray(t.im, int) + np.asarray(lueur, int)).astype(np.uint8)); t.d = ImageDraw.Draw(t.im)
    for x, z, r in ((0.3, 1.9, 0.13), (1.5, 1.75, 0.08), (2.35, 2.0, 0.15), (3.05, 1.7, 0.07), (3.82, 1.5, 0.08)): t.d.ellipse([*t.P(x - r, z + r), *t.P(x + r, z - r)], fill=(255, 204, 122))
    for x, z in ((1.15, 2.15), (3.55, 2.1)): t.d.polygon([t.P(x - 0.09, z + 0.2), t.P(x + 0.09, z + 0.2), t.P(x + 0.2, z - 0.22), t.P(x - 0.2, z - 0.22)], fill=(238, 196, 132))
    return t.fini()


def rayures(l, h, px):
    t = Panneau(l, h, px, CREME)
    for k in range(round(l / PAS)): t.rect(k * PAS, 0, (k + 0.55) * PAS, h, ROUGE)
    return t


def images():
    r = {'mita001-noir': uni(NOIR), 'mita001-rouge': uni(ROUGE), 'mita001-neon': uni(NEON), 'mita001-fil': uni(FIL), 'mita001-fond': fond_chaud(), 'mita001-raies': rayures(32 * PAS, 0.1, 25).fini()}
    # le nom : capitale de 0,08 H et « LE CARDINAL » de 0,83 H, mesurés sur la photo
    t = Panneau(LETTRAGE, 0.4, 80, NOIR); capitales(t, 0.06, 0.04, 0.32, 'LE CARDINAL', LETTRAGE - 0.12, NEON); r['mita001-nom'] = t.fini()
    for cle, texte in MOTS:
        t = rayures(MOT_L, MOT_H, 25); h = 0.22
        l = min(MOT_L - 0.2, large(texte, 0.3) * h); ecrire(t.d, *t.P((MOT_L - l) / 2, 0.11), h * t.k * l / (large(texte, 0.3) * h), texte, ENCRE, 0.1, 0.3)
        r['mita001-' + cle] = t.fini()
    return r


def toile(F, nom, a, b, za, zb, da, db, u=(0, 1), v=(0, 1), jour=None):
    """Un pan de toile texturé, de (`za`, `da`) en bas à (`zb`, `db`) en haut."""
    u0, u1, v0, v1 = F.R.uv(nom, *u, *v)
    F.E._verser(F.E.rasant, [F.q(a, da, za), F.q(b, da, za), F.q(b, db, zb), F.q(a, db, zb)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def cafe(F, s0, s1, H):
    L = s1 - s0; X = lambda m: s0 + m
    haut = H - 0.04; zb = haut - 0.5                                                 # bandeau noir
    zv = H * 0.615; zl = zv + MOT_H; zt = zb - 0.04; d1 = 1.15                       # store : lambrequin de zv à zl, toile inclinée jusqu'à zt
    zg = zv + 0.2; dn = 0.14
    # fond chaud derrière la glace, à 35 cm (le creux que t873 demande), sol sombre et joues
    n = max(1, int(np.ceil(L / 4.0)))
    for k in range(n): F.mur(X(L * k / n), X(L * (k + 1) / n), 0.12, zg, -0.35, 'mita001-fond', (0, 1) if k % 3 != 1 else (1, 0))
    F.plat(s0, s1, -0.35, dn, 0.12, NOIR)
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.35, dn, 0.0, H - 0.04, NOIR, g)
    # glaces, montants noirs, deux traverses, soubassement
    aplat(F, s0, s1, 0.0, 0.14, dn, 'mita001-noir')
    porte = (2.2, 3.5); m = max(1, round(L / 1.55))
    for k in range(m + 1):
        x = L * k / m
        if porte[0] - 0.3 < x < porte[1] + 0.3: continue
        aplat(F, max(s0, X(x - 0.05)), min(s1, X(x + 0.05)), 0.12, zg, 0.05, 'mita001-noir')
    for x in (porte[0], porte[1]): aplat(F, X(x - 0.08), X(x + 0.08), 0.0, zg, 0.1, 'mita001-noir')
    aplat(F, s0, X(porte[0]), 0.98, 1.05, 0.045, 'mita001-fil'); aplat(F, X(porte[1]), s1, 0.98, 1.05, 0.045, 'mita001-fil')
    aplat(F, s0, s1, zg, zb, 0.05, 'mita001-noir')
    for a, b in ((0.0, porte[0]), (porte[1], L / 2 + porte[1] / 2), (L / 2 + porte[1] / 2, L)): F.verre(X(a), X(b), 0.14, zg, 0.02, False)
    # bandeau, nom qui finit à 4 m du bout droit, filets de néon
    aplat(F, s0, s1, zb, haut, dn, 'mita001-noir'); F.plat(s0, s1, 0.0, dn, zb, NOIR, False)
    b = X(L - 4.1); a = b - LETTRAGE; F.mur(a, b, zb + 0.05, zb + 0.45, dn + 0.012, 'mita001-nom')
    for u, v in ((X(0.15), a - 0.08), (b + 0.08, X(L - 0.2))): aplat(F, u, v, zb + 0.15, zb + 0.19, dn + 0.012, 'mita001-neon')
    F.bloc(s0, s1, 0.0, dn + 0.05, haut, H, NOIR, 'fh')
    # store : toile inclinée et lambrequin à rayures, joues ; l'auvent rouge de la porte, au bout droit
    fin = L - 1.5; lr = 32 * PAS; n = int(np.ceil(fin / lr))
    for k in range(n):
        u, v = lr * k, min(fin, lr * (k + 1)); toile(F, 'mita001-raies', X(u), X(v), zl, zt, d1, dn + 0.01, (0, (v - u) / lr))
    F.plat(s0, X(fin), dn, d1, zl - 0.012, (112, 40, 36), False, 1.0, z1=zl - 0.012)
    for s, g in ((s0, -1), (X(fin), 1)): F.E.rel([F.q(s, dn, zl), F.q(s, d1, zl), F.q(s, dn, zt)], (F.t[0] * g, F.t[1] * g, 0), (150, 62, 54))
    places = [(fin * p - MOT_L / 2, 'mita001-' + cle) for p, (cle, _) in zip((0.13, 0.52, 0.85), MOTS)]
    places = [(round(x / PAS) * PAS, nom) for x, nom in places]
    x = 0.0
    for p, nom in places + [(fin, None)]:
        while x < p - 0.01:
            y = min(p, x + lr); toile(F, 'mita001-raies', X(x), X(y), zv, zl, d1, d1, (0, (y - x) / lr)); x = y
        if nom: toile(F, nom, X(p), X(p + MOT_L), zv, zl, d1, d1); x = p + MOT_L
    # l'auvent de la porte : rouge uni, plus haut, plus court
    a, b = X(fin + 0.1), X(L - 0.05); za, zc = zv + 0.02, zt - 0.02
    F.E.rel([F.q(a, 0.9, za + 0.24), F.q(b, 0.9, za + 0.24), F.q(b, dn, zc), F.q(a, dn, zc)], (*F.jour, 0), ROUGE)
    toile(F, 'mita001-raies', a, b, za, za + 0.24, 0.9, 0.9, (0, (b - a) / lr))
    for s, g in ((a, -1), (b, 1)): F.E.rel([F.q(s, dn, za + 0.24), F.q(s, 0.9, za + 0.24), F.q(s, dn, zc)], (F.t[0] * g, F.t[1] * g, 0), ROUGE)


FACADES = {'mita1-cafe': cafe}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'mita1-cafe': ((0.0, 2.4, -0.05, (44, 30, 22)), (2.4, 3.1, 0.3, (190, 98, 88)), (3.1, None, 0.02, NOIR))}
