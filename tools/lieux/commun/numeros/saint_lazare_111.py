"""111, rue Saint-Lazare (lieu `havre`, T776) : la brasserie Garnier, petit indépendant, sous son vrai nom.
Vu, regardé seulement, sur Panoramax : 18 mai 2018 (la seule date). Mètres depuis le bord gauche vu de la rue et depuis le trottoir.

Garnier (`garnier`)
  police : capitales bâton géométriques, fines et très espacées, gris clair, au milieu d'un bandeau sombre ; petites capitales noires sur les lambrequins blancs
  couleurs : bandeau anthracite, stores rayés noir et blanc, grande toile crème, piles crème, vitres sombres
  forme en gros : bandeau plein, un store rayé court dessous, une bande vitrée, puis en bas la toile crème à gauche et le store rayé à droite, baies sombres
  enseigne sur la rue : « SERVICE CONTINU - BRASSERIE » au lambrequin de la toile crème, « GARNIER » sur un cartouche blanc du store rayé
  signes distinctifs : les rayures serrées sur deux niveaux, la haie basse taillée devant les vitres"""
from devantures_outils import Panneau, aplat
from enseignes_rue import ecrire, large

LIEU = 'havre'
NOM = 'GARNIER'
SERVICE = 'SERVICE CONTINU - BRASSERIE'
FOND, CREME, BLANC, NOIR = (46, 44, 43), (232, 224, 204), (238, 236, 228), (30, 28, 28)
GRIS, VITRE, FER, HAIE = (206, 204, 196), (14, 14, 16), (40, 36, 34), (62, 96, 38)
LN, HN = 2.8, 0.38                                                                  # le nom du bandeau
LS, HS = 4.4, 0.27                                                                  # le lambrequin de la toile crème
LC, HC = 1.5, 0.22                                                                  # le cartouche du store rayé
LR = 10.3                                                                           # la plaque de rayures : trente-deux paires


def mot(texte, l, h, px, fond, c, cap, e, esp):
    """`texte` au bâton, centré, serré à la plaque sans changer sa hauteur de capitales `cap`."""
    from PIL import Image, ImageDraw
    p = Panneau(l, h, px, fond); hk = cap * p.k; n = large(texte, esp, e) + e
    im = Image.new('L', (round(n * hk) + 4, p.im.size[1]), 0); ecrire(ImageDraw.Draw(im), e * hk / 2 + 2, (h / 2 + cap / 2) * p.k, hk, texte, 255, e, esp)
    lw = min(im.width, round((l - 0.08) * p.k)); im = im.resize((lw, im.height), Image.LANCZOS); p.im.paste(c, ((p.im.width - lw) // 2, 0), im)
    return p.fini()


def images():
    r = Panneau(LR, 0.16, 24, BLANC)
    for k in range(32): r.rect(LR / 32 * k, 0, LR / 32 * (k + 0.55), 0.16, NOIR)
    teinte = lambda c: Panneau(0.1, 0.1, 40, c).fini()                              # quatre texels de côté : la feuille est pleine
    return {'111-nom': mot(NOM, LN, HN, 46, FOND, GRIS, 0.3, 0.11, 0.55), '111-service': mot(SERVICE, LS, HS, 40, CREME, NOIR, 0.2, 0.15, 0.3),
            '111-cartouche': mot(NOM, LC, HC, 36, CREME, FER, 0.15, 0.14, 0.45), '111-raies': r.fini(), '111-fond': teinte(FOND), '111-creme': teinte(CREME)}


def pente(F, a, b, d0, z0, d1, z1, nom, u=(0, 1)):
    """Un pan de store, de (`d0`, `z0`) au mur à (`d1`, `z1`) devant."""
    u0, u1, v0, v1 = F.R.uv(nom, *u, 0.3, 0.7)
    F.E._verser(F.E.rasant, [F.q(a, d1, z1), F.q(b, d1, z1), F.q(b, d0, z0), F.q(a, d0, z0)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def joue_store(F, s, g, z0, d, z1, h, c):
    F.E.rel([F.q(s, 0.08, z0), F.q(s, d, z1), F.q(s, d, z1 - h)], (F.t[0] * g, F.t[1] * g, 0), c)


def facade(F, s0, s1, H):
    """Bandeau anthracite, store rayé, bande vitrée, toile crème et store rayé, baies sombres, haie."""
    L = s1 - s0; X = lambda m: s0 + m * L / 11.0
    zb0 = H - 0.6                                                                    # le bas du bandeau
    a, b = X(0.35), X(10.65)
    # piles crème et bandeau
    for x, y in ((0.0, 0.35), (10.65, 11.0)): aplat(F, X(x), X(y), 0.0, H, 0.1, '111-creme')
    aplat(F, a, b, zb0, H, 0.06, '111-fond')
    F.mur((a + b - LN) / 2, (a + b + LN) / 2, zb0 + 0.11, zb0 + 0.11 + HN, 0.07, '111-nom')
    # les baies sombres, sans rien derrière
    F.pan(a, b, 0.0, zb0, -0.06, VITRE); F.verre(a, b, 0.4, zb0, 0.0, False)
    for m in (3.4, 7.4): F.pan(X(m), X(m) + 0.1, 0.0, zb0, 0.035, FER)
    # le store rayé du haut, court
    z1 = zb0 - 0.34
    pente(F, a, b, 0.08, zb0 + 0.02, 0.45, z1, '111-raies'); F.mur(a, b, z1 - 0.13, z1, 0.45, '111-raies')
    # en bas : la toile crème à gauche, plus avancée, le store rayé à droite
    c = X(5.9); d, e, zt, z2, h = 1.15, 0.85, zb0 - 0.66, zb0 - 1.04, 0.32
    pente(F, a, c, 0.08, zt, d, z2, '111-creme', (0.3, 0.7))
    aplat(F, a, a + 0.5, z2 - h, z2, d, ('111-raies', (0, 0.06), (0.3, 0.7))); aplat(F, c - 0.5, c, z2 - h, z2, d, ('111-raies', (0, 0.06), (0.3, 0.7)))
    x0 = (a + c - LS) / 2; aplat(F, a + 0.5, c - 0.5, z2 - h, z2, d, '111-creme'); F.mur(x0, x0 + LS, z2 - h + 0.02, z2 - h + 0.02 + HS, d + 0.012, '111-service')
    pente(F, c, b, 0.08, zt - 0.1, e, z2, '111-raies', (0, 0.46)); F.mur(c, b, z2 - h, z2, e, '111-raies', (0, 0.46))
    x1 = (c + b - LC) / 2; F.mur(x1, x1 + LC, z2 - 0.27, z2 - 0.27 + HC, e + 0.012, '111-cartouche')
    joue_store(F, c, 1, zt, d, z2, h, CREME)                                        # le flanc vu : celui contre le store rayé
    # la haie basse dans son bac
    F.pan(a, b, 0.0, 0.3, 0.38, NOIR); F.pan(a, b, 0.3, 0.78, 0.36, HAIE); F.plat(a, b, 0.0, 0.36, 0.78, HAIE)


LIGNES = {'garnier': dict(place=[[-39.5, 133.2], 11], metier='brasserie', rang='T')}
FACADES = {'garnier': facade}
LOIN = {'garnier': ()}
