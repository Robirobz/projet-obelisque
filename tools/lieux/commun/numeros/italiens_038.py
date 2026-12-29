"""38, boulevard des Italiens (lieu `capucines`, T898). `qui_est_la.py` (29 déc. 2026) : Boggi (habillement) et Calzedonia (habillement), OpenStreetMap du
2025-08-26, rien contre eux. Le musée (fanions magenta) : OSM le donne au n° 30, à moins de 12 m ; il est dessiné ici, à confirmer. Noms du jeu (`commerces.md`) :
Bogi, Paradoxe Museum, Calzédonio. Vu sur les photos Panoramax du 29 oct. 2026, regardées seulement (23 à 26 m). Le mur est en pierre très claire.
Mètres depuis l'ouest (bord gauche vu de la rue) et depuis le trottoir. Arcs tassés sous l'entablement du jeu (3,6 à 4,2 m ; sur la photo environ 4,9 m).

Habillement (`ita38-vetements`, trois baies)
  police : capitales à empattements grasses, blanc cassé, sur un panneau plat bleu marine ; petite ligne « MILANO » espacée dessous
  couleurs : pierre très claire, panneau et stores bleu marine, vitrines noires, rayons blancs des impostes en éventail
  forme en gros : trois arcs à éventail, sous chacun le panneau puis un store profond ; entre les baies, porte étroite et petite fenêtre
  enseigne sur la rue : aucune
  signes distinctifs : les trois éventails et les trois stores marine identiques
Musée et lingerie (`ita38-musee` : la clef était à la place du front noir)
  police : fanion : capitales bâton grasses blanches sur deux lignes ; front noir : capitales bâton grasses blanches, larges
  couleurs : magenta vif, front noir, pierre claire, fonds sombres
  forme en gros : arc et fanion magenta à gauche ; long bandeau noir sous deux éventails, porte en retrait à droite
  enseigne sur la rue : aucune
  signes distinctifs : le fanion magenta collé au front noir
Le premier fanion magenta (trait illisible), l'affiche et le passage (y 140 à 146) ne sont pas dessinés.
Vitrines : fonds sombres à lueurs rondes, pas de salle."""
import math

from devantures_outils import Panneau, aplat, uni
from enseignes_rue import ecrire, large

LIEU = 'capucines'

PIERRE, JOINT, MARINE, TOILE, MAGENTA, NOIR, VITRE = (232, 224, 208), (186, 176, 158), (38, 52, 92), (92, 98, 120), (232, 30, 140), (24, 21, 18), (36, 31, 28)
BLANC = (244, 240, 230)

# le relevé ferme les murs de ce numéro de y 124,3 (rue de la Chaussée-d'Antin) à 158,2 ; les places vues sur les photos, décalées d'environ 8 m par
# leur géolocalisation, s'y rangent ; la maison change à y 146, aucune devanture n'est à cheval
# le relevé ferme les murs de ce numéro de y 124,3 (rue de la Chaussée-d'Antin) à 158,2 ; les places vues sur les photos, décalées d'environ 8 m par
# leur géolocalisation, s'y rangent. La maison change à y 146 et la liste du lieu a deux clefs (38 devantures en tout, t853) : la seconde porte le second fanion
# et le front noir ; le premier fanion et le passage (y 140 à 146) restent le mur ordinaire.
LIGNES = {'ita38-vetements': ('N', 132.1, 14.2, 'ita38-vetements', '', 'homme', 'T', 'noir', {}),
          'ita38-musee': ('N', 152.2, 11.7, 'ita38-musee', '', 'ecran', 'T', 'clair', {})}


def plaque(l, h, fond, lignes, PX=110):
    """Lignes centrées (texte, pied, hauteur, largeur, trait, écart, genre, teinte), en mètres."""
    p = Panneau(l, h, PX, fond)
    for texte, z, ht, w, e, esp, genre, c in lignes:
        nat = large(texte, esp, e) * ht
        im = Panneau(nat + 0.2, ht * 1.6, PX, fond); ecrire(im.d, *im.P(0.1, ht * 0.25), ht * im.k, texte, c, e, esp, genre)
        bb = im.im.crop((round(0.1 * im.k - e * ht * im.k), 0, round((0.1 + nat) * im.k + e * ht * im.k), im.im.height))
        g = bb.resize((round(w * p.k), round(bb.height * p.k / im.k)))
        p.im.paste(g, (round((p.im.width - g.width) / 2), round(p.P(0, z + ht * 1.35)[1])))
    return p.fini()


def images():
    r = {'italiens038-' + n: uni(c) for n, c in (('pierre', PIERRE), ('joint', JOINT), ('marine', MARINE), ('toile', TOILE), ('magenta', MAGENTA),
                                                  ('noir', NOIR), ('vitre', VITRE))}
    r['italiens038-bogi'] = plaque(2.3, 0.52, MARINE, (('BOGI', 0.17, 0.27, 1.45, 0.2, 0.2, 'plume', BLANC), ('MILANO', 0.04, 0.085, 0.7, 0.14, 0.5, 'baton', BLANC)))
    r['italiens038-musee'] = plaque(2.6, 0.56, MAGENTA, (('PARADOXE', 0.29, 0.21, 2.2, 0.22, 0.24, 'baton', BLANC), ('MUSEUM', 0.04, 0.19, 1.6, 0.22, 0.3, 'baton', BLANC)), 82)
    r['italiens038-calz'] = plaque(4.6, 0.46, NOIR, (('CALZÉDONIO', 0.05, 0.28, 4.3, 0.24, 0.3, 'baton', BLANC),), 82)
    return r


def a(F, s0, s1, z0, z1, d, nom):
    aplat(F, s0, s1, z0, z1, d, 'italiens038-' + nom)


def disque(F, s, z, rx, rz, d, c, k=1.0, n=6, biais=0.3):
    """Lueur ronde, un peu irrégulière, à demi fondue dans la vitre sombre."""
    c = tuple((3 * v + 2 * w) // 5 for v, w in zip(c, VITRE))
    P = [F.q(s + rx * math.cos(2 * math.pi * i / n + biais) * (1.0, 0.82, 1.12)[i % 3], d, z + rz * math.sin(2 * math.pi * i / n + biais)) for i in range(n)]
    F.E.rel(P, (*F.n, 0), c, k, lampe=True)


def arc(F, c, r, zb, zh, d=0.03):
    """Imposte en éventail : demi-disque de vitre sombre, cinq rayons et l'appui blancs."""
    rz = zh - zb; Q = lambda t, q=1.0: (c + r * q * math.cos(t), zb + rz * q * math.sin(t))
    T = [math.pi * i / 6 for i in range(7)]
    F.E.rel([F.q(u, d, z) for u, z in map(Q, T)], (*F.n, 0), (52, 62, 66), 1.0)
    for i in (1, 2, 3, 4, 5):
        t = math.pi * i / 6; u, z = Q(t, 0.96); nx, nz = -math.sin(t) * 0.04, math.cos(t) * 0.04
        F.E.rel([F.q(c - nx, d + 0.01, zb - nz), F.q(u - nx, d + 0.01, z - nz), F.q(u + nx, d + 0.01, z + nz), F.q(c + nx, d + 0.01, zb + nz)], (*F.n, 0), BLANC, 1.5, lampe=True)
    a(F, c - r - 0.05, c + r + 0.05, zb - 0.07, zb, d + 0.015, 'pierre')


def pierre(F, s0, s1, H, trous):
    """Le mur de pierre claire, découpé autour des baies, à joints horizontaux sur les trumeaux."""
    x = s0
    for u, v, z in trous + [(s1, s1, 0)]:
        if u - x > 0.02:
            a(F, x, u, 0.0, H, 0.0, 'pierre')
            for h in (0.6, 1.4, 2.2): a(F, x, u, h, h + 0.025, 0.006, 'joint')
        if v > u: a(F, u, v, z, H, 0.0, 'pierre')
        x = v


def store(F, s0, s1, z0, z1, d, toile, joue):
    """Store profond : toile inclinée du mur (z1) au bord (z0, saillie d), retombée et joues."""
    u0, u1, v0, v1 = F.R.uv('italiens038-' + toile, 0.25, 0.75, 0.25, 0.75)
    F.E._verser(F.E.rasant, [F.q(s0, d, z0), F.q(s1, d, z0), F.q(s1, 0.05, z1), F.q(s0, 0.05, z1)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    a(F, s0, s1, z0 - 0.16, z0, d, 'marine')
    for s, g in ((s0, -1), (s1, 1)):
        F.E.rel([F.q(s, 0.05, z1), F.q(s, d, z0), F.q(s, d, z0 - 0.16), F.q(s, 0.05, z1 - 0.42)], (F.t[0] * g, F.t[1] * g, 0), joue, 1.1)


def vetements(F, s0, s1, H):
    """Trois baies : éventail, panneau marine au nom, store profond, vitrine sombre ; entre elles une porte étroite sous une petite fenêtre."""
    L = s1 - s0; pas = L / 3; baies = [s0 + pas * (i + 0.5) for i in range(3)]; zr = H - 0.02
    portes = [s0 + pas, s0 + 2 * pas]
    trous = sorted([(c - 1.15, c + 1.15, 3.2) for c in baies] + [(p - 0.4, p + 0.4, 2.35) for p in portes])
    pierre(F, s0, s1, H, trous)
    lueurs = (((-0.55, 1.25, 0.2, 0.55, (196, 168, 130)), (0.45, 1.6, 0.24, 0.2, (210, 172, 112))),
              ((-0.3, 1.55, 0.34, 0.2, (206, 178, 128)), (0.5, 1.0, 0.19, 0.45, (150, 140, 128))),
              ((0.05, 1.05, 0.22, 0.6, (174, 156, 128)), (-0.6, 1.75, 0.15, 0.15, (214, 180, 120))))
    for i, c in enumerate(baies):
        a(F, c - 1.15, c + 1.15, 0.0, 2.72, -0.2, 'vitre')
        for dx, z, rx, rz, col in lueurs[i]: disque(F, c + dx, z, rx, rz, -0.19 + 0.002 * i, col, 0.75, biais=0.3 + i)
        for s in (c - 1.15, c + 0.05, c + 1.09): a(F, s, s + 0.06, 0.22, 2.3, -0.04, 'noir')
        arc(F, c, 1.1, 3.25, zr)
        F.mur(c - 1.15, c + 1.15, 2.68, 3.2, 0.06, 'italiens038-bogi')
        store(F, c - 1.15, c + 1.15, 2.22, 2.68, 1.05, 'marine' if i == 2 else 'toile', MARINE)
    for p in portes:
        a(F, p - 0.4, p + 0.4, 0.0, 2.35, -0.25, 'noir')
        a(F, p - 0.32, p + 0.32, 2.65, 3.25, 0.012, 'vitre')
        a(F, p - 0.025, p + 0.025, 2.65, 3.25, 0.018, 'pierre')


def musee(F, s0, s1, H):
    """À gauche, l'arc et le fanion magenta au nom du musée ; à droite, le front noir sous deux éventails, son nom en grand et sa porte en retrait."""
    c = s0 + 2.1; u, v = s0 + 4.6, s1 - 0.1; zb = 2.4; zh = 3.02; pl = v - 1.45
    pierre(F, s0, s1, H, [(c - 1.55, c + 1.55, 2.76), (u, v, zh)])
    a(F, c - 1.55, c + 1.55, 0.0, 2.76, -0.18, 'vitre')
    disque(F, c + 0.5, 1.4, 0.36, 0.3, -0.17, (176, 130, 138), 0.7, biais=2.3)
    disque(F, c - 0.65, 0.85, 0.18, 0.24, -0.168, (200, 166, 92), 0.7, biais=3.3)
    for s in (c - 1.55, c - 0.03, c + 1.49): a(F, s, s + 0.06, 0.0, 2.2, -0.04, 'noir')
    arc(F, c, 1.45, 2.82, H - 0.01)
    F.mur(c - 1.3, c + 1.3, 2.2, 2.76, 0.1, 'italiens038-musee')
    for x in (u + 1.75, v - 1.75): arc(F, x, 1.05, zh + 0.09, H - 0.01)
    a(F, u, pl, 0.0, zb, -0.2, 'vitre')
    for x, z, rx, rz, col in ((u + 0.6, 1.25, 0.22, 0.5, (196, 150, 140)), (u + 1.8, 1.65, 0.3, 0.22, (212, 178, 140)), (u + 3.9, 1.3, 0.24, 0.42, (172, 128, 128))):
        disque(F, x, z, rx, rz, -0.19, col, 0.75, biais=x)
    a(F, pl, v, 0.0, zb, -0.45, 'vitre')                              # porte en retrait
    a(F, pl + 0.68, pl + 0.73, 0.0, 2.2, -0.44, 'joint')
    F.E.rel([F.q(pl, -0.45, 0.0), F.q(pl, 0.05, 0.0), F.q(pl, 0.05, zb), F.q(pl, -0.45, zb)], (F.t[0], F.t[1], 0), NOIR)
    for x in (u, u + 1.75, u + 3.5, pl - 0.1, v - 0.1): a(F, x, x + 0.1, 0.0, zb, 0.02, 'noir')
    a(F, u, v, zb, zh, 0.05, 'noir')
    m = (u + v) / 2
    F.mur(m - 2.3, m + 2.3, zb + 0.08, zb + 0.54, 0.07, 'italiens038-calz')


FACADES = {'ita38-vetements': vetements, 'ita38-musee': musee}
# vue d'un lieu voisin : (bas, haut, saillie, teinte) ; haut `None` : l'entablement
LOIN = {'ita38-vetements': ((0.0, 2.2, -0.05, VITRE), (2.2, 3.2, 0.05, MARINE), (3.2, None, 0.02, (214, 206, 190))),
        'ita38-musee': ((0.0, 2.4, -0.05, VITRE), (2.4, 3.02, 0.05, NOIR), (3.02, None, 0.02, (214, 206, 190)))}
