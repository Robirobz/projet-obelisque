"""Palais du Louvre côté cour Napoléon et place du Carrousel (T497, docs/details-louvre.md) : atlas peint et travées en vrais volumes, à réemployer.
Une façade est un `Front` (s le long, z la hauteur, d vers le dehors) ; `Palais` y pose des travées de `w` m et range chaque face, coupée au bord des
ombres, dans l'une de trois lumières du même matériau de mur vitré de la place : plein soleil, dos au soleil, ombre portée. Hauteurs lues sur les photos."""
import math

import numpy as np
from PIL import Image, ImageFilter

from zones_outils import PIERRE_SOLEIL, VERS_SOLEIL, Maille, Toile, ombre_mur, webp

AL, AH, PW, PH = 20.0, 25.0, 1024, 1280                                     # l'atlas : 20 x 25 m
SOL_ARC, TERRASSE, CORNICHE = 7.6, 8.2, 20.2                                 # haut des arcades, terrasse des statues, dessus de la corniche
GALERIE = 5.0                                                                # profondeur de la galerie, donc retrait des étages
RENVOI = (1.92, 1.79, 1.62)
# cases de l'atlas : x, z (depuis le pied), largeur, hauteur
CASES = dict(arc=(0, 0, 5, 7.6), galerie=(5, 0, 5, 7.6), pavillon=(10, 0, 5, 7.6), rez=(15, 0, 5, 7.6), etage=(0, 7.6, 5, 12), etage_pav=(5, 7.6, 5, 12), etage_nu=(10, 7.6, 5, 12),
             ardoise=(15, 7.6, 5, 4), fronton=(15, 11.6, 5, 1.9), haut=(15, 13.5, 5, 4.6), corniche=(15, 18.1, 5, 0.8), socle=(15, 18.9, 5, 0.7), nu=(0, 20, 5, 5), colonne=(5.1, 20, 1.0, 5),
             dehors=(6.3, 20, 5, 5), sombre=(11.5, 20, 0.8, 5), plomb=(12.5, 20, 2.3, 2.4), souche=(12.5, 22.5, 2.3, 2.5), lucarne=(15, 20, 5, 5))
PIERRE, CLAIR, GRIS, CREUX = (206, 193, 163), (226, 214, 186), (158, 145, 119), (84, 75, 61)
VITRE, BOIS = (62, 64, 64), (196, 190, 176)


# ------------------------------------------------------------------ atlas

class _Atlas(Toile):
    """Peint deux fois plus fin, rendu en 1024 x 1280 ; les salissures ne touchent que la pierre."""
    def __init__(self):
        super().__init__(AL, AH, PW * 2, PH * 2, PIERRE, graine=497)

    def cadre(self, nom):
        """Repère d'une case : ses fonctions prennent x, z en mètres depuis son pied gauche."""
        return _Case(self, *CASES[nom])

    def rendre(self):
        a = np.asarray(self.img, float); m = np.asarray(self.msk); a = np.where((m[..., 1] == 235)[..., None], a * self.sal[..., None], a)
        a = np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((PW, PH), Image.BOX), float); a = np.clip(a + self.r.randn(PH, PW, 1) * 1.5, 0, 255).astype(np.uint8)
        mm = np.asarray(Image.fromarray(m).resize((PW // 2, PH // 2), Image.BOX)); mm = np.dstack([mm, np.full(mm.shape[:2], 255, np.uint8)])
        return np.ascontiguousarray(a[::-1]), np.ascontiguousarray(mm[::-1])


class _Case:
    def __init__(self, T, x, z, l, h): self.T, self.x, self.z, self.l, self.h = T, x, z, l, h

    def R(self, x0, z0, x1, z1, c, m=None): self.T.R(self.x + x0, self.z + z0, self.x + x1, self.z + z1, c, m or T_PIERRE)

    def voile(self, x0, z0, x1, z1, bas, haut): self.T.voile(self.x + x0, self.z + z0, self.x + x1, self.z + z1, bas, haut)

    def P(self, pts, c, m=None): self.T.poly([(self.x + a, self.z + b) for a, b in pts], c, m or T_PIERRE)

    def pierre(self, x0=0.0, z0=0.0, x1=None, z1=None, c=PIERRE, assise=0.45, joint=0.86): self.T.appareil(self.x + x0, self.z + z0, self.x + (self.l if x1 is None else x1), self.z + (self.h if z1 is None else z1), c, assise=assise, joint=joint, ecart=0.03)

    def moulure(self, x0, z0, x1, z1, e=0.09):
        """Bandeau : filet clair dessus, corps, ombre dessous."""
        self.R(x0, z0, x1, z1, CLAIR); self.R(x0, z0, x1, z0 + e * 0.7, GRIS); self.R(x0, z0 - e * 1.6, x1, z0, (140, 127, 103))

    def cadre(self, x0, z0, x1, z1, e=0.17):
        """Chambranle mouluré autour d'une baie."""
        self.R(x0 - e, z0, x1 + e, z1 + e, CLAIR); self.R(x0 - e, z0, x0 - e + 0.05, z1 + e, (236, 226, 201)); self.R(x1 + e - 0.05, z0, x1 + e, z1 + e, GRIS); self.R(x0 - 0.05, z0, x1 + 0.05, z1 + 0.05, (132, 120, 98))

    def croisee(self, x0, z0, x1, z1, cols=2, rangs=4):
        """Vitres sombres au reflet inégal, menuiserie claire à petits-bois."""
        r = self.T.r; self.R(x0, z0, x1, z1, (106, 100, 88), Toile.PEINT); l, h = (x1 - x0) / cols, (z1 - z0) / rangs
        for i in range(cols):
            for j in range(rangs):
                k = 0.72 + 0.5 * r.rand() + 0.25 * j / rangs; self.R(x0 + i * l + 0.045, z0 + j * h + 0.035, x0 + (i + 1) * l - 0.045, z0 + (j + 1) * h - 0.035, tuple(int(v * k) for v in VITRE), T_VITRE)
        self.R((x0 + x1) / 2 - 0.05, z0, (x0 + x1) / 2 + 0.05, z1, BOIS, Toile.PEINT)

    def arc(self, cx, zi, r, c, m=None): self.P([(cx + r * math.cos(math.pi * k / 24), zi + r * math.sin(math.pi * k / 24)) for k in range(25)], c, m)

    def sculpture(self, x0, z0, x1, z1, n, graine, taille=0.16):
        """Relief sculpté : masses éclairées d'en haut à gauche, leur creux dessous à droite."""
        r = np.random.RandomState(graine); T = self.T
        for _ in range(int(n * 1.8)):
            x, z, a, b = x0 + (x1 - x0) * r.rand(), z0 + (z1 - z0) * r.rand(), taille * (0.35 + 0.6 * r.rand()), taille * (0.5 + 1.3 * r.rand())
            for dx, dz, k, c in ((0.035, -0.04, 1.03, (136, 124, 100)), (0, 0, 1.0, (190, 177, 148)), (-0.02, 0.03, 0.6, (217, 205, 177))):
                q = [T.X(self.x + max(x0, x + dx - a * k)), T.Z(self.z + min(z1, z + dz + b * k)), T.X(self.x + min(x1, x + dx + a * k)), T.Z(self.z + max(z0, z + dz - b * k))]
                if q[2] > q[0] and q[3] > q[1]: T.d.ellipse(q, fill=c)

    def fronton(self, cx, z, l, h):
        """Fronton triangulaire : corniche rampante claire, tympan à l'ombre."""
        self.P([(cx - l, z), (cx + l, z), (cx, z + h)], CLAIR); self.P([(cx - l * 0.72, z + 0.1), (cx + l * 0.72, z + 0.1), (cx, z + h * 0.78)], (150, 137, 112)); self.sculpture(cx - l * 0.3, z + 0.12, cx + l * 0.3, z + h * 0.5, 7, int(l * 100 + z * 10), 0.09); self.R(cx - l, z - 0.12, cx + l, z, GRIS)


T_PIERRE, T_VITRE = Toile.PIERRE, (0, 60, 105)
ARC = dict(r=1.62, zi=4.2)                                                  # arcade : demi-largeur, naissance (travée de 5 m)
FENETRE, ATTIQUE = (1.72, 3.28, 1.5, 5.6), (1.92, 3.08, 8.35, 10.15)          # baies de l'étage noble et de l'attique : x0, x1, z0, z1 dans la case


def _peindre():
    T = _Atlas(); K = T.cadre
    # arcade de la galerie : piliers, archivolte, clef et écoinçons sculptés
    c = K('arc'); c.pierre(assise=0.52, joint=0.8); c.R(0, 0, 5, 0.75, (182, 170, 143)); c.moulure(0, 0.75, 5, 0.86)
    c.moulure(0, ARC['zi'] - 0.32, 5, ARC['zi'] - 0.05)
    for r, q in ((ARC['r'] + 0.42, GRIS), (ARC['r'] + 0.38, CLAIR), (ARC['r'] + 0.2, (190, 177, 148)), (ARC['r'] + 0.15, (232, 221, 195)), (ARC['r'] + 0.02, CREUX)): c.arc(2.5, ARC['zi'], r, q)
    c.R(2.5 - ARC['r'] - 0.02, 0, 2.5 + ARC['r'] + 0.02, ARC['zi'], CREUX); c.sculpture(2.2, 5.75, 2.8, 6.75, 16, 3, 0.12)
    for a, b in ((0.45, 1.35), (3.65, 4.55)): c.sculpture(a, 5.7, b, 6.75, 26, int(a * 10), 0.13)
    c.moulure(0, 6.95, 5, 7.12); c.voile(0, 0, 5, 0.6, 0.78, 1.0)
    # fond de la galerie : mur à l'ombre, haute baie vitrée, voûte sombre
    c = K('galerie'); c.pierre(c=(116, 105, 86), joint=0.9); c.R(1.4, 0, 3.6, 5.2, (92, 83, 68)); c.arc(2.5, 4.1, 1.1, (92, 83, 68)); c.croisee(1.55, 0.35, 3.45, 4.1, 4, 5); c.R(0, 5.6, 5, 7.6, (66, 60, 50)); c.voile(0, 3.2, 5, 5.6, 1.0, 0.6)
    # rez-de-chaussée d'un pavillon : porte cintrée entre des niches
    c = K('pavillon'); c.pierre(assise=0.6, joint=0.72); c.moulure(0, 0.9, 5, 1.02)
    for r, q in ((1.85, GRIS), (1.8, CLAIR), (1.6, (180, 167, 139)), (1.52, CREUX)): c.arc(2.5, 4.3, r, q)
    c.R(1.0, 0, 4.0, 4.3, CREUX); c.croisee(1.05, 0.0, 3.95, 3.3, 4, 3); c.R(1.05, 3.3, 3.95, 3.55, (120, 108, 86)); c.croisee(1.35, 3.55, 3.65, 5.3, 4, 2); c.sculpture(2.1, 5.7, 2.9, 6.9, 22, 8, 0.15); c.sculpture(0.5, 5.9, 4.5, 6.8, 40, 9, 0.12); c.moulure(0, 7.0, 5, 7.2)
    # rez-de-chaussée des longues ailes : refends et baie cintrée
    c = K('rez'); c.pierre(assise=0.62, joint=0.62); c.R(0, 0, 5, 0.8, (180, 168, 141))
    for r, q in ((1.62, GRIS), (1.56, CLAIR), (1.32, (150, 137, 112))): c.arc(2.5, 4.1, r, q)
    c.R(1.2, 1.1, 3.8, 4.1, (150, 137, 112)); c.croisee(1.25, 1.2, 3.75, 4.1, 4, 4); c.arc(2.5, 4.1, 1.22, VITRE, T_VITRE)
    for k in range(1, 6): c.P([(2.5, 4.1), (2.5 + 1.22 * math.cos(math.pi * k / 6 - 0.03), 4.1 + 1.22 * math.sin(math.pi * k / 6 - 0.03)), (2.5 + 1.22 * math.cos(math.pi * k / 6 + 0.03), 4.1 + 1.22 * math.sin(math.pi * k / 6 + 0.03))], BOIS, Toile.PEINT)
    c.sculpture(2.25, 5.5, 2.75, 6.3, 10, 21, 0.1); c.moulure(0, 6.9, 5, 7.1)
    # étages d'une aile : étage noble à frontons, attique, frise ; la case monte de la terrasse à la corniche
    for nom, riche in (('etage', 1), ('etage_nu', 0)):
        c = K(nom); c.pierre(joint=0.88); c.R(0, 0, 5, 0.5, (186, 173, 145)); x0, x1, z0, z1 = FENETRE
        for a in (0.0, 4.72): c.R(a, 0.5, a + 0.28, 7.0, CLAIR); c.R(a + (0.24 if a < 1 else 0), 0.5, a + (0.28 if a < 1 else 0.04), 7.0, GRIS)
        c.R(x0 - 0.5, 0.5, x1 + 0.5, 1.3, (192, 179, 150)); [c.R(x0 - 0.3 + 0.27 * k, 0.62, x0 - 0.16 + 0.27 * k, 1.2, (232, 221, 195)) for k in range(8)]; c.moulure(x0 - 0.55, 1.3, x1 + 0.55, 1.46)
        c.cadre(x0, z0, x1, z1, 0.24); c.croisee(x0, z0, x1, z1, 2, 5); c.sculpture(x0 - 0.2, z1 + 0.2, x1 + 0.2, z1 + 0.45, 12, 31 + riche, 0.07)
        if riche: c.fronton(2.5, 6.2, 1.35, 0.72); c.sculpture(0.45, 5.0, 1.15, 6.5, 14, 41, 0.12); c.sculpture(3.85, 5.0, 4.55, 6.5, 14, 42, 0.12)
        else: c.moulure(1.3, 6.15, 3.7, 6.4)
        c.moulure(0, 7.15, 5, 7.42); x0, x1, z0, z1 = ATTIQUE; c.cadre(x0, z0, x1, z1, 0.2); c.croisee(x0, z0, x1, z1, 2, 3); c.moulure(x0 - 0.3, z0 - 0.2, x1 + 0.3, z0 - 0.04)
        if riche: c.sculpture(0.5, 8.7, 1.25, 10.0, 16, 51, 0.13); c.sculpture(3.75, 8.7, 4.5, 10.0, 16, 52, 0.13)
        c.moulure(0, 10.72, 5, 10.9); c.sculpture(0, 10.95, 5, 11.25, 46 if riche else 18, 61, 0.1); c.voile(0, 9.9, 5, 11.4, 1.0, 0.72)
    # étages d'un pavillon : grande baie cintrée, trophées, attique
    c = K('etage_pav'); c.pierre(joint=0.88); c.R(0, 0, 5, 0.9, (190, 177, 148)); c.moulure(0, 0.9, 5, 1.08)
    for r, q in ((1.72, GRIS), (1.68, CLAIR), (1.45, (176, 163, 135)), (1.38, CREUX)): c.arc(2.5, 4.9, r, q)
    c.R(1.12, 1.1, 3.88, 4.9, CREUX); c.croisee(1.18, 1.15, 3.82, 4.9, 4, 5); c.arc(2.5, 4.9, 1.3, VITRE, T_VITRE); [c.R(2.5 + 0.64 * k - 0.04, 4.9, 2.5 + 0.64 * k + 0.04, 6.1 - 0.3 * abs(k), BOIS, Toile.PEINT) for k in (-1, 0, 1)]
    c.sculpture(0.3, 5.9, 1.2, 7.1, 24, 71, 0.14); c.sculpture(3.8, 5.9, 4.7, 7.1, 24, 72, 0.14); c.sculpture(2.1, 6.4, 2.9, 7.3, 14, 73, 0.12); c.moulure(0, 7.4, 5, 7.66)
    c.cadre(1.75, 8.5, 3.25, 10.3, 0.22); c.croisee(1.75, 8.5, 3.25, 10.3, 2, 3); c.sculpture(0.4, 8.2, 1.4, 10.4, 34, 74, 0.17); c.sculpture(3.6, 8.2, 4.6, 10.4, 34, 75, 0.17); c.moulure(0, 10.75, 5, 10.95); c.sculpture(0, 11.0, 5, 11.3, 50, 76, 0.1)
    # dernier étage d'un pavillon, sous le fronton
    c = K('haut'); c.pierre(joint=0.88); c.R(0, 0, 5, 0.55, (188, 175, 146))
    for r, q in ((1.2, GRIS), (1.16, CLAIR), (0.98, CREUX)): c.arc(2.5, 2.7, r, q)
    c.R(1.52, 0.6, 3.48, 2.7, CREUX); c.croisee(1.58, 0.65, 3.42, 2.7, 2, 3); c.arc(2.5, 2.7, 0.9, VITRE, T_VITRE); c.R(2.45, 2.7, 2.55, 3.6, BOIS, Toile.PEINT); c.sculpture(0.3, 0.8, 1.1, 3.6, 40, 81, 0.17); c.sculpture(3.9, 0.8, 4.7, 3.6, 40, 82, 0.17); c.moulure(0, 4.05, 5, 4.25)
    # moitié d'un fronton sculpté (l'autre en miroir) : la base est à gauche haute
    c = K('fronton'); c.R(0, 0, 5, 1.9, (134, 121, 98)); c.sculpture(0, 0.05, 2.6, 1.7, 60, 91, 0.2); c.sculpture(2.4, 0.05, 4.4, 0.95, 34, 92, 0.16)
    c = K('corniche'); c.R(0, 0, 5, 0.8, (196, 183, 154)); c.R(0, 0, 5, 0.3, (122, 110, 88)); [c.R(0.08 + 0.25 * k, 0.08, 0.2 + 0.25 * k, 0.32, CLAIR) for k in range(20)]; c.R(0, 0.34, 5, 0.42, (232, 221, 195)); c.R(0, 0.62, 5, 0.68, GRIS); c.R(0, 0.7, 5, 0.8, (232, 221, 195))
    # attique bas à balustres (peint)
    c = K('socle'); c.R(0, 0, 5, 0.7, (112, 101, 82)); [c.R(0.06 + 0.2 * k, 0.12, 0.17 + 0.2 * k, 0.58, (216, 204, 176)) for k in range(25)]; c.R(0, 0, 5, 0.12, CLAIR); c.R(0, 0.58, 5, 0.7, (230, 219, 192)); c.R(0, 0, 0.5, 0.7, PIERRE); c.R(4.5, 0, 5, 0.7, PIERRE)
    c = K('nu'); c.pierre(assise=0.5, joint=0.78); c.voile(0, 0, 5, 5, 0.95, 1.0)
    # fût cannelé : base, chapiteau à feuillage ; la case d'un mètre fait le demi-tour
    c = K('colonne'); c.R(0, 0, 1, 5, (214, 201, 172)); [c.R(0.04 + 0.125 * k, 0.45, 0.075 + 0.125 * k, 4.2, (158, 146, 120)) for k in range(8)]; c.R(0, 0, 1, 0.42, CLAIR); c.R(0, 0.2, 1, 0.26, CREUX); c.R(0, 0.4, 1, 0.45, GRIS); c.R(0, 4.2, 1, 4.25, GRIS); c.R(0, 4.25, 1, 5, (150, 137, 112)); c.sculpture(0, 4.28, 1, 4.85, 26, 95, 0.09); c.R(0, 4.87, 1, 5, CLAIR); c.R(0, 1.75, 1, 1.85, CLAIR)
    # dehors, vu au bout d'un passage : ciel pâle, immeubles clairs, arbres, chaussée
    c = K('dehors'); M = Toile.MAT; c.R(0, 0, 5, 5, (196, 214, 232), M); c.R(0, 0, 5, 3.7, (205, 196, 174), M)
    for i in range(9):
        for j in range(3): c.R(0.15 + 0.55 * i, 1.35 + 0.72 * j, 0.42 + 0.55 * i, 1.85 + 0.72 * j, (112, 114, 116), M)
    c.R(0, 3.4, 5, 3.85, (116, 124, 138), M); c.R(0, 0, 5, 0.75, (146, 142, 132), M); r = np.random.RandomState(5)
    for _ in range(90): x, z = 5 * r.rand(), 0.95 + 0.9 * r.rand(); c.R(max(0, x - 0.2), z - 0.12, min(5, x + 0.2), z + 0.16, [(74, 92, 48), (92, 110, 60), (58, 74, 40)][r.randint(3)], M)
    K('sombre').R(0, 0, 0.8, 5, (58, 53, 45), Toile.MAT)
    # ardoise : rangs décalés, chacune son ton
    c = K('ardoise'); r = T.r; c.R(0, 0, 5, 4, (74, 74, 76), Toile.MAT)
    for j in range(20):
        for i in range(-1, 21): k = 0.86 + 0.28 * r.rand(); x = 0.25 * i + 0.125 * (j % 2); c.R(max(0, x + 0.012), 0.2 * j + 0.018, min(5, x + 0.25), 0.2 * j + 0.2, tuple(int(v * k) for v in (92, 91, 92)), Toile.MAT) if x < 5 else None
    c = K('plomb'); c.R(0, 0, 2.3, 2.4, (112, 120, 128), Toile.ZINC); [c.R(0.23 * k, 0, 0.23 * k + 0.04, 2.4, (78, 85, 93), Toile.ZINC) for k in range(10)]; c.R(0, 2.1, 2.3, 2.4, (150, 156, 160), Toile.ZINC)
    # souche de cheminée sculptée
    c = K('souche'); c.pierre(joint=0.8); c.R(0.3, 0.3, 2.0, 1.7, (176, 163, 135)); c.sculpture(0.45, 0.45, 1.85, 1.6, 40, 97, 0.14); c.moulure(0, 1.95, 2.3, 2.2)
    # grande lucarne de pierre des pavillons d'angle
    c = K('lucarne'); c.pierre(joint=0.88); c.arc(2.5, 2.9, 1.3, CLAIR); c.arc(2.5, 2.9, 1.06, CREUX); c.R(1.44, 0.7, 3.56, 2.9, CREUX); c.croisee(1.5, 0.75, 3.5, 2.9, 2, 3); c.arc(2.5, 2.9, 0.98, VITRE, T_VITRE); c.R(2.45, 2.9, 2.55, 3.85, BOIS, Toile.PEINT); c.sculpture(0.1, 0.6, 1.0, 4.0, 60, 98, 0.18); c.sculpture(4.0, 0.6, 4.9, 4.0, 60, 99, 0.18); c.sculpture(0.5, 4.1, 4.5, 4.9, 70, 100, 0.2)
    return T.rendre()


def textures():
    a, m = _peindre()
    return [dict(nom='palais', l=PW, h=PH, c=0, data=webp(a, 84), rep=0, aniso=8, srgb=1, type='image/webp'), dict(nom='palais-m', l=PW // 2, h=PH // 2, c=4, data=m.tobytes(), plans=1, rep=0, aniso=1)]


def mats():
    """Trois lumières du mur vitré de la place (aucun programme) : le dos au soleil reçoit le renvoi de la cour, l'ombre portée le ciel et un peu de lui."""
    o = [round(v * r, 4) for v, r in zip(ombre_mur(0.75, PIERRE_SOLEIL), RENVOI)]; t = {'map': 'palais', 'roughnessMap': 'palais-m', 'metalnessMap': 'palais-m'}
    return [dict(nom='z-palais', base='t38-vitres', tex=t, coul=[1, 1, 1]), dict(nom='z-palais-dos', base='t38-vitres', tex=t, coul=list(RENVOI)), dict(nom='z-palais-ombre', base='t38-vitres', tex=t, coul=o)]


# ------------------------------------------------------------------ volumes

class Front:
    """Le nu d'une façade de `a` à `b`, normale vers `vers` (un point du dehors)."""
    def __init__(self, a, b, vers):
        self.a, self.L = a, math.dist(a, b); self.t = ((b[0] - a[0]) / self.L, (b[1] - a[1]) / self.L); n = (self.t[1], -self.t[0])
        self.n = n if (vers[0] - a[0]) * n[0] + (vers[1] - a[1]) * n[1] > 0 else (-n[0], -n[1])

    def P(self, s, z, d=0.0): return self.a[0] + self.t[0] * s + self.n[0] * d, self.a[1] + self.t[1] * s + self.n[1] * d, z

    def v(self, s, d, z=0.0): return self.t[0] * s + self.n[0] * d, self.t[1] * s + self.n[1] * d, z


def _uv(case, x, z):
    """(x, z) de 0 à 1 dans la case, à un demi-texel de son bord."""
    a, b, l, h = CASES[case]; e = 0.015; return (a + e + (l - 2 * e) * x) / AL, (b + e + (h - 2 * e) * z) / AH


class Palais:
    COUPES = 1                                                               # une face à cheval sur le bord d'une ombre est coupée en quatre

    def __init__(self, ombres):
        noir = {'aFen': (0.0,) * 4}; f = lambda: Maille({'position': 3, 'normal': 3, 'uv': 2, 'aFen': 4}, noir)
        self.o, self.soleil, self.dos, self.ombre, self.masses = ombres, f(), f(), f(), []

    def masse(self, x0, y0, x1, y1, h, z0=0.0, sol=True):
        """Un volume qui porte ombre ; `sol` : sur le sol aussi."""
        x0, x1, y0, y1 = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1); self.o.boite(x0, y0, x1, y1, z0, h)
        if sol: self.masses.append(([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], h))

    def face(self, pts, n, uv, lum=None, k=COUPES):
        """Quadrilatère ou triangle, rangé selon sa lumière."""
        m = math.sqrt(sum(v * v for v in n)); n = [v / m for v in n]; nl = sum(p * q for p, q in zip(n, VERS_SOLEIL))
        if lum is None and nl <= 0.06: lum = 'dos'
        if lum is None:
            c = [sum(p[i] for p in pts) / len(pts) for i in range(3)]; q = np.array([[c[i] + (p[i] - c[i]) * 0.9 + n[i] * 0.08 for i in range(3)] for p in pts + [c]]); s = self.o.a_l_ombre(q[:, 0], q[:, 1], q[:, 2])
            if k and len(pts) == 4 and s.any() and not s.all() and max(math.dist(pts[0], pts[1]), math.dist(pts[1], pts[2])) > 1.2:
                M = lambda L, i, j: tuple((a + b) / 2 for a, b in zip(L[i], L[j])); C = lambda L: tuple(sum(v) / 4 for v in zip(*L))
                for i in range(4): self.face([pts[i], M(pts, i, (i + 1) % 4), C(pts), M(pts, i - 1, i)], n, [uv[i], M(uv, i, (i + 1) % 4), C(uv), M(uv, i - 1, i)], None, k - 1)
                return
            lum = 'ombre' if s[-1] else 'soleil'
        getattr(self, lum).face(pts, n, uv=uv)

    def pan(self, F, s0, z0, s1, z1, d, case, q=(0, 0, 1, 1), lum=None, d1=None):
        """Rectangle de face (`d1` : saillie du haut, pour un pan incliné) ; `q` : part de la case."""
        e = d if d1 is None else d1; n = F.v(0, z1 - z0, d - e)
        self.face([F.P(s0, z0, d), F.P(s1, z0, d), F.P(s1, z1, e), F.P(s0, z1, e)], n, [_uv(case, q[0], q[1]), _uv(case, q[2], q[1]), _uv(case, q[2], q[3]), _uv(case, q[0], q[3])], lum)

    def flanc(self, F, s, d0, d1, z0, z1, sens, case='nu', q=(0, 0, 0.3, 1), lum=None):
        self.face([F.P(s, z0, d0), F.P(s, z0, d1), F.P(s, z1, d1), F.P(s, z1, d0)], F.v(sens, 0), [_uv(case, q[0], q[1]), _uv(case, q[2], q[1]), _uv(case, q[2], q[3]), _uv(case, q[0], q[3])], lum)

    def plat(self, F, s0, s1, d0, d1, z, sens=1, case='nu', q=(0, 0, 1, 0.2), lum=None):
        self.face([F.P(s0, z, d0), F.P(s1, z, d0), F.P(s1, z, d1), F.P(s0, z, d1)], (0, 0, sens), [_uv(case, q[0], q[1]), _uv(case, q[2], q[1]), _uv(case, q[2], q[3]), _uv(case, q[0], q[3])], lum)

    def bloc(self, F, s0, s1, d0, d1, z0, z1, case='nu', q=(0, 0, 1, 1), dessus=True, dessous=False, lum=None, dos=False):
        self.pan(F, s0, z0, s1, z1, d1, case, q, lum); w = (q[0], q[1], q[0] + (q[2] - q[0]) * min(1, (d1 - d0) / max(0.1, s1 - s0)), q[3])
        self.flanc(F, s0, d1, d0, z0, z1, -1, case, w, lum); self.flanc(F, s1, d1, d0, z0, z1, 1, case, w, lum)
        if dos: self.face([F.P(s0, z0, d0), F.P(s1, z0, d0), F.P(s1, z1, d0), F.P(s0, z1, d0)], F.v(0, -1), [_uv(case, q[0], q[1]), _uv(case, q[2], q[1]), _uv(case, q[2], q[3]), _uv(case, q[0], q[3])], lum)
        if dessus: self.plat(F, s0, s1, d0, d1, z1)
        if dessous: self.plat(F, s0, s1, d0, d1, z0, -1, 'nu', (0, 0, 1, 0.1), lum)

    def corniche(self, F, s0, s1, z0, z1, d=0.4, base=0.0):
        """Bandeau à modillons, par morceaux de 5 m ; dessus et dessous."""
        n = max(1, round((s1 - s0) / 5)); p = (s1 - s0) / n
        for i in range(n): self.pan(F, s0 + i * p, z0, s0 + (i + 1) * p, z1, base + d, 'corniche')
        self.plat(F, s0, s1, base, base + d, z0, -1, 'corniche', (0, 0, 1, 0.2)); self.plat(F, s0, s1, base, base + d, z1)
        for s, k in ((s0, -1), (s1, 1)): self.flanc(F, s, base + d, base, z0, z1, k, 'corniche', (0, 0, 0.1, 1))

    def baie(self, F, s0, w, case, zb, zh, x0, x1, z0, zi, arc, prof, zc=(0.0, 1.0), fond=None, n=8, dfond=None):
        """Mur d'une travée de `w` m, de zb à zh, percé d'une baie (x0 à x1 dans la case de 5 m, z0 à zi au-dessus de zb, cintrée si `arc`) aux vrais
        tableaux de `prof` m ; `zc` : part de la case qu'occupe le mur ; au fond, la même image, donc ses vitres peintes."""
        k, H = w / 5.0, zh - zb; S = lambda x: s0 + x * k; V = lambda z: zc[0] + (zc[1] - zc[0]) * (z - zb) / H; r = (x1 - x0) / 2; cx = (x0 + x1) / 2; z0, zi = zb + z0, zb + zi
        Q = lambda a, za, b, zz: self.pan(F, S(a), za, S(b), zz, 0.0, case, (a / 5, V(za), b / 5, V(zz))) if b - a > 1e-3 and zz - za > 1e-3 else None
        Q(0, zb, x0, zh); Q(x1, zb, 5, zh); Q(x0, zb, x1, z0); self.flanc(F, S(x0), 0, -prof, z0, zi, 1); self.flanc(F, S(x1), 0, -prof, z0, zi, -1)
        if zb < 5 and z0 - zb > 0.05: self.plat(F, S(x0), S(x1), -prof, 0, z0)
        if arc:
            A = [(cx - r * math.cos(math.pi * i / n), zi + r * k * math.sin(math.pi * i / n)) for i in range(n + 1)]
            for (a, za), (b, zz) in zip(A, A[1:]):
                self.face([F.P(S(a), za), F.P(S(b), zz), F.P(S(b), zh), F.P(S(a), zh)], F.v(0, 1), [_uv(case, a / 5, V(za)), _uv(case, b / 5, V(zz)), _uv(case, b / 5, V(zh)), _uv(case, a / 5, V(zh))])
                self.face([F.P(S(a), za), F.P(S(b), zz), F.P(S(b), zz, -prof), F.P(S(a), za, -prof)], F.v(S(cx) - S((a + b) / 2), 0, zi - (za + zz) / 2 - 1e-3), [_uv('nu', 0, 0), _uv('nu', 0.1, 0), _uv('nu', 0.1, 0.2), _uv('nu', 0, 0.2)])
            haut = zi + r * k
        else: Q(x0, zi, x1, zh); self.plat(F, S(x0), S(x1), -prof, 0, zi, -1); haut = zi
        if fond is None: self.pan(F, S(x0), z0, S(x1), haut, -prof, case, (x0 / 5, V(z0), x1 / 5, V(haut)))
        elif fond: self.pan(F, S(0), zb, S(5), zh, -(dfond or prof), fond, lum='ombre' if sum(p * q for p, q in zip(F.v(0, 1), VERS_SOLEIL)) > 0.06 else 'dos')

    def colonne(self, F, s, d, r, z0, z1, n=6, dos=False):
        """Fût à pans, sans la face contre le mur."""
        A = [math.pi * (i / (n - 1) if not dos else 2 * i / n) for i in range(n if not dos else n + 1)]
        for i, (a, b) in enumerate(zip(A, A[1:])):
            m = (a + b) / 2; u = (i % 8) / 8.0; P = lambda a, z, k=1.0: F.P(s - r * k * math.cos(a), z, d + r * k * math.sin(a)); self.face([P(a, z0), P(b, z0), P(b, z1, 0.88), P(a, z1, 0.88)], F.v(-math.cos(m), math.sin(m)), [_uv('colonne', u, 0), _uv('colonne', u + 0.2, 0), _uv('colonne', u + 0.2, 1), _uv('colonne', u, 1)], k=0)

    # --------------------------------------------------------------- travées courantes
    def aile(self, F, s0, s1, pas=4.9, debut=True, fin=True):
        """Aile de la cour : galerie d'arcades, terrasse aux socles des hommes illustres, deux étages en retrait, comble. Rend les abscisses des piliers."""
        n = max(1, round((s1 - s0) / pas)); w = (s1 - s0) / n; piles = [s0 + i * w for i in range(n + 1)]; g = GALERIE
        for i in range(n):
            s = piles[i]; self.baie(F, s, w, 'arc', 0.0, SOL_ARC, 2.5 - ARC['r'], 2.5 + ARC['r'], 0.0, ARC['zi'], True, 0.95, fond='galerie', dfond=g - 0.4); a = w * (0.5 - ARC['r'] / 5); self.bloc(F, s + a, s + w - a, -0.6, -0.08, 0, 0.5, 'socle', (0, 0, 0.7, 1))      # banc de pierre d'un pilier à l'autre
            self.etages(F, s, w, -g, 'etage', True)
        self.plat(F, s0, s1, 1 - g, -0.9, 6.9, -1, 'sombre', lum='dos'); self.plat(F, s0, s1, -g, 0.3, TERRASSE, 1, 'nu', (0, 0, 1, 0.3)); self.corniche(F, s0, s1, SOL_ARC, TERRASSE, 0.3)
        for i, s in enumerate(piles):
            if (i == 0 and not debut) or (i == n and not fin): continue
            self.bloc(F, s - 0.5, s + 0.5, 0, 0.5, 0, 0.86, dessous=False); self.colonne(F, s, 0.08, 0.34, 0.86, 6.95, 5); self.bloc(F, s - 0.46, s + 0.46, 0, 0.5, 6.95, TERRASSE, 'corniche', (0, 0, 0.2, 1)); self.bloc(F, s - 0.42, s + 0.42, -0.42, 0.36, TERRASSE, 9.05)
        self.dessus(F, s0, s1, -g); return piles

    def etages(self, F, s, w, d, case, fronton=False, zb=TERRASSE):
        """L'étage noble et l'attique d'une travée, au retrait `d` ; les baies sont vraies, le fronton aussi."""
        G = Front(F.P(0, 0, d)[:2], F.P(F.L, 0, d)[:2], F.P(0, 0, d + 5)[:2]); k = w / 5; H = CORNICHE - 0.0 - zb; e = H / 12.0; m = zb + 7.3 * e; x0, x1, z0, z1 = FENETRE
        self.baie(G, s, w, case, zb, m, x0, x1, z0 * e, z1 * e, False, 0.32, (0, 7.3 / 12)); x0, x1, z0, z1 = ATTIQUE; self.baie(G, s, w, case, m, CORNICHE, x0, x1, (z0 - 7.3) * e, (z1 - 7.3) * e, False, 0.26, (7.3 / 12, 1))
        if fronton:
            a, b, c, z = s + 1.15 * k, s + 3.85 * k, s + 2.5 * k, zb + 6.2 * e; P = G.P; D = 0.34; T = [_uv('etage', x / 5, y / 12) for x, y in ((1.15, 6.2), (3.85, 6.2), (2.5, 6.92))]
            self.face([P(a, z, D), P(b, z, D), P(c, z + 0.74, D)], G.v(0, 1), T); self.plat(G, a, b, 0, D, z, -1)
            for u, v, q in ((a, c, -1), (b, c, 1)): self.face([P(u, z, 0), P(u, z, D), P(v, z + 0.74, D), P(v, z + 0.74, 0)], G.v(q * 0.74, 0, abs(c - a)), [_uv('nu', 0, 0), _uv('nu', 0.1, 0), _uv('nu', 0.1, 0.3), _uv('nu', 0, 0.3)])

    def dessus(self, F, s0, s1, d, souches=True, prof=9.0):
        """Corniche, balustrade, comble bas d'ardoise et souches de cheminée d'une aile."""
        G = Front(F.P(0, 0, d)[:2], F.P(F.L, 0, d)[:2], F.P(0, 0, d + 5)[:2]); z = CORNICHE; self.corniche(G, s0, s1, z - 0.7, z, 0.5); n = max(1, round((s1 - s0) / 5)); p = (s1 - s0) / n
        for i in range(n):
            a, b = s0 + i * p, s0 + (i + 1) * p; self.pan(G, a, z, b, z + 0.95, 0.1, 'socle'); self.plat(G, a, b, -0.3, 0.1, z + 0.95); self.pan(G, a, z, b, z + 3.6, -0.9, 'ardoise', (0, 0, 1, 1), d1=-4.6)
            if souches and i % 4 == 2: self.bloc(G, a - 1.0, a + 1.0, -3.6, -2.4, z + 1.2, z + 5.0, 'souche', dos=True)
        self.plat(G, s0, s1, -prof, -4.6, z + 3.6, 1, 'plomb')

    def aile_nue(self, F, s0, s1, pas=5.0, souches=True, sans=()):
        """Longue aile de la place du Carrousel : tout au même nu, baies cintrées au rez-de-chaussée ; `sans` : tronçons (s0, s1) dont le bas est un porche."""
        n = max(1, round((s1 - s0) / pas)); w = (s1 - s0) / n
        for i in range(n):
            s = s0 + i * w
            if not any(a - 0.1 < s + w / 2 < b + 0.1 for a, b in sans): self.baie(F, s, w, 'rez', 0.0, SOL_ARC, 1.25, 3.75, 1.15, 4.1, True, 0.4, n=6); self.etages(F, s, w, 0.0, 'etage_nu')
        self.corniche(F, s0, s1, SOL_ARC, TERRASSE, 0.25); self.dessus(F, s0, s1, 0.0, souches)

    # --------------------------------------------------------------- pavillons
    def paire(self, F, s, d, z0, z1, r=0.42, socle=0.9, tete=1.35):
        """Deux colonnes jumelles détachées du mur, leur piédestal et leur morceau d'entablement."""
        self.bloc(F, s - 1.12, s + 1.12, 0, d + 0.62, z0, z0 + socle); [self.colonne(F, s + e, d, r, z0 + socle, z1 - tete, 6) for e in (-0.56, 0.56)]; self.bloc(F, s - 1.15, s + 1.15, 0, d + 0.6, z1 - tete, z1, 'corniche', (0, 0, 0.45, 1), dessous=True)

    def corps(self, F, s0, s1, baies=3, colonnes=True, w=5.0, perce=None):
        """Façade d'un pavillon du sol à la corniche : `baies` grandes travées au milieu entre des paires de colonnes, une travée ordinaire de chaque côté ; `perce` : rang de
        la travée dont le rez-de-chaussée est un vrai passage."""
        e = ((s1 - s0) - baies * w) / 2
        for i in range(baies):
            s = s0 + e + i * w; self.baie(F, s, w, 'pavillon', 0.0, SOL_ARC, 1.0, 4.0, 0.0, 4.3, True, 0.7, n=8, fond=False if i == perce else None); m = TERRASSE + 7.4
            if i != perce: self.bloc(F, s + 1.0, s + w - 1.0, 0, 0.75, 0, 0.36)                     # perron
            self.baie(F, s, w, 'etage_pav', TERRASSE, m, 1.18, 3.82, 1.15, 4.9, True, 0.55, (0, 7.4 / 12), n=8); self.baie(F, s, w, 'etage_pav', m, CORNICHE, 1.75, 3.25, 1.1, 2.9, False, 0.3, (7.4 / 12, 1))
        if e > 1.2:
            for s in (s0, s1 - e): self.baie(F, s, e, 'rez', 0.0, SOL_ARC, 1.25, 3.75, 1.15, 4.1, True, 0.4, n=6); self.etages(F, s, e, 0.0, 'etage', True)
        if colonnes:
            for i in range(baies + 1): s = s0 + e + i * w; self.paire(F, s, 0.62, 0.0, TERRASSE); self.paire(F, s, 0.5, TERRASSE, 17.3, 0.38, 1.0); self.bloc(F, s - 0.8, s + 0.8, 0.1, 0.95, 17.3, 18.5, 'souche', dessus=True)
        self.corniche(F, s0, s1, SOL_ARC, TERRASSE, 0.35); self.corniche(F, s0, s1, CORNICHE - 0.7, CORNICHE, 0.55)

    def flancs(self, F, s0, s1, d0, d1, z0=0.0, z1=CORNICHE):
        """Les deux côtés nus d'un pavillon qui avance de d1 sur ce qui l'entoure (d0)."""
        for s, k in ((s0, -1), (s1, 1)):
            for a, b in ((z0, 5.0), (5.0, 10.0), (10.0, 15.0), (15.0, z1)):
                if b > a: self.flanc(F, s, d1, d0, a, b, k, 'nu', (0, 0, min(1, abs(d1 - d0) / 5), 1))

    def boite(self, F, s0, s1, d0, d1, z0, z1, case, w=5.0, faces='adg', q=(0, 0, 1, 1)):
        """Quatre murs peints d'une même travée répétée : a devant, d droite, g gauche, r derrière."""
        def rang(P, v, L):
            n = max(1, round(L / w))
            for i in range(n): self.face([P(L * i / n, z0), P(L * (i + 1) / n, z0), P(L * (i + 1) / n, z1), P(L * i / n, z1)], v, [_uv(case, q[0], q[1]), _uv(case, q[2], q[1]), _uv(case, q[2], q[3]), _uv(case, q[0], q[3])])
        if 'a' in faces: rang(lambda s, z: F.P(s0 + s, z, d1), F.v(0, 1), s1 - s0)
        if 'r' in faces: rang(lambda s, z: F.P(s0 + s, z, d0), F.v(0, -1), s1 - s0)
        if 'g' in faces: rang(lambda s, z: F.P(s0, z, d0 + s), F.v(-1, 0), d1 - d0)
        if 'd' in faces: rang(lambda s, z: F.P(s1, z, d0 + s), F.v(1, 0), d1 - d0)

    def toit(self, F, cs, cd, hs, hd, z, profil, case='ardoise', faces='adrg'):
        """Comble de plan carré : `profil` [(hauteur, part de la demi-largeur)], arêtiers et bandeau de plomb."""
        for (za, ka), (zb, kb) in zip(profil, profil[1:]):
            for f, (us, ud) in dict(a=(0, 1), r=(0, -1), d=(1, 0), g=(-1, 0)).items():
                if f not in faces: continue
                n = 2
                def P(t, h, k): return F.P(cs + (us * hs + (t if ud else 0) * hs) * k, z + h, cd + (ud * hd + (t if us else 0) * hd) * k)
                for i in range(n):
                    a, b = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; v0 = (za * 0.31) % 1; v1 = min(1.0, v0 + (zb - za) * 0.25); self.face([P(a, za, ka), P(b, za, ka), P(b, zb, kb), P(a, zb, kb)], F.v(us * (zb - za), ud * (zb - za), (ka - kb) * (hs if us else hd) + 1e-6), [_uv(case, 0, v0), _uv(case, 1, v0), _uv(case, 1, v1), _uv(case, 0, v1)])

    DOME = [(0.0, 1.0), (1.6, 0.995), (3.2, 0.96), (4.6, 0.9), (5.8, 0.81), (6.8, 0.7), (7.6, 0.56), (8.1, 0.42)]

    def pavillon_dome(self, F, s0, s1, avance, prof, haut=0.0, baies=3, perce=None, attique=0.0):
        """Grand pavillon (Richelieu, Denon, Horloge) : façade à deux ordres, dernier étage à trois baies, fronton sculpté, dôme carré bombé, crête, souches.
        `attique` : étage bas de toute la largeur sous le dernier ; le dôme est alors à part (`dome_horloge`)."""
        self.corps(F, s0, s1, baies, perce=perce); self.flancs(F, s0, s1, -avance, 0); c, w = (s0 + s1) / 2, 9.3 if attique else baies * 5.0 / 2 + 1.2; z, h = CORNICHE + attique, 5.0 + haut; b = z + h
        self.plat(F, s0, s1, -prof, 0, z); e = w - baies * 2.5
        if attique: self.attique(F, s0, s1, CORNICHE, z, prof)
        for i in range(baies): self.baie(F, c - baies * 2.5 + 5 * i, 5.0, 'haut', z, b, 1.55, 3.45, 0.62 * h / 4.6, 2.7 * h / 4.6, True, 0.45, n=6)
        for s in (c - w, c + w - e): self.pan(F, s, z, s + e, b, 0, 'nu', (0, 0, 0.24, 1))
        self.boite(F, c - w, c + w, -prof + 1, 0, z, b, 'haut', faces='dg'); self.corniche(F, c - w, c + w, b - 0.6, b, 0.45)
        # fronton : deux moitiés de tympan en miroir, corniches rampantes
        l, t = w + 0.3, 3.4
        for k in (-1, 1): self.face([F.P(c, b, 0.05), F.P(c + k * l, b, 0.05), F.P(c, b + t, 0.05)], F.v(0, 1), [_uv('fronton', 0, 0), _uv('fronton', 1, 0), _uv('fronton', 0, 1)])
        for k in (-1, 1):
            A, B, E = (c + k * (l + 0.45), b), (c, b + t + 0.15), 0.6; D = [(A, 0.0), (B, 0.0), (B, E), (A, E)]; self.face([F.P(q[0], q[1] + 0.5, d) for q, d in ((A, 0.55), (B, 0.55), (B, -2.5), (A, -2.5))], F.v(k * t, 0, l), [_uv('plomb', x, y) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))])
            self.face([F.P(A[0], A[1], 0.55), F.P(B[0], B[1], 0.55), F.P(B[0], B[1] + 0.5, 0.55), F.P(A[0], A[1] + 0.5, 0.55)], F.v(0, 1), [_uv('corniche', x, y) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]); self.face([F.P(A[0], A[1], 0.55), F.P(B[0], B[1], 0.55), F.P(B[0], B[1], 0.05), F.P(A[0], A[1], 0.05)], F.v(-k * t, 0, -l), [_uv('corniche', x, y) for x, y in ((0, 0), (1, 0), (1, 0.2), (0, 0.2))])
        if attique: return b
        cd, hd = -prof / 2 - 0.4, prof / 2 - 0.9; self.toit(F, c, cd, w - 0.3, hd, b, self.DOME); k = self.DOME[-1][1]; zt = b + self.DOME[-1][0]
        self.boite(F, c - (w - 0.3) * k, c + (w - 0.3) * k, cd - hd * k, cd + hd * k, zt, zt + 1.3, 'plomb', 2.3, 'adgr'); self.plat(F, c - (w - 0.3) * k, c + (w - 0.3) * k, cd - hd * k, cd + hd * k, zt + 1.3, 1, 'plomb')
        for s in (c - w + 0.4, c + w - 2.6): self.bloc(F, s, s + 2.2, cd - 0.9, cd + 0.9, b, b + 10.4, 'souche', dos=True); self.bloc(F, s - 0.25, s + 2.45, cd - 1.15, cd + 1.15, b + 9.6, b + 10.2, 'corniche', (0, 0, 0.5, 1), dos=True)
        return b

    def attique(self, F, s0, s1, za, zb, prof):
        """Étage bas du pavillon de l'Horloge : petites fenêtres de part et d'autre du cadran (posé par le lieu), corniche."""
        n = round((s1 - s0) / 5); w = (s1 - s0) / n; m = (zb - za) / 4.6
        for i in range(n):
            if i == n // 2: self.pan(F, s0 + i * w, za, s0 + (i + 1) * w, zb, 0, 'nu', (0, 0, 1, m))
            else: self.baie(F, s0 + i * w, w, 'haut', za, zb, 1.55, 3.45, 0.62 * m, 2.7 * m, True, 0.45, n=4)
        self.flancs(F, s0, s1, -prof, 0, za, zb); self.corniche(F, s0, s1, zb - 0.5, zb, 0.35)

    def dome_horloge(self, F, c, cd):
        """Souche, dôme carré (31 à 40,6 m), terrasse à crête et cheminées du pavillon de l'Horloge, aux cotes de `cour_carree.py` : la même
        silhouette, tant que le paquet `carree` n'est pas dessiné. `cd` : profondeur du milieu du dôme derrière le front."""
        hs, hd = 9.2, 8.4; N = 6; self.boite(F, c - 9.3, c + 9.3, cd - hd, cd + hd + 0.3, CORNICHE, 31.0, 'nu', faces='dgr'); self.corniche(F, c - 9.3, c + 9.3, 30.4, 31.0, 0.45)
        k = lambda i: 0.42 + 0.58 * math.cos(math.pi / 2 * i / N) ** 0.9; self.toit(F, c, cd, hs, hd, 31.0, [(9.6 * math.sin(math.pi / 2 * i / N), k(i)) for i in range(N + 1)])
        a, b = hs * 0.42 + 0.3, hd * 0.42 + 0.3; self.boite(F, c - a, c + a, cd - b, cd + b, 40.5, 42.1, 'plomb', 2.3, 'adgr'); self.plat(F, c - a, c + a, cd - b, cd + b, 41.2, 1, 'plomb')
        for s in (c - 8.2, c + 8.2): self.bloc(F, s - 0.8, s + 0.8, cd - 1.6, cd + 1.6, 30.0, 39.6, 'souche', dos=True)

    def pavillon_angle(self, x0, y0, x1, y1, faces, haut=11.5, colonnes=True, lucarnes=True):
        """Pavillon carré à comble tronqué (Turgot, Mollien, Colbert, Daru). `faces` : 's', 'n', 'o', 'e' visibles, celles à façade ordonnée en majuscule."""
        bords = dict(s=((x0, y0), (x1, y0), (0, -1)), n=((x0, y1), (x1, y1), (0, 1)), o=((x0, y0), (x0, y1), (-1, 0)), e=((x1, y0), (x1, y1), (1, 0))); z = CORNICHE
        for f in faces:
            a, b, v = bords[f.lower()]; F = Front(a, b, (a[0] + v[0], a[1] + v[1])); n = 1 if F.L < 24 else 3
            if f.isupper():
                self.corps(F, 0, F.L, n, colonnes, 6.0 if n == 1 else 5.0)
                if lucarnes:
                    c = F.L / 2; self.pan(F, c - 3, z, c + 3, z + 6.2, -0.2, 'lucarne'); [self.flanc(F, c + 3 * k, -0.2, -4.5, z, z + 6.2, k, 'nu') for k in (-1, 1)]; self.plat(F, c - 3, c + 3, -4.5, -0.2, z + 6.2, 1, 'plomb')
                    self.face([F.P(c - 3.3, z + 6.2, 0.1), F.P(c + 3.3, z + 6.2, 0.1), F.P(c, z + 8.0, 0.1)], F.v(0, 1), [_uv('fronton', 1, 0), _uv('fronton', 0, 0), _uv('fronton', 0.1, 1)]); [self.face([F.P(c + 3.3 * k, z + 6.2, 0.1), F.P(c, z + 8.0, 0.1), F.P(c, z + 8.0, -3), F.P(c + 3.3 * k, z + 6.2, -3)], F.v(1.8 * k, 0, 3.3), [_uv('plomb', 0, 0), _uv('plomb', 1, 0), _uv('plomb', 1, 1), _uv('plomb', 0, 1)]) for k in (-1, 1)]
            else: self.boite(F, 0, F.L, -1, 0, 0, SOL_ARC, 'rez', faces='a'); self.boite(F, 0, F.L, -1, 0, SOL_ARC, CORNICHE, 'etage_nu', faces='a')
        F = Front((x0, y0), (x1, y0), (x0, y0 - 1)); hs, hd = (x1 - x0) / 2, (y1 - y0) / 2; P = [(0, 0.97), (haut * 0.35, 0.88), (haut * 0.7, 0.78), (haut, 0.7)]; self.plat(F, 0, 2 * hs, -2 * hd, 0, z); self.toit(F, hs, -hd, hs, hd, z, P)
        self.boite(F, hs * 0.3, hs * 1.7, -hd * 1.7, -hd * 0.3, z + haut, z + haut + 1.1, 'plomb', 2.3, 'adgr'); self.plat(F, hs * 0.3, hs * 1.7, -hd * 1.7, -hd * 0.3, z + haut + 1.1, 1, 'plomb')

    # --------------------------------------------------------------- guichets
    def porche(self, F, s0, s1, arches, prof, zi, zh, bout=None):
        """Bas d'un corps de passage : mur percé d'arches (centre, demi-largeur, ouverte), leurs voûtes sur `prof` m, et au bout, `bout` m plus loin, le dehors."""
        A = sorted(arches); bords = [s0] + [v for c, r, _ in A for v in (c - r, c + r)] + [s1]
        def mur(a, b, za, zb):
            n = max(1, round((b - a) / 5))
            for i in range(n): self.pan(F, a + (b - a) * i / n, za, a + (b - a) * (i + 1) / n, zb, 0, 'nu', (0, 0, min(1, (b - a) / n / 5), min(1, (zb - za) / 5)))
        for a, b in zip(bords[::2], bords[1::2]):
            if b - a > 0.05: mur(a, b, 0, zh * 0.5); mur(a, b, zh * 0.5, zh)
        for c, r, ouvert in A:
            n = 12 if r > 3 else 8; q = min(r, zh - zi - 0.6) / r; C = [(c - r * math.cos(math.pi * i / n), zi + r * q * math.sin(math.pi * i / n)) for i in range(n + 1)]; p = prof if ouvert else 0.3
            for (a, za), (b, zb) in zip(C, C[1:]):
                self.face([F.P(a, za), F.P(b, zb), F.P(b, zh), F.P(a, zh)], F.v(0, 1), [_uv('nu', (x - c + r) / (2 * r), y / zh) for x, y in ((a, za), (b, zb), (b, zh), (a, zh))])
                self.face([F.P(a, za, 0.12), F.P(b, zb, 0.12), F.P(c + (b - c) * 1.1, zi + (zb - zi) * 1.1, 0.12), F.P(c + (a - c) * 1.1, zi + (za - zi) * 1.1, 0.12)], F.v(0, 1), [_uv('corniche', x, y) for x, y in ((0, 0.42), (0.1, 0.42), (0.1, 1), (0, 1))])
                for d0, d1, lum in ((0.12, -1.5, None), (-1.5, -p, 'dos')):
                    if d1 < d0 and p > -d0: self.face([F.P(a, za, d0), F.P(b, zb, d0), F.P(b, zb, max(d1, -p)), F.P(a, za, max(d1, -p))], F.v(c - (a + b) / 2, 0, zi - (za + zb) / 2 - 1e-3), [_uv('nu', x, y) for x, y in ((0, 0), (0.15, 0), (0.15, 1), (0, 1))], lum)
            for s, k in ((c - r, 1), (c + r, -1)): self.flanc(F, s, 0, -1.5 if p > 1.5 else -p, 0, zi, k, 'nu', (0, 0, 0.3, 1)); [self.flanc(F, s, -1.5 - (p - 1.5) * i / 3, -1.5 - (p - 1.5) * (i + 1) / 3, 0, zi, k, 'nu', (0, 0, 1, 1), 'dos') for i in range(3 if p > 1.5 else 0)]
            if ouvert and bout is not None: self.face([F.P(c - 14, 0, -prof - bout), F.P(c + 14, 0, -prof - bout), F.P(c + 14, 18, -prof - bout), F.P(c - 14, 18, -prof - bout)], F.v(0, 1), [_uv('dehors', x, y) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))], 'dos')
            elif not ouvert: self.pan(F, c - r, 0, c + r, zi + r * q, -p, 'galerie', (0.2, 0, 0.8, 0.8), 'dos')

    def lanterne(self, F, s, d, z, h=11.0):
        """Toit carré et lanternon des pavillons des guichets."""
        self.toit(F, s, d, 4.6, 4.6, z, [(0, 1.0), (h * 0.2, 0.75), (h * 0.5, 0.52)]); t = z + h * 0.5; self.plat(F, s - 2.4, s + 2.4, d - 2.4, d + 2.4, t, 1, 'plomb')
        self.boite(F, s - 1.5, s + 1.5, d - 1.5, d + 1.5, t, t + 1.0, 'plomb', 2.3, 'adgr'); [self.bloc(F, s + a - 0.16, s + a + 0.16, d + b - 0.16, d + b + 0.16, t + 1, t + 3.2, 'plomb', (0, 0, 0.2, 1), dos=True, dessus=False) for a in (-0.9, 0.9) for b in (-0.9, 0.9)]
        self.toit(F, s, d, 1.35, 1.35, t + 3.2, [(0, 1.0), (0.5, 0.95), (1.1, 0.7), (1.5, 0.35), (h * 0.22 + 1.2, 0.05)], 'plomb')
