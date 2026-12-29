"""7, boulevard des Capucines (lieu `capucines`, T904). `qui_est_la.py` (29 déc. 2026) : boutique de téléphonie, OpenStreetMap du 2026-09-06, rien de plus récent contre elle ;
nom du jeu « Oranje » (`capucines-commerces.md`, `commerces.md` « Les marques »). Vu sur les photos Panoramax du 29 oct. 2026 (18,5 à 22 m), regardées seulement ; le
voisin de droite, vu de la rue, porte le nom du n° 9 : c'est le bon front. Parts mesurées sur une vue redressée, depuis le bord gauche vu de la rue.

Téléphonie (`cap7-telephonie`)
  police : bas de casse bâton grasse, à capitale, lumineuse orange au cœur plus clair et au halo rouge-orangé ; 15 % de la largeur du front, centrée à 48 %, au-dessus de la porte, sans panneau
  couleurs : front noir mat (chaud, pas bleu), carrés orange vif, stuc et pierre clairs au-dessus, vitrines sombres à gauche, chaudes et éclairées à droite
  forme en gros : corniche, bandeau noir, vitrine gauche (6 à 36 %), pilier, porte en retrait (40 à 56 %), pilier, vitrine droite (62 à 95 %) à un meneau, soubassement noir haut
  enseigne sur la rue : un carré orange en potence, en haut à droite
  signes distinctifs : le second carré orange sur le bandeau à gauche (20 %), le présentoir encadré d'orange dans la vitrine gauche, les spots et l'anneau lumineux à droite
Vitrines : des fonds peints à la silhouette de la photo, sans salle ni nom ; le carré orange n'a que sa barre blanche, aucun mot."""
import random

from PIL import Image, ImageDraw, ImageFilter

from devantures_outils import Panneau, aplat, drapeau, uni
from enseignes_rue import ecrire, large

LIEU = 'capucines'

NOM = 'Oranje'
# peints chauds : la lumière d'ombre du jeu éteint le rouge et relève le bleu (un noir neutre sortait bleu nuit)
NOIR, CORNICHE, CREUX, PIERRE, ORANGE, BLANC, ACIER = (48, 36, 16), (62, 48, 30), (30, 22, 12), (212, 186, 142), (255, 112, 12), (240, 236, 228), (168, 166, 160)


def nom():
    """Le nom lumineux sur le noir du bandeau : halo rouge-orangé, trait orange, cœur clair. 0,92 m de large, capitale de 0,27 m."""
    p = Panneau(1.1, 0.46, 110, NOIR); h, e, esp = 0.28, 0.25, 0.22; w = large(NOM, esp, e) * h
    k = 660; im = Image.new('L', (round((w + 0.2) * k), round(0.46 * k)), 0); d = ImageDraw.Draw(im)
    ecrire(d, 0.1 * k, 0.33 * k, h * k, NOM, 255, e, esp, 'baton')
    im = im.resize((round((w + 0.2) / w * 0.92 * p.k), p.im.height), Image.LANCZOS)
    xy = ((p.im.width - im.width) // 2, 0)
    halo = im.filter(ImageFilter.GaussianBlur(0.028 * p.k)).point(lambda v: min(255, v * 2))
    p.im.paste((255, 66, 0), xy, halo); p.im.paste((255, 160, 30), xy, im)
    coeur = im.filter(ImageFilter.MinFilter(int(0.03 * p.k) | 1)).filter(ImageFilter.GaussianBlur(0.006 * p.k))
    p.im.paste((255, 250, 215), xy, coeur)
    return p.fini()


def vitrine_gauche():
    """Fond sombre : reflets de plafond, présentoir encadré d'orange, affiche blanche sans texte, petit écran."""
    p = Panneau(1.9, 2.18, 34, (26, 23, 20)); r = random.Random(7)
    for _ in range(46):
        x, z = r.uniform(0.05, 1.85), r.uniform(1.5, 2.12); c = r.choice(((150, 128, 90), (96, 86, 66), (214, 192, 140), (62, 66, 58)))
        p.rect(x, z, x + r.uniform(0.04, 0.16), z + r.uniform(0.02, 0.07), c)
    p.rect(0.86, 0.72, 1.32, 1.42, (222, 220, 214))                                          # affiche blanche : des blocs, aucun mot
    for x, l in ((0.91, 0.1), (1.04, 0.08), (1.15, 0.12)): p.rect(x, 1.19, x + l, 1.32, (30, 28, 28))
    p.rect(1.2, 0.2, 1.3, 1.36, (232, 230, 224))
    p.rect(0.42, 0.3, 1.02, 1.04, ORANGE); p.rect(0.5, 0.4, 0.94, 0.94, (150, 112, 74)); p.rect(0.58, 0.5, 0.86, 0.84, (52, 58, 66))
    for x in (0.12, 1.5): p.rect(x, 0.1, x + 0.3, 0.42, (66, 46, 32))
    p.rect(1.56, 0.16, 1.78, 0.5, (196, 196, 190))
    p.im = p.im.filter(ImageFilter.GaussianBlur(0.012 * p.k))
    return p.fini()


def vitrine_droite():
    """Fond chaud : plafond à spots, anneau lumineux, totem blanc à gauche, présentoirs et rayons bas à droite."""
    p = Panneau(2.05, 2.18, 34, (44, 34, 24)); r = random.Random(9); k = p.k
    p.rect(0.0, 1.45, 2.05, 2.18, (176, 122, 66))
    for rang, z in enumerate((2.02, 1.86, 1.72, 1.58)):
        for i in range(9 - rang):
            x = 0.12 + 0.22 * i + 0.09 * rang + r.uniform(-0.03, 0.03); p.rect(x, z, x + 0.09, z + 0.07, (255, 228, 170))
    p.d.ellipse([*p.P(0.55, 1.47), *p.P(1.7, 1.27)], outline=(255, 248, 232), width=round(0.055 * k))
    p.rect(0.06, 0.1, 0.4, 1.28, (204, 196, 180)); p.rect(0.11, 0.75, 0.34, 1.12, (116, 96, 84))
    for z in (0.42, 0.72, 1.0):
        p.rect(1.3, z, 2.0, z + 0.04, (150, 120, 84))
        for i in range(5): x = 1.34 + 0.13 * i; p.rect(x, z + 0.04, x + 0.07, z + r.uniform(0.14, 0.22), r.choice(((226, 214, 190), (188, 140, 104), (240, 236, 226))))
    for x in (0.62, 0.98): p.rect(x, 0.05, x + 0.2, 0.62, (20, 18, 17)); p.rect(x + 0.04, 0.62, x + 0.16, 0.84, (188, 176, 160))
    p.im = p.im.filter(ImageFilter.GaussianBlur(0.012 * k))
    return p.fini()


def entree():
    """Le fond de l'entrée : presque noir, une lueur en haut, une petite marque rouge."""
    p = Panneau(0.99, 2.78, 22, CREUX)
    for x, z, l, h, c in ((0.3, 2.02, 0.5, 0.07, (214, 180, 128)), (0.42, 1.9, 0.18, 0.09, (190, 50, 30)), (0.2, 1.62, 0.36, 0.05, (96, 82, 60)), (0.6, 1.3, 0.24, 0.3, (48, 38, 30))):
        p.rect(x, z, x + l, z + h, c)
    p.im = p.im.filter(ImageFilter.GaussianBlur(0.015 * p.k))
    return p.fini()


def potence():
    """Le carré orange à barre blanche des deux faces de l'enseigne en potence, sans mot."""
    p = Panneau(0.46, 0.52, 40, ORANGE); p.rect(0.08, 0.06, 0.38, 0.14, BLANC)
    return p.fini()


def images():
    r = {'capucines007-' + n: uni(c) for n, c in (('noir', NOIR), ('corniche', CORNICHE), ('pierre', PIERRE), ('orange', ORANGE), ('blanc', BLANC), ('acier', ACIER))}
    r.update({'capucines007-nom': nom(), 'capucines007-gauche': vitrine_gauche(), 'capucines007-droite': vitrine_droite(), 'capucines007-entree': entree(), 'capucines007-potence': potence()})
    return r


def a(F, s0, s1, z0, z1, d, n):
    aplat(F, s0, s1, z0, z1, d, 'capucines007-' + n)


def carre(F, s0, s1, z0, z1, d):
    """Le carré orange à barre blanche, sans mot."""
    a(F, s0, s1, z0, z1, d, 'orange'); a(F, s0 + 0.07, s1 - 0.07, z0 + 0.05, z0 + 0.1, d + 0.004, 'blanc')


ZF, ZT = 3.75, 2.96   # haut de la corniche (comme l'ordinaire), haut des vitrines


def boutique(F, s0, s1, H):
    """Front noir à sa largeur : deux vitrines, porte en retrait entre deux piliers, bandeau au nom lumineux, carré orange à gauche et un autre en potence à droite."""
    L = s1 - s0; X = lambda f: s0 + f * L
    a(F, s0, s1, ZF, H, 0.03, 'pierre')
    a(F, s0, s1, ZT, ZF - 0.11, 0.1, 'noir')
    F.bloc(s0, s1, 0.0, 0.2, ZF - 0.11, ZF, CORNICHE, 'fhb')
    F.plat(s0, s1, -0.3, 0.1, ZT, CREUX, False)
    for x, g in ((s0, -1), (s1, 1)): F.joue(x, -0.03, 0.1, 0.0, ZF, NOIR, g)
    # montants, piliers de la porte et soubassements
    for f, g in ((0.0, 0.057), (0.36, 0.4), (0.56, 0.62), (0.95, 1.0)):
        a(F, X(f), X(g), 0.0, ZT, 0.1, 'noir')
    # les deux vitrines : fond peint en retrait, glace, soubassement, linteau sombre
    for f, g, n in ((0.057, 0.36, 'gauche'), (0.62, 0.95, 'droite')):
        u, v = X(f), X(g)
        F.mur(u, v, 0.62, ZT, -0.3, 'capucines007-' + n)
        F.verre(u, v, 0.62, ZT, 0.02, False)
        a(F, u, v, 0.0, 0.62, 0.08, 'noir')
        a(F, u, v, 0.62, 0.67, 0.085, 'corniche')
        F.joue(u, -0.3, 0.1, 0.62, ZT, NOIR, 1); F.joue(v, -0.3, 0.1, 0.62, ZT, NOIR, -1)
    a(F, X(0.69), X(0.69) + 0.07, 0.6, ZT, 0.05, 'noir')                                    # le meneau de la vitrine droite
    # la porte en retrait : joues, fond, traverse, battant à poignée
    u, v = X(0.4), X(0.56)
    F.mur(u, v, 0.0, ZT, -0.5, 'capucines007-entree')
    F.joue(u, -0.5, 0.1, 0.0, ZT, CORNICHE, 1); F.joue(v, -0.5, 0.1, 0.0, ZT, CORNICHE, -1)
    for z0, z1 in ((2.52, 2.62), (0.0, 0.16)):
        a(F, u, v, z0, z1, -0.45, 'corniche')
    a(F, u, u + 0.09, 0.0, 2.52, -0.45, 'corniche'); a(F, v - 0.09, v, 0.0, 2.52, -0.45, 'corniche')
    a(F, u + 0.2, u + 0.25, 0.9, 1.65, -0.42, 'acier')
    F.verre(u + 0.09, v - 0.09, 0.16, 2.52, -0.46, False)
    # bandeau : le nom sans panneau au-dessus de la porte, le carré orange à gauche
    c = X(0.483); F.mur(c - 0.55, c + 0.55, 3.1, 3.56, 0.104, 'capucines007-nom')
    carre(F, X(0.175), X(0.175) + 0.36, 3.13, 3.54, 0.11)
    # en haut à droite, le carré orange en potence
    drapeau(F, X(0.925), 3.16, 'capucines007-potence', 0.46, 0.52, ORANGE, 0.16, NOIR)


FACADES = {'cap7-telephonie': boutique}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'cap7-telephonie': ((0.0, ZT, -0.05, (34, 30, 26)), (ZT, ZF, 0.08, NOIR), (ZF, None, 0.02, PIERRE))}
