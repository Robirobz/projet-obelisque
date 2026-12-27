"""Intérieur de la gare Saint-Lazare (lieu `lazare`, enfant de `havre`, docs/details-lazare.md).

Repère local : origine à la porte centrale (travée 7, nu extérieur d = -1,25), x le long de la façade vers l'est (-36..+36),
y entrant vers les voies (-4..+118), z en hauteur (sol à SLAB_H = 0,10 m comme le parvis de la cour de Rome).
Aucun programme de shader nouveau : `z-sol` (sol), `z-mur` / `z-mur-dos` (t38-vitres), `z-verre` (nappe-eau), `vcFlat`, `vcMetal`.
Aucune marque réelle ni logo ferroviaire (`docs/lieux/enseignes.md`)."""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import raccord as RA
from oeuvres import Metal
from repere import Repere, RepereLieu
from sol_lieu import FeuilleLieu
from zones_outils import SLAB_H, VERS_SOLEIL, Maille, Ombres, Relief, lin, webp

# --- Cotes principales (mètres, repère local) ---
X_HALL = 35.4                 # demi-largeur intérieure de la salle des pas perdus
Y_SUD = 0.55                  # face intérieure du mur sud (alignée sur les embrasures de havre)
Y_QUAI = 26.8                 # poutre de transition salle des pas perdus → quai transversal
Y_PORT = 40.4                 # ligne des portiques d'accès aux quais
Y_FIN = 116.0                 # fond des halles voyageurs (pignon nord vitré)
H_SUD = 14.4                  # imposte / corniche basse des fermes Polonceau
H_FAITE = 21.6                # faîtage de la grande verrière
H_QUAI = 11.4                 # plafond à caissons du quai transversal
Z0 = SLAB_H                   # niveau du sol marchable (0,10 m)

# Travées de la façade sud (15 arcades identiques à facade_gare.py : c0=-119.5, c1=-44.4, mid=-81.95)
PAS_BAIE = 75.1 / 15.0        # 5,0067 m
BAIE_L = 3.5                  # largeur libre d'une arcade
BAIE_H = 5.55                 # sommet du cintre des portes

# Deux trémies vers le niveau -1 (escalators + cœur commercial éclairé)
TREMIES = [(-20.2, 9.6, -6.4, 20.6), (6.4, 9.6, 20.2, 20.6)]
FOND_TREMIE = -4.6

# Palette architecturale (acier gris-bleu clair façon Saint-Lazare restaurée)
PIERRE = (228, 222, 209)
PIERRE_CLAIRE = (238, 233, 221)
PIERRE_OMBRE = (176, 169, 155)
ACIER = (84, 94, 106)
ACIER_CLAIR = (128, 138, 150)
FONTE = (68, 76, 86)
BOIS_BANC = (154, 110, 70)
BOIS_SOMBRE = (98, 70, 46)
INOX = (204, 210, 216)
CAOUTCHOUC = (32, 34, 38)
JAUNE_QUAI = (234, 200, 58)
ROUGE_BUTOIR = (182, 42, 38)
IVOIRE = (240, 236, 226)
OR = (224, 180, 88)

ATLAS_W, ATLAS_H = 1024, 1024
VERRE_W, VERRE_H = 256, 256

# Rectangles de l'atlas 1024×1024 (x0, y0, x1, y1 en pixels PIL, y=0 en haut)
SHOP_RECTS = [
    (0, 192, 256, 368), (256, 192, 512, 368), (512, 192, 768, 368), (768, 192, 1024, 368),
    (0, 368, 256, 544), (256, 368, 512, 544), (512, 368, 768, 544), (768, 368, 1024, 544),
]
KIOSQUE_RECTS = [(i * 128, 544, (i + 1) * 128, 672) for i in range(4)]
DEPART_RECT = (512, 544, 1024, 736)
SIGN_RECTS = [(i * 256, 736, (i + 1) * 256, 800) for i in range(4)]
CLOCK_RECT = (0, 800, 224, 1024)
BALLAST_RECT = (224, 800, 480, 1024)
QUAI_RECT = (480, 800, 736, 1024)
HORIZON_RECT = (736, 800, 1024, 1024)

_FONT_CACHE = {}
_FONT_PATHS_BOLD = (
    '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
    '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',
    '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf',
)
_FONT_PATHS_REG = (
    '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
    '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
    '/usr/share/fonts/truetype/freefont/FreeSans.ttf',
)


# ------------------------------------------------------------------ outils de dessin
def _font(size, bold=True):
    key = (int(size), bool(bold))
    if key in _FONT_CACHE:
        return _FONT_CACHE[key]
    paths = _FONT_PATHS_BOLD if bold else _FONT_PATHS_REG
    f = None
    for p in paths:
        try:
            f = ImageFont.truetype(p, int(size))
            break
        except OSError:
            continue
    if f is None:
        try:
            f = ImageFont.load_default(int(size))
        except TypeError:
            f = ImageFont.load_default()
    _FONT_CACHE[key] = f
    return f


def _fit_font(d, text, max_w, max_size, min_size=10, bold=True):
    """Choisit la plus grande police tenant proprement dans `max_w` pixels."""
    for sz in range(int(max_size), int(min_size) - 1, -1):
        f = _font(sz, bold=bold)
        if d.textlength(text, font=f) <= max_w:
            return f
    return _font(min_size, bold=bold)


def _quad(m, pts, n, uvs):
    """Ajoute un quad à une Maille `t38-vitres` (`aFen` nul)."""
    m.face(pts, n, uv=uvs)


def _rect_box(R, x0, y0, x1, y1, z0, z1, c, faces='hbsnoe'):
    R.bloc(x0, y0, x1, y1, z0, z1, c, faces)


def _m_barre(Mm, x0, y0, x1, y1, z0, z1, c, a, faces='hbsnoe'):
    """Boîte sur `vcMetal` incluant la face nord (`n`, absente d'`oeuvres.Metal.barre`)."""
    Mm.barre(x0, y0, x1, y1, z0, z1, c, a, faces.replace('n', ''))
    if 'n' in faces:
        Mm.quad(((x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)), [(0, 1, 0)] * 4, c, a)


def _solid(solides, x, y, hw, hh, tag, z):
    solides.append({'x': round(float(x), 2), 'y': round(float(y), 2), 'hw': round(float(hw), 2), 'hh': round(float(hh), 2), 'tag': tag, 'z': round(float(z), 2)})


def _uv_rect(px0, py0, px1, py1, W=ATLAS_W, H=ATLAS_H, pad=1.5):
    """Rectangle de pixels PIL (haut = 0) → UVs OpenGL (bas = 0)."""
    u0, u1 = (px0 + pad) / W, (px1 - pad) / W
    v0, v1 = 1.0 - (py1 - pad) / H, 1.0 - (py0 + pad) / H
    return (u0, v0), (u1, v0), (u1, v1), (u0, v1)


def _pane(m, pts, n, px0, py0, px1, py1, W=ATLAS_W, H=ATLAS_H, pad=1.5):
    """Plaque une zone de l'atlas en orientant automatiquement `u` dans le sens de lecture (droite du spectateur)."""
    u0, u1 = (px0 + pad) / W, (px1 - pad) / W
    v0, v1 = 1.0 - (py1 - pad) / H, 1.0 - (py0 + pad) / H
    if len(pts) == 4 and abs(n[2]) < 0.2:
        # Pour une face verticale de normale (nx, ny, 0), le vecteur droite vu de face est (-ny, nx)
        hx, hy = pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]
        if hx * (-n[1]) + hy * n[0] < 0:
            u0, u1 = u1, u0
        if pts[0][2] > pts[3][2]:
            v0, v1 = v1, v0
    _quad(m, pts, n, ((u0, v0), (u1, v0), (u1, v1), (u0, v1)))


class FeuilleLazare(FeuilleLieu):
    """Feuille de sol locale droite, d'un seul tenant (sans repli)."""
    def __init__(self, cadre, fond, taille=(256, 384)):
        x0, x1, y0, y1 = cadre
        self.repere, self.cote, self.pliee, self.tourne = None, None, False, False
        self.W, self.H = taille
        self.LX, self.LY = x1 - x0, y1 - y0
        self.X0, self.Y0 = x0, y0
        self.ech = max(self.LX / 213.0, self.LY / 344.0)
        self.x = np.broadcast_to(self.X0 + (np.arange(self.W) + 0.5) / self.W * self.LX, (self.H, self.W)).copy()
        self.y = np.broadcast_to((self.Y0 + (np.arange(self.H) + 0.5) / self.H * self.LY)[:, None], (self.H, self.W)).copy()
        self.rgb = np.empty((self.H, self.W, 3), np.float32)
        self.rgb[:] = fond
        self.masque = np.zeros((self.H, self.W, 4), np.uint8)
        self.masque[..., 2] = 255
        self.ombre = np.zeros((self.H, self.W), np.float32)

    def uv(self, x, y):
        return ((x - self.X0) / self.LX, (y - self.Y0) / self.LY)

    def rendre(self):
        plein, demi, masque = self.plans()
        self.plein, self.masq = plein, masque
        return self._cartes(plein, demi, masque, self.W, self.H)


# ------------------------------------------------------------------ textures
def _peindre_vitrine(d, x0, y0, w, h, bandeau, bg, fg, style, idx):
    """Une devanture lumineuse dans l'atlas : enseigne nette auto-ajustée en haut, vitrine éclairée en bas, silhouettes de produits."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(38, 42, 48))
    # Bandeau enseigne (haut)
    bh = max(28, int(h * 0.25))
    d.rectangle([x0 + 3, y0 + 3, x0 + w - 3, y0 + bh], fill=bg)
    d.rectangle([x0 + 3, y0 + bh - 3, x0 + w - 3, y0 + bh], fill=fg)
    f = _fit_font(d, bandeau, w - 20, int(bh * 0.54), min_size=10, bold=True)
    d.text((x0 + w // 2, y0 + (bh + 1) // 2), bandeau, fill=fg, font=f, anchor='mm')
    # Fond intérieur lumineux (effet boutique ouverte)
    vx0, vy0, vx1, vy1 = x0 + 6, y0 + bh + 5, x0 + w - 6, y0 + h - 6
    cols = {
        'pain': ((126, 86, 48), (248, 214, 152), (206, 154, 80)),
        'cafe': ((56, 72, 62), (238, 218, 178), (156, 114, 74)),
        'beignet': ((238, 232, 222), (238, 146, 172), (128, 82, 56)),
        'pharma': ((226, 242, 236), (42, 170, 108), (248, 252, 250)),
        'livres': ((76, 64, 54), (248, 206, 78), (206, 92, 56)),
        'tel': ((44, 48, 56), (255, 146, 44), (226, 234, 242)),
        'bazar': ((234, 228, 218), (224, 68, 60), (58, 138, 194)),
        'papet': ((242, 240, 234), (66, 148, 134), (236, 174, 56)),
        'billet': ((38, 62, 102), (236, 242, 250), (88, 162, 224)),
        'presse': ((66, 72, 84), (242, 232, 204), (204, 60, 56)),
        'fleurs': ((82, 106, 76), (236, 128, 156), (246, 208, 82)),
        'bistro': ((98, 38, 44), (248, 218, 148), (194, 156, 98)),
    }[style]
    d.rectangle([vx0, vy0, vx1, vy1], fill=cols[0])
    # Plafond éclairé de la boutique + spots ronds
    ceil_h = max(12, int((vy1 - vy0) * 0.14))
    d.rectangle([vx0, vy0, vx1, vy0 + ceil_h], fill=(250, 244, 226))
    n_spots = 4 if w >= 200 else 2
    for k in range(n_spots):
        lx = vx0 + int((vx1 - vx0) * (k + 0.5) / n_spots)
        d.ellipse([lx - 9, vy0 + 4, lx + 9, vy0 + ceil_h - 2], fill=(255, 252, 238))
    # Tablettes et articles
    n_rows = 2 if h < 140 else 3
    n_items = 7 if w >= 200 else 4
    span_y = max(24, vy1 - vy0 - ceil_h - 26)
    item_w = max(12, int((vx1 - vx0 - 24) / n_items) - 6)
    for r in range(n_rows):
        ry = vy0 + ceil_h + int(span_y * (r + 1) / (n_rows + 0.3))
        d.rectangle([vx0 + 4, ry, vx1 - 4, ry + 4], fill=(64, 60, 56))
        for j in range(n_items):
            px = vx0 + 10 + j * int((vx1 - vx0 - 20) / n_items)
            c = cols[1] if (j + r + idx) % 2 == 0 else cols[2]
            ih = 12 + ((j * 7 + r * 5) % 10)
            d.rectangle([px, ry - ih, min(vx1 - 6, px + item_w), ry], fill=c)
    # Croix pharmacie / pictogramme discret
    if style == 'pharma':
        cx, cy = (vx0 + vx1) // 2, vy0 + ceil_h + int(span_y * 0.45)
        d.rectangle([cx - 22, cy - 7, cx + 22, cy + 7], fill=(28, 178, 96))
        d.rectangle([cx - 7, cy - 22, cx + 7, cy + 22], fill=(28, 178, 96))
    # Comptoir / plinthe
    d.rectangle([vx0, vy1 - max(14, int(h * 0.11)), vx1, vy1], fill=(58, 54, 50))
    # Montants verticaux fins
    if w >= 200:
        for frac in (0.33, 0.67):
            mx = vx0 + int((vx1 - vx0) * frac)
            d.rectangle([mx - 2, vy0, mx + 2, vy1], fill=(42, 46, 52))
    else:
        mx = (vx0 + vx1) // 2
        d.rectangle([mx - 1, vy0, mx + 1, vy1], fill=(42, 46, 52))
    # Reflet doux diagonal sur la glace
    d.polygon([(vx0 + 10, vy0), (vx0 + 34, vy0), (vx0 + 8, vy1), (vx0, vy1)], fill=tuple(min(255, c + 24) for c in cols[0]))


def _texture_atlas():
    """Atlas 1024×1024 sRGB + masque 256×256 rugosité/métal (`t38-vitres`)."""
    im = Image.new('RGB', (ATLAS_W, ATLAS_H), PIERRE)
    d = ImageDraw.Draw(im)
    rng = np.random.RandomState(630)

    # 1) Pierre appareillée intérieure (x: 0..512, y: 0..192)
    d.rectangle([0, 0, 512, 192], fill=(228, 222, 210))
    for row in range(6):
        y0 = row * 32
        off = 32 if row % 2 else 0
        for col in range(-1, 9):
            x0 = col * 64 + off
            xa, xb = max(0, x0 + 1), min(511, x0 + 63)
            if xb < xa:
                continue
            tone = int(rng.randint(-7, 8))
            c = (228 + tone, 222 + tone, 210 + tone)
            d.rectangle([xa, y0 + 1, xb, y0 + 30], fill=c)
        d.line([(0, y0), (511, y0)], fill=(194, 186, 174), width=1)
    # Soubassement marbre gris-beige léger au bas du bloc pierre
    d.rectangle([0, 158, 511, 191], fill=(186, 180, 170))
    d.line([(0, 158), (511, 158)], fill=(148, 142, 132), width=2)

    # 2) Plafond à caissons ivoire lumineux du quai transversal (x: 512..1024, y: 0..192)
    d.rectangle([512, 0, 1023, 191], fill=(236, 232, 222))
    for cy in range(2):
        for cx in range(4):
            a, b = 512 + cx * 128 + 8, cy * 96 + 8
            d.rectangle([a, b, a + 112, b + 80], fill=(220, 214, 202), outline=(176, 168, 156), width=3)
            d.rectangle([a + 14, b + 12, a + 98, b + 68], fill=(246, 242, 234))
            d.rectangle([a + 24, b + 31, a + 88, b + 49], fill=(255, 250, 232))

    # 3) 8 grandes boutiques 256×176 chacune (2 rangs sur y: 192..544)
    specs = [
        ('PAULINO', (28, 24, 24), (248, 234, 202), 'pain'),
        ('STARBRICK', (24, 88, 62), (246, 242, 228), 'cafe'),
        ('CROQUIGNOLE', (244, 240, 232), (20, 112, 72), 'beignet'),
        ('PHARMACIE', (242, 248, 244), (22, 148, 86), 'pharma'),
        ('FRÉNAC', (26, 26, 28), (250, 218, 66), 'livres'),
        ('MANDARINE', (24, 24, 28), (255, 142, 38), 'tel'),
        ('HELMIA', (28, 22, 24), (250, 76, 66), 'bazar'),
        ('LYNX VOLANT', (244, 242, 236), (26, 28, 34), 'papet'),
    ]
    for i, (nom, bg, fg, st) in enumerate(specs):
        x0, y0, x1, y1 = SHOP_RECTS[i]
        _peindre_vitrine(d, x0, y0, x1 - x0, y1 - y0, nom, bg, fg, st, i)

    # 4) 4 kiosques / services (x: 0..512, y: 544..672, 128×128)
    kiosques = [
        ('BILLETTERIE', (26, 62, 116), (246, 248, 252), 'billet'),
        ('PRESSE', (42, 48, 58), (250, 216, 82), 'presse'),
        ('FLEURS', (44, 94, 58), (246, 242, 228), 'fleurs'),
        ('CAFÉ DU QUAI', (104, 30, 38), (248, 216, 130), 'bistro'),
    ]
    for i, (nom, bg, fg, st) in enumerate(kiosques):
        x0, y0, x1, y1 = KIOSQUE_RECTS[i]
        _peindre_vitrine(d, x0, y0, x1 - x0, y1 - y0, nom, bg, fg, st, i + 10)

    # Espace sous les kiosques (x: 0..512, y: 672..736) : bandeau sous-sol chaleureux "GALERIE BASSE -1"
    d.rectangle([0, 672, 511, 735], fill=(32, 44, 62))
    d.text((256, 704), '←  MÉTRO  •  GALERIE COMMERCIALE  -1  →', fill=(246, 218, 108), font=_fit_font(d, '←  MÉTRO  •  GALERIE COMMERCIALE  -1  →', 480, 20), anchor='mm')

    # 5) Grand panneau numérique DÉPARTS (x: 512..1024, y: 544..736)
    bx0, by0, bx1, by1 = DEPART_RECT
    d.rectangle([bx0, by0, bx1, by1], fill=(16, 26, 44))
    d.rectangle([bx0 + 4, by0 + 4, bx1 - 4, by0 + 38], fill=(26, 68, 132))
    d.text((bx0 + 16, by0 + 21), 'DÉPARTS  •  PROCHAINS TRAINS', fill=(252, 240, 202), font=_font(18, True), anchor='lm')
    d.text((bx1 - 14, by0 + 21), 'VOIE', fill=(224, 236, 252), font=_font(15, True), anchor='rm')
    rows = [
        ('14:26', 'ROUEN R.D.', "À L'HEURE", '04', (104, 238, 152)),
        ('14:31', 'LE HAVRE', "À L'HEURE", '08', (104, 238, 152)),
        ('14:34', 'VERSAILLES R.D.', 'À QUAI', '15', (255, 218, 84)),
        ('14:38', 'ST-GERMAIN', "À L'HEURE", '12', (104, 238, 152)),
        ('14:42', 'CAEN / CHERBOURG', '5 MIN', '02', (255, 156, 74)),
        ('14:47', 'ARGENTEUIL', "À L'HEURE", '19', (104, 238, 152)),
    ]
    f_hr = _font(17, True)
    f_dest = _font(17, True)
    f_st = _font(13, True)
    f_voie = _font(16, True)
    for r, (hr, dest, st, voie, col) in enumerate(rows):
        ry = by0 + 44 + r * 24
        d.rectangle([bx0 + 6, ry, bx1 - 6, ry + 21], fill=(24, 36, 58) if r % 2 == 0 else (18, 28, 46))
        d.text((bx0 + 14, ry + 11), hr, fill=(255, 218, 86), font=f_hr, anchor='lm')
        d.text((bx0 + 82, ry + 11), dest, fill=(250, 252, 255), font=f_dest, anchor='lm')
        d.text((bx0 + 340, ry + 11), st, fill=col, font=f_st, anchor='lm')
        d.rectangle([bx1 - 50, ry + 2, bx1 - 12, ry + 19], fill=(244, 248, 255))
        d.text((bx1 - 31, ry + 11), voie, fill=(16, 30, 56), font=f_voie, anchor='mm')

    # 6) Signalétique directionnelle suspendue (y: 736..800, 4 panneaux de 256×64)
    signs = [
        ('← VOIES 1 – 12', (24, 62, 122), (248, 250, 254)),
        ('VOIES 13 – 24 →', (24, 62, 122), (248, 250, 254)),
        ('↑ SORTIE COUR DE ROME', (30, 36, 44), (252, 218, 88)),
        ('M  MÉTRO  ↓', (24, 112, 82), (248, 250, 248)),
    ]
    for i, (txt, bg, fg) in enumerate(signs):
        sx0, sy0, sx1, sy1 = SIGN_RECTS[i]
        d.rectangle([sx0 + 2, sy0 + 2, sx1 - 2, sy1 - 2], fill=bg, outline=(206, 212, 220), width=2)
        d.text(((sx0 + sx1) // 2, (sy0 + sy1) // 2), txt, fill=fg, font=_fit_font(d, txt, 232, 20), anchor='mm')

    # 7) Cadran d'horloge monumentale (x: 0..224, y: 800..1024)
    cx0, cy0, cx1, cy1 = CLOCK_RECT
    cx, cy, R = (cx0 + cx1) // 2, (cy0 + cy1) // 2, 102
    d.rectangle([cx0, cy0, cx1 - 1, cy1 - 1], fill=(56, 64, 74))
    d.ellipse([cx - R - 8, cy - R - 8, cx + R + 8, cy + R + 8], fill=(196, 158, 82))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(248, 244, 234), outline=(44, 42, 38), width=4)
    for k in range(60):
        ang = math.radians(k * 6 - 90)
        r0 = R * (0.76 if k % 5 == 0 else 0.88)
        w = 6 if k % 15 == 0 else (4 if k % 5 == 0 else 2)
        d.line([(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * R * 0.94, cy + math.sin(ang) * R * 0.94)], fill=(26, 26, 28), width=w)
    f_num = _font(18, True)
    for lbl, deg in (('XII', 0), ('III', 90), ('VI', 180), ('IX', 270)):
        ang = math.radians(deg - 90)
        d.text((cx + math.cos(ang) * R * 0.62, cy + math.sin(ang) * R * 0.62), lbl, fill=(32, 30, 28), font=f_num, anchor='mm')
    # Aiguilles (14h22)
    for deg, lr, w in ((72, 0.50, 9), (132, 0.76, 5)):
        ang = math.radians(deg - 90)
        d.line([(cx - math.cos(ang) * 16, cy - math.sin(ang) * 16), (cx + math.cos(ang) * R * lr, cy + math.sin(ang) * R * lr)], fill=(22, 22, 24), width=w)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(196, 156, 72))

    # 8) Ballast & traverses des voies (x: 224..480, y: 800..1024)
    bx0, by0, bx1, by1 = BALLAST_RECT
    bw, bh = bx1 - bx0, by1 - by0
    b = np.full((bh, bw, 3), 116, np.int16)
    b += rng.randint(-26, 27, (bh, bw, 1))
    b[..., 0] += rng.randint(-6, 7, (bh, bw))
    b[..., 2] += rng.randint(-6, 7, (bh, bw))
    im.paste(Image.fromarray(b.clip(40, 210).astype(np.uint8), 'RGB'), (bx0, by0))
    for k in range(14):
        sy = by0 + k * 16 + 4
        d.rectangle([bx0 + 16, sy, bx1 - 16, sy + 7], fill=(86, 70, 56))

    # 9) Quais béton à bande podotactile jaune (x: 480..736, y: 800..1024)
    qx0, qy0, qx1, qy1 = QUAI_RECT
    qw, qh = qx1 - qx0, qy1 - qy0
    q = np.full((qh, qw, 3), 162, np.int16)
    q += rng.randint(-8, 9, (qh, qw, 1))
    im.paste(Image.fromarray(q.clip(110, 220).astype(np.uint8), 'RGB'), (qx0, qy0))
    d.rectangle([qx0, qy0, qx0 + 22, qy1 - 1], fill=(234, 200, 62))
    d.rectangle([qx1 - 22, qy0, qx1 - 1, qy1 - 1], fill=(234, 200, 62))
    for k in range(4):
        d.line([(qx0, qy0 + k * 56), (qx1 - 1, qy0 + k * 56)], fill=(136, 134, 128), width=2)

    # 10) Bande d'horizon lointain claire (x: 736..1024, y: 800..1024) — pierre parisienne très pâle
    hx0, hy0, hx1, hy1 = HORIZON_RECT
    d.rectangle([hx0, hy0, hx1 - 1, hy1 - 1], fill=(214, 210, 202))
    for k in range(8):
        xx = hx0 + k * 36
        d.rectangle([xx + 4, hy0 + 40, xx + 30, hy1 - 1], fill=(202, 198, 190))

    # Masque rugosité/métal (RGBA, R=1, G=rugosité, B=métal) — pierre mate, vitrines satinées
    mk = np.zeros((256, 256, 4), np.uint8)
    mk[..., 0] = 255
    mk[..., 1] = 216   # pierre mate
    mk[..., 2] = 0
    mk[..., 3] = 255
    # Vitrines plus satinées (y PIL 192..544 → lignes 48..136)
    mk[48:136, :, 1] = 108
    # Kiosques, écrans & horloge lisses
    mk[136:184, :, 1] = 84
    mk[184:200, :, 1] = 96
    mk[200:256, 0:56, 1] = 90

    t_atlas = dict(nom='atlas', l=ATLAS_W, h=ATLAS_H, c=0, data=webp(np.ascontiguousarray(np.asarray(im)[::-1]), 90), rep=0, aniso=8, srgb=1, type='image/webp')
    t_mask = dict(nom='atlas-m', l=256, h=256, c=4, data=np.ascontiguousarray(mk[::-1]).tobytes(), plans=1, rep=0, aniso=1, srgb=0)
    return t_atlas, t_mask


def _texture_verre():
    """Texture RGBA 256×256 pour `z-verre` (`nappe-eau`, double face, sans éclairage)."""
    im = Image.new('RGBA', (VERRE_W, VERRE_H), (206, 224, 236, 68))
    d = ImageDraw.Draw(im)
    # Moitié haute (y PIL 0..128) : grande verrière zénithale lumineuse à fins meneaux acier clair
    yy, xx = np.mgrid[0:128, 0:256]
    grad = 0.78 + 0.22 * (1.0 - yy / 128.0)
    pane_x = ((xx % 64) < 3) | ((xx % 64) > 61)
    pane_y = ((yy % 64) < 3) | ((yy % 64) > 61)
    sky = np.zeros((128, 256, 4), np.uint8)
    sky[..., 0] = (220 * grad + 26).clip(0, 255)
    sky[..., 1] = (232 * grad + 20).clip(0, 255)
    sky[..., 2] = (244 * grad + 10).clip(0, 255)
    sky[..., 3] = 128
    mull = pane_x | pane_y
    sky[mull] = (92, 102, 114, 225)
    im.paste(Image.fromarray(sky, 'RGBA'), (0, 0))

    # Moitié basse (y PIL 128..256) : garde-corps vitré bleuté clair + éclats obliques
    y2, x2 = np.mgrid[0:128, 0:256]
    gl = np.exp(-(((x2 / 256.0 + 0.35 * y2 / 128.0) % 0.65 - 0.32) / 0.065) ** 2)
    bal = np.zeros((128, 256, 4), np.uint8)
    bal[..., 0] = (176 + 50 * gl).clip(0, 255)
    bal[..., 1] = (202 + 40 * gl).clip(0, 255)
    bal[..., 2] = (216 + 32 * gl).clip(0, 255)
    bal[..., 3] = (58 + 42 * gl).clip(0, 255)
    im.paste(Image.fromarray(bal, 'RGBA'), (0, 128))
    d.rectangle([0, 128, 255, 134], fill=(196, 204, 210, 225))
    return dict(nom='verre', l=VERRE_W, h=VERRE_H, c=0, data=webp(np.ascontiguousarray(np.asarray(im)[::-1]), 90), rep=1, aniso=4, srgb=1, type='image/webp')


# ------------------------------------------------------------------ sol (granit clair + soleil)
def _peindre_sol():
    """Granit beige-gris clair peint proprement (sans damier diagonal `grand`), bandes de guidage, ballast sombre, soleil d'après-midi."""
    cadre = (-40.0, 40.0, -6.0, 120.0)
    Fe = FeuilleLazare(cadre, (212, 206, 196), (512, 768))
    X, Y = Fe.x, Fe.y
    rng = np.random.RandomState(42)

    # Hall + quai transversal : granit clair finement calepiné
    hall = Y <= Y_PORT + 0.5
    Fe.rgb[hall] = np.array([214.0, 208.0, 196.0])
    # Dalles rectangulaires architecturales 1,6 × 0,8 m avec joints très doux
    u_d, v_d = (X + 40.0) / 1.6, (Y + 6.0) / 0.8
    tx, ty = np.floor(u_d), np.floor(v_d)
    fu, fv = u_d - tx, v_d - ty
    h = np.sin(tx * 12.9898 + ty * 78.233) * 43758.5453
    h -= np.floor(h)
    Fe.rgb[hall] += ((h[hall] - 0.5) * 9.0)[..., None]
    joint = hall & ((fu < 0.045) | (fv < 0.065))
    Fe.rgb[joint] *= 0.91

    # Micro-grain minéral très discret
    grain = rng.randint(-3, 4, (Fe.H, Fe.W, 1)).astype(np.float32)
    Fe.rgb[hall] += grain[hall]

    # Bandes architecturales plus sombres structurant la circulation (axe central & pourtour trémies)
    bande = hall & (
        (np.abs(np.abs(X) - 6.0) < 0.42)
        | (np.abs(Y - Y_QUAI) < 0.60)
        | (np.abs(Y - 8.8) < 0.32)
        | (np.abs(Y - 21.4) < 0.32)
        | (np.abs(X) > X_HALL - 2.6)
    )
    Fe.rgb[bande] *= 0.84

    # Masque neutre (désactive le motif procédural diagonal `grand` de sol.ts)
    Fe.masque[:] = (0, 0, 255, 0)

    # Zone des voies : ballast gris-brun sombre
    voies = Y > Y_PORT + 0.5
    Fe.rgb[voies] = np.array([104.0, 100.0, 96.0]) + rng.randint(-10, 11, (voies.sum(), 1))

    # Ombres cuites : lumière douce sous la verrière, ombres des fermes, flaques de soleil chaud
    Fe.ombre[:] = 0.22
    # Sous la grande verrière : très lumineux (bandes de soleil filtrées par les fermes tous les 5 m)
    sous_verr = (Y > 1.2) & (Y < Y_QUAI - 0.5) & (np.abs(X) < X_HALL - 1.5)
    truss_sh = np.abs(((X + 2.5) % 5.0) - 2.5) < 0.50
    Fe.ombre[sous_verr] = np.where(truss_sh[sous_verr], 0.26, 0.03)
    # Rayons de soleil passant par les 3 portes sud ouvertes
    for bx in (-PAS_BAIE, 0.0, PAS_BAIE):
        porte_sun = (Y > -5.0) & (Y < 8.8) & (np.abs(X - bx - (Y * 0.2)) < 1.85)
        Fe.ombre[porte_sun] = 0.0
        Fe.rgb[porte_sun] *= np.array([1.05, 1.02, 0.96])
    # Quai transversal : légèrement plus ombragé sous le plafond à caissons (mais plus clair qu'en v1)
    quai = (Y >= Y_QUAI - 0.5) & (Y <= Y_PORT + 0.5)
    Fe.ombre[quai] = 0.30
    # Ombres douces le long des murs est/ouest
    bord = (np.abs(X) > X_HALL - 2.4) & hall
    Fe.ombre[bord] = np.maximum(Fe.ombre[bord], 0.42)
    # Lissage léger
    im_o = Image.fromarray((np.clip(Fe.ombre, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.0))
    Fe.ombre = np.asarray(im_o, np.float32) / 255.0
    return Fe


def _mailler_sol(Fe):
    """Dalle à SLAB_H = 0,10 m percée pour les deux trémies d'escalators + sol des voies à z = 0,0 m."""
    sol = Maille({'position': 3, 'normal': 3, 'uv': 2})
    def rect(x0, y0, x1, y1, z=Z0):
        if x1 - x0 < 0.05 or y1 - y0 < 0.05: return
        sol.face([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], (0, 0, 1), uv=[Fe.uv(x0, y0), Fe.uv(x1, y0), Fe.uv(x1, y1), Fe.uv(x0, y1)])

    # Sas d'entrée (y: -4.2..0.6)
    rect(-7.8, -4.2, 7.8, Y_SUD + 0.1)
    # Découpe en grille propre autour des deux trémies (-20.2..-6.4 et 6.4..20.2, y: 9.6..20.6)
    xs = [-X_HALL - 0.8, -20.2, -6.4, 6.4, 20.2, X_HALL + 0.8]
    ys = [Y_SUD, 9.6, 20.6, Y_PORT + 0.3]
    trous = {(1, 1), (3, 1)}
    for j, (ya, yb) in enumerate(zip(ys, ys[1:])):
        for i, (xa, xb) in enumerate(zip(xs, xs[1:])):
            if (i, j) not in trous:
                rect(xa, ya, xb, yb)
    # Zone voies / ballast (y: 40.4..118.0) en contrebas léger
    rect(-X_HALL - 1.5, Y_PORT + 0.2, X_HALL + 1.5, Y_FIN + 2.0, 0.0)
    return sol


# ------------------------------------------------------------------ géométrie de la gare
def _salle_des_pas_perdus(R, V, M, Mm, G, solides):
    """Mur sud percé des 15 travées (3 ouvertes), murs est/ouest à boutiques & mezzanines, charpente Polonceau & verrière."""
    # --- 1) Mur sud (face intérieure des 15 travées) ---
    # La façade est à y = 0 (nu extérieur) .. y = Y_SUD (0,55) ; les trois baies ouvertes sont i = 6, 7, 8 (axes -5,007 ; 0 ; +5,007).
    ouvertes = {6, 7, 8}
    x_start = -7.5 * PAS_BAIE
    for i in range(15):
        xc = x_start + (i + 0.5) * PAS_BAIE
        xl, xr = xc - PAS_BAIE / 2, xc + PAS_BAIE / 2
        bl, br = xc - BAIE_L / 2, xc + BAIE_L / 2
        # Piles gauche/droite de chaque travée
        _pane(M, [(xl, Y_SUD, Z0), (bl, Y_SUD, Z0), (bl, Y_SUD, 6.4), (xl, Y_SUD, 6.4)], (0, 1, 0), 0, 0, 128, 192)
        _pane(M, [(br, Y_SUD, Z0), (xr, Y_SUD, Z0), (xr, Y_SUD, 6.4), (br, Y_SUD, 6.4)], (0, 1, 0), 0, 0, 128, 192)
        # Linteau au-dessus de la baie
        _pane(M, [(bl, Y_SUD, BAIE_H), (br, Y_SUD, BAIE_H), (br, Y_SUD, 6.4), (bl, Y_SUD, 6.4)], (0, 1, 0), 0, 0, 128, 64)
        if i in ouvertes:
            # Embrasures de pierre traversantes jusqu'à y = 0 (raccord sans fente avec havre)
            for s, xb in ((-1, bl), (1, br)):
                R.plan([(xb, 0.0, Z0), (xb, Y_SUD, Z0), (xb, Y_SUD, BAIE_H), (xb, 0.0, BAIE_H)], PIERRE, (-s, 0, 0))
            R.plan([(bl, 0.0, BAIE_H), (br, 0.0, BAIE_H), (br, Y_SUD, BAIE_H), (bl, Y_SUD, BAIE_H)], PIERRE_OMBRE, (0, 0, -1))
            # Imposte vitrée haute (z: 3.32..5.55) pour le cadre de porte
            R.bloc(bl, Y_SUD - 0.14, br, Y_SUD, 3.32, 3.44, ACIER, 'hbno')
            _pane(G, [(bl, Y_SUD - 0.06, 3.44), (br, Y_SUD - 0.06, 3.44), (br, Y_SUD - 0.06, BAIE_H), (bl, Y_SUD - 0.06, BAIE_H)], (0, 1, 0), 0, 132, 256, 256, VERRE_W, VERRE_H)
            # Montants fins verticaux de porte (les vantaux sont repliés dans havre)
            for xb in (bl + 0.06, br - 0.06):
                R.bloc(xb - 0.05, Y_SUD - 0.12, xb + 0.05, Y_SUD, Z0, 3.32, ACIER, 'oe')
        else:
            # Baies fermées latérales : vitrage clair bleu-gris reflétant la lumière du parvis
            _pane(G, [(bl, Y_SUD - 0.08, Z0 + 0.1), (br, Y_SUD - 0.08, Z0 + 0.1), (br, Y_SUD - 0.08, BAIE_H), (bl, Y_SUD - 0.08, BAIE_H)], (0, 1, 0), 0, 132, 256, 256, VERRE_W, VERRE_H)
            # Meneaux en acier
            for xb in (bl + 0.06, xc, br - 0.06):
                R.bloc(xb - 0.05, Y_SUD - 0.06, xb + 0.05, Y_SUD + 0.02, Z0, BAIE_H, ACIER, 'no')
            R.bloc(bl, Y_SUD - 0.06, br, Y_SUD + 0.02, 2.75, 2.86, ACIER, 'hn')
            # Pilier solide implicite : hors de l'aire principale (y=0.55 < aire 1.0)
        # Étage galerie (z: 6.4..14.4) : bandeau pierre, grandes verrières hautes et pilastres
        _pane(M, [(xl, Y_SUD, 6.4), (xr, Y_SUD, 6.4), (xr, Y_SUD, 7.9), (xl, Y_SUD, 7.9)], (0, 1, 0), 0, 0, 256, 64)
        _pane(M, [(xl, Y_SUD, 12.2), (xr, Y_SUD, 12.2), (xr, Y_SUD, H_SUD), (xl, Y_SUD, H_SUD)], (0, 1, 0), 0, 0, 256, 80)
        _pane(M, [(xl, Y_SUD, 7.9), (xc - 1.5, Y_SUD, 7.9), (xc - 1.5, Y_SUD, 12.2), (xl, Y_SUD, 12.2)], (0, 1, 0), 0, 0, 96, 152)
        _pane(M, [(xc + 1.5, Y_SUD, 7.9), (xr, Y_SUD, 7.9), (xr, Y_SUD, 12.2), (xc + 1.5, Y_SUD, 12.2)], (0, 1, 0), 0, 0, 96, 152)
        # Verrière d'étage
        _pane(G, [(xc - 1.5, Y_SUD - 0.05, 7.9), (xc + 1.5, Y_SUD - 0.05, 7.9), (xc + 1.5, Y_SUD - 0.05, 12.2), (xc - 1.5, Y_SUD - 0.05, 12.2)], (0, 1, 0), 0, 0, 256, 128, VERRE_W, VERRE_H)
        R.bloc(xc - 0.04, Y_SUD - 0.02, xc + 0.04, Y_SUD + 0.06, 7.9, 12.2, ACIER, 'n')
        # Pilastre cannelé entre travées
        R.bloc(xl - 0.36, Y_SUD, xl + 0.36, Y_SUD + 0.28, 6.4, H_SUD, PIERRE_CLAIRE, 'noeh')
    # Corniche filante sud
    R.bloc(-X_HALL - 0.5, Y_SUD, X_HALL + 0.5, Y_SUD + 0.52, 6.3, 6.75, PIERRE_CLAIRE, 'hbn')
    R.bloc(-X_HALL - 0.5, Y_SUD, X_HALL + 0.5, Y_SUD + 0.45, H_SUD - 0.55, H_SUD, PIERRE_CLAIRE, 'bn')
    # Solides des deux piles intérieures séparant les baies 6/7 et 7/8
    for sx in (-PAS_BAIE / 2, PAS_BAIE / 2):
        _solid(solides, sx, 0.32, 0.76, 0.55, 'zone-mur', 6.0)
    # Raccords pleins pour fermer le mur sud à l'est et l'ouest des 15 travées (aucun vide)
    for sg in (-1, 1):
        R.bloc(min(sg * 37.55, sg * (X_HALL + 1.0)), 0.0, max(sg * 37.55, sg * (X_HALL + 1.0)), Y_SUD, Z0, H_SUD, PIERRE, 'noeh')
    # Tympan triangulaire sud sous la charpente Polonceau fermé
    R.plan([(-X_HALL, Y_SUD, H_SUD), (X_HALL, Y_SUD, H_SUD), (X_HALL, Y_SUD, H_SUD + 0.4), (-X_HALL, Y_SUD, H_SUD + 0.4)], PIERRE_CLAIRE, (0, 1, 0))

    # --- 2) Murs est et ouest : boutiques rez-de-chaussée, mezzanine niveau +1 vitrée, pierre haute ---
    west_shops = [(2.0, 9.8, 0), (10.4, 18.2, 1), (18.8, 26.2, 2), (28.0, 36.2, 3)]   # Paulino, Starbrick, Croquignole, Pharmacie
    east_shops = [(2.0, 9.8, 4), (10.4, 18.2, 5), (18.8, 26.2, 6), (28.0, 36.2, 7)]   # Frénac, Mandarine, Helmia, Lynx Volant
    for side, shops in ((-1, west_shops), (1, east_shops)):
        xw = side * X_HALL
        nx = -side
        # Mur plein en pierre du fond (z: 0..H_SUD)
        _pane(M, [(xw, Y_SUD, Z0), (xw, Y_QUAI, Z0), (xw, Y_QUAI, H_SUD), (xw, Y_SUD, H_SUD)], (nx, 0, 0), 0, 0, 512, 192)
        _pane(M, [(xw, Y_QUAI, Z0), (xw, Y_PORT + 0.6, Z0), (xw, Y_PORT + 0.6, H_QUAI), (xw, Y_QUAI, H_QUAI)], (nx, 0, 0), 0, 0, 256, 192)
        # Devantures commerciales
        for y0, y1, idx in shops:
            sx = xw + nx * 0.14
            rx0, ry0, rx1, ry1 = SHOP_RECTS[idx]
            _pane(M, [(sx, y0, Z0), (sx, y1, Z0), (sx, y1, 4.9), (sx, y0, 4.9)], (nx, 0, 0), rx0, ry0, rx1, ry1)
            # Encadrement acier sombre
            R.bloc(min(xw, sx + nx * 0.12), y0 - 0.15, max(xw, sx + nx * 0.12), y0 + 0.15, Z0, 5.1, ACIER, 'n')
            R.bloc(min(xw, sx + nx * 0.12), y1 - 0.15, max(xw, sx + nx * 0.12), y1 + 0.15, Z0, 5.1, ACIER, 's')
            R.bloc(min(xw, sx + nx * 0.16), y0 - 0.15, max(xw, sx + nx * 0.16), y1 + 0.15, 4.9, 5.2, ACIER, 'hb' + ('e' if nx > 0 else 'o'))
        # Mezzanine niveau +1 (coursive vitrée de y = 1 à y = 26.5, hauteur dalle z = 5.9..6.35)
        xm = xw + nx * 3.0
        R.bloc(min(xw, xm), Y_SUD, max(xw, xm), Y_QUAI, 5.85, 6.25, PIERRE_CLAIRE, 'hb' + ('e' if nx > 0 else 'o'))
        # Garde-corps vitré mezzanine + main courante inox
        _pane(G, [(xm, Y_SUD + 0.4, 6.25), (xm, Y_QUAI - 0.4, 6.25), (xm, Y_QUAI - 0.4, 7.35), (xm, Y_SUD + 0.4, 7.35)], (nx, 0, 0), 0, 132, 256, 256, VERRE_W, VERRE_H)
        Mm.barre(xm - 0.06, Y_SUD + 0.4, xm + 0.06, Y_QUAI - 0.4, 7.32, 7.40, INOX, 0.85, 'hsn' + ('e' if nx > 0 else 'o'))
        # Petites boutiques / baies éclairées au niveau +1
        for k in range(3):
            ya, yb = 2.5 + k * 7.8, 9.2 + k * 7.8
            rx0, ry0, rx1, ry1 = SHOP_RECTS[k + (4 if side > 0 else 0)]
            _pane(M, [(xw + nx * 0.12, ya, 6.25), (xw + nx * 0.12, yb, 6.25), (xw + nx * 0.12, yb, 10.6), (xw + nx * 0.12, ya, 10.6)], (nx, 0, 0), rx0, ry0, rx1, ry1)
        # Bandeaux lumineux sous mezzanine
        for k in range(4):
            ya = 3.0 + k * 6.0
            _m_barre(Mm, min(xw, xm - nx * 0.6), ya, max(xw, xm - nx * 0.6), ya + 2.4, 5.80, 5.85, (255, 244, 214), 2.0, 'b')
        # Tympan est/ouest triangulaire sous la verrière Polonceau
        R.plan([(xw, Y_SUD, H_SUD), (xw, Y_QUAI, H_SUD), (xw, (Y_SUD + Y_QUAI) / 2, H_FAITE)], PIERRE_CLAIRE, (nx, 0, 0))
        _pane(G, [(xw + nx * 0.12, Y_SUD + 2.0, H_SUD + 0.4), (xw + nx * 0.12, Y_QUAI - 2.0, H_SUD + 0.4), (xw + nx * 0.12, (Y_SUD + Y_QUAI) / 2, H_FAITE - 0.6)], (nx, 0, 0), 0, 0, 256, 128, VERRE_W, VERRE_H)

    # --- 3) Deux kiosques d'information / billetterie / presse sur les côtés de la nef ---
    kiosque_pos = [(-31.8, 15.0, 0, 1), (31.8, 15.0, 2, 3)]
    for kx, ky, tex_f, tex_b in kiosque_pos:
        hw, hh, hk = 2.4, 2.2, 3.3
        _solid(solides, kx, ky, hw + 0.08, hh + 0.08, 'zone-kiosque', hk + 0.3)
        # Toit/bandeau acier + luminaire chaud dessous
        R.bloc(kx - hw - 0.25, ky - hh - 0.25, kx + hw + 0.25, ky + hh + 0.25, hk - 0.35, hk, ACIER, 'hbsnoe')
        _m_barre(Mm, kx - hw + 0.3, ky - hh + 0.3, kx + hw - 0.3, ky + hh - 0.3, hk - 0.4, hk - 0.35, (255, 244, 212), 2.0, 'b')
        # 4 faces texturées
        kf = KIOSQUE_RECTS[tex_f]
        kb = KIOSQUE_RECTS[tex_b]
        _pane(M, [(kx - hw, ky - hh, Z0), (kx + hw, ky - hh, Z0), (kx + hw, ky - hh, hk - 0.35), (kx - hw, ky - hh, hk - 0.35)], (0, -1, 0), *kf)
        _pane(M, [(kx + hw, ky + hh, Z0), (kx - hw, ky + hh, Z0), (kx - hw, ky + hh, hk - 0.35), (kx + hw, ky + hh, hk - 0.35)], (0, 1, 0), *kb)
        _pane(M, [(kx - hw, ky + hh, Z0), (kx - hw, ky - hh, Z0), (kx - hw, ky - hh, hk - 0.35), (kx - hw, ky + hh, hk - 0.35)], (-1, 0, 0), *kb)
        _pane(M, [(kx + hw, ky - hh, Z0), (kx + hw, ky + hh, Z0), (kx + hw, ky + hh, hk - 0.35), (kx + hw, ky - hh, hk - 0.35)], (1, 0, 0), *kf)

    # --- 4) Charpente métallique Polonceau restaurée + Grande verrière zénithale ---
    ym = (Y_SUD + Y_QUAI) / 2
    def _barre_diag(p0, p1, e, c):
        """Poutre fine rectangulaire entre p0 et p1."""
        dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
        L = math.sqrt(dx * dx + dy * dy + dz * dz) or 1.0
        # Vecteur transverse en y/z dans le plan de la ferme (x fixe)
        ny, nz = -dz / L * e, dy / L * e
        for s in (-1, 1):
            R.plan([(p0[0] + s * e, p0[1] - ny, p0[2] - nz), (p0[0] + s * e, p0[1] + ny, p0[2] + nz),
                    (p1[0] + s * e, p1[1] + ny, p1[2] + nz), (p1[0] + s * e, p1[1] - ny, p1[2] - nz)], c, (s, 0, 0))
        R.plan([(p0[0] - e, p0[1] - ny, p0[2] - nz), (p0[0] + e, p0[1] - ny, p0[2] - nz),
                (p1[0] + e, p1[1] - ny, p1[2] - nz), (p1[0] - e, p1[1] - ny, p1[2] - nz)], c, (0, -ny, -nz))

    xs_fermes = [x_start + i * PAS_BAIE for i in range(1, 15)]
    for x in xs_fermes:
        a = (x, Y_SUD, H_SUD)
        b = (x, Y_QUAI, H_SUD)
        c = (x, ym, H_FAITE)
        # Deux arbalétriers
        _barre_diag(a, c, 0.24, ACIER)
        _barre_diag(b, c, 0.24, ACIER)
        # Poinçons Polonceau perpendiculaires aux versants
        ml = (x, (Y_SUD + ym) / 2, (H_SUD + H_FAITE) / 2)
        mr = (x, (Y_QUAI + ym) / 2, (H_SUD + H_FAITE) / 2)
        pl = (x, ml[1] + 1.4, ml[2] - 2.6)
        pr = (x, mr[1] - 1.4, mr[2] - 2.6)
        mc = (x, ym, H_SUD + 1.8)
        _barre_diag(ml, pl, 0.14, ACIER)
        _barre_diag(mr, pr, 0.14, ACIER)
        # Tirants de ferme Polonceau (en V + entrait retroussé)
        _barre_diag(a, pl, 0.08, ACIER_CLAIR)
        _barre_diag(pl, c, 0.08, ACIER_CLAIR)
        _barre_diag(b, pr, 0.08, ACIER_CLAIR)
        _barre_diag(pr, c, 0.08, ACIER_CLAIR)
        _barre_diag(pl, mc, 0.08, ACIER_CLAIR)
        _barre_diag(pr, mc, 0.08, ACIER_CLAIR)
        _barre_diag(c, mc, 0.10, ACIER)

    # Pannes longitudinales reliant les fermes
    for t in (0.0, 0.35, 0.7, 1.0):
        z = H_SUD + (H_FAITE - H_SUD) * t
        for y in ({Y_SUD + (ym - Y_SUD) * t, Y_QUAI - (Y_QUAI - ym) * t}):
            R.bloc(-X_HALL, y - 0.1, X_HALL, y + 0.1, z - 0.16, z + 0.06, ACIER, 'bns')

    # Verrière zénithale translucide (deux grands pans vitrés sur z-verre)
    for y0, n in ((Y_SUD, (0, 0.45, -0.89)), (Y_QUAI, (0, -0.45, -0.89))):
        pts = [(-X_HALL, y0, H_SUD + 0.25), (X_HALL, y0, H_SUD + 0.25), (X_HALL, ym, H_FAITE + 0.25), (-X_HALL, ym, H_FAITE + 0.25)]
        G.face(pts, n, uv=[(0, 0.52), (10, 0.52), (10, 0.98), (0, 0.98)])


def _tremies(R, Mm, G, M, solides):
    """Deux puits de lumière vers le niveau -1 (métro / galerie basse) : escaliers mécaniques croisés, boutiques éclairées, garde-corps vitrés."""
    for x0, y0, x1, y1 in TREMIES:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        hw, hh = (x1 - x0) / 2, (y1 - y0) / 2
        # Solide de la trémie (empêche de tomber dans la fosse)
        _solid(solides, cx, cy, hw, hh, 'zone-pavillon', 1.15)
        # Fond niveau -1 éclairé
        R.plan([(x0, y0, FOND_TREMIE), (x1, y0, FOND_TREMIE), (x1, y1, FOND_TREMIE), (x0, y1, FOND_TREMIE)], (188, 184, 174), (0, 0, 1))
        # Quadrillage discret au niveau -1
        for k in range(1, 4):
            yk = y0 + (y1 - y0) * k / 4
            R.plan([(x0, yk - 0.12, FOND_TREMIE + 0.02), (x1, yk - 0.12, FOND_TREMIE + 0.02), (x1, yk + 0.12, FOND_TREMIE + 0.02), (x0, yk + 0.12, FOND_TREMIE + 0.02)], (146, 142, 134), (0, 0, 1))
        # Parois de la fosse : dalle supérieure grise + bandeau galerie -1 + vitrines chaleureuses niveau -1
        for k_side, (p0, p1, n) in enumerate((((x0, y0), (x1, y0), (0, 1, 0)), ((x1, y1), (x0, y1), (0, -1, 0)), ((x0, y1), (x0, y0), (1, 0, 0)), ((x1, y0), (x1, y1), (-1, 0, 0)))):
            # Dalle de bordure (z: -0.55..Z0)
            R.plan([(*p0, -0.55), (*p1, -0.55), (*p1, Z0), (*p0, Z0)], (158, 156, 152), n)
            # Bandeau directionnel niveau -1 (sur les grands côtés sud/nord)
            if k_side in (0, 1):
                _pane(M, [(*p0, -1.35), (*p1, -1.35), (*p1, -0.55), (*p0, -0.55)], n, 0, 672, 512, 736)
                z_top_shop = -1.35
            else:
                z_top_shop = -0.55
            # Mur de boutiques niveau -1 (deux devantures côte à côte ou une grande)
            idx = (4 if cx < 0 else 1) if k_side % 2 == 0 else (5 if cx < 0 else 2)
            _pane(M, [(*p0, FOND_TREMIE), (*p1, FOND_TREMIE), (*p1, z_top_shop), (*p0, z_top_shop)], n, *SHOP_RECTS[idx])
        # Colonnes structurales en acier apparent aux angles de la trémie (montant du -1 vers la mezzanine)
        for px in (x0 + 0.18, x1 - 0.18):
            for py in (y0 + 0.18, y1 - 0.18):
                _m_barre(Mm, px - 0.22, py - 0.22, px + 0.22, py + 0.22, FOND_TREMIE, Z0 + 1.1, ACIER, 0.45, 'snoe')
        # Garde-corps vitré (z: Z0..Z0+1.06) et main courante inox tout autour
        for (ax, ay), (bx, by), n in (((x0, y0), (x1, y0), (0, -1, 0)), ((x0, y1), (x1, y1), (0, 1, 0)), ((x0, y0), (x0, y1), (-1, 0, 0)), ((x1, y0), (x1, y1), (1, 0, 0))):
            G.face([(ax, ay, Z0 + 0.08), (bx, by, Z0 + 0.08), (bx, by, Z0 + 1.02), (ax, ay, Z0 + 1.02)], n, uv=[(0, 0.04), (3, 0.04), (3, 0.46), (0, 0.46)])
            _m_barre(Mm, min(ax, bx) - 0.05, min(ay, by) - 0.05, max(ax, bx) + 0.05, max(ay, by) + 0.05, Z0 + 1.0, Z0 + 1.08, INOX, 0.88, 'hsnoe')
            # Plinthe acier au ras du sol
            _m_barre(Mm, min(ax, bx) - 0.07, min(ay, by) - 0.07, max(ax, bx) + 0.07, max(ay, by) + 0.07, Z0, Z0 + 0.10, ACIER, 0.5, 'hsnoe')
        # Deux paires d'escaliers mécaniques croisés en inox et marches sombres
        for off, sens in ((-2.4, 1), (2.4, -1)):
            ex0, ex1 = cx + off - 0.68, cx + off + 0.68
            ey_haut = y0 + 0.6 if sens > 0 else y1 - 0.6
            ey_bas = y1 - 0.8 if sens > 0 else y0 + 0.8
            steps = 12
            for k in range(steps):
                t0, t1 = k / steps, (k + 1) / steps
                ya, yb = ey_haut + (ey_bas - ey_haut) * t0, ey_haut + (ey_bas - ey_haut) * t1
                za = Z0 - (Z0 - FOND_TREMIE) * t0
                Mm.quad([(ex0, ya, za), (ex1, ya, za), (ex1, yb, za), (ex0, yb, za)], [(0, 0, 1)] * 4, (64, 68, 72), 0.2)
            # Flancs inox et mains courantes noires
            for sx in (ex0 - 0.12, ex1):
                Mm.quad([(sx, ey_haut, Z0), (sx, ey_bas, FOND_TREMIE), (sx, ey_bas, FOND_TREMIE + 1.0), (sx, ey_haut, Z0 + 1.0)], [(1, 0, 0)] * 4, INOX, 0.85)
                Mm.quad([(sx + 0.12, ey_haut, Z0), (sx + 0.12, ey_bas, FOND_TREMIE), (sx + 0.12, ey_bas, FOND_TREMIE + 1.0), (sx + 0.12, ey_haut, Z0 + 1.0)], [(-1, 0, 0)] * 4, INOX, 0.85)
                Mm.quad([(sx - 0.02, ey_haut, Z0 + 0.96), (sx + 0.14, ey_haut, Z0 + 0.96), (sx + 0.14, ey_bas, FOND_TREMIE + 0.96), (sx - 0.02, ey_bas, FOND_TREMIE + 0.96)], [(0, 0, 1)] * 4, CAOUTCHOUC, 0.08)


def _quai_transversal(R, V, M, Mm, G, solides, mobilier, rl):
    """Poutre portique, plafond à caissons lumineux, grande horloge centrale, tableaux de départs, signalétique, bancs, piano, portiques."""
    # Poutre portique allégée de séparation entre grande verrière et plafond du quai transversal
    R.bloc(-X_HALL - 0.5, Y_QUAI - 0.36, X_HALL + 0.5, Y_QUAI + 0.36, H_QUAI - 0.38, H_QUAI + 1.55, ACIER, 'bsn')
    # Mur tympan vertical vitré au-dessus de la poutre (ferme la verrière au nord en laissant entrer la lumière)
    _pane(G, [(-X_HALL, Y_QUAI - 0.1, H_QUAI + 1.55), (X_HALL, Y_QUAI - 0.1, H_QUAI + 1.55), (0, Y_QUAI - 0.1, H_FAITE)], (0, -1, 0), 0, 0, 256, 128, VERRE_W, VERRE_H)

    # Plafond à caissons ivoire lumineux du quai transversal (z = H_QUAI)
    _pane(M, [(-X_HALL, Y_QUAI, H_QUAI), (X_HALL, Y_QUAI, H_QUAI), (X_HALL, Y_PORT + 1.4, H_QUAI), (-X_HALL, Y_PORT + 1.4, H_QUAI)], (0, 0, -1), 512, 0, 1024, 192)
    # Poutres transversales acier clair sous plafond
    for y in (31.2, 36.0, Y_PORT + 0.4):
        R.bloc(-X_HALL, y - 0.18, X_HALL, y + 0.18, H_QUAI - 0.38, H_QUAI, ACIER_CLAIR, 'bsn')
    # Bandes lumineuses chaudes encastrées
    for y in (28.8, 33.6, 38.4):
        for x in (-24, -12, 0, 12, 24):
            _m_barre(Mm, x - 3.6, y - 0.22, x + 3.6, y + 0.22, H_QUAI - 0.08, H_QUAI - 0.02, (255, 248, 228), 2.8, 'b')

    # Poteaux d'acier clair du portique quai transversal (hors de la nef centrale x in [-10..10])
    for px in (-24.0, -12.0, 12.0, 24.0):
        _m_barre(Mm, px - 0.30, Y_QUAI - 0.30, px + 0.30, Y_QUAI + 0.30, Z0, H_QUAI - 0.35, ACIER, 0.45, 'snoe')
        _m_barre(Mm, px - 0.42, Y_QUAI - 0.42, px + 0.42, Y_QUAI + 0.42, Z0, Z0 + 0.35, PIERRE_OMBRE, 0.0, 'hsnoe')
        _solid(solides, px, Y_QUAI, 0.46, 0.46, 'zone-borne', H_QUAI)

    # --- Grande horloge monumentale ronde double face suspendue au centre (vue dégagée depuis la porte) ---
    hx, hy, hz, hr = 0.0, Y_QUAI + 0.2, 8.1, 1.58
    for sx in (-0.36, 0.36):
        _m_barre(Mm, hx + sx - 0.05, hy - 0.05, hx + sx + 0.05, hy + 0.05, hz + hr - 0.08, H_QUAI - 0.35, ACIER_CLAIR, 0.65, 'snoe')
    # Couronne ronde (16 pans) sans angles carrés noirs
    N_SEG = 16
    r_out = hr + 0.09
    dy_c = 0.26
    for k in range(N_SEG):
        a0 = 2.0 * math.pi * k / N_SEG
        a1 = 2.0 * math.pi * (k + 1) / N_SEG
        am = 0.5 * (a0 + a1)
        x0_c, z0_c = hx + math.cos(a0) * r_out, hz + math.sin(a0) * r_out
        x1_c, z1_c = hx + math.cos(a1) * r_out, hz + math.sin(a1) * r_out
        nx_c, nz_c = math.cos(am), math.sin(am)
        Mm.quad([(x0_c, hy - dy_c, z0_c), (x1_c, hy - dy_c, z1_c), (x1_c, hy + dy_c, z1_c), (x0_c, hy + dy_c, z0_c)], [(nx_c, 0, nz_c)] * 4, (74, 82, 92), 0.7)
    # Deux cadrans ronds texturés (octogone/16-gone pour épouser parfaitement le bord rond de l'horloge)
    ccx, ccy = (CLOCK_RECT[0] + CLOCK_RECT[2]) / 2.0, (CLOCK_RECT[1] + CLOCK_RECT[3]) / 2.0
    cr_px = 109.0
    for sy, ny in ((hy - dy_c - 0.01, -1), (hy + dy_c + 0.01, 1)):
        for k in range(N_SEG):
            a0 = 2.0 * math.pi * k / N_SEG
            a1 = 2.0 * math.pi * (k + 1) / N_SEG
            p0 = (hx + math.cos(a0) * r_out, sy, hz + math.sin(a0) * r_out)
            p1 = (hx + math.cos(a1) * r_out, sy, hz + math.sin(a1) * r_out)
            pc = (hx, sy, hz)
            def _cuv(ang):
                dx = math.cos(ang) * cr_px * (-ny)
                dy = -math.sin(ang) * cr_px
                return ((ccx + dx) / ATLAS_W, 1.0 - (ccy + dy) / ATLAS_H)
            _quad(M, [pc, p0, p1], (0, ny, 0), ((ccx / ATLAS_W, 1.0 - ccy / ATLAS_H), _cuv(a0), _cuv(a1)))

    # --- Grands tableaux de départs suspendus ---
    for px in (-13.2, 13.2):
        bw, bh, bz, by = 4.1, 1.54, 5.2, 31.2
        for sx in (-bw + 0.6, bw - 0.6):
            _m_barre(Mm, px + sx - 0.04, by - 0.04, px + sx + 0.04, by + 0.04, bz + bh, H_QUAI - 0.35, ACIER_CLAIR, 0.65, 'snoe')
        R.bloc(px - bw - 0.09, by - 0.18, px + bw + 0.09, by + 0.18, bz - bh - 0.09, bz + bh + 0.09, (34, 42, 54), 'hboe')
        _pane(M, [(px - bw, by - 0.19, bz - bh), (px + bw, by - 0.19, bz - bh), (px + bw, by - 0.19, bz + bh), (px - bw, by - 0.19, bz + bh)], (0, -1, 0), *DEPART_RECT, pad=2)
        _pane(M, [(px + bw, by + 0.19, bz - bh), (px - bw, by + 0.19, bz - bh), (px - bw, by + 0.19, bz + bh), (px + bw, by + 0.19, bz + bh)], (0, 1, 0), *DEPART_RECT, pad=2)

    # --- Signalétique directionnelle suspendue ---
    for px, py, s_idx in ((-16.5, 26.8, 0), (16.5, 26.8, 1), (-28.5, 22.0, 3)):
        sw, sh, sz = 2.5, 0.60, 4.9
        for sx in (-sw + 0.5, sw - 0.5):
            _m_barre(Mm, px + sx - 0.03, py - 0.03, px + sx + 0.03, py + 0.03, sz + sh, H_QUAI - 0.35 if py > 25 else 8.6, ACIER_CLAIR, 0.65, 'snoe')
        R.bloc(px - sw, py - 0.08, px + sw, py + 0.08, sz - sh, sz + sh, (42, 50, 60), 'hboe')
        _pane(M, [(px - sw, py - 0.09, sz - sh), (px + sw, py - 0.09, sz - sh), (px + sw, py - 0.09, sz + sh), (px - sw, py - 0.09, sz + sh)], (0, -1, 0), *SIGN_RECTS[s_idx], pad=2)
        _pane(M, [(px + sw, py + 0.09, sz - sh), (px - sw, py + 0.09, sz - sh), (px - sw, py + 0.09, sz + sh), (px + sw, py + 0.09, sz + sh)], (0, 1, 0), *SIGN_RECTS[s_idx], pad=2)

    # Panneau SORTIE COUR DE ROME monté au-dessus des portes sud (visible en sortant, ne masque plus l'horloge en entrant !)
    sw_e, sh_e, sz_e, sy_e = 3.1, 0.66, 6.08, Y_SUD + 0.54
    R.bloc(-sw_e - 0.06, sy_e - 0.16, sw_e + 0.06, sy_e + 0.06, sz_e - sh_e - 0.06, sz_e + sh_e + 0.06, (34, 40, 48), 'hbsoe')
    _pane(M, [(sw_e, sy_e + 0.07, sz_e - sh_e), (-sw_e, sy_e + 0.07, sz_e - sh_e), (-sw_e, sy_e + 0.07, sz_e + sh_e), (sw_e, sy_e + 0.07, sz_e + sh_e)], (0, 1, 0), *SIGN_RECTS[2], pad=2)

    # --- Bancs d'attente (bois chaud + piètement acier, jouables via assis.ts) ---
    # assis.ts lit les bancs le long de y dans le jeu : on aligne la pose ou on ajoute les bancs orientés
    banc_coords = [(-26.0, 24.5), (-3.5, 6.2), (3.5, 6.2), (-25.0, 34.5), (-10.0, 35.0), (10.0, 35.0), (25.0, 34.5), (0.0, 33.8)]
    for bx, by in banc_coords:
        hw, hh = 1.65, 0.36
        _solid(solides, bx, by, hw, hh + 0.08, 'zone-banc', 0.92)
        # Assise et dossier en lattes de bois
        R.bloc(bx - hw, by - 0.32, bx + hw, by + 0.32, Z0 + 0.42, Z0 + 0.48, BOIS_BANC, 'hbsnoe')
        R.bloc(bx - hw, by + 0.24, bx + hw, by + 0.32, Z0 + 0.56, Z0 + 0.88, BOIS_BANC, 'hbsnoe')
        for lx in (bx - hw + 0.22, bx, bx + hw - 0.22):
            _m_barre(Mm, lx - 0.06, by - 0.26, lx + 0.06, by + 0.28, Z0, Z0 + 0.42, ACIER, 0.55, 'snoe')
        wx, wy = rl.jeu(bx, by)
        mobilier.append(['banc', round(wx, 2), round(wy, 2), round(rl.a + math.pi / 2, 3)])

    # --- Piano droit public de la gare (touche iconique parisienne !) ---
    px, py = 30.8, 30.8
    _solid(solides, px, py, 0.82, 0.48, 'zone-pavillon', 1.35)
    R.bloc(px - 0.78, py - 0.38, px + 0.78, py + 0.38, Z0, Z0 + 1.24, (34, 30, 30), 'hsnoe')
    R.bloc(px - 0.74, py - 0.52, px + 0.74, py - 0.34, Z0 + 0.68, Z0 + 0.76, (34, 30, 30), 'hsnoe')
    R.bloc(px - 0.66, py - 0.51, px + 0.66, py - 0.36, Z0 + 0.76, Z0 + 0.79, (244, 242, 236), 'hsn')
    # Tabouret
    R.bloc(px - 0.24, py - 0.92, px + 0.24, py - 0.66, Z0, Z0 + 0.48, BOIS_SOMBRE, 'hsnoe')
    _solid(solides, px, py - 0.79, 0.26, 0.16, 'zone-banc', 0.5)

    # --- Bornes libre-service billetterie contre les flancs du quai transversal ---
    for sx in (-1, 1):
        for ky in (32.5, 34.4, 36.3):
            kx = sx * (X_HALL - 0.75)
            _solid(solides, kx, ky, 0.42, 0.52, 'zone-borne', 1.9)
            R.bloc(kx - 0.38, ky - 0.46, kx + 0.38, ky + 0.46, Z0, Z0 + 1.85, (38, 66, 114), 'hsnoe')
            _m_barre(Mm, kx - sx * 0.39, ky - 0.32, kx - sx * 0.36, ky + 0.32, Z0 + 1.0, Z0 + 1.56, (176, 214, 244), 3.0, 'eo')

    # --- Ligne de portiques automatiques d'accès aux quais (y = Y_PORT) ---
    # Ferme visuellement la zone marchable juste devant les voies
    for x in np.arange(-X_HALL + 0.9, X_HALL - 0.6, 1.35):
        _m_barre(Mm, x - 0.14, Y_PORT - 0.55, x + 0.14, Y_PORT + 0.55, Z0, Z0 + 0.96, INOX, 0.85, 'hsnoe')
        _m_barre(Mm, x - 0.15, Y_PORT - 0.56, x + 0.15, Y_PORT - 0.48, Z0 + 0.82, Z0 + 0.92, (46, 218, 118), 2.5, 's')
        # Vantaux vitrés entre deux bornes
        if x + 1.35 < X_HALL - 0.6:
            G.face([(x + 0.16, Y_PORT, Z0 + 0.18), (x + 1.19, Y_PORT, Z0 + 0.18), (x + 1.19, Y_PORT, Z0 + 0.88), (x + 0.16, Y_PORT, Z0 + 0.88)], (0, -1, 0), uv=[(0, 0.05), (0.6, 0.05), (0.6, 0.45), (0, 0.45)])


def _rame(R, Mm, x_voie, y0, longueur, livree):
    """Rame moderne stylisée (sans marque ni logo) : caisse profilée brillante, vitres teintées, feux avant, bande couleur."""
    hw = 1.48
    zb, z1, zt = 1.05, 1.85, 3.85
    c_haut, c_bande = livree
    y1 = y0 + longueur
    # Bogies / bas de caisse
    R.bloc(x_voie - hw + 0.15, y0 + 0.4, x_voie + hw - 0.15, y1 - 0.4, 0.35, zb, (44, 46, 50), 'oe')
    # Nez profilé et caisse principale
    _m_barre(Mm, x_voie - hw, y0, x_voie + hw, y1, zb, zt, c_haut, 0.35, 'hsoe')
    # Bande de livrée couleur (bleu nuit / carmin / émeraude selon la ligne)
    _m_barre(Mm, x_voie - hw - 0.02, y0 + 0.2, x_voie + hw + 0.02, y1 - 0.2, z1, z1 + 0.48, c_bande, 0.38, 'oe')
    # Nez face sud (vers le quai transversal) : pare-brise sombre, bandeau LED, feux blancs
    Mm.quad([(x_voie - hw + 0.18, y0 - 0.02, 2.35), (x_voie + hw - 0.18, y0 - 0.02, 2.35), (x_voie + hw - 0.24, y0 - 0.02, 3.32), (x_voie - hw + 0.24, y0 - 0.02, 3.32)], [(0, -1, 0)] * 4, (32, 42, 54), 0.72)
    Mm.quad([(x_voie - 0.85, y0 - 0.03, 3.42), (x_voie + 0.85, y0 - 0.03, 3.42), (x_voie + 0.85, y0 - 0.03, 3.64), (x_voie - 0.85, y0 - 0.03, 3.64)], [(0, -1, 0)] * 4, (252, 206, 78), 3.0)
    for fx in (-0.98, 0.98):
        Mm.quad([(x_voie + fx - 0.2, y0 - 0.03, 1.45), (x_voie + fx + 0.2, y0 - 0.03, 1.45), (x_voie + fx + 0.2, y0 - 0.03, 1.66), (x_voie + fx - 0.2, y0 - 0.03, 1.66)], [(0, -1, 0)] * 4, (255, 248, 224), 3.0)
    # Baies latérales éclairées / vitres teintées
    for w_y in np.arange(y0 + 2.2, y1 - 3.5, 4.2):
        for sg in (-1, 1):
            wx = x_voie + sg * (hw + 0.02)
            Mm.quad([(wx, w_y, 2.42), (wx, w_y + 2.9, 2.42), (wx, w_y + 2.9, 3.22), (wx, w_y, 3.22)], [(sg, 0, 0)] * 4, (74, 92, 108), 0.65)
            # Lueur intérieure chaude discrète
            Mm.quad([(wx + sg * 0.005, w_y + 0.4, 2.58), (wx + sg * 0.005, w_y + 2.5, 2.58), (wx + sg * 0.005, w_y + 2.5, 2.86), (wx + sg * 0.005, w_y + 0.4, 2.86)], [(sg, 0, 0)] * 4, (238, 212, 152), 2.0)


def _halles_et_voies(R, M, Mm, G):
    """Décor ferroviaire au-delà des portiques : 5 quais béton, 10 voies, ballast, butoirs, 4 grandes halles vitrées, caténaires et 3 rames."""
    y0, y1 = Y_PORT + 0.5, Y_FIN
    # Fond ballast texturé
    for xa in np.arange(-X_HALL, X_HALL, 18.0):
        xb = min(X_HALL, xa + 18.0)
        _pane(M, [(xa, y0, 0.02), (xb, y0, 0.02), (xb, y1, 0.02), (xa, y1, 0.02)], (0, 0, 1), *BALLAST_RECT, pad=2)

    # 5 quais béton de 4,2 m de large, espacés de 14 m ; 2 voies entre chaque paire de quais
    quais_x = [-28.0, -14.0, 0.0, 14.0, 28.0]
    for qx in quais_x:
        hw = 2.05
        R.bloc(qx - hw, y0 + 0.8, qx + hw, y1, 0.02, 1.02, (172, 170, 164), 'soe')
        _pane(M, [(qx - hw, y0 + 0.8, 1.03), (qx + hw, y0 + 0.8, 1.03), (qx + hw, y1, 1.03), (qx - hw, y1, 1.03)], (0, 0, 1), *QUAI_RECT, pad=2)
        # Colonnes de fonte soutenant les halles métalliques
        for cy in range(48, int(y1), 16):
            _m_barre(Mm, qx - 0.16, cy - 0.16, qx + 0.16, cy + 0.16, 1.03, 9.6, FONTE, 0.5, 'snoe')

    # Voies (2 entre chaque quai + 2 extérieures) : rails acier + butoirs rouges
    voies_x = [-32.4, -23.6, -18.4, -9.6, -4.4, 4.4, 9.6, 18.4, 23.6, 32.4]
    for vx in voies_x:
        for rx in (-0.72, 0.72):
            _m_barre(Mm, vx + rx - 0.05, y0 + 1.2, vx + rx + 0.05, y1, 0.04, 0.18, (124, 128, 134), 0.75, 'hoe')
        # Butoir rouge en tête de voie
        R.bloc(vx - 1.15, y0 + 1.4, vx + 1.15, y0 + 2.35, 0.15, 1.28, ROUGE_BUTOIR, 'hsnoe')
        R.bloc(vx - 1.22, y0 + 1.25, vx + 1.22, y0 + 1.42, 0.88, 1.18, (42, 46, 52), 'hs')

    # 3 rames modernes à quai (livrées originales propres, sans logo ni marque)
    _rame(R, Mm, -18.4, 47.0, 56.0, ((232, 234, 238), (34, 74, 148)))     # blanche / bleu nuit
    _rame(R, Mm, -4.4, 49.5, 58.0, ((222, 226, 232), (172, 38, 54)))      # argent / carmin
    _rame(R, Mm, 9.6, 46.5, 54.0, ((234, 236, 238), (38, 132, 98)))       # blanche / émeraude

    # 4 grandes halles voyageurs en berceau brisé (acier clair + verrière claire)
    halles = [(-35.4, -14.0), (-14.0, 0.0), (0.0, 14.0), (14.0, 35.4)]
    for hx0, hx1 in halles:
        hm = (hx0 + hx1) / 2
        hz0, hz1 = 9.6, 13.8
        for hy in range(44, int(y1) + 1, 16):
            # Poutre ferme d'arche simple
            R.plan([(hx0, hy - 0.15, hz0), (hm, hy - 0.15, hz1), (hm, hy + 0.15, hz1), (hx0, hy + 0.15, hz0)], ACIER, (0, 0, -1))
            R.plan([(hm, hy - 0.15, hz1), (hx1, hy - 0.15, hz0), (hx1, hy + 0.15, hz0), (hm, hy + 0.15, hz1)], ACIER, (0, 0, -1))
            # Entrait caténaire fin
            R.bloc(hx0, hy - 0.06, hx1, hy + 0.06, hz0 - 0.1, hz0 + 0.06, ACIER_CLAIR, 'bsn')
        # Pans de verrière au-dessus des quais
        for xa, xb, n in ((hx0, hm, (0.35, 0, -0.94)), (hm, hx1, (-0.35, 0, -0.94))):
            za, zb = (hz0, hz1) if xa == hx0 else (hz1, hz0)
            G.face([(xa, y0, za), (xb, y0, zb), (xb, y1, zb), (xa, y1, za)], n, uv=[(0, 0.52), (3, 0.52), (3, 0.98), (0, 0.98)])

    # Murs latéraux et pignon nord ouvert sur le vrai ciel parisien (pas de faux mur bleu sombre)
    for sg in (-1, 1):
        R.bloc(sg * X_HALL, y0, sg * (X_HALL + 0.5), y1, 0.0, 10.0, PIERRE_OMBRE, 'e' if sg < 0 else 'o')
    # Muret bas de fond des voies / horizon pont de l'Europe (z: 0..2.2 seulement, ciel ouvert au-dessus)
    _pane(M, [(-X_HALL, y1, 0.0), (X_HALL, y1, 0.0), (X_HALL, y1, 2.2), (-X_HALL, y1, 2.2)], (0, -1, 0), *HORIZON_RECT, pad=2)
    # Poutre d'arc légère marquant la sortie des halles vers les voies nord
    R.bloc(-X_HALL, y1 - 0.25, X_HALL, y1 + 0.25, 9.45, 9.85, ACIER_CLAIR, 'bsn')


# ------------------------------------------------------------------ repli (vue cour de Rome depuis la porte)
def _repli(Fe):
    """Sol et façade lointaine de la cour de Rome / hôtel vus par les portes ouvertes si `havre` n'est pas chargé."""
    sol = Maille({'position': 3, 'normal': 3, 'uv': 2})
    sol.face([(-45, -60, Z0), (45, -60, Z0), (45, -4.0, Z0), (-45, -4.0, Z0)], (0, 0, 1), uv=[Fe.uv(-20, -2), Fe.uv(20, -2), Fe.uv(20, 4), Fe.uv(-20, 4)])
    V = Relief(Ombres())
    V.plan([(-45, -46, 0), (45, -46, 0), (45, -46, 22), (-45, -46, 22)], (216, 208, 192), (0, 1, 0))
    V.plan([(-45, -46, 22), (45, -46, 22), (45, -50, 26), (-45, -50, 26)], (98, 108, 118), (0, 1, 0.6))
    return sol, V


# ------------------------------------------------------------------ point d'entrée de zones.py
def construire(nom, fiche):
    st = fiche['paquet']['style']
    rl = RepereLieu(*st['repere'])
    solides, mobilier = [], []

    # Reliefs (couleurs de sommet sRGB → linéaires via Relief)
    R = Relief(Ombres())
    Mm = Metal()
    M = Maille({'position': 3, 'normal': 3, 'uv': 2, 'aFen': 4}, {'aFen': (0.0, 0.0, 0.0, 0.0)})
    G = Maille({'position': 3, 'normal': 3, 'uv': 2})

    # Construction de toutes les parties architecturales
    _salle_des_pas_perdus(R, None, M, Mm, G, solides)
    _tremies(R, Mm, G, M, solides)
    _quai_transversal(R, None, M, Mm, G, solides, mobilier, rl)
    _halles_et_voies(R, M, Mm, G)

    # Barrière de fermeture côté `lazare` (vue seulement si `havre` n'est pas chargé)
    B = Relief(Ombres())
    RA.barriere(Repere(B, 0.0, -3.45, 0.0), -7.0, 7.0, 0.0)

    # Sol et textures
    Fe = _peindre_sol()
    sol = _mailler_sol(Fe)
    tex_sol = Fe.rendre()
    tex_atlas, tex_mask = _texture_atlas()
    tex_verre = _texture_verre()

    # Repli extérieur (cour de Rome)
    repli_sol, repli_vol = _repli(Fe)

    # Remettre tous les maillages dans le repère du jeu
    mailles = [
        dict(nom=nom + '-sol', mat='z-sol', m=sol, ombre=1),
        dict(nom=nom + '-murs', mat='z-mur-dos', m=M, ombre=0),
        dict(nom=nom + '-charpente', mat='vcFlat', m=R, ombre=0),
        dict(nom=nom + '-metal', mat='vcMetal', m=Mm, ombre=0),
        dict(nom=nom + '-verre', mat='z-verre', m=G, ordre=1, ombre=0),
        dict(nom='repli-sol', mat='z-sol', m=repli_sol, ombre=1),
        dict(nom='repli-volumes', mat='vcFlat', m=repli_vol, ombre=0),
        dict(nom='porte', mat='vcFlat', m=B, ombre=0),
    ]
    for e in mailles:
        rl.maille(e['m'])
        if e['mat'] == 'z-verre':
            e['m'].a.pop('normal', None)
            e['m'].attrs.pop('normal', None)

    # Quantisation compacte
    for e in mailles:
        e['plans'] = 1

    mats = [
        dict(nom='z-sol', base='sol', tex={'map': 'sol', 'groundC': 'sol-c', 'matMask': 'sol-m'}, coul=[1, 1, 1], sel=1),
        dict(nom='z-mur-dos', base='t38-vitres', tex={'map': 'atlas', 'roughnessMap': 'atlas-m', 'metalnessMap': 'atlas-m'}, coul=[1.72, 1.65, 1.54]),
        dict(nom='z-verre', base='nappe-eau', tex={'map': 'verre'}, coul=[1, 1, 1]),
    ]
    textures = [*tex_sol, tex_atlas, tex_mask, tex_verre]

    # Aire et solides dans le repère du jeu
    aire_local = [
        [0.0, 0.25, 7.0, 4.25],     # sas d'entrée couvrant les travées 6, 7, 8 (recouvre havre de 4 m avant la porte)
        [0.0, 20.3, 34.6, 19.3],    # salle des pas perdus + quai transversal (y = 1.0..39.6)
    ]
    aire = [rl.boite(b) for b in aire_local]
    solides_jeu = [rl.solide(s) for s in solides]
    # Trottoir couvrant toute la zone intérieure (pas de bordure de chaussée)
    trottoirs = [[list(rl.jeu(-34.6, 1.0)), list(rl.jeu(34.6, 1.0)), list(rl.jeu(34.6, 39.6)), list(rl.jeu(-34.6, 39.6))]]

    sim = {'aire': aire, 'solides': solides_jeu, 'trottoirs': trottoirs}
    vie = {'gens': [], 'garees': [], 'mobilier': mobilier, 'pelouses': []}
    releve = {'salle': '69.2x25.8', 'quai': '69.2x12.8', 'fermes': 14}
    return sim, vie, mailles, textures, mats, releve, []
