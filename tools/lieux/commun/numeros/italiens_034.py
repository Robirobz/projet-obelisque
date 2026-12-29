"""34, boulevard des Italiens (lieu `capucines`, T899). `qui_est_la.py` (29 déc. 2026) : une restauration rapide (nom : `commerces.md`, OpenStreetMap du 2026-12-12), rien contre lui ;
marque déformée en « McDonard's ».
Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement (22 à 27 m, à demi cachées par un car et un camion selon la vue) : le store vert au M jaune est à lui et
non à l'hôtel du 32, dont l'entrée, plus à droite, porte un panneau « HOTEL » sur la pierre et l'enseigne verticale.

Restauration rapide (`ita34-rapide`)
  police : un grand M jaune sur un panneau noir (le plus lisible), et le nom en petites lettres bâton grasses blanches sur le store de gauche
  couleurs : store vert sombre, panneau et devanture noirs, jaune vif, blanc, petites taches orange de la carte affichée
  forme en gros : deux stores inclinés et profonds, celui de gauche plus haut ; à gauche une borne noire dressée devant la façade (M et carte) ; dessous, devanture sombre à porte
  enseigne sur la rue : la borne noire au M jaune
  signes distinctifs : le M jaune sur noir, les deux stores verts, la bande blanche à traits rouges sur le store de droite (illisible : des traits, pas de mots)
Écart voulu : notre M est à fûts droits, non les arches de la marque. Vitrines : fond sombre à lueurs rondes, sans salle."""
import numpy as np

from devantures_outils import Panneau, aplat, uni

LIEU = 'capucines'

NOM = "McDonard's"
SOMBRE, NOIR, VERT, VERTC, JAUNE, BLANC, ORANGE, ROUGE, PIERRE = (20, 22, 18), (20, 20, 20), (52, 82, 56), (74, 108, 76), (250, 190, 20), (244, 244, 238), (220, 120, 34), (184, 40, 34), (200, 190, 168)


def images():
    r = {'italiens034-' + n: uni(c) for n, c in (('sombre', SOMBRE), ('noir', NOIR), ('vert', VERT), ('vertc', VERTC), ('blanc', BLANC), ('pierre', PIERRE), ('metal', (132, 124, 112)))}
    # le grand M de la borne, à fûts droits
    p = Panneau(0.95, 0.85, 80, NOIR)
    pts = ((0.13, 0.08), (0.2, 0.77), (0.33, 0.77), (0.475, 0.33), (0.62, 0.77), (0.75, 0.77), (0.82, 0.08), (0.69, 0.08), (0.65, 0.52), (0.53, 0.18), (0.42, 0.18), (0.30, 0.52), (0.26, 0.08))
    p.d.polygon([p.P(*c) for c in pts], fill=JAUNE); r['italiens034-m'] = p.fini()
    # la carte affichée : trois rangs de vignettes, des rondeurs orange et des traits clairs, sans texte
    p = Panneau(0.95, 1.2, 40, NOIR)
    for j, z in enumerate((0.82, 0.45, 0.1)):
        for i, x in enumerate((0.08, 0.52)):
            p.d.ellipse([*p.P(x, z + 0.3), *p.P(x + 0.35, z + 0.07)], fill=((228, 138, 40), (196, 92, 30), (240, 176, 62))[(i + 2 * j) % 3]); p.rect(x + 0.02, z, x + 0.3, z + 0.035, BLANC)
    r['italiens034-carte'] = p.fini()
    # la retombée de gauche : le nom en petit caractère blanc, au fond vert du store
    p = Panneau(2.2, 0.38, 90, VERT); p.baton(0.1, 2.1, 0.07, 0.25, NOM, BLANC, e=0.21, esp=0.22); r['italiens034-nom'] = p.fini()
    # la bande blanche de droite, à traits rouges illisibles
    p = Panneau(1.7, 0.18, 40, BLANC)
    for i, l in enumerate((0.14, 0.09, 0.2, 0.12, 0.17, 0.08, 0.15)):
        x = 0.12 + i * 0.22; p.rect(x, 0.05, x + l, 0.13, ROUGE)
    r['italiens034-bande'] = p.fini()
    d = np.hypot(*np.mgrid[-1:1:24j, -1:1:24j]); t = np.clip((1 - d) * 1.7, 0, 1)[..., None]
    r['italiens034-halo'] = (np.uint8(np.array(SOMBRE) + t * (np.array((150, 108, 52)) - np.array(SOMBRE))), 1, 1, None)
    return r


def a(F, s0, s1, z0, z1, d, nom):
    aplat(F, s0, s1, z0, z1, d, 'italiens034-' + nom)


def store(F, s0, s1, zm, zb, D, teinte_toile, joue):
    """Toile inclinée et profonde, retombée et joues."""
    u0, u1, v0, v1 = F.R.uv('italiens034-' + teinte_toile, 0.25, 0.75, 0.25, 0.75)
    F.E._verser(F.E.rasant, [F.q(s0, D, zb), F.q(s1, D, zb), F.q(s1, 0.08, zm), F.q(s0, 0.08, zm)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    a(F, s0, s1, zb - 0.38, zb, D, 'vert')
    for s, g in ((s0, -1), (s1, 1)):
        F.E.rel([F.q(s, 0.08, zm), F.q(s, D, zb), F.q(s, D, zb - 0.38), F.q(s, 0.08, zb - 0.1)], (F.t[0] * g, F.t[1] * g, 0), joue, 1.0)


def rapide(F, s0, s1, H):
    """Devanture sombre sous deux stores verts profonds ; la borne noire au M jaune et à la carte, dressée devant à gauche."""
    L = s1 - s0; X = lambda f: s0 + f * L
    a(F, s0, s1, 0.0, 3.5, -0.12, 'sombre')
    a(F, s0, s1, 3.0, H, -0.02, 'pierre')
    for f, z, r in ((0.3, 1.5, 0.35), (0.55, 2.0, 0.25), (0.8, 1.3, 0.5)):
        F.mur(X(f) - r, X(f) + r, z - r * 0.8, z + r * 0.8, -0.113, 'italiens034-halo')
    F.verre(X(0.2), s1 - 0.1, 0.4, 2.5, 0.0, False)
    for f in (0.2, 0.44, 0.63, 0.82, 0.985):
        a(F, X(f) - 0.05, X(f) + 0.05, 0.0, 2.5, 0.06, 'noir')
    a(F, X(0.2), s1, 0.0, 0.4, 0.05, 'noir')
    for f in (0.445, 0.53, 0.615):                                 # la porte double : montants et traverse en métal
        a(F, X(f), X(f) + 0.05, 0.0, 2.3, 0.07, 'metal')
    a(F, X(0.445), X(0.615) + 0.05, 2.24, 2.3, 0.072, 'metal')
    store(F, X(0.17), X(0.585), 3.5, 2.92, 1.35, 'vert', VERT)
    store(F, X(0.6), s1 - 0.03, 3.2, 2.6, 1.2, 'vertc', VERT)
    c = X(0.375); F.mur(c - 1.1, c + 1.1, 2.54, 2.92, 1.36, 'italiens034-nom')
    F.mur(X(0.645), X(0.645) + 1.7, 2.3, 2.48, 1.215, 'italiens034-bande')
    # la borne : bloc noir devant la façade, M en tête, carte dessous
    F.bloc(s0 + 0.05, s0 + 1.1, 0.0, 0.2, 0.0, 2.9, NOIR, 'fgdh')
    F.mur(s0 + 0.1, s0 + 1.05, 1.98, 2.83, 0.215, 'italiens034-m')
    F.mur(s0 + 0.1, s0 + 1.05, 0.55, 1.75, 0.215, 'italiens034-carte')


FACADES = {'ita34-rapide': rapide}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'ita34-rapide': ((0.0, 2.55, -0.05, NOIR), (2.55, 3.45, 0.4, VERT), (3.45, None, 0.02, PIERRE))}
