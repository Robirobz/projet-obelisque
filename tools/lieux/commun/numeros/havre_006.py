"""6, rue du Havre (lieu `havre`, T776). `qui_est_la.py` : Orange, « dessiner » (OpenStreetMap du 6 sept. 2026). Photos Panoramax du 15 oct. 2026, regardées seulement.
La boutique prend trois baies entre quatre piliers de pierre.

mandarine (le jeu dit « Oranje »)
  police : grotesque grasse à bouts droits, O capital puis bas de casse, lettres orange serrées, au milieu du bandeau (environ 60 % de la baie), capitale 60 % du bandeau
  couleurs : pierre beige claire, bandeaux et menuiseries anthracite presque noirs, lettres et carrés orange vif, vitres sombres
  forme en gros : trois hautes baies sombres entre des piliers ; en bas vitrine sur soubassement à lames, au milieu la porte ; bandeau par baie ; au-dessus une fenêtre
  enseigne sur la rue : cube orange en potence sur le pilier de gauche (vu de la rue)
  signes distinctifs : « Oranje » aux deux baies de côté, carré orange seul à celle du milieu ; « Votre boutique reste ouverte pendant les travaux » en blanc sur la fenêtre de
                       gauche ; petite affiche cadrée d'orange à la fenêtre de droite

L'emblème des carrés est le nôtre (un quartier de mandarine). Les étais métalliques et l'échafaudage voisin (travaux) ne sont pas dessinés."""
import math

import boutiques as BO
from devantures_outils import Panneau, aplat, uni
from enseignes_rue import ecrire, large, quartier

LIEU = 'havre'

ORANGE, ANTHRACITE, CADRE, BLANC, VITRE = (255, 116, 28), (34, 36, 33), (30, 31, 30), (244, 244, 240), (38, 44, 48)
NOM, NOM_L, NOM_H, CAP = 'havre006-nom', 2.0, 0.64, 0.42                           # la plaque du nom, au mètre : jamais étirée
ZS, ZH, ZF = 0.42, 2.28, 2.94                                                      # soubassement, pied et sommet du bandeau


# ---------------------------------------------------------------- les lettres : (largeur, pièces), en hauteurs de capitale
def _arc(cx, cy, rx, ry, a0, a1, ex=0.21, ey=0.19):
    """Un morceau d'anneau, bouts coupés droit."""
    A = [math.radians(a0 + (a1 - a0) * k / 24) for k in range(25)]
    return [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in A] + [(cx + (rx - ex) * math.cos(a), cy + (ry - ey) * math.sin(a)) for a in A[::-1]]


def _barre(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


LETTRES = {
    'O': (1.02, [_arc(0.51, 0.5, 0.51, 0.515, 0, 180), _arc(0.51, 0.5, 0.51, 0.515, 180, 360)]),
    'r': (0.45, [_barre(0, 0, 0.21, 0.75), _arc(0.45, 0.47, 0.35, 0.29, 75, 180, 0.2, 0.19)]),
    'a': (0.66, [_barre(0.45, 0, 0.66, 0.5), _arc(0.34, 0.47, 0.32, 0.29, 0, 165), _arc(0.33, 0.23, 0.33, 0.245, 0, 360, 0.2, 0.17)]),
    'n': (0.66, [_barre(0, 0, 0.21, 0.75), _barre(0.45, 0, 0.66, 0.44), _arc(0.36, 0.42, 0.30, 0.34, 0, 165)]),
    'j': (0.24, [_barre(0.03, -0.12, 0.24, 0.75), _barre(0.03, 0.84, 0.24, 1.02), _arc(-0.06, -0.12, 0.30, 0.25, -90, 0, 0.21, 0.17)]),
    'e': (0.72, [_arc(0.36, 0.375, 0.36, 0.39, 0, 180, 0.2, 0.17), _arc(0.36, 0.375, 0.36, 0.39, 180, 318, 0.2, 0.17), _barre(0.12, 0.32, 0.7, 0.47)]),
}
ECART = 0.075


def largeur_nom(mot='Oranje'): return sum(LETTRES[c][0] + ECART for c in mot) - ECART


def ecrire_nom(t, x, z, h, c, mot='Oranje'):
    for ch in mot:
        w, Q = LETTRES[ch]
        for q in Q: t.d.polygon([t.P(x + u * h, z + v * h) for u, v in q], fill=c)
        x += (w + ECART) * h


def images():
    r = {'havre006-' + n: uni(c) for n, c in (('anthracite', ANTHRACITE),)}

    t = Panneau(NOM_L, NOM_H, 80, ANTHRACITE); ecrire_nom(t, (NOM_L - largeur_nom() * CAP) / 2, (NOM_H - CAP) / 2 + 0.035, CAP, ORANGE); r[NOM] = t.fini()

    t = Panneau(0.5, 0.5, 64, ORANGE); quartier(t.d, *t.P(0.25, 0.25), 0.4 * t.k, BLANC, ORANGE); r['havre006-carre'] = t.fini()

    t = Panneau(3.2, 0.9, 28, VITRE)                                               # la fenêtre : montants, et le reflet des fenêtres d'en face
    for x in (0.35, 1.0, 1.95, 2.6): t.rect(x, 0.15, x + 0.28, 0.62, (56, 63, 68)); t.rect(x + 0.11, 0.15, x + 0.15, 0.62, VITRE)
    for x in (0.0, 1.56, 3.12): t.rect(x, 0, x + 0.08, 0.9, CADRE)
    t.rect(0, 0, 3.2, 0.07, CADRE); t.rect(0, 0.83, 3.2, 0.9, CADRE); r['havre006-fenetre'] = t.fini()

    t = Panneau(2.5, 0.76, 52, VITRE)
    for k, ligne in enumerate(('Votre boutique', 'reste ouverte', 'pendant les travaux')):
        h = min(0.18, 2.4 / large(ligne, 0.2, 0.15)); ecrire(t.d, *t.P(0.05, 0.54 - 0.24 * k), h * t.k, ligne, BLANC, 0.15, 0.2)
    r['havre006-travaux'] = t.fini()

    t = Panneau(0.7, 0.8, 32, ORANGE); t.rect(0.09, 0.09, 0.61, 0.71, (226, 232, 230)); t.rect(0.27, 0.2, 0.43, 0.62, (50, 70, 90)); r['havre006-affiche'] = t.fini()

    t = Panneau(1.0, 0.42, 24, CADRE)                                              # le soubassement à lames
    for z in (0.09, 0.2, 0.31): t.rect(0.04, z, 0.96, z + 0.04, (70, 72, 70))
    r['havre006-lames'] = t.fini()
    return r


def mandarine(F, s0, s1, H):
    q = BO.BOUTIQUES['mandarine']; fond, sol, mur, P = BO.garnir(q); prof = BO.PROF[q['rang']]
    l = (s1 - s0) / (13.5 / 3.25); pile = (s1 - s0 - 3 * l) / 4                    # trois baies égales entre quatre piliers
    k0 = 0                                                                        # le mur de la maison commence à H : tout tient dessous
    for k in range(4):
        a = s0 + k * (l + pile); b = a + pile
        F.pan(a, b, 0.0, H, 0.05, BO.PIERRE)
        for z in (1.15, 2.3): F.pan(a, b, z, z + 0.03, 0.055, BO.teinte(BO.PIERRE, 0.72))
    for k in range(3):
        a = s0 + pile + k * (l + pile); b = a + l; m = (a + b) / 2
        F.mur(a, b, ZF, H, 0.02, 'havre006-fenetre')
        aplat(F, a, b, ZH, ZF, 0.06, 'havre006-anthracite')
        if k == 1: F.mur(m - 0.25, m + 0.25, ZH + 0.09, ZH + 0.59, 0.07, 'havre006-carre')
        else: F.mur(m - NOM_L / 2, m + NOM_L / 2, (ZH + ZF - NOM_H) / 2, (ZH + ZF + NOM_H) / 2, 0.07, NOM)
        zs = 0.06 if k == 1 else ZS
        F.boite(a, b, zs, ZH, prof, fond, sol, mur); F.verre(a, b, zs, ZH, 0.0, True, prof); k0 = F.etaler(a, b, zs, prof, P, q['rang'], k0)
        if k == 1:                                                                  # la porte à deux vantaux
            for x in (m - 0.95, m, m + 0.95): aplat(F, x - 0.05, x + 0.05, 0.0, ZH, 0.03, 'havre006-anthracite')
        else: F.mur(a, b, 0.0, ZS, 0.03, 'havre006-lames')
        aplat(F, a, b, 1.9, 1.99, 0.03, 'havre006-anthracite')
        for x in (a + 0.04, b - 0.04): aplat(F, x - 0.04, x + 0.04, 0.0, ZH, 0.055, 'havre006-anthracite')
    a = s0 + pile; F.mur(a + 0.15, a + 2.65, ZF + 0.05, ZF + 0.81, 0.03, 'havre006-travaux')
    b = s1 - pile; F.mur(b - 1.1, b - 0.5, ZF + 0.1, ZF + 0.79, 0.03, 'havre006-affiche')
    x = s0 + pile / 2; uv = F.R.uv('havre006-carre', 0, 1, 0, 1)                    # le cube en potence : ses deux faces, rien d'autre (triangles)
    for g in (1, -1):
        d0, d1 = (0.67, 0.05) if g > 0 else (0.05, 0.67); A, B, C, D = uv
        F.E._verser(F.E.rasant, [F.q(x + g * 0.03, d0, ZH + 0.02), F.q(x + g * 0.03, d1, ZH + 0.02), F.q(x + g * 0.03, d1, ZH + 0.64), F.q(x + g * 0.03, d0, ZH + 0.64)], (F.t[0] * g, F.t[1] * g, 0), None, uv=[(A, C), (B, C), (B, D), (A, D)])


FACADES = {'mandarine': mandarine}
LOIN = {'mandarine': ()}
