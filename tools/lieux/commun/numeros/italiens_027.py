"""27, boulevard des Italiens (lieu `capucines`, T893). `qui_est_la.py` (29 déc. 2026) : « Quick » (restauration rapide, OpenStreetMap du 2026-09-10) et « Shinko » (restaurant,
2026-08-30), rien contre eux ; la marque est déformée (`commerces.md`, « Quik »), le petit indépendant garde son nom.
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement (16 à 20 m ; le 27 est prouvé par la plaque, la porte cochère et la brasserie du 29 à sa droite).
De gauche à droite vu de la rue : Shinko, la porte cochère (à l'immeuble, pas dessinée ici), Quik ; la brasserie du 29 (`italiens_029.py`) vient ensuite et n'est pas redessinée.

Restauration rapide (`ita27-rapide`)
  police : bâton grasse, blanche, en bas de casse à capitale : « Burger Restaurant » serré à gauche, le nom plus grand à droite au-dessus de la porte, sur la tête de la verrière
  couleurs : bronze brun sombre (montants, bandeau), verre fumé bleu-noir, lettres blanches, rouge vif (enseigne et carré), affiches rouge et jaune ; cadre de pierre vert-noir au-dessus
  forme en gros : marquise de verre inclinée sur toute la largeur, dessous une suite de grandes vitres à montants fins, porte double à droite
  enseigne sur la rue : un drapeau rouge au nom blanc, à l'étage, vers le milieu
  signes distinctifs : le cadre de pierre sombre à deux fenêtres sur la moitié gauche, le burger et le cornet en néon blanc sur les vitres
  écart voulu : le premier mot de la petite ligne (un slogan de la marque) n'est pas repris ; son monogramme non plus, un burger à nous dans le carré rouge

Restaurant (`ita27-restaurant`)
  police : « SHINKO » en capitales bâton moyennes, blanches, petites (le quart de la largeur), sur la retombée du store, à droite, côté porte cochère
  couleurs : tout noir (store, montants), porte à panneau gris bleuté clair, petites lampes orange
  forme en gros : long store noir incliné à haute retombée ; devanture sombre dessous, porte claire à droite
  enseigne sur la rue : aucune
  signes distinctifs : le noir uni, le nom petit et blanc, le chapelet de lampes sous le store
Les parasols gris de la terrasse et le second nom peint sur le store côté 25 ne sont pas dessinés. Vitrines : fond sombre à lueurs rondes, sans salle."""
from devantures_outils import Panneau, aplat, drapeau, uni
from enseignes_rue import glyphe

LIEU = 'capucines'

BRONZE, VERRE, SOMBRE, NOIR, TOILE, CLAIR, ORANGE, COEUR, ROUGE = (108, 88, 72), (54, 56, 56), (42, 32, 18), (42, 36, 18), (56, 48, 26), (150, 168, 184), (255, 144, 40), (255, 214, 140), (206, 30, 36)
BLANC, PIERRE, MOULURE = (250, 248, 242), (50, 52, 36), (94, 96, 70)
NOM, LIGNE = 'Quik', 'Burger Restaurant'


def mot(l, z, fond, texte, w, h, e, pied=None, esp=0.17, px=52):
    """Une plaque au fond uni (celui de ce qu'elle couvre) : `texte` de `w` de large, capitales de `h`."""
    p = Panneau(l, z, px, fond); x = (l - w) / 2
    p.baton(x, x + w, (z - h) / 2 if pied is None else pied, h, texte, BLANC, e=e, esp=esp)
    if 'i' in texte:   # le point du i se collait à son fût : on rouvre le jour, au fond de la plaque
        g = [glyphe(q)[0] + esp for q in texte]; kx = (w - e * h) / (sum(g) - esp); u = x + e * h / 2 + sum(g[:texte.index('i')]) * kx; y = (z - h) / 2 if pied is None else pied
        p.rect(u - e * h * 0.6, y + 0.64 * h, u + e * h * 0.6, y + 0.76 * h, fond)
    return p.fini()


def burger(d, k, cx, cy, t, c, e):
    """Notre burger au trait : deux pains et la garniture ; (cx, cy) en texels de la plaque."""
    w = round(e * k); L = lambda P: d.line([(cx + u * t * k, cy - v * t * k) for u, v in P], fill=c, width=w, joint='curve')
    L([(-0.46, 0.12), (-0.4, 0.34), (-0.18, 0.46), (0.18, 0.46), (0.4, 0.34), (0.46, 0.12), (-0.46, 0.12)])
    L([(-0.46, -0.06), (-0.22, -0.14), (0.0, -0.05), (0.22, -0.14), (0.46, -0.06)])
    L([(-0.44, -0.27), (0.44, -0.27), (0.36, -0.44), (-0.36, -0.44), (-0.44, -0.27)])


def images():
    r = {'italiens027-' + n: uni(c) for n, c in (('bronze', BRONZE), ('sombre', SOMBRE), ('noir', NOIR), ('toile', TOILE), ('clair', CLAIR), ('orange', ORANGE), ('coeur', COEUR), ('rouge', ROUGE))}
    r['italiens027-ligne'] = mot(4.3, 0.55, BRONZE, LIGNE, 4.15, 0.34, 0.2, pied=0.14)
    r['italiens027-nom'] = mot(1.75, 0.62, BRONZE, NOM, 1.55, 0.44, 0.19, pied=0.09, esp=0.36, px=70)
    r['italiens027-drapeau'] = mot(0.7, 0.8, ROUGE, NOM, 0.62, 0.25, 0.18, esp=0.34, px=64)
    r['italiens027-shinko'] = mot(1.75, 0.46, NOIR, 'SHINKO', 1.6, 0.31, 0.13, esp=0.34, px=64)
    # la verrière : verre fumé, reflet, chevrons clairs
    p = Panneau(4.2, 0.6, 24, VERRE); p.rect(0, 0.36, 4.2, 0.5, (88, 92, 92))
    for i in range(8): p.rect(i * 0.6, 0, i * 0.6 + 0.05, 0.6, (112, 112, 110))
    r['italiens027-verriere'] = p.fini()
    # le cadre de pierre vert-noir de l'étage : corniches, deux fenêtres, médaillon
    p = Panneau(3.0, 1.0, 26, PIERRE)
    for z0, z1 in ((0.0, 0.09), (0.86, 0.93)): p.rect(0, z0, 3.0, z1, MOULURE)
    for x in (0.55, 1.85):
        p.rect(x - 0.06, 0.18, x + 0.66, 0.8, MOULURE); p.rect(x, 0.22, x + 0.6, 0.74, (30, 40, 54)); p.rect(x + 0.28, 0.22, x + 0.32, 0.74, (150, 150, 140))
    p.d.ellipse([*p.P(1.32, 0.76), *p.P(1.68, 0.24)], outline=MOULURE, width=round(0.07 * p.k))
    for x in (0.08, 2.6): p.rect(x, 0.18, x + 0.32, 0.8, (38, 46, 40))
    r['italiens027-pierre'] = p.fini()
    # les néons blancs collés aux vitres
    for n in ('neon', 'cornet'):
        p = Panneau(0.9, 1.0, 32, SOMBRE); k = p.k
        if n == 'neon': burger(p.d, k, 0.45 * k, 0.5 * k, 0.82, BLANC, 0.06)
        else: p.d.line([p.P(*q) for q in ((0.2, 0.42), (0.45, 0.06), (0.7, 0.42), (0.16, 0.42), (0.14, 0.58), (0.28, 0.6), (0.28, 0.76), (0.44, 0.78), (0.5, 0.94), (0.62, 0.78), (0.72, 0.74), (0.7, 0.6), (0.78, 0.55), (0.74, 0.42))], fill=BLANC, width=round(0.055 * k), joint='curve')
        r['italiens027-' + n] = p.fini()
    # le carré rouge à notre burger, et l'affiche jaune et rouge
    p = Panneau(0.8, 0.8, 32, ROUGE); burger(p.d, p.k, 0.4 * p.k, 0.4 * p.k, 0.66, BLANC, 0.075); r['italiens027-carre'] = p.fini()
    p = Panneau(0.7, 1.1, 30, (238, 186, 40)); p.rect(0, 0.82, 0.7, 1.1, ROUGE); p.d.ellipse([*p.P(0.1, 0.66), *p.P(0.6, 0.42)], fill=(190, 110, 40)); p.rect(0.1, 0.36, 0.6, 0.44, (70, 130, 50)); p.rect(0.12, 0.28, 0.58, 0.36, (90, 40, 24))
    p.d.rounded_rectangle([*p.P(0.11, 0.28), *p.P(0.59, 0.16)], round(0.05 * p.k), fill=(200, 122, 46)); r['italiens027-affiche'] = p.fini()
    return r


def a(F, s0, s1, z0, z1, d, nom):
    aplat(F, s0, s1, z0, z1, d, 'italiens027-' + nom)


def pente(F, s0, s1, d, zm, zb, nom, u=1.0, chant=BRONZE):
    """Un toit incliné du mur (`zm`) au bord (`d`, `zb`), et ses deux joues."""
    u0, u1, v0, v1 = F.R.uv('italiens027-' + nom, 0.0, u, 0.0, 1.0)
    F.E._verser(F.E.rasant, [F.q(s0, d, zb), F.q(s1, d, zb), F.q(s1, 0.06, zm), F.q(s0, 0.06, zm)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    for s, g in ((s0, -1), (s1, 1)):
        F.E.rel([F.q(s, 0.06, zm), F.q(s, d, zb), F.q(s, 0.06, zb)], (F.t[0] * g, F.t[1] * g, 0), chant, 1.0)


def lueur(F, s, z, r, d=-0.11):
    """Une lueur ronde : deux aplats en croix et le cœur."""
    a(F, s - r, s + r, z - r * 0.5, z + r * 0.5, d, 'orange'); a(F, s - r * 0.5, s + r * 0.5, z - r, z + r, d + 0.002, 'orange'); a(F, s - r * 0.45, s + r * 0.45, z - r * 0.45, z + r * 0.45, d + 0.004, 'coeur')


def rapide(F, s0, s1, H):
    """Grandes vitres à montants bronze sous la marquise de verre ; la petite ligne à gauche, le nom au-dessus de la porte ; la pierre sombre et le drapeau rouge à l'étage."""
    L = s1 - s0; X = lambda f: s0 + f * L
    D, ZB, ZF = 0.95, 3.12, 2.55
    a(F, s0, s1, 0.0, H, -0.12, 'sombre')
    for f, z, r in ((0.17, 2.1, 0.17), (0.29, 1.7, 0.09), (0.46, 2.15, 0.19), (0.63, 1.85, 0.11), (0.94, 2.0, 0.15)):
        lueur(F, X(f), z, r)
    F.verre(s0 + 0.1, s1 - 0.1, 0.3, ZB, 0.0, False)
    for f in (0.0, 0.11, 0.22, 0.34, 0.46, 0.57, 0.68, 0.80, 0.91, 1.0):
        u = min(max(X(f), s0 + 0.06), s1 - 0.06); a(F, u - 0.06, u + 0.06, 0.0, ZB, 0.06, 'bronze')
    a(F, s0, s1, 0.0, 0.3, 0.05, 'bronze'); a(F, s0, s1, ZF - 0.12, ZF, 0.055, 'bronze')
    for f, g, z0, z1, n in ((0.015, 0.095, 0.55, 1.6, 'neon'), (0.125, 0.19, 0.8, 2.0, 'affiche'), (0.355, 0.43, 0.8, 1.75, 'carre'), (0.475, 0.555, 0.6, 1.7, 'cornet')):
        F.mur(X(f), X(g), z0, z1, 0.075, 'italiens027-' + n)
    # la tête de la marquise, bandeau bronze où tiennent les lettres
    a(F, s0, s1, ZF, ZB, D, 'bronze')
    pente(F, s0, s1, D, H, ZB, 'verriere')
    c = X(0.30); F.mur(c - 2.15, c + 2.15, ZF + 0.01, ZF + 0.56, D + 0.006, 'italiens027-ligne')
    c = X(0.80); F.mur(c - 0.875, c + 0.875, ZF, ZF + 0.62, D + 0.008, 'italiens027-nom')
    # à l'étage : la pierre vert-noir sur la moitié gauche, et le drapeau rouge
    F.mur(X(0.03), X(0.5), H, H + 1.65, 0.2, 'italiens027-pierre')
    drapeau(F, X(0.555), H + 0.25, 'italiens027-drapeau', 0.7, 0.8, (150, 24, 30), d0=0.25)


def noir(F, s0, s1, H):
    """Tout noir : long store incliné à haute retombée, le nom à droite, des lampes ; porte à panneau clair à droite."""
    L = s1 - s0; X = lambda f: s0 + f * L
    D, ZB, ZF = 1.05, 3.05, 2.48
    a(F, s0, s1, 0.0, H, -0.12, 'sombre')
    for f, z, r in ((0.1, 1.9, 0.09), (0.27, 1.6, 0.06), (0.4, 2.05, 0.12), (0.93, 1.8, 0.07)):
        lueur(F, X(f), z, r)
    F.verre(s0 + 0.1, X(0.55), 0.45, ZF, 0.0, False)
    for f, g in ((0.0, 0.035), (0.27, 0.3), (0.55, 0.62), (0.84, 0.89), (0.96, 1.0)):
        a(F, X(f), X(g), 0.0, ZF + 0.1, 0.06, 'noir')
    a(F, s0, X(0.55), 0.0, 0.45, 0.05, 'noir'); a(F, X(0.89), X(0.96), 0.0, ZF, 0.04, 'noir')
    a(F, X(0.64), X(0.82), 0.12, 2.3, 0.07, 'clair'); a(F, X(0.725), X(0.735), 0.12, 2.3, 0.075, 'noir')
    a(F, s0, s1, ZF, ZB, D, 'noir')
    pente(F, s0, s1, D, H - 0.04, ZB, 'toile', chant=NOIR)
    c = X(0.70); F.mur(c - 0.875, c + 0.875, ZF + 0.05, ZF + 0.51, D + 0.006, 'italiens027-shinko')
    for f, dz in ((0.07, 0.0), (0.19, 0.03), (0.3, 0.01), (0.43, 0.04), (0.52, 0.0)):
        a(F, X(f) - 0.05, X(f) + 0.05, ZF - 0.12 - dz, ZF - 0.02 - dz, D - 0.04, 'orange')


FACADES = {'ita27-rapide': rapide, 'ita27-restaurant': noir}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'ita27-rapide': ((0.0, 2.55, -0.05, (50, 44, 40)), (2.55, 3.12, 0.05, BRONZE), (3.12, None, 0.03, VERRE)),
        'ita27-restaurant': ((0.0, 2.48, -0.05, SOMBRE), (2.48, 3.05, 0.05, NOIR), (3.05, None, 0.03, TOILE))}
