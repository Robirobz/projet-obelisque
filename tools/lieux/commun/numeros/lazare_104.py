"""104, rue Saint-Lazare (lieu `havre`, T776). Vu sur les photos Panoramax du 17 juillet 2024, du 23 juillet et du 13 août 2025, regardées seulement.
Mètres depuis le bord gauche vu de la rue (l'ouest) et depuis le trottoir.

Café Le Saint-Lazare (`buffet`)
  police : « CAFE ST LAZARE » en grandes capitales grasses à empattements, orange en relief, sur un caisson brun-noir, calé à droite ; « CAFÉ » / « LE St LAZARE » en capitales
           fines crème à empattements sur la toile (moitié gauche), répété en une ligne sur le lambrequin de droite
  couleurs : store rouge-orangé, caisson et menuiseries brun très sombre, pilier de pierre crème
  forme en gros : caisson sur toute la largeur, grand store en pente sur toute la largeur, vitres à montants sombres, pilier clair à droite
  enseigne sur la rue : aucune potence au café (celle de l'hôtel, au-dessus, n'est pas à lui)
  signes distinctifs : ampoules sous le lambrequin, affiche aux deux toques blanches sur le pilier

Maître Kebabier (`broche`)
  police : « MAITRE KEBABIER » en bâtons blancs étroits entre deux filets blancs, deux fois
  couleurs : façade et stores noirs, filet orange, blanc, affiche rouge vif à gauche, broche au néon orange
  forme en gros : bandeau noir haut, deux stores noirs en pente (le gauche plus avancé), vitres noires, porte au milieu
  enseigne sur la rue : petite potence noire « DÖNER » au bout droit ; emblème rond sur le bandeau (le nôtre, pas le leur)
  signes distinctifs : cône de kebab blanc sur le store de gauche, broche au néon dans la vitre"""
import numpy as np

import boutiques as BO
from devantures_outils import Panneau, aplat, drapeau, uni
from enseignes_rue import ecrire, large
from zones_outils import SLAB_H

LIEU = 'havre'

TOILE, CAISSON, BOIS, PIERRE_C = (198, 82, 50), (38, 27, 24), (56, 32, 26), (222, 208, 182)      # le café : toile, caisson, menuiseries, pilier
CREME, ORANGE, OMBRE = (250, 222, 165), (242, 122, 52), (132, 50, 24)                            # ses lettres : toile, caisson, leur chant
NOIR, TOILE_N, CADRE_N, BLANC_K, FEU, ROUGE = (24, 23, 24), (30, 29, 31), (46, 44, 46), (240, 238, 232), (246, 132, 44), (196, 40, 34)


def texte(p, cx, z, h, t, c, e, esp, genre='plume', l=None, dx=0.0):
    """`t` centré en `cx`, pied en `z`, capitales de `h` mètres ; `l` : largeur visée."""
    n = large(t, esp, e)
    if l: hx = l / n
    else: hx = h
    k = p.k; x = (cx - n * hx / 2 + dx) * k; y = (p.h - z) * k
    if not l or abs(hx - h) < 1e-6: ecrire(p.d, x, y, h * k, t, c, e, esp, genre); return
    # étroitisé ou élargi : peint à part, à sa hauteur, puis mis à la largeur
    from PIL import Image, ImageDraw
    m = round(h * k * 0.5); im = Image.new('L', (round(n * h * k) + 2 * m, round(h * k * 1.3) + 2 * m), 0)
    ecrire(ImageDraw.Draw(im), m, m + h * k * 1.3, h * k, t, 255, e, esp, genre)
    f = l / (n * h); im = im.resize((round(im.width * f), im.height), Image.LANCZOS)
    p.im.paste(c, (round(x - m * f), round(y - m - h * k * 1.3)), im)


def images():
    r = {}
    # le caisson du café : les lettres orange, leur chant sombre dessous à droite
    a = Panneau(6.3, 0.5, 76, CAISSON)
    for c, d in ((OMBRE, 0.035), (ORANGE, 0.0)): texte(a, 3.15, 0.075 - d, 0.35, 'CAFE ST LAZARE', c, 0.25, 0.1, l=5.95, dx=d)
    r['lazare104-caisson'] = a.fini()
    # la toile : deux lignes crème
    t = Panneau(4.2, 0.75, 72, TOILE)
    texte(t, 2.1, 0.39, 0.23, 'CAFÉ', CREME, 0.14, 0.34)
    texte(t, 2.1, 0.04, 0.29, 'LE St LAZARE', CREME, 0.15, 0.2, l=4.0)
    r['lazare104-toile'] = t.fini()
    v = Panneau(4.0, 0.3, 66, TOILE); texte(v, 2.0, 0.055, 0.19, 'CAFÉ LE St LAZARE', CREME, 0.15, 0.18, l=3.8); r['lazare104-lambrequin'] = v.fini()
    # l'affiche des deux toques sur le pilier
    q = Panneau(0.66, 1.5, 48, (34, 26, 26))
    for z in (0.95, 0.2):
        q.d.ellipse([*q.P(0.08, z + 0.42), *q.P(0.34, z + 0.14)], fill=BLANC_K); q.d.ellipse([*q.P(0.32, z + 0.42), *q.P(0.58, z + 0.14)], fill=BLANC_K); q.d.ellipse([*q.P(0.18, z + 0.5), *q.P(0.48, z + 0.2)], fill=BLANC_K); q.rect(0.17, z, 0.49, z + 0.25, BLANC_K)
    q.rect(0.3, 0.73, 0.36, 0.89, BLANC_K); q.rect(0.25, 0.79, 0.41, 0.83, BLANC_K); r['lazare104-toques'] = q.fini()
    # Maître Kebabier : le nom entre deux filets
    m = Panneau(4.0, 0.3, 90, TOILE_N)
    texte(m, 2.0, 0.06, 0.19, 'MAITRE KEBABIER', BLANC_K, 0.17, 0.2, 'baton', l=3.0)
    for x0, x1 in ((0.04, 0.38), (3.62, 3.96)): m.rect(x0, 0.14, x1, 0.17, BLANC_K)
    r['lazare104-nom'] = m.fini()
    # le cône blanc du store : disques empilés, de plus en plus étroits vers le bas
    c = Panneau(0.7, 0.8, 70, TOILE_N); c.rect(0.335, 0.03, 0.365, 0.78, BLANC_K)
    for k in range(6): l = 0.18 + 0.064 * k; z = 0.1 + 0.105 * k; c.d.rounded_rectangle([*c.P(0.35 - l / 2 - 0.02, z + 0.08), *c.P(0.35 + l / 2 + 0.02, z)], 0.035 * c.k, fill=BLANC_K)
    r['lazare104-cone'] = c.fini()
    # la broche au néon, sur la vitre noire
    g = Panneau(0.52, 0.86, 62, (20, 18, 19))
    g.d.line([g.P(0.26, 0.03), g.P(0.26, 0.83)], fill=FEU, width=round(0.022 * g.k))
    for k in range(7): l = 0.16 + 0.04 * k; z = 0.13 + 0.092 * k; g.d.line([g.P(0.26 - l / 2, z + 0.055), g.P(0.26 + l / 2, z)], fill=FEU, width=round(0.04 * g.k))
    r['lazare104-neon'] = g.fini()
    # l'emblème du bandeau, le nôtre : un anneau ouvert blanc, une flamme orange
    e = Panneau(0.62, 0.56, 70, NOIR)
    e.d.arc([*e.P(0.1, 0.5), *e.P(0.5, 0.06)], 20, 320, fill=BLANC_K, width=round(0.075 * e.k))
    e.d.ellipse([*e.P(0.27, 0.36), *e.P(0.37, 0.2)], fill=BLANC_K); e.d.polygon([e.P(0.34, 0.42), e.P(0.56, 0.54), e.P(0.5, 0.34)], fill=FEU)
    r['lazare104-embleme'] = e.fini()
    d = Panneau(0.62, 0.28, 90, (20, 20, 22)); texte(d, 0.31, 0.075, 0.13, 'DÖNER', BLANC_K, 0.18, 0.22, 'baton', l=0.5); r['lazare104-doner'] = d.fini()
    for n, c in (('toile-unie', TOILE), ('pierre', PIERRE_C), ('noir', TOILE_N), ('orange', FEU), ('rouge', ROUGE), ('ampoule', (255, 232, 170))): r['lazare104-' + n] = uni(c)
    return r


def piece(F, cle, a, b, z0, z1, ea, eb):
    """L'intérieur déjà en place, derrière sa glace ; ses objets de `ea` à `eb`, pas derrière ce qui est plein."""
    q = BO.BOUTIQUES[cle]; fond, sol, mur, P = BO.garnir(q); prof = BO.PROF[q['rang']]
    F.boite(a, b, z0, z1, prof, fond, sol, mur); F.etaler(ea, eb, z0, prof, P, q['rang'], 0); F.verre(a, b, z0, z1, 0.0, False, prof)


def pente(F, a, b, d0, z0, d1, z1, nom):
    """Un pan de toile en pente, du mur (`d0`, `z0`) au bord (`d1`, `z1`), peint."""
    u0, u1, v0, v1 = F.R.uv(nom, 0, 1, 0, 1) if nom.endswith('-toile') else F.R.uv(nom, 0.3, 0.7, 0.3, 0.7)
    F.E._verser(F.E.rasant, [F.q(a, d1, z1), F.q(b, d1, z1), F.q(b, d0, z0), F.q(a, d0, z0)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])


def banne(F, a, b, d0, z0, d1, z1, h, c, dessous=True):
    """Dessous et joues d'un store, et ce qu'il couvre."""
    if dessous: F.plat(a, b, d0, d1, z0 - 0.03, c, False, 1.0, z1=z1 - 0.01)
    for s, g in ((a, -1), (b, 1)): F.E.rel([F.q(s, d0, z0), F.q(s, d1, z1), F.q(s, d1, z1 - h)], (F.t[0] * g, F.t[1] * g, 0), c)
    F.E.couverts.append([F.q(*v, 0)[:2] for v in ((a, 0), (a, d1), (b, d1), (b, 0))])


def cafe(F, s0, s1, H):
    """Caisson brun-noir à grandes lettres orange, grand store rouge-orangé écrit en crème, ampoules, vitres sombres, pilier de pierre à l'affiche."""
    k = (s1 - s0) / 10.4; X = lambda m: s0 + m * k
    zc = H - 0.52; z0 = zc + 0.02; z1 = 2.45; d1 = 0.68; h = 0.3; zh = 2.75
    # le caisson et ses lettres
    F.bloc(s0, s1, 0.0, 0.2, zc, H - 0.04, CAISSON, 'hgdb'); F.mur(s0, X(3.8), zc, H - 0.04, 0.2, 'lazare104-caisson', (0.0, 0.01)); F.mur(X(3.8), X(10.1), zc, H - 0.04, 0.2, 'lazare104-caisson'); F.mur(X(10.1), s1, zc, H - 0.04, 0.2, 'lazare104-caisson', (0.99, 1.0))
    F.plat(s0, s1, 0.2, 0.25, H - 0.1, (84, 60, 48), True)
    # le store : pan écrit à gauche, uni ailleurs, lambrequin écrit à droite
    pente(F, X(0.0), X(0.6), 0.2, z0, d1, z1, 'lazare104-toile-unie'); pente(F, X(4.8), s1, 0.2, z0, d1, z1, 'lazare104-toile-unie')
    pente(F, X(0.6), X(4.8), 0.2, z0, d1, z1, 'lazare104-toile')
    F.mur(s0, X(5.9), z1 - h, z1, d1, 'lazare104-toile-unie'); F.mur(X(5.9), X(9.9), z1 - h, z1, d1, 'lazare104-lambrequin'); F.mur(X(9.9), s1, z1 - h, z1, d1, 'lazare104-toile-unie')
    F.plat(X(5.55) - 0.02, X(5.55) + 0.02, 0.21, d1 + 0.005, z0 + 0.008, (120, 48, 34), True, 1.0, z1=z1 + 0.008)
    banne(F, s0, s1, 0.2, z0, d1, z1, h, (150, 62, 40))
    for i in range(7): m = X(5.9 + 0.66 * i); aplat(F, m - 0.04, m + 0.04, z1 - h - 0.1, z1 - h - 0.01, d1 - 0.02, 'lazare104-ampoule')
    # la devanture : soubassement de bois, glaces, montants, pilier de pierre et son affiche
    zs = 0.6
    F.pan(s0, X(8.5), 0.0, zs, 0.08, BOIS); F.plat(s0, X(8.5), 0.0, 0.08, zs, (92, 58, 44))
    piece(F, 'buffet', s0 + 0.05, X(8.5), zs, zh, X(0.4), X(7.8))
    for m, l, bas in ((0.0, 0.3, 0.0), (2.1, 0.14, zs), (3.86, 0.18, 0.0), (5.28, 0.18, 0.0), (6.8, 0.14, zs), (8.3, 0.24, 0.0)): F.pan(X(m), X(m + l), bas, zh, 0.09, BOIS)
    F.pan(s0, X(8.5), 2.22, 2.3, 0.07, BOIS)
    F.pan(X(4.02), X(5.3), 0.0, zs, 0.085, (30, 20, 18)); F.pan(X(4.98), X(5.04), 0.95, 1.4, 0.095, (200, 164, 90))
    aplat(F, X(8.54), X(10.0), 0.0, zh, 0.1, 'lazare104-pierre'); F.mur(X(8.94), X(9.6), 0.8, 2.3, 0.11, 'lazare104-toques')
    F.pan(X(10.0), s1, 0.0, zh, 0.07, CAISSON)
    F.pan(s0, s1, zh, zc + 0.02, 0.03, CAISSON)
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.03, 0.1, 0.0, H - 0.04, CAISSON, g)


def kebab(F, s0, s1, H):
    """Façade noire : bandeau à filet orange et emblème, deux stores noirs au nom blanc, affiche rouge, broche au néon, potence « DÖNER »."""
    k = (s1 - s0) / 7.6; X = lambda m: s0 + m * k
    zb = H - 0.5; z0 = zb + 0.04; zh = 2.75
    # bandeau
    aplat(F, s0, s1, zb, H - 0.04, 0.08, 'lazare104-noir')
    for a, b in ((0.1, 2.0), (3.0, 4.9)): aplat(F, X(a), X(b), H - 0.27, H - 0.23, 0.09, 'lazare104-orange')
    F.mur(X(2.25), X(2.75), H - 0.49, H - 0.05, 0.095, 'lazare104-embleme')
    # deux stores, celui de gauche plus avancé, chacun son nom
    for a, b, d1, z1, u in ((0.05, 4.15, 0.78, 2.56, (0.0, 1.0)), (4.25, 7.55, 0.58, 2.62, (0.09, 0.91))):
        h = 0.3; pente(F, X(a), X(b), 0.09, z0, d1, z1, 'lazare104-noir'); banne(F, X(a), X(b), 0.09, z0, d1, z1, h, (18, 18, 20), False)
        F.mur(X(a), X(b), z1 - h, z1, d1, 'lazare104-nom', u)
    # le cône sur la toile de gauche
    u0, u1, v0, v1 = F.R.uv('lazare104-cone', 0, 1, 0, 1); P = lambda m, t: F.q(X(m), 0.78 + (0.09 - 0.78) * t + 0.012, 2.56 + (z0 - 2.56) * t + 0.012)
    F.E._verser(F.E.rasant, [P(1.75, 0.02), P(2.45, 0.02), P(2.45, 0.98), P(1.75, 0.98)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    # les vitres noires, la porte au milieu, l'affiche rouge, le néon
    zs = 0.14
    F.pan(s0, s1, 0.0, zs, 0.06, CADRE_N); piece(F, 'broche', s0 + 0.08, s1 - 0.08, zs, zh, X(2.4), X(6.0))
    for m, l in ((0.0, 0.16), (1.2, 0.08), (2.3, 0.1), (3.6, 0.1), (4.25, 0.3), (7.44, 0.16)): F.pan(X(m), X(m) + l, zs, zh, 0.07, NOIR)
    F.pan(s0, s1, 2.2, 2.28, 0.06, NOIR)
    aplat(F, X(0.16), X(1.2), 0.3, 2.2, 0.05, 'lazare104-rouge'); F.plat(X(0.3), X(1.08), 0.05, 0.062, 0.8, (236, 232, 228), True, 1.0, z1=1.7)
    F.mur(X(1.5), X(2.14), 1.05, 2.1, 0.05, 'lazare104-neon')
    F.pan(X(4.62), X(5.9), zs, 1.0, 0.05, CADRE_N); F.pan(X(6.2), X(7.3), 0.5, 2.1, 0.05, (38, 58, 110))
    F.pan(s0, s1, zh, zb, 0.03, NOIR)
    for s, g in ((s0, -1), (s1, 1)): F.joue(s, -0.03, 0.08, 0.0, H - 0.04, NOIR, g)
    drapeau(F, s1 - 0.12, z0 + 0.02, 'lazare104-doner', 0.62, 0.28, (20, 20, 22), 0.12)


FACADES = {'buffet': cafe, 'broche': kebab}
LOIN = {'buffet': (), 'broche': ()}
