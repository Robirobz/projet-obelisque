"""Commerces et théâtres de la rue des Mathurins (T588, docs/details-mathurins.md). Les commerces sont des lignes de `BOUTIQUES` comme ailleurs
(`boutiques.py`), sous des noms inventés ; les deux théâtres de la rive nord ont leur dessin : au no 36 un avant-corps clair de trois niveaux à
grandes baies sous une marquise plate et une lame lumineuse, au no 38 un portail à colonnes et fronton, des cadres d'affiches inventées de
part et d'autre. La fiche dit où (`style.commerces`) et nomme ce fichier (`style.boutiques`). Rien de plus à dessiner : mêmes feuilles et
mêmes matières que les autres rues ; le relief va dans le mobilier du lieu."""
import numpy as np

import boutiques as BO
import enseignes_rue as ER
import pieces_luxe  # noqa: F401  (l'orfèvre : ses pièces et son fond entrent dans `pieces_vitrine`)
import pieces_vitrine as PV
from boutiques import ARDOISE, BLANC, NOIR, PIERRE, B
from enseignes_rue import E
from silhouettes import teinte

MARBRE, LAITON, CREME, NUIT, ZINC, LAMPE = (44, 42, 46), (176, 138, 76), (232, 224, 204), (26, 24, 28), (120, 128, 132), (255, 232, 176)
ROUGE, VITRE, FER, CLAIR = (176, 30, 34), (64, 82, 104), (58, 50, 44), (224, 214, 192)
AVANCE, CORPS, ETAGES = 2.0, 0.5, 6.5                                            # marquise du no 36, saillie et hauteur de son avant-corps
CONSOLES = ((-1, 9.0), (-1, 51.0), (-1, 94.0), (-1, 137.0), (-1, 174.0), (1, 33.2), (1, 76.0), (1, 114.0), (1, 153.0), (1, 196.0))      # lanternes en console du relevé de la Ville : (rive, mètres le long de l'axe)
Z_CONSOLE = 6.9


def f_affiches(t):
    """Trois affiches inventées, côte à côte : une nuit à la lune, un masque, une chaise au soleil ; des barres pour titres, aucun texte."""
    t.rect(0, 0, 3.5, 2.3, (236, 228, 208))
    x = 0.0; t.rect(x + 0.04, 0.04, x + 1.126, 2.26, (26, 40, 92)); t.ell(x + 0.78, 1.72, 0.22, 0.22, (250, 226, 130)); t.poly([(x + 0.3, 0.62), (x + 0.86, 0.62), (x + 0.58, 1.5)], (236, 236, 228))
    t.ell(x + 0.58, 1.52, 0.13, 0.13, (236, 236, 228)); t.rect(x + 0.16, 0.36, x + 1.0, 0.5, (250, 226, 130)); t.rect(x + 0.3, 0.18, x + 0.86, 0.26, (200, 206, 230))
    x = 1.167; t.rect(x + 0.04, 0.04, x + 1.126, 2.26, (176, 30, 36)); t.ell(x + 0.58, 1.38, 0.4, 0.3, (22, 20, 22)); t.ell(x + 0.42, 1.42, 0.1, 0.07, (176, 30, 36)); t.ell(x + 0.74, 1.42, 0.1, 0.07, (176, 30, 36))
    t.rect(x + 0.14, 1.92, x + 1.02, 2.1, (250, 238, 210)); t.rect(x + 0.24, 0.3, x + 0.92, 0.42, (250, 238, 210)); t.rect(x + 0.36, 0.16, x + 0.8, 0.22, (240, 190, 150))
    x = 2.333; t.rect(x + 0.04, 0.04, x + 1.126, 2.26, (240, 230, 204)); t.ell(x + 0.74, 1.66, 0.3, 0.3, (236, 130, 44)); t.rect(x + 0.3, 0.7, x + 0.38, 1.6, (34, 92, 70)); t.rect(x + 0.3, 1.0, x + 0.72, 1.08, (34, 92, 70))
    t.rect(x + 0.64, 0.7, x + 0.72, 1.08, (34, 92, 70)); t.rect(x + 0.14, 0.34, x + 1.02, 0.5, (34, 92, 70)); t.rect(x + 0.3, 0.18, x + 0.86, 0.25, (120, 110, 96))


PV.FONDS.update({'f-affiches': ((236, 228, 208), (236, 228, 208), f_affiches)})
ER.RUE.update({
    # rive sud, de la rue Tronchet vers la rue Pasquier
    'mt-provence': E('FRANK PROVENCE', (22, 22, 24), BLANC, 'baton', 0.17, 0.3, part=0.6), 'mt-piada': E('Piada Nostra', (232, 222, 196), (30, 62, 46), 'plume', 0.18, 0.18, part=0.68),
    'mt-kochi': E('KOCHI', (26, 24, 24), (240, 228, 200), 'baton', 0.2, 0.44, part=0.62), 'mt-coulisses': E('Café des Coulisses', (150, 34, 34), (246, 206, 116), 'plume', 0.17, 0.16),
    'mt-nusa': E('NUSA', (222, 112, 36), BLANC, 'baton', 0.24, 0.3), 'mt-bol': E('BOL & BAGUETTES', (50, 55, 58), BLANC, 'baton', 0.18, 0.2, part=0.6),
    'mt-greville': E('Le Gréville', (112, 30, 40), (240, 200, 110), 'plume', 0.18, 0.18, part=0.68), 'mt-ophelie': E('HÔTEL OPHÉLIE', ER.PIERRE, (120, 92, 48), 'plume', 0.18, 0.3, part=0.62),
    'mt-tavan': E('VENTES TAVAN', (24, 23, 25), BLANC, 'plume', 0.16, 0.4, part=0.6), 'mt-ecrins': E("ÉCRINS D'ARGENT", (28, 36, 70), (214, 218, 224), 'plume', 0.17, 0.3, part=0.6),
    'mt-wicket': E('THE WICKET', (28, 66, 46), (232, 196, 104), 'plume', 0.19, 0.3), 'mt-trinitaires': E('HÔTEL DES TRINITAIRES', (214, 214, 208), (52, 52, 58), 'baton', 0.16, 0.26, part=0.6),
    'mt-sandwichs': E('SANDWICHS', (190, 36, 36), BLANC, 'baton', 0.22, 0.24),
    # rive nord
    'mt-allure': E('ALLURE COURSE', (22, 22, 24), BLANC, 'baton', 0.22, 0.2, 0.14, emb=ER.comete, ce=(250, 212, 40)), 'mt-masque': E('ATELIER MASQUE', (236, 232, 224), NOIR, 'baton', 0.17, 0.3, part=0.6),
    'mt-banque': E('BANQUE', (28, 40, 74), (228, 224, 210), 'plume', 0.18, 0.5, part=0.62), 'mt-pharmacie': E('PHARMACIE', (238, 242, 238), (20, 132, 78), 'baton', 0.2, 0.3),
    'mt-canberra': E('HÔTEL CANBERRA OPÉRA', (30, 38, 70), BLANC, 'baton', 0.16, 0.24, part=0.6),
    # rue de l'Arcade
    'mt-encrier': E("L'Encrier", (36, 96, 104), (240, 230, 204), 'main', 0.18, 0.14, 0.16, part=0.68), 'mt-nouilles': E('NOUILLES & PERLES', (24, 22, 24), (244, 130, 170), 'baton', 0.18, 0.2, part=0.6),
    # les théâtres : le monument garde son nom, l'autre n'a que son métier
    'th-mathurins': E('THÉÂTRE DES MATHURINS', NUIT, (244, 62, 50), 'baton', 0.2, 0.3, part=0.66), 'th-lame': E('MATHURINS', NUIT, (244, 62, 50), 'baton', 0.24, 0.34, part=0.7),
    'th-michel': E('THÉÂTRE', CLAIR, ROUGE, 'plume', 0.2, 0.6, part=0.7)})
BO.BOUTIQUES.update({
    'mt-provence': B('coiffure', 'E', NOIR, 'mt-provence', dr='dr-fauteuil', bas=0.3), 'mt-piada': B('tables', 'E', (30, 62, 46), 'mt-piada', store=(232, 222, 196), cadre=(206, 170, 92)),
    'mt-kochi': B('tables', 'E', (92, 62, 40), 'mt-kochi', 1, store=(26, 24, 24), porte=0.2), 'mt-coulisses': B('cafe', 'E', (104, 30, 30), 'mt-coulisses', store=(150, 34, 34), cadre=(206, 170, 92)),
    'mt-nusa': B('grill', 'T', (222, 112, 36), 'mt-nusa', 1, porte=0.85, pieces=('table2',)), 'mt-bol': B('tables', 'T', ARDOISE, 'mt-bol', 2, porte=0.15),
    'mt-greville': B('cafe', 'E', NOIR, 'mt-greville', 1, store=(112, 30, 40), cadre=(206, 170, 92), porte=0.8), 'mt-ophelie': B('hotel', 'E', PIERRE, 'mt-ophelie', pierre=True, cadre=(150, 116, 62), dr='dr-lune', bas=0.3),
    'mt-tavan': B('meubles', 'P', NOIR, 'mt-tavan', bas=0.3, fond='f-blanc', cadre=(64, 64, 66), porte=0.5), 'mt-ecrins': B('orfevre', 'E', (28, 36, 70), 'mt-ecrins', cadre=(190, 194, 200), bas=0.6, porte=0.85),
    'mt-wicket': B('cafe', 'E', (28, 66, 46), 'mt-wicket', 2, cadre=(206, 170, 92), dr='dr-tasse', bas=0.9), 'mt-trinitaires': B('hotel', 'E', (198, 198, 192), 'mt-trinitaires', 1, pierre=True, cadre=(70, 70, 74), bas=0.3),
    'mt-sandwichs': B('pain', 'T', (190, 36, 36), 'mt-sandwichs', 1, porte=0.2), 'mt-allure': B('sport', 'E', NOIR, 'mt-allure', bas=0.25, pieces=('sport1', 'souliers1', 'sport2', 'souliers2')),
    'mt-masque': B('coiffure', 'T', (232, 228, 218), 'mt-masque', 1, cadre=NOIR, bas=0.3, porte=0.2), 'mt-banque': B('banque', 'E', PIERRE, 'mt-banque', pierre=True, cadre=(28, 40, 74), bas=0.9, fond='f-rideau', pieces=()),
    'mt-pharmacie': B('savon', 'T', (236, 238, 234), 'mt-pharmacie', dr='dr-croix', cadre=(24, 140, 84), fond='f-flacons', porte=0.8), 'mt-canberra': B('hotel', 'E', (30, 38, 70), 'mt-canberra', 2, cadre=(206, 170, 92), bas=0.3),
    'mt-encrier': B('bazar', 'T', (36, 96, 104), 'mt-encrier', cadre=(232, 222, 196), pieces=('papiers', 'piles1')), 'mt-nouilles': B('tables', 'T', NOIR, 'mt-nouilles', 3, cadre=(236, 120, 160)),
    'th-mathurins': B('hotel', 'P', MARBRE), 'th-michel': B('hotel', 'P', (92, 26, 30), rang0=1)})
THEATRES = ('th-mathurins', 'th-michel')
GRANDES = {'th-mathurins': 40, 'th-lame': 44, 'th-michel': 44}                   # texels de haut : ces noms se lisent de loin


class Boutiques(BO.Boutiques):
    """Les commerces de la rue et ses deux théâtres, sur la feuille des boutiques."""
    def __init__(self, V, O, liste, passage=False, arcades=(), plus=None):
        super().__init__(V, O, liste, passage, arcades, {**(plus or {}), 'f-affiches': PV.pieces()['f-affiches'], **{'ens-' + n: (np.asarray(ER.peindre(n, h)), 1, 1, None) for n, h in GRANDES.items()}})

    def poser(self, g, vides, pierre):
        super().poser(g, [q for q in vides if q[3] not in THEATRES], pierre); x0, y0, x1, y1, nx, ny = g
        for s0, s1, h, cle in vides:
            if cle in THEATRES: F = BO.Devanture(self.E[1 if nx * BO.VERS_SOLEIL[0] + ny * BO.VERS_SOLEIL[1] > 0.3 else -1], (x0, y0), (x1, y1), self); (self.mathurins if cle == 'th-mathurins' else self.michel)(F, s0, s1, h, pierre)
        F = BO.Devanture(self.E[-1], (x0, y0), (x1, y1), self); t = (y1 - y0) / F.L
        for cote, y in CONSOLES:
            s = (y - y0) / t if abs(t) > 0.9 else -1.0
            if cote * nx < -0.9 and 0.4 < s < F.L - 0.4: self.console(F, s)

    @staticmethod
    def affiche(F, a, b, z0, z1, d, k, cadre):
        """Un cadre d'affiche éclairé par sa rampe ; `k` : laquelle des trois."""
        F.pan(a, b, z0, z1, d, cadre); F.mur(a + 0.07, b - 0.07, z0 + 0.07, z1 - 0.07, d + 0.015, 'f-affiches', (k / 3 + 0.012, (k + 1) / 3 - 0.012), (0.02, 0.98))
        F.bloc(a, b, d, d + 0.16, z1 + 0.05, z1 + 0.11, cadre, 'fgdh'); F.plat(a, b, d, d + 0.16, z1 + 0.05, LAMPE, False, 4.0, lampe=True)

    @staticmethod
    def console(F, s):
        """Lanterne de façade : la rue n'a pas de mâts. Platine au mur, bras, lanterne à quatre glaces sous son chapeau."""
        z = Z_CONSOLE; F.bloc(s - 0.07, s + 0.07, 0.0, 0.05, z - 0.5, z + 0.12, FER, 'fgdhb'); F.bloc(s - 0.025, s + 0.025, 0.05, 1.0, z, z + 0.05, FER, 'gdhb'); F.bloc(s - 0.02, s + 0.02, 0.05, 0.5, z - 0.42, z - 0.38, FER, 'gdhb')
        F.bloc(s - 0.17, s + 0.17, 0.72, 1.06, z - 0.5, z - 0.08, LAMPE, 'fgdb', 2.6, lampe=True); F.pan(s - 0.17, s + 0.17, z - 0.5, z - 0.08, 0.72, LAMPE, 2.6, lampe=True); F.bloc(s - 0.21, s + 0.21, 0.68, 1.1, z - 0.08, z - 0.02, FER, 'fgdhb')
        for a, d in ((-0.17, 0.72), (0.17, 0.72), (-0.17, 1.06), (0.17, 1.06)): F.bloc(s + a - 0.015, s + a + 0.015, d - 0.015, d + 0.015, z - 0.52, z - 0.06, FER, 'fgd')

    def mathurins(self, F, s0, s1, H, pierre):
        """No 36 : pierre sombre polie au rez-de-chaussée, trois portes de laiton entre quatre affiches, marquise plate au nom rouge ; au-dessus, l'avant-corps
        clair plaqué sur trois niveaux, trois hautes baies à petits fers entre des piles cannelées, et une lame lumineuse en drapeau."""
        m = (s0 + s1) / 2; fond, sol, mur, _ = BO.garnir(BO.BOUTIQUES['th-mathurins']); zp, pile, cad = 2.85, 0.35, 1.5; a0, a1 = s0 + pile + cad, s1 - pile - cad; w = (a1 - a0) / 3
        for a, b in ((s0, a0), (a1, s1)): F.pan(a, b, 0.0, H, 0.04, MARBRE); F.pan(a, b, 0.0, 0.5, 0.07, teinte(MARBRE, 0.7)); F.plat(a, b, 0.04, 0.07, 0.5, teinte(MARBRE, 1.5))
        F.pan(a0, a1, zp, H, 0.04, MARBRE); F.pan(a0, a1, zp, zp + 0.07, 0.06, LAITON)
        for k in range(4): x = a0 + w * k; F.pan(max(a0, x - 0.13), min(a1, x + 0.13), 0.0, zp, 0.04, MARBRE)
        for k in range(3): x, y = a0 + w * k + 0.13, a0 + w * (k + 1) - 0.13; F.porte(x, y, zp, LAITON, fond, sol, mur); F.pan((x + y) / 2 - 0.035, (x + y) / 2 + 0.035, 0.05, min(2.3, zp - 0.25), -0.24, LAITON)
        for k, a in enumerate((s0 + pile, a1 + 0.0)): self.affiche(F, a + 0.14, a + cad - 0.14, 0.8, 2.7, 0.07, (k * 2) % 3, LAITON)
        for x, g in ((s0, -1), (s1, 1)): F.joue(x, -0.03, 0.04, 0.0, H, MARBRE, g)
        # la marquise : dessous lumineux, rive sombre au nom rouge
        c0, c1, z, ep = s0 + 0.2, s1 - 0.2, 3.22, 0.52; F.plat(c0, c1, 0.0, AVANCE, z + ep, ZINC); F.plat(c0, c1, 0.0, AVANCE, z, (250, 240, 214), False, 1.5, lampe=True)
        for x, g in ((c0, -1), (c1, 1)): F.joue(x, 0.0, AVANCE, z, z + ep, NUIT, g)
        l = min(ER.prop('th-mathurins') * (ep - 0.04), c1 - c0 - 0.5); F.noms(c0, c1, z, z + ep, AVANCE, 'th-mathurins', l); n = max(2, round((c1 - c0) / 1.1))
        for k in range(n):
            for d in (0.55, 1.5): x = c0 + (c1 - c0) * (k + 0.5) / n; F.plat(x - 0.09, x + 0.09, d - 0.09, d + 0.09, z - 0.006, LAMPE, False, 5.0, lampe=True)
        F.E.couverts.append([F.q(*v, 0)[:2] for v in ((c0, 0), (c0, AVANCE), (c1, AVANCE), (c1, 0))])
        # l'avant-corps des trois premiers niveaux
        D, zb, zt, bw = CORPS, H, H + ETAGES, 2.1; gap = (s1 - s0 - 3 * bw) / 4; z0, z1 = zb + 1.05, zt - 0.85; clair = teinte(CREME, 1.06)
        for x, g in ((s0, -1), (s1, 1)): F.joue(x, 0.0, D, zb, zt, CREME, g)
        F.plat(s0, s1, 0.0, D, zb, CREME, False); F.pan(s0, s1, zb, z0, D, CREME); F.pan(s0, s1, z1, zt, D, CREME); F.bloc(s0, s1, D, D + 0.05, z0 - 0.42, z0 - 0.3, clair, 'fhb'); F.bloc(s0, s1, D, D + 0.05, z1 + 0.3, z1 + 0.42, clair, 'fhb')
        for k in range(4):
            x = s0 + (gap + bw) * k; F.pan(x, x + gap, z0, z1, D, CREME)
            for j in (1, 2, 3): c = x + gap * j / 4; F.bloc(c - 0.05, c + 0.05, D, D + 0.06, z0 - 0.3, z1 + 0.3, clair, 'fgd')
        for k in range(3):
            x = s0 + gap + (gap + bw) * k; y = x + bw; r = D - 0.3; F.pan(x, y, z0, z1, r, VITRE, (0.7, 0.7, 1.7, 1.7)); F.joue(x, r, D, z0, z1, CREME, 1); F.joue(y, r, D, z0, z1, CREME, -1); F.plat(x, y, r, D, z0, CREME); F.plat(x, y, r, D, z1, CREME, False)
            for j in (1, 2): c = x + bw * j / 3; F.pan(c - 0.035, c + 0.035, z0, z1, r + 0.03, clair)
            for c in np.arange(z0 + 0.9, z1 - 0.3, 0.9): F.pan(x, y, c - 0.035, c + 0.035, r + 0.03, clair)
            F.pan(x, y, z1 - 0.62, z1 - 0.5, r + 0.035, LAITON); F.pan(x, y, z0, z0 + 0.1, r + 0.035, FER)
        F.bloc(s0, s1, 0.0, D + 0.14, zt, zt + 0.22, CREME, 'fgdhb'); F.bloc(s0, s1, 0.0, D + 0.06, zt + 0.22, zt + 0.4, clair, 'fgdh')
        # la lame, au bout de la marquise : elle se lit de bas en haut des deux côtés, d'un bout à l'autre de la rue
        p = ER.prop('th-lame'); hb = min(z1 - z0 + 0.3, p * 0.74); lb = hb / p; s = s0 + gap / 2; d0, d1 = D + 0.16, D + 0.16 + lb; zl = (z0 + z1 - hb) / 2; a, b, c, e = self.uv('ens-th-lame', 0, 1, 0, 1); q = F.q
        for g in (1, -1): u, v = (d1, d0) if g > 0 else (d0, d1); F.E._verser(F.E.rasant, [q(s + g * 0.07, u, zl), q(s + g * 0.07, v, zl), q(s + g * 0.07, v, zl + hb), q(s + g * 0.07, u, zl + hb)], (F.t[0] * g, F.t[1] * g, 0), None, uv=[(a, e), (a, c), (b, c), (b, e)])
        F.bloc(s - 0.07, s + 0.07, d0, d1, zl - 0.03, zl + hb + 0.03, NUIT, 'fhb'); [F.bloc(s - 0.03, s + 0.03, D, d0, zz, zz + 0.07, FER, 'gdhb') for zz in (zl + 0.3, zl + hb - 0.37)]

    def michel(self, F, s0, s1, H, pierre):
        """No 38 : rez-de-chaussée de pierre, portail entre deux colonnes sous un entablement au nom rouge et un fronton bas, portes rouge sombre, deux cadres
        d'affiches de chaque côté."""
        m = (s0 + s1) / 2; fond, sol, mur, _ = BO.garnir(BO.BOUTIQUES['th-michel']); zp, lw = 3.0, 1.5; bois = BO.BOUTIQUES['th-michel']['c']; ze = 3.55
        pierre(s0, m - lw, 0.0, H); pierre(m + lw, s1, 0.0, H); pierre(m - lw, m + lw, zp, H)
        for a, b in ((m - lw + 0.04, m - 0.05), (m + 0.05, m + lw - 0.04)): F.porte(a, b, zp, bois, fond, sol, mur)
        F.pan(m - 0.05, m + 0.05, 0.0, zp, 0.0, bois)
        for g in (-1, 1):
            x = m + g * (lw + 0.42); F.bloc(x - 0.33, x + 0.33, 0.0, 0.72, 0.0, 0.55, CLAIR, 'fgdh'); T = lambda u, v, z, x=x: F.q(x + u, 0.38 + v, z)
            F.E.tourne(T, [(0.55, 0.29), (0.63, 0.29), (0.66, 0.245), (2.2, 0.235), (3.3, 0.205), (3.34, 0.25), (3.42, 0.27)], 12, CLAIR, dehors=F.n); F.bloc(x - 0.3, x + 0.3, 0.0, 0.7, 3.42, ze, CLAIR, 'fgdb')
        e0, e1 = m - lw - 0.85, m + lw + 0.85; F.bloc(e0, e1, 0.0, 0.74, ze, ze + 0.5, CLAIR, 'gdhb'); l = min(ER.prop('th-michel') * 0.4, e1 - e0 - 0.5); F.noms(e0, e1, ze + 0.05, ze + 0.45, 0.74, 'th-michel', l)
        F.pan(e0, e1, ze, ze + 0.05, 0.74, CLAIR); F.pan(e0, e1, ze + 0.45, ze + 0.5, 0.74, CLAIR); F.bloc(e0 - 0.08, e1 + 0.08, 0.0, 0.84, ze + 0.5, ze + 0.62, CLAIR, 'fgdhb')
        zf, hf, q = ze + 0.62, 0.95, F.q; F.E.rel([q(e0, 0.72, zf), q(e1, 0.72, zf), q(m, 0.72, zf + hf)], (*F.n, 0), teinte(CLAIR, 0.94))
        for g, e in ((-1, e0 - 0.08), (1, e1 + 0.08)):
            F.E.rel([q(e, 0.84, zf), q(m, 0.84, zf + hf), q(m, 0.84, zf + hf + 0.14), q(e, 0.84, zf + 0.14)], (*F.n, 0), CLAIR); F.E.rel([q(e, 0.0, zf + 0.14), q(e, 0.84, zf + 0.14), q(m, 0.84, zf + hf + 0.14), q(m, 0.0, zf + hf + 0.14)], (F.t[0] * g * 0.5, F.t[1] * g * 0.5, 1), ZINC)
        for k, c in enumerate((m - lw - 2.65, m + lw + 2.65)): self.affiche(F, c - 0.72, c + 0.72, 0.78, 2.72, 0.03, 1 + k, bois)
        for g in (-1, 1): x = m + g * (lw + 1.45); F.bloc(x - 0.09, x + 0.09, 0.03, 0.25, 2.5, 2.86, FER, 'fgdhb'); F.bloc(x - 0.07, x + 0.07, 0.05, 0.27, 2.54, 2.8, LAMPE, 'fgd', 3.0, lampe=True)
