"""25, boulevard des Italiens (lieu `capucines`, T896). `qui_est_la.py` (29 déc. 2026) : « La Brigade » (restaurant), OpenStreetMap du 2026-08-30, rien contre lui ;
l'enseigne a plusieurs adresses : nom proche (`commerces.md`, « La Brigande »). Le nom lu sur la photo et le voisin du 27 situent le numéro.
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement (15 à 18 m). L'échafaudage, provisoire, n'est pas dessiné (ni ses gaines rouges).
Mètres depuis le bord gauche vu de la rue et depuis le trottoir.

Maison à viande (`ita25-restaurant`)
  police : capitales bâton très grasses et étroites, crème, sans contour ni panneau, sur trois textes en ligne : à gauche « MAISON A VIANDE », au milieu le nom, plus haut de
           lettre, à droite « BOISSONS FESTIVES »
  couleurs : store et retombant bordeaux très sombre, montants rouge sombre, fond presque noir, ampoules chaudes blanc orangé et rosé, feuillage vert sombre
  forme en gros : store profond et incliné sur toute la largeur, son retombant porte les textes ; dessous, devanture ouverte en terrasse, montants rouges, entrée au milieu
  enseigne sur la rue : aucune
  signes distinctifs : les trois textes sur le retombant, les guirlandes d'ampoules rondes sous le store
Vitrines : fonds sombres sans salle (ni tables, ni chaises, ni affiche : rien de l'intérieur ni de la publicité)."""
import random


from PIL import Image, ImageDraw, ImageFilter

from devantures_outils import Panneau, aplat, uni
from enseignes_rue import ecrire, large

LIEU = 'capucines'

NOM, GAUCHE, DROITE = 'LA BRIGANDE', 'MAISON A VIANDE', 'BOISSONS FESTIVES'
TOILE, BANDE, ROUGE, FOND, LAITON = (102, 30, 6), (84, 22, 4), (128, 34, 10), (34, 17, 2), (188, 150, 84)   # peu de bleu : la feuille en ajoute
LETTRE = (255, 238, 196)
ZB, ZL, D1 = 3.12, 2.54, 1.3   # store : au bord, bas du retombant, saillie ; au mur, il monte jusqu'à l'entablement


def texte(mot, l, h, haut, e):
    """Un texte du retombant : peint sur la teinte même du tissu, sans panneau ; capitales de `haut`, serrées à la largeur `l - 0,06`."""
    p = Panneau(l, h, 80, BANDE); esp = 0.2; w = large(mot, esp, e) * haut
    im = Image.new('L', (round((w + 0.1) * p.k), round((haut + 0.1) * p.k)), 0)
    ecrire(ImageDraw.Draw(im), 0.05 * p.k, (haut + 0.05) * p.k, haut * p.k, mot, 255, e, esp, 'baton')
    im = im.resize((round((l - 0.06) * p.k), im.height), Image.LANCZOS)
    p.im.paste(LETTRE, ((p.im.width - im.width) // 2, (p.im.height - im.height) // 2), im)
    return p.fini()


def ampoule(teinte):
    """Une ampoule ronde et son halo, sur le fond même de la vitrine : la plaque ne se voit pas."""
    p = Panneau(0.2, 0.2, 100, FOND); k = p.k
    halo = Image.new('L', p.im.size, 0); ImageDraw.Draw(halo).ellipse([0.05 * k, 0.05 * k, 0.15 * k, 0.15 * k], fill=210)
    p.im.paste(tuple(v * 3 // 4 for v in teinte), (0, 0), halo.filter(ImageFilter.GaussianBlur(0.022 * k))); p.d = ImageDraw.Draw(p.im)
    p.d.ellipse([0.055 * k, 0.055 * k, 0.145 * k, 0.145 * k], fill=teinte); p.d.ellipse([0.078 * k, 0.078 * k, 0.122 * k, 0.122 * k], fill=(255, 244, 218))
    return p.fini()


def feuilles():
    """Une touffe de feuillage sombre, au contour irrégulier."""
    p = Panneau(0.8, 0.3, 30, FOND); k = p.k; r = random.Random(5)
    for _ in range(26):
        x, z = r.uniform(0.16, 0.64), r.uniform(0.09, 0.21); a, b = r.uniform(0.05, 0.14), r.uniform(0.03, 0.08)
        p.d.ellipse([(x - a) * k, (z - b) * k, (x + a) * k, (z + b) * k], fill=r.choice([(30, 40, 12), (44, 54, 16), (24, 30, 8), (56, 62, 20)]))
    return p.fini()


# les trois textes : (mot, centre en part de la largeur, l, h, capitales, graisse, nom d'image)
TEXTES = ((GAUCHE, 0.175, 2.2, 0.3, 0.24, 0.23, 'gauche'), (NOM, 0.525, 2.7, 0.43, 0.36, 0.25, 'nom'), (DROITE, 0.845, 2.0, 0.28, 0.22, 0.23, 'droite'))
BAIES = ((0.034, 0.335, 11, 9), (0.365, 0.625, 29, 6), (0.655, 0.966, 47, 10))   # début, fin, graine, ampoules


def images():
    r = {'italiens025-' + n: uni(c) for n, c in (('toile', TOILE), ('bande', BANDE), ('rouge', ROUGE), ('fond', FOND), ('laiton', LAITON))}
    for mot, _, l, h, haut, e, nom in TEXTES:
        r['italiens025-' + nom] = texte(mot, l, h, haut, e)
    r['italiens025-orange'], r['italiens025-rose'], r['italiens025-feuilles'] = ampoule((255, 172, 70)), ampoule((255, 134, 92)), feuilles()
    return r


def a(F, s0, s1, z0, z1, d, nom):
    aplat(F, s0, s1, z0, z1, d, 'italiens025-' + nom)


def brigade(F, s0, s1, H):
    """Store profond bordeaux à trois textes crème ; dessous, devanture ouverte à montants rouges, entrée au milieu, guirlandes d'ampoules."""
    L = s1 - s0; X = lambda f: s0 + f * L; zm = H - 0.02
    a(F, s0, s1, 0.0, zm, -0.12, 'fond')
    # les guirlandes : ampoules et touffes à des places et des tailles qui changent d'une baie à l'autre
    for f, g, graine, n in BAIES:
        r = random.Random(graine); l = X(g) - X(f)
        for i in range(n // 2):
            x = X(f) + l * (i + r.uniform(0.3, 0.7)) / (n // 2); w = r.uniform(0.55, 0.95); z = r.uniform(2.22, 2.34)
            F.mur(x - w / 2, x + w / 2, z, z + w * 0.34, -0.105 + 0.002 * i, 'italiens025-feuilles')
        for i in range(n):
            x = X(f) + l * (i + r.uniform(0.28, 0.72)) / n; t = r.uniform(0.22, 0.34); z = 2.02 + r.uniform(-0.24, 0.17) - 0.12 * (1 - abs(2 * (x - X(f)) / l - 1))
            F.mur(x - t / 2, x + t / 2, z - t / 2, z + t / 2, -0.09, 'italiens025-' + r.choice(('orange', 'orange', 'rose')))
    for f, g in ((0.034, 0.335), (0.655, 0.966)):   # les côtés : soubassement rouge et glace
        a(F, X(f), X(g), 0.0, 0.46, 0.05, 'rouge')
        F.verre(X(f), X(g), 0.46, ZL, 0.0, False)
    # montants rouge sombre : les deux bords, puis les deux de l'entrée
    for u, v in ((0.0, 0.034), (0.335, 0.365), (0.625, 0.655), (0.966, 1.0)):
        a(F, X(u), X(v), 0.0, ZL + 0.06, 0.1, 'rouge')
    for u in (0.135, 0.235, 0.755, 0.86):   # meneaux fins des côtés
        a(F, X(u) - 0.035, X(u) + 0.035, 0.46, ZL, 0.06, 'rouge')
    # l'entrée, au milieu : imposte, deux vantaux, poignées de laiton, seuil
    a(F, X(0.365), X(0.625), 2.14, 2.24, 0.06, 'rouge')
    for u in (0.385, 0.495, 0.605):
        a(F, X(u) - 0.045, X(u) + 0.045, 0.0, 2.14, 0.02, 'rouge')
    a(F, X(0.385), X(0.605), 0.0, 0.3, 0.015, 'rouge')
    for u in (0.473, 0.517):
        a(F, X(u) - 0.025, X(u) + 0.025, 0.95, 1.3, 0.05, 'laiton')
    # le store : toile inclinée, joues, retombant ; les textes à même le retombant
    b0, b1 = s0 + 0.02, s1 - 0.02
    u0, u1, v0, v1 = F.R.uv('italiens025-toile', 0.25, 0.75, 0.25, 0.75)
    F.E._verser(F.E.rasant, [F.q(b0, D1, ZB), F.q(b1, D1, ZB), F.q(b1, 0.1, zm), F.q(b0, 0.1, zm)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    a(F, b0, b1, ZL, ZB, D1, 'bande')
    for s, g in ((b0, -1), (b1, 1)):
        F.E.rel([F.q(s, 0.1, zm), F.q(s, D1, ZB), F.q(s, D1, ZL), F.q(s, 0.1, ZL + 0.3)], (F.t[0] * g, F.t[1] * g, 0), TOILE, 1.2)
    zc = (ZL + ZB) / 2
    for _, f, l, h, _, _, nom in TEXTES:
        F.mur(X(f) - l / 2 + 1e-5, X(f) + l / 2 - 1e-5, zc - h / 2, zc + h / 2, D1 + 0.012, 'italiens025-' + nom)


FACADES = {'ita25-restaurant': brigade}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'ita25-restaurant': ((0.0, ZL, -0.05, FOND), (ZL, ZB, 0.08, BANDE), (ZB, None, 0.05, TOILE))}
