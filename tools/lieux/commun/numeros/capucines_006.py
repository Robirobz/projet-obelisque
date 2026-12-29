"""6, boulevard des Capucines (lieu `capucines`, T874). `qui_est_la.py` (adresse en 75009) : Nocibé (OSM d'octobre 2025) et Mango (OSM de septembre 2026), tous deux sur les photos
du 29 oct. 2026 ; « Nocibay » et « Mangue » (`commerces.md`). Photos Panoramax regardées seulement ; la nacelle de travaux n'est pas dessinée.

Nocibay (`cap6-parfumerie`)
  police : « NOCIBAY » en capitales fines sans empattement, rondes, blanches, espacées ; deux fois, sur le bandeau noir ; au-dessus de l'entrée, « L'INSTITUT » doré sous un emblème, sur panneau rouge sombre
  couleurs : noir (bandeau, montants, pilier), vitrines entièrement voilées de beige rosé, rouge sombre et or de l'institut
  forme en gros : front noir ; à gauche deux larges vitrines voilées autour d'un pilier noir à quatre ronds, à droite la porte vitrée double à cadres noirs entre deux voiles
  enseigne sur la rue : aucune ; le panneau rouge est à l'entresol
  signes distinctifs : les voiles beige rosé, le pilier aux quatre ronds, le panneau rouge

Mangue (`cap6-vetements`)
  police : « MANGUE » en capitales sans empattement, demi-grasses, larges et rondes, blanches, grandes, au milieu du bandeau ; aucune ligne secondaire
  couleurs : devanture gris chaud clair (bandeau et piliers), intérieur éclairé chaud derrière les glaces
  forme en gros : bandeau plein sur trois baies hautes séparées par des piliers gris, porte au milieu
  enseigne sur la rue : aucune
  signes distinctifs : le grand nom blanc sur gris, la pierre claire autour"""
import numpy as np

import boutiques as BO
from devantures_outils import Panneau, aplat, uni
from enseignes_rue import glyphe

LIEU = 'capucines'
NOCI, MANG = 'cap6-parfumerie', 'cap6-vetements'
NOIR, NOIR2 = (26, 30, 25), (48, 52, 46)
VOILE, VOILE2 = (234, 190, 160), (218, 176, 148)
NOIRP = (36, 34, 22)                                              # le noir peint : la feuille tire au bleu
ROUGE, OR, BLANC = (128, 34, 44), (214, 176, 112), (246, 246, 242)
GRIS, GRIS2 = (196, 183, 162), (150, 140, 124)


def nom(t, texte, x0, x1, z, h, c, e, esp):
    """Capitales au trait égal ; l'apostrophe, absente des glyphes, est un petit trait."""
    g = [(0.12, [[(0.06, 1.0), (0.04, 0.72)]]) if q == "'" else glyphe(q) for q in texte]
    kx = (x1 - x0 - e * h) / (sum(w + esp for w, _ in g) - esp); x = x0 + e * h / 2; ep = round(e * h * t.k)
    for w, T in g:
        for Q in T:
            R = [t.P(x + a * kx, z + e * h / 2 + b * h * (1 - e)) for a, b in Q]
            t.d.line(R, fill=c, width=ep, joint='curve')
            for X, Y in (R[0], R[-1]): t.d.ellipse([X - ep / 2, Y - ep / 2, X + ep / 2, Y + ep / 2], fill=c)
        x += (w + esp) * kx


def images():
    r = {}
    t = Panneau(3.1, 0.6, 52, NOIRP); nom(t, 'NOCIBAY', 0.1, 3.0, 0.11, 0.39, BLANC, 0.105, 0.34); r['cap006-nocibay'] = t.fini()
    p = Panneau(0.6, 1.9, 28, NOIRP)
    for k in range(4):
        z = 0.32 + 0.42 * k; p.d.ellipse([*p.P(0.15, z + 0.15), *p.P(0.45, z - 0.15)], fill=(176, 180, 172)); p.d.ellipse([*p.P(0.23, z + 0.07), *p.P(0.37, z - 0.07)], fill=(64, 66, 62))
    r['cap006-ronds'] = p.fini()
    i = Panneau(1.9, 1.15, 40, ROUGE)                                 # emblème à nous : quatre points en losange
    for x, z in ((0.95, 0.99), (0.95, 0.69), (0.8, 0.84), (1.1, 0.84)): i.d.ellipse([*i.P(x - 0.085, z + 0.085), *i.P(x + 0.085, z - 0.085)], outline=OR, width=round(0.045 * i.k))
    nom(i, "L'INSTITUT", 0.13, 1.77, 0.18, 0.3, OR, 0.15, 0.28); r['cap006-institut'] = i.fini()
    m = Panneau(4.6, 0.68, 40, GRIS); nom(m, 'MANGUE', 0.15, 4.45, 0.09, 0.5, BLANC, 0.23, 0.32); r['cap006-mangue'] = m.fini()
    for n, c in (('cap006-voile', VOILE), ('cap006-voile2', VOILE2), ('cap006-gris', GRIS), ('cap006-noir', NOIRP)): r[n] = uni(c)
    return r


def nocibay(F, s0, s1, H):
    """Front noir : deux voiles et leur pilier à ronds, l'entrée à droite, le nom deux fois, le panneau rouge à l'entresol."""
    b = BO.BOUTIQUES[NOCI]; fond, sol, mur, _ = BO.garnir(b); L = s1 - s0; u = lambda f: s0 + f * L
    zh = min(2.8, H - 0.7); p0, p1 = u(0.71), u(0.85)
    F.porte(p0, p1, zh, NOIR, fond, sol, mur)
    pm = (p0 + p1) / 2; F.pan(pm - 0.05, pm + 0.05, 0.3, zh - 0.25, -0.22, NOIR)                 # porte à deux battants
    for a, e, v in ((u(0.02), u(0.21), 'cap006-voile'), (u(0.225), u(0.405), 'cap006-voile2'), (u(0.475), u(0.655), 'cap006-voile'), (u(0.875), u(0.98), 'cap006-voile')):
        aplat(F, a, e, 0.24, zh, 0.02, v)
    F.mur(u(0.415), u(0.465), 0.24, zh, 0.09, 'cap006-ronds')
    for a, e in ((s0, u(0.02)), (u(0.21), u(0.225)), (u(0.405), u(0.415)), (u(0.465), u(0.475)), (u(0.655), p0), (p1, u(0.875)), (u(0.98), s1)):
        F.pan(a, e, 0.0, zh, 0.08, NOIR)
    for a, e in ((u(0.02), u(0.405)), (u(0.475), u(0.655)), (u(0.875), u(0.98))): F.pan(a, e, 0.0, 0.24, 0.07, NOIR)
    aplat(F, s0, s1, zh, H, 0.11, 'cap006-noir'); F.plat(s0, s1, 0.0, 0.11, zh, NOIR2, False)
    z = (zh + H) / 2
    for c in (u(0.215), pm): F.mur(c - 1.55, c + 1.55, z - 0.3, z + 0.3, 0.125, 'cap006-nocibay')
    F.mur(pm - 0.95, pm + 0.95, H + 0.12, H + 1.27, 0.34, 'cap006-institut')
    F.bloc(s0, s1, 0.0, 0.16, H - 0.05, H + 0.04, NOIR2, 'fhb')
    F.joue(s0, -0.03, 0.11, 0.0, H, NOIR, -1); F.joue(s1, -0.03, 0.11, 0.0, H, NOIR, 1)


def mangue(F, s0, s1, H):
    """Gris clair : bandeau plein au grand nom, trois baies entre des piliers ; derrière la glace, la boutique ordinaire, inchangée."""
    b = BO.BOUTIQUES[MANG]; fond, sol, mur, P = BO.garnir(b); prof, zs = BO.PROF[b['rang']], b['bas']; L = s1 - s0
    zh = min(2.8, H - 0.75); m = (s0 + s1) / 2; p0, p1 = m - 0.75, m + 0.75; g = min(0.9, L * 0.07)
    F.porte(p0, p1, zh, GRIS2, fond, sol, mur)
    k0 = 0
    for x, y in ((s0 + g, p0 - g * 0.8), (p1 + g * 0.8, s1 - g)):
        F.boite(x, y, zs, zh, prof, fond, sol, mur); F.verre(x, y, zs, zh, 0.0, False, prof); k0 = F.etaler(x, y, zs, prof, P, b['rang'], k0)
        F.pan(x, y, 0.0, zs, 0.08, GRIS2)
    for x, y in ((s0, s0 + g), (p0 - g * 0.8, p0), (p1, p1 + g * 0.8), (s1 - g, s1)):
        aplat(F, x, y, 0.0, zh, 0.09, 'cap006-gris')
    aplat(F, s0, s1, zh, H, 0.11, 'cap006-gris'); F.plat(s0, s1, 0.0, 0.11, zh, GRIS2, False)
    z = (zh + H) / 2; F.mur(m - 2.3, m + 2.3, z - 0.34, z + 0.34, 0.125, 'cap006-mangue')
    F.joue(s0, -0.03, 0.11, 0.0, H, GRIS2, -1); F.joue(s1, -0.03, 0.11, 0.0, H, GRIS2, 1)


FACADES = {NOCI: nocibay, MANG: mangue}
LOIN = {NOCI: ((0.0, 2.8, -0.05, VOILE2), (2.8, None, 0.02, NOIR)), MANG: ((0.0, 2.8, -0.05, (120, 100, 78)), (2.8, None, 0.02, GRIS2))}
