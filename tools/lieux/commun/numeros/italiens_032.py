"""32, boulevard des Italiens (lieu `capucines`, T894). `qui_est_la.py` (29 déc. 2026) : « UGC Opéra » (cinéma) et « Hôtel London », OpenStreetMap, rien contre eux ;
« Jōyō » (place incertaine, n° 30 ou 32) est fermé et n'est pas dessiné. Le cinéma est une marque : « UGS OPERA » (`commerces.md`) ; l'hôtel est un indépendant : « Hôtel London » (réel).
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement (22 à 44 m ; bus et fourgons cachent une partie du rez-de-chaussée). Mètres depuis le bord gauche vu de la rue (l'ouest) et depuis le trottoir.

Hôtel (`ita32-hotel`)
  police : « HOTEL » en capitales bâton grasses blanches, empilées sur une enseigne verticale rouge orangé, « LONDON » dans un petit cartouche blanc dessous ; au premier étage « HOTEL LONDON » en grandes capitales brun gris sur un bandeau de pierre ; « HOTEL » blanc sur la marquise noire
  couleurs : pierre crème très claire, rouge orangé, blanc, marquise et porte noires, voilage blanc, plantes vertes
  forme en gros : marquise noire profonde au-dessus de l'entrée sombre à gauche, voilage à droite de la porte, plantes à droite jusqu'au cinéma
  enseigne sur la rue : la grande verticale rouge, haute de 3,8 m
  signes distinctifs : l'enseigne verticale « HOTEL » et le nom au premier étage
  écart voulu : pas de store vert (le relevé en donnait un ; sur les photos, le store vert est celui du 34, à son enseigne jaune)

Cinéma (`ita32-cinema`)
  police : capitales bâton blanches sur un fond noir haut, au-dessus du premier étage, avec un petit emblème à gauche (inventé)
  couleurs : bandeau noir, grand panneau gris pâle, auvent blanc, cases d'affiches jaune pâle, totem rose et bleu, cases sombres, entrée noire
  forme en gros : à gauche deux murs de cases d'affiches séparés par un totem coloré, à droite une entrée sombre sous auvent noir, avec un cordon bleu devant
  enseigne sur la rue : aucune
  signes distinctifs : les grilles de cases, le totem, le bandeau noir en hauteur ; aucune affiche de film, des formes floues seulement
L'œuvre à paillettes dorées en étage n'est pas reproduite. La façade au-dessus, hors les bandeaux, est celle du jeu."""
import random
from PIL import ImageFilter
from devantures_outils import Panneau, aplat, drapeau, uni
from enseignes_rue import ecrire, large

LIEU = 'capucines'

PIERRE, BANDEAU, BRUN, ROUGE, BLANC = (214, 203, 180), (222, 209, 180), (82, 68, 56), (196, 72, 42), (246, 242, 232)
NOIR, SOMBRE, VOILE, VOILE2, AUVENT, CADRE, GRIS = (30, 28, 30), (22, 22, 26), (224, 222, 214), (186, 184, 178), (232, 230, 222), (164, 168, 172), (70, 70, 74)



def mot(p, texte, x, z, h, c, e=0.2, esp=0.24, l=None):
    """`texte` en bâton, centré en `x`, pied en `z`, capitales de `h` ; serré à `l` mètres s'il déborde."""
    w = large(texte, esp, e) * h
    if l and w > l: h *= l / w; w = l
    ecrire(p.d, *p.P(x - w / 2, z), h * p.k, texte, c, e, esp, 'baton')


def images():
    r = {'italiens032-' + n: uni(c) for n, c in (('pierre', PIERRE), ('noir', NOIR), ('sombre', SOMBRE), ('voile', VOILE), ('voile2', VOILE2),
                                                  ('auvent', AUVENT), ('cadre', CADRE), ('gris', GRIS), ('brun', BRUN), ('cordon', (40, 110, 196)))}
    # l'enseigne verticale : cinq lettres empilées sur rouge, liseré blanc
    p = Panneau(0.85, 3.8, 40, ROUGE); p.d.rectangle([*p.P(0.04, 3.76), *p.P(0.81, 0.04)], outline=BLANC, width=round(0.035 * p.k))
    for i, q in enumerate('HOTEL'): mot(p, q, 0.425, 3.06 - i * 0.73, 0.56, BLANC, 0.27)
    r['italiens032-vertical'] = p.fini()
    p = Panneau(1.15, 0.38, 40, BLANC); p.d.rectangle([*p.P(0.02, 0.36), *p.P(1.13, 0.02)], outline=NOIR, width=round(0.03 * p.k))
    mot(p, 'LONDON', 0.575, 0.09, 0.2, NOIR, 0.2, l=1.0)
    r['italiens032-london'] = p.fini()
    # le nom sur la pierre du premier étage
    p = Panneau(5.6, 0.72, 40, BANDEAU); p.rect(0, 0, 5.6, 0.06, (120, 108, 92))
    mot(p, 'HOTEL LONDON', 2.8, 0.17, 0.44, BRUN, 0.18, 0.3, l=5.3)
    r['italiens032-pierre-nom'] = p.fini()
    p = Panneau(1.7, 0.4, 40, NOIR); mot(p, 'HOTEL', 0.85, 0.08, 0.25, BLANC, 0.18, 0.4, l=1.5)
    r['italiens032-marquise'] = p.fini()
    # le bandeau noir du cinéma : un emblème inventé (cadre blanc à disque) et le nom
    p = Panneau(4.6, 0.92, 40, (36, 38, 42)); k = p.k
    p.d.rounded_rectangle([*p.P(0.14, 0.72), *p.P(0.66, 0.2)], radius=round(0.12 * k), outline=BLANC, width=round(0.06 * k)); p.d.ellipse([*p.P(0.29, 0.57), *p.P(0.51, 0.35)], fill=BLANC)
    mot(p, 'UGS OPERA', 2.66, 0.23, 0.48, BLANC, 0.19, 0.22, l=3.6)
    r['italiens032-ciname'] = p.fini()
    # le grand panneau pâle : des halos gris, rien à lire
    a = random.Random(32)
    p = Panneau(4.4, 2.2, 6, (192, 194, 196))
    for _ in range(14):
        x, z, d = a.uniform(0, 4.2), a.uniform(0, 2.0), a.uniform(0.3, 1.1); g = a.randint(166, 214); p.d.ellipse([*p.P(x, z + d * 0.7), *p.P(x + d, z)], fill=(g, g, g + 4))
    p.im = p.im.filter(ImageFilter.GaussianBlur(0.09 * p.k)); r['italiens032-ecran'] = p.fini()

    # les cases : `fond` puis, dans chaque case, des taches rondes et floues
    def cases(nom, l, h, nx, nz, fond, case, taches, bord):
        p = Panneau(l, h, 11, fond); w, t = l / nx, h / nz
        for i in range(nx):
            for j in range(nz):
                x, z = i * w, j * t; p.rect(x + 0.07, z + 0.07, x + w - 0.07, z + t - 0.07, case)
                for _ in range(4):
                    u, v, d = a.uniform(0.1, w - 0.36), a.uniform(0.1, t - 0.34), a.uniform(0.14, 0.28)
                    p.d.ellipse([*p.P(x + u, z + v + d), *p.P(x + u + d, z + v)], fill=a.choice(taches))
                p.rect(x + 0.12, z + 0.1, x + w - 0.12, z + 0.16, bord)
        p.im = p.im.filter(ImageFilter.GaussianBlur(0.012 * p.k)); r[nom] = p.fini()

    cases('italiens032-cases', 3.6, 2.35, 5, 4, (206, 204, 196), (240, 226, 158), ((250, 240, 190), (212, 190, 120), (250, 250, 240), (170, 160, 130)), (90, 90, 90))
    cases('italiens032-noires', 3.4, 2.35, 4, 4, (26, 26, 28), (58, 62, 66), ((168, 160, 70), (90, 130, 90), (180, 80, 60), (216, 216, 210), (60, 90, 130)), (220, 220, 214))
    p = Panneau(0.85, 2.7, 10, (34, 34, 38))
    for i, c in enumerate(((236, 110, 160), (80, 196, 208), (236, 110, 160), (80, 196, 208))):
        z = 0.12 + (3 - i) * 0.63; p.d.rounded_rectangle([*p.P(0.08, z + 0.56), *p.P(0.77, z)], radius=round(0.1 * p.k), fill=c)
        p.d.ellipse([*p.P(0.2 + 0.1 * (i % 2), z + 0.45), *p.P(0.55 + 0.1 * (i % 2), z + 0.1)], fill=(34, 60, 90) if i % 2 == 0 else (240, 232, 214))
    p.im = p.im.filter(ImageFilter.GaussianBlur(0.02 * p.k)); r['italiens032-totem'] = p.fini()
    # les plantes : des feuilles rondes sur la pierre, en trois verts, et leurs bacs
    p = Panneau(1.6, 2.6, 10, PIERRE)
    for x0 in (0.4, 1.2):
        for _ in range(110):
            z = a.uniform(0.55, 2.4); ray = 0.34 * (1 - abs(z - 1.4) / 1.9); x, d = x0 + a.uniform(-ray, ray), a.uniform(0.09, 0.2)
            p.d.ellipse([*p.P(x - d / 2, z + d / 2), *p.P(x + d / 2, z - d / 2)], fill=a.choice(((52, 92, 46), (86, 128, 60), (128, 160, 82))))
        p.rect(x0 - 0.22, 0.0, x0 + 0.22, 0.55, (52, 46, 44))
    r['italiens032-plantes'] = p.fini()
    return r


def a_(F, s0, s1, z0, z1, d, nom):
    aplat(F, s0, s1, z0, z1, d, 'italiens032-' + nom)


def marquise(F, s0, s1, z, saillie, pente, teinte, ep=0.3, front=None):
    """Auvent profond : dessus incliné, bandeau de front, joues ; `front` : la plaque posée sur le bandeau (sinon la teinte)."""
    u0, u1, v0, v1 = F.R.uv('italiens032-' + teinte, 0.25, 0.75, 0.25, 0.75); zm = z + ep + pente
    F.E._verser(F.E.rasant, [F.q(s0, saillie, z + ep), F.q(s1, saillie, z + ep), F.q(s1, 0.05, zm), F.q(s0, 0.05, zm)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    a_(F, s0, s1, z, z + ep, saillie, teinte)
    if front: m = (s0 + s1) / 2; F.mur(m - 0.85, m + 0.85, z - 0.04, z + 0.36, saillie + 0.01, 'italiens032-' + front)
    for s, g in ((s0, -1), (s1, 1)):
        F.E.rel([F.q(s, 0.05, z), F.q(s, saillie, z), F.q(s, saillie, z + ep), F.q(s, 0.05, zm)], (F.t[0] * g, F.t[1] * g, 0), NOIR, 1.0)


def hotel(F, s0, s1, H):
    """Marquise noire « HOTEL » sur l'entrée sombre, voilage, plantes ; nom sur la pierre au premier, grande enseigne verticale rouge à droite."""
    L = s1 - s0
    a_(F, s0, s1, 0.0, H, 0.02, 'pierre')
    # l'entrée : porte sombre et ses montants
    a_(F, s0 + 0.5, s0 + 3.0, 0.0, 2.85, 0.03, 'noir')
    F.verre(s0 + 0.65, s0 + 2.85, 0.1, 2.7, 0.05, False)
    for s in (s0 + 0.6, s0 + 1.75, s0 + 2.9): a_(F, s - 0.05, s + 0.05, 0.0, 2.75, 0.07, 'brun')
    for s, l, n in ((s0 + 3.0, 0.45, 'voile'), (s0 + 3.45, 0.2, 'voile2'), (s0 + 3.65, 0.4, 'voile')):
        a_(F, s, s + l, 0.25, 2.85, 0.06, n)
    F.mur(s1 - 1.75, s1 - 0.15, 0.0, 2.6, 0.08, 'italiens032-plantes')
    marquise(F, s0 + 0.3, s0 + 3.7, 2.92, 1.15, 0.28, 'noir', front='marquise')
    # le nom sur la pierre, sous une corniche
    m = s0 + L * 0.5
    F.bloc(m - 2.95, m + 2.95, 0.02, 0.4, 5.45, 5.58, PIERRE, 'fhb')
    F.mur(m - 2.8, m + 2.8, 4.72, 5.44, 0.36, 'italiens032-pierre-nom')
    F.bloc(m - 2.95, m + 2.95, 0.02, 0.4, 4.6, 4.72, BRUN, 'fhb')
    # la verticale et son cartouche
    drapeau(F, s1 - 0.5, 6.15, 'italiens032-vertical', 0.85, 3.8, ROUGE, 0.45)
    drapeau(F, s1 - 0.5, 5.68, 'italiens032-london', 1.15, 0.38, BLANC, 0.45)


def cinema(F, s0, s1, H):
    """Deux murs de cases et un totem sous un auvent blanc, l'entrée noire à droite ; au-dessus un grand panneau pâle et le bandeau noir du nom."""
    L = s1 - s0
    X = lambda f: s0 + f * L
    a_(F, s0, s1, 0.0, H, 0.02, 'pierre')
    a_(F, X(0.02), X(0.68), 0.35, 3.05, 0.04, 'cadre')
    F.mur(X(0.035), X(0.32), 0.55, 2.95, 0.06, 'italiens032-cases')
    F.mur(X(0.34), X(0.405), 0.1, 2.95, 0.12, 'italiens032-totem')
    F.mur(X(0.42), X(0.665), 0.55, 2.95, 0.06, 'italiens032-noires')
    marquise(F, X(0.02), X(0.68), 3.0, 0.7, 0.16, 'auvent', ep=0.42)
    # l'entrée : noire, des montants gris, l'auvent noir et un cordon devant
    a_(F, X(0.69), s1, 0.0, 3.0, 0.03, 'sombre')
    F.verre(X(0.71), s1 - 0.15, 0.1, 2.75, 0.05, False)
    for f in (0.695, 0.8, 0.9, 0.99): a_(F, X(f) - 0.04, X(f) + 0.04, 0.0, 2.85, 0.07, 'gris')
    # le cordon bleu devant l'entrée, sur deux potelets clairs
    a_(F, X(0.72), X(0.96), 0.95, 1.07, 0.42, 'cordon')
    for f in (0.72, 0.84, 0.96): a_(F, X(f) - 0.04, X(f) + 0.04, 0.0, 1.14, 0.43, 'voile2')
    marquise(F, X(0.69), s1 - 0.05, 2.9, 0.95, 0.2, 'noir', ep=0.38)
    # au premier étage : le panneau pâle, puis le bandeau noir qui avance, avec le nom
    c = X(0.72)
    a_(F, c - 2.45, c + 2.45, 3.95, 6.32, 0.3, 'noir')
    F.mur(c - 2.2, c + 2.2, 4.05, 6.25, 0.32, 'italiens032-ecran')
    F.bloc(c - 2.5, c + 2.5, 0.02, 0.62, 6.32, 7.34, (40, 42, 46), 'fhbgd')
    F.mur(c - 2.3, c + 2.3, 6.37, 7.29, 0.63, 'italiens032-ciname')


FACADES = {'ita32-hotel': hotel, 'ita32-cinema': cinema}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'ita32-hotel': ((0.0, 2.9, -0.03, (84, 76, 66)), (2.9, 3.3, 0.05, NOIR), (3.3, None, 0.02, PIERRE)),
        'ita32-cinema': ((0.0, 3.0, -0.03, (104, 100, 88)), (3.0, 3.5, 0.05, AUVENT), (3.5, None, 0.02, (70, 70, 74)))}
