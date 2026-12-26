"""Commerces d'une rue (T553) : devantures de bois ou de pierre, vitrines garnies selon le métier (`pieces_vitrine.py`), enseignes (`enseignes_rue.py`), stores,
drapeaux. La fiche dit où : `style.commerces`, [côté -1 ou 1, début, fin, clef], en mètres le long de l'axe ; `BOUTIQUES` dit quoi, une ligne par commerce, la
même pour toutes les rues. Trois appels en tout : une feuille par côté de la rue (l'ombre, le soleil) et les glaces ; le relief va dans le mobilier du lieu.
Aucun programme de plus : matières de la place (`t38-vitres`, `vcFlat`, `nappe-eau`)."""
import math

import numpy as np
from PIL import Image

import devantures as DV
import enseignes_rue as ER
import grand_magasin as GM
import pieces_vitrine as PV
from atlas_magasins import ranger
from facades import RENVOI
from repere import oreilles
from silhouettes import teinte
from zones_outils import webp

L_FEUILLE, GAIN, H_ENS, H_ENS_T, COTE_DR = 1024, 1.35, 28, 22, 38                 # feuille ; éclat des vitrines ; texels de haut d'une enseigne propre, d'une simple, d'un drapeau
PROF = {'P': 1.3, 'E': 0.9, 'T': 0.62}                                           # fond des vitrines selon le rang (docs/lieux/commerces.md, « Le tri »)
SOLEIL = (0.62, 0.61, 0.58)                                                      # le côté au soleil reçoit deux fois la lumière de l'autre : ses vitrines blanchissaient
PIERRE, BRONZE, SEUIL = (206, 196, 174), (70, 58, 46), (168, 160, 146)


def B(metier, rang, c, ens=None, rang0=0, porte=0.5, pierre=False, store=None, dr=None, bas=0.42, cadre=None, pieces=None, fond=None, bande=None, terrasse=None):
    """`c` : bois de la devanture ; `rang0` : où elle prend ses pièces et son fond dans son métier ; `porte` : sa place, 0 à 1, None : aucune ; `pierre` : bandeau et
    piles de la maison ; `store` : couleur, le nom passe alors sur le lambrequin ; `dr` : drapeau ; `bas` : hauteur de l'allège ; `terrasse` : rangs de tables."""
    return dict(metier=metier, rang=rang, c=c, ens=ens, rang0=rang0, porte=porte, pierre=pierre, store=store, dr=dr, bas=bas, cadre=cadre or teinte(c, 1.35), pieces=pieces, fond=fond, bande=bande, terrasse=terrasse)


NOIR, ARDOISE, BLANC, ACIER = (30, 29, 31), (50, 55, 58), (232, 228, 218), (72, 76, 80)
BOUTIQUES = {
    'colonnade': B('cafe', 'E', (96, 48, 36), 'colonnade', store=(186, 46, 40), terrasse=(0.75,)), 'kujtali': B('maille', 'T', (188, 178, 158), 'kujtali', pierre=True, bas=0.2, cadre=ACIER), 'cluzeraie': B('chocolat', 'E', (24, 38, 33), 'cluzeraie', store=(24, 38, 33), pieces=('coffrets', 'macarons')), 'saintjacques': B('marin', 'E', (92, 62, 42), 'saintjacques', store=(38, 40, 72)),
    'belleroche': B('optique', 'T', (96, 64, 44), 'belleroche', dr='dr-besicles', cadre=(196, 156, 88)), 'kozeme': B('mode', 'E', (188, 178, 158), 'kozeme', pierre=True, bas=0.12, cadre=ACIER, fond='f-blanc', pieces=('tailleur2', 'manteau2', 'tailleur1')), 'filacier': B('couteaux', 'T', NOIR, 'filacier', dr='dr-couteau', bas=0.6),
    'petitvoilier': B('enfant', 'P', (228, 224, 212), 'petitvoilier', dr='dr-voilier', cadre=(250, 248, 240), fond='f-marine', pieces=('enfant1', 'voilier', 'enfant2', 'enfant5')), 'ferme1': B('vide', 'T', NOIR), 'ferme2': B('vide', 'T', (38, 37, 39), rang0=1), 'iksolo': B('enfant', 'T', (214, 212, 206), 'iksolo', store=(238, 236, 230), pieces=('enfant5', 'enfant6', 'enfant2')),
    'jacadabra': B('enfant', 'E', (76, 92, 106), 'jacadabra', 2, pieces=('enfant3', 'enfant6', 'enfant5'), dr='dr-lune'), 'dimanche': B('cafe', 'E', (112, 46, 36), 'dimanche', store=(158, 52, 40), terrasse=(0.75, 2.05)), 'tourmaline': B('montres', 'T', NOIR, 'tourmaline', dr='dr-cadran', bas=0.7, porte=0.8), 'artus': B('calecon', 'P', (126, 34, 34), 'artus', dr='dr-artus', cadre=(224, 196, 150), porte=0.14),
    'vapeur': B('ecran', 'T', (232, 232, 230), 'vapeur', porte=0.8), 'etamine': B('lingerie', 'P', NOIR, 'etamine', dr='dr-noeud', bas=0.25, fond='f-rose', porte=0.86), 'serenade': B('image', 'E', NOIR, 'serenade', bas=0.3, pieces=('drap', 'dessous3', 'dessous1'), fond='f-noir', porte=0.14), 'orchange': B('or', 'T', (40, 50, 96), 'orchange', bas=0.8, porte=0.8),
    'florine': B('mode', 'T', (58, 92, 70), 'florine', 1, store=(46, 84, 62), pieces=('robe3', 'robe1')), 'coronel': B('mode', 'T', (172, 128, 74), 'coronel', 2, cadre=(222, 184, 116)), 'tictac': B('lingerie', 'T', NOIR, 'tictac', 1, fond='f-prune', pieces=('dessous2', 'dessous1', 'soies'), porte=0.2), 'pierrot': B('costume-enfant', 'E', (220, 92, 34), 'pierrot', dr=None, cadre=(248, 176, 84), porte=0.85), 'savonine': B('savon', 'T', NOIR, 'savonine', porte=0.15),
    'gris': B('vide', 'T', (150, 146, 138), pierre=True, porte=None, pieces=()), 'louer': B('vide', 'T', (196, 186, 164), None, 1, pierre=True, cadre=NOIR), 'lainiers': B('mode', 'E', NOIR, 'lainiers', 3, dr='dr-cintre', bas=0.25, fond='f-penderie', pieces=('maille1', 'manteau1', 'robe2', 'tailleur1')), 'marionnette': B('beaute', 'E', (226, 226, 218), 'marionnette', dr='dr-flacon', cadre=(72, 160, 116)), 'epice': B('bain', 'E', (44, 54, 54), 'epice', bas=0.25, porte=0.85),
    'erenie': B('bain', 'E', (236, 234, 228), 'erenie', cadre=NOIR, bas=0.15, fond='f-sable', pieces=('bain3', 'soies', 'bain1', 'bain2')), 'vaudelin': B('bijoux', 'E', (222, 214, 202), 'vaudelin', dr='dr-bague', bas=0.75, fond='f-nuit'), 'carelise': B('chaussures', 'E', (214, 196, 168), 'carelise', store=(222, 144, 118)), 'madurelle': B('rideaux', 'P', (146, 58, 42), 'madurelle', dr='dr-rideau', cadre=(222, 178, 100)),
    'falconetta': B('maille', 'E', (212, 198, 178), 'falconetta', fond='f-plis', bas=0.3), 'christelle': B('mode', 'T', (190, 180, 160), 'christelle', 4, pierre=True, cadre=ACIER, fond='f-sable', pieces=('robe3', 'manteau2', 'robe2')), 'sacocherie': B('sacs', 'E', (234, 226, 214), 'sacocherie', dr='dr-sac', cadre=(120, 112, 104)), 'chaudron': B('cuisine', 'P', ARDOISE, 'chaudron', dr='dr-cocotte', bas=0.5, cadre=(96, 102, 106)),
    'temple': B('cafe', 'E', (40, 36, 34), 'temple', store=(30, 28, 28), terrasse=(0.75, 2.05), cadre=(178, 150, 108)), 'tisanes': B('the', 'E', (36, 30, 72), 'tisanes', dr='dr-tasse', cadre=(206, 170, 92), porte=0.85), 'marechal': B('hotel', 'T', (56, 50, 48), 'marechal', store=(26, 26, 28), terrasse=(0.75,)), 'embruline': B('mode', 'T', (88, 136, 82), 'embruline', 1, pieces=('robe1',), porte=0.8), 'bolivelle': B('meubles', 'E', (196, 196, 188), 'bolivelle', dr='dr-fauteuil', bas=0.25),
    'celadon': B('hotel', 'T', (232, 230, 220), 'celadon', bas=0.3), 'clairiere': B('bas', 'T', (108, 128, 150), 'clairiere', cadre=(170, 188, 204)), 'clarence': B('mariee', 'P', (228, 224, 216), 'clarence', cadre=(248, 246, 240), bas=0.25, fond='f-nuit'), 'welline': B('mode', 'T', (238, 236, 230), 'welline', 5, fond='f-blanc', pieces=('manteau2', 'manteau1')), 'helice': B('coiffure', 'T', (238, 240, 238), 'helice', cadre=(64, 178, 176)), 'natalune': B('bebe', 'E', (240, 238, 230), 'natalune', cadre=(250, 248, 242), porte=0.85),
    'edensquare': B('homme', 'E', (36, 41, 48), 'edensquare', dr='dr-cintre', cadre=(92, 100, 110)), 'cafelin': B('homme', 'T', (36, 40, 56), 'cafelin', 2, fond='f-plis', pieces=('chemise1', 'chemise3', 'chemise2'))}


def garnir(b):
    """(fond, sol, joues, pièces) d'une boutique : les siennes, sinon celles de son métier à partir de son rang."""
    fonds, sol, mur, P = PV.METIERS[b['metier']]; P = P if b['pieces'] is None else b['pieces']; k = b['rang0'] % max(1, len(P)); return b['fond'] or fonds[b['rang0'] % len(fonds)], sol, mur, [*P[k:], *P[:k]]


class Devanture(GM.Front):
    """Un front vu de dehors, sur la feuille des boutiques."""
    def __init__(self, E, a, b, R): super().__init__(E, a, b); self.R = R

    def mur(self, s0, s1, z0, z1, d, nom, u=(0, 1), v=(0, 1)):
        a, b, c, e = self.R.uv(nom, *u, *v); self.E._verser(self.E.rasant, [self.q(s0, d, z0), self.q(s1, d, z0), self.q(s1, d, z1), self.q(s0, d, z1)], (*self.n, 0), None, uv=[(a, c), (b, c), (b, e), (a, e)])

    def carte(self, nom, s, d, z, ech=1.0, sens=1):
        T, C, l, h = self.R.coins[nom]; M = self.E.rasant; n0 = M.n(); u0, u1, v0, v1 = self.R.uv(nom, 0, 1, 0, 1)
        for a, b in C: x, y, w = self.q(s + (a - 0.5) * l * ech * sens, d, z + b * h * ech); M.a['position'] += [x, w, -y]; M.a['normal'] += [self.n[0], 0.0, -self.n[1]]; M.a['uv'] += [u0 + (u1 - u0) * a, v0 + (v1 - v0) * b]; M.a['aFen'] += GM.NOIR
        for t in T: M.idx += [n0 + i for i in (t if sens > 0 else t[::-1])]

    # ---------------------------------------------------------------- une boutique
    def boite(self, a, b, z0, z1, prof, fond, sol, mur):
        """La pièce derrière la glace : fond peint, sol, plafond à rampe, joues ; rien ne s'ouvre entre son plafond et le bandeau."""
        q, l = self.q, b - a; n = max(1, round(l / 3.4)); w = l / n
        for k in range(n): m = min(1.0, w / 3.5) / 2; c = 0.5 + (0.5 - m) * (-1) ** (k + int(a)); self.mur(a + w * k, a + w * (k + 1), z0, z1, -prof, fond, (c - m, c + m), (0, min(1, (z1 - z0) / 2.3)))
        self.E.rel([q(a, -prof, z0), q(b, -prof, z0), q(b, 0.06, z0), q(a, 0.06, z0)], (0, 0, 1), sol, (0.7, 0.7, 1.0, 1.0), lampe=True); self.plat(a, b, -prof, 0.06, z1, (246, 238, 222), False, 1.1, lampe=True)
        for x, g in ((a, 1), (b, -1)): self.E.rel([q(x, -prof, z0), q(x, 0.06, z0), q(x, 0.06, z1), q(x, -prof, z1)], (self.t[0] * g, self.t[1] * g, 0), mur, (0.56, 0.92, 0.92, 0.56), lampe=True)
        self.plat(a + l * 0.06, b - l * 0.06, -prof * 0.4, -prof * 0.4 + 0.08, z1 - 0.015, DV.BLANC, False, 4.5, lampe=True)

    aere = 1.0                                                                             # au-delà de 1, une vitrine de luxe : peu de pièces, un seul rang

    def etaler(self, a, b, z, prof, P, rang, k0):
        """Les pièces côte à côte, à leur largeur, sur deux profondeurs ; une vitrine de rang P en a un second rang, au fond."""
        if not P: return k0
        rangs = [(-min(0.3, prof * 0.42), 1.0, 0.0)] + ([(-0.86, 0.94, 0.5)] if rang == 'P' and b - a > 2.0 and self.aere == 1.0 else [])
        for d, e, dec in rangs:
            L, x = [], 0.0; serre = (1.12 if rang == 'T' else 0.98 if dec == 0.0 else 1.25) * self.aere
            while True:
                n = P[(k0 + len(L)) % len(P)]; l = self.R.coins[n][2] * e
                if x + l > b - a - 0.06: break
                L.append((n, x + l / 2, l)); x += l * serre
            if not L and dec == 0.0: n = P[k0 % len(P)]; k = min(1.0, (b - a - 0.08) / self.R.coins[n][2]); self.carte(n, (a + b) / 2, d, z, k); k0 += 1; continue
            if not L: continue
            jeu = (b - a - (L[-1][1] + L[-1][2] / 2)) / (len(L) + (0 if dec else 1))
            for i, (n, x, l) in enumerate(L): self.carte(n, min(b - l / 2 - 0.02, a + x + jeu * (i + (0.5 if dec else 1))), d - (0.16 if i % 2 and prof > 0.7 else 0.0), z, e, 1 if (i + k0) % 3 else -1)
            k0 += len(L)
        return k0

    def porte(self, a, b, zh, c, fond, sol, mur):
        """Porte vitrée 26 cm derrière le bandeau : on voit la boutique au travers."""
        d = -0.26; ha = min(2.3, zh - 0.25); q = self.q; self.mur(a, b, 0.05, zh, -0.7, fond, (0.3, 0.3 + (b - a) / 3.5), (0, 1)); self.plat(a, b, -0.7, 0.1, 0.05, SEUIL); self.plat(a, b, -0.7, 0.06, zh, (246, 238, 222), False, 1.0, lampe=True)
        for x, g in ((a, 1), (b, -1)): self.joue(x, -0.7, 0.1, 0.0, zh, c, g, 0.9)
        for x0, x1, z0, z1 in ((a, a + 0.09, 0.05, ha), (b - 0.09, b, 0.05, ha), (a + 0.09, b - 0.09, 0.05, 0.3), (a, b, ha, ha + 0.1)): self.pan(x0, x1, z0, z1, d, teinte(c, 1.12))
        self.pan(b - 0.2, b - 0.17, 0.9, 1.45, d + 0.05, GM.OR); self.verre(a, b, 0.3, zh, d - 0.02, False)

    def verre(self, a, b, z0, z1, d=0.0, deux=True, prof=0.9):
        u = ((a + b) * 0.155) % 0.5
        for e, uv in (((max(-0.75, -prof + 0.1), (u, u + 0.5, 0.02, 0.48)),) if deux else ()) + ((d, (0.01, 0.99, 0.51, 0.99)),): self.E.verre.face([self.q(a, e, z0), self.q(b, e, z0), self.q(b, e, z1), self.q(a, e, z1)], (*self.n, 0), uv=[(uv[0], uv[2]), (uv[1], uv[2]), (uv[1], uv[3]), (uv[0], uv[3])])

    def boutique(self, s0, s1, H, cle, pierre):
        """Une boutique entre `s0` et `s1`, sous l'entablement de la maison à `H` ; `pierre(a, b, z0, z1)` : le mur de la maison."""
        b = BOUTIQUES[cle]; L = s1 - s0; c, cadre, rang = b['c'], b['cadre'], b['rang']; fond, sol, mur, P = garnir(b); prof, zs = PROF[rang], b['bas']; zh = min(3.1, H - 0.8); hf = min(0.68, H - zh - 0.12); zf = zh + hf; av = 0.02 if b['pierre'] else 0.1; pile = 0.34 if b['pierre'] else 0.2
        # --- partage : piles, porte, glaces ; aucune glace de plus de 3,2 m
        lp = min(1.3, L * 0.34) if b['porte'] is not None else 0.0; i0, i1 = s0 + pile, s1 - pile; p0 = i0 + (i1 - i0 - lp) * (b['porte'] or 0.0); p0 = i0 if p0 - i0 < 0.75 else i1 - lp if i1 - lp - p0 < 0.75 else p0; vides = [(i0, p0 - 0.1), (p0 + lp + 0.1, i1)] if lp else [(i0, i1)]; vides = [(max(i0, x), min(i1, y)) for x, y in vides if y - x > 0.5]
        piles = [(s0, i0), (i1, s1)] + ([(x, x + 0.1) for x in (p0 - 0.1, p0 + lp) if i0 < x < i1 - 0.05] if lp else [])
        if lp: self.porte(p0, p0 + lp, zh, c if not b['pierre'] else cadre, fond, sol, mur)
        k0 = 0
        for x, y in vides:
            n = max(1, math.ceil((y - x) / 3.2)); self.pan(x, y, 0.0, zs, av - 0.02, c if not b['pierre'] else teinte(PIERRE, 0.9)); self.plat(x, y, 0.0, av - 0.02, zs, cadre); self.boite(x, y, zs, zh, prof, fond, sol, mur); self.verre(x, y, zs, zh, 0.0, rang != 'T', prof)
            if not b['pierre'] and zs > 0.35: self.pan(x + 0.12, y - 0.12, 0.1, zs - 0.07, av - 0.005, teinte(c, 1.22))
            for k in range(n + 1): m = x + (y - x) * k / n; self.pan(max(x, m - 0.035), min(y, m + 0.035), zs, zh, 0.04, cadre)
            self.pan(x, y, zh - 0.06, zh, 0.045, cadre); [self.joue(m, -0.02, av, zs, zh, c, g, 0.8) for m, g in ((x, 1), (y, -1))]; k0 = self.etaler(x, y, zs, prof, P, rang, k0)
        for x, y in piles:
            if b['pierre'] and y - x > 0.2: pierre(x, y, 0.0, zh)
            else: self.pan(x, y, 0.0, zh, av, c)
            if rang != 'T' and not b['pierre'] and y - x > 0.15: self.pan(x + 0.05, y - 0.05, 0.5, zh - 0.12, av + 0.015, cadre); self.pan(x + 0.075, y - 0.075, 0.53, zh - 0.15, av + 0.028, c)
        for x, g in ((s0, -1), (s1, 1)): self.joue(x, -0.03, av, 0.0, zh, c if not b['pierre'] else PIERRE, g); self.joue(x, -0.03, 0.05, zf, H, c if not b['pierre'] else PIERRE, g)      # sans ces retours, un filet noir en pointillé longeait chaque devanture
        # --- bandeau, enseigne, corniche ; au-dessus, bois ou pierre jusqu'à l'entablement
        ens = b['ens']; db = 0.14; self.plat(s0, s1, 0.0, db, zh, teinte(c, 0.7), False)
        for x, g in ((s0, -1), (s1, 1)): self.joue(x, 0.0, db, zh, zf, c, g)
        if ens and not b['store']: l = self.R.large(cle, L, hf); self.noms(s0, s1, zh, zf, db, ens, l, 2 if L > 15 else 1)
        else: self.pan(s0, s1, zh, zf, db, c if not b['pierre'] else PIERRE)
        self.bloc(s0, s1, 0.0, 0.24, zf, zf + 0.09, teinte(c, 1.15) if not b['pierre'] else PIERRE, 'fhb')
        if H - zf > 0.12:
            if b['pierre'] or H - zf > 1.0: pierre(s0, s1, zf + 0.09, H)
            else: self.pan(s0, s1, zf + 0.09, H, 0.05, c)
        if b['store']: self.store(s0 + 0.05, s1 - 0.05, zf - 0.04, cle, (b['terrasse'] or (0.45,))[-1] + 0.75)
        if b['dr']: self.drapeau(s0 + 0.32 if self.n[0] > 0 else s1 - 0.32, zh + 0.02, b['dr'])

    def noms(self, s0, s1, z0, z1, d, ens, l, n=1):
        """Le nom `n` fois le long d'un bandeau, et le fond de l'enseigne tiré entre : ni raccord de ton, ni nom coupé."""
        w = (s1 - s0) / n
        for k in range(n):
            a, b = s0 + w * k, s0 + w * (k + 1); m = (a + b) / 2; [self.mur(x, y, z0, z1, d, 'ens-' + ens, u) for x, y, u in ((a, m - l / 2, (0.0, 0.003)), (m - l / 2, m + l / 2, (0, 1)), (m + l / 2, b, (0.997, 1.0))) if y - x > 0.01]

    def store(self, s0, s1, z0, cle, d1):
        """Banne de toile en pente et son lambrequin, qui porte le nom ; jamais plus bas que 2,75 m."""
        b = BOUTIQUES[cle]; c = b['store']; h = 0.44; z1 = max(2.75 + h, z0 - 0.16 - 0.24 * d1); d0 = 0.15; l = min(self.R.prop(cle) * h, s1 - s0 - 0.1); q = self.q; z0 = max(z0, z1 + 0.12)
        self.plat(s0, s1, d0, d1, z0, c, z1=z1); self.plat(s0, s1, d0, d1, z0 - 0.02, teinte(c, 0.9), False, 1.1, z1=z1 - 0.02); self.E.rel([q(s0, d1 - 0.01, z1 - h), q(s1, d1 - 0.01, z1 - h), q(s1, d1 - 0.01, z1), q(s0, d1 - 0.01, z1)], (-self.n[0], -self.n[1], 0), teinte(c, 0.8))
        self.noms(s0, s1, z1 - h, z1, d1, b['ens'], l); n = max(1, round((s1 - s0) / 1.6)) if b['terrasse'] else 0
        for k in range(n): m = s0 + (s1 - s0) * (k + 0.5) / n; self.plat(m - 0.05, m + 0.05, d1 - 0.35, d1 - 0.25, z1 + 0.0, DV.BLANC, False, 5.0, lampe=True)
        for s, g in ((s0, -1), (s1, 1)): self.E.rel([q(s, d0, z0), q(s, d1, z1), q(s, d1, z1 - h)], (self.t[0] * g, self.t[1] * g, 0), c)
        self.E.couverts.append([self.q(*v, 0)[:2] for v in ((s0, 0), (s0, d1), (s1, d1), (s1, 0))])

    def drapeau(self, s, z, nom, h=0.6):
        """Enseigne en drapeau, à lire du trottoir quand un arbre cache le bandeau."""
        d0, d1 = 0.24, 0.24 + h; z = max(z, 2.95)
        for g in (1, -1): x, y = (d1, d0) if g > 0 else (d0, d1); a, b, c, e = self.R.uv(nom, 0, 1, 0, 1); q = self.q; self.E._verser(self.E.rasant, [q(s + g * 0.03, x, z), q(s + g * 0.03, y, z), q(s + g * 0.03, y, z + h), q(s + g * 0.03, x, z + h)], (self.t[0] * g, self.t[1] * g, 0), None, uv=[(a, c), (b, c), (b, e), (a, e)])
        self.pan(s - 0.03, s + 0.03, z, z + h, d1, BRONZE); self.bloc(s - 0.02, s + 0.02, 0.1, d1, z + h, z + h + 0.04, BRONZE, 'gdb')


class Boutiques:
    """Tous les commerces d'un lieu : la feuille qu'ils partagent, puis chacun posé sur le front qui le porte."""
    def __init__(self, V, O, liste):
        self.liste = [tuple(q) for q in liste]; self.E = {g: GM.Etal(V, O) for g in (-1, 1)}; self.E[1].verre = self.E[-1].verre; T = {}; toutes = PV.pieces()
        for _, a, b, cle in self.liste:
            q = BOUTIQUES[cle]; fond, _, _, P = garnir(q)
            for n in [fond, *P]: T[n] = toutes[n]
            if q['dr']: T[q['dr']] = np.asarray(ER.drapeau(q['dr'], COTE_DR)), 0.6, 0.6, None
            if q['ens']: h = H_ENS if q['rang'] != 'T' else H_ENS_T; T['ens-' + q['ens']] = np.asarray(ER.peindre(q['ens'], h, round(h * self.rapport(cle, a, b)))), 1, 1, None
        # 2 texels de bord recopiés, 5 aux deux bouts d'une enseigne : de loin, un carreau prenait la couleur de son voisin, et le fond tiré jusqu'aux piles se rayait
        self.images = {n: (np.pad(q[0], ((2, 2), (b, b), (0, 0)), 'edge') if q[3] is None else q[0], (b, 2) if q[3] is None else (0, 0)) for n, q in T.items() for b in (5 if n[:4] == 'ens-' else 2,)}; self.coins = {n: (oreilles(q[3]), q[3], q[1], q[2]) for n, q in T.items() if q[3]}; self.h = 256
        while True:
            try: self.cases = ranger({'|' + n: (a.shape[1], a.shape[0]) for n, (a, _) in self.images.items()}, L_FEUILLE, self.h); break
            except ValueError: self.h += 16

    @staticmethod
    def prop(cle): return ER.prop(BOUTIQUES[cle]['ens'])

    def rapport(self, cle, a, b):
        """Largeur sur hauteur de l'enseigne peinte, pour un commerce long de `b - a`."""
        return min(self.prop(cle), (b - a - self.marge(cle)) / (0.44 if BOUTIQUES[cle]['store'] else 0.62))

    def large(self, cle, L, hf): return min(self.prop(cle) * hf, L - self.marge(cle))

    @staticmethod
    def marge(cle): return 1.1 if BOUTIQUES[cle]['dr'] else 0.3                     # le drapeau pend à côté du nom, jamais devant

    def uv(self, nom, a, b, c, d):
        x, y, w, h = self.cases['|' + nom]; (g, k) = self.images[nom][1]; x, y, w, h = x + g, y + k, w - 2 * g, h - 2 * k; u = lambda k: (x + 0.5 + (w - 1) * k) / L_FEUILLE; v = lambda k: 1 - (y + h - 0.5 - (h - 1) * k) / self.h; return u(a), u(b), v(c), v(d)

    def sur(self, x0, y0, x1, y1, nx, ny):
        """Les boutiques du front : [(s0, s1, clef)], là où il est le plus proche de l'axe sur leur milieu."""
        L = math.dist((x0, y0), (x1, y1)); t = (y1 - y0) / L; r = []
        for g, a, b, cle in self.liste:
            m = (a + b) / 2
            if g * nx >= -0.9 or not min(y0, y1) < m < max(y0, y1) or not 0 < g * (x0 + (x1 - x0) * (m - y0) / (y1 - y0)) < 32: continue
            u, v = sorted(((a - y0) / t, (b - y0) / t)); r.append((max(0.05, u), min(L - 0.05, v), cle))
        return sorted(r)

    def poser(self, g, vides, pierre):
        """`g` : le front ; `vides` : [(s0, s1, hauteur, clef)] laissés par `Maisons.front`."""
        x0, y0, x1, y1, nx, ny = g; F = Devanture(self.E[1 if nx < 0 else -1], (x0, y0), (x1, y1), self)
        for s0, s1, h, cle in vides: F.boutique(s0, s1, h, cle, pierre)

    def rendre(self, nom):
        """(maillages, textures, matières) ; le relief est déjà dans le maillage reçu."""
        A = np.full((self.h, L_FEUILLE, 3), 128, np.uint8)
        for n, (a, _) in self.images.items(): x, y, w, h = self.cases['|' + n]; A[y:y + h, x:x + w] = a
        t = {'map': 'boutiques', 'roughnessMap': 'boutiques-m', 'metalnessMap': 'boutiques-m'}; self.E[1].verre.a.pop('normal'); self.E[1].verre.attrs.pop('normal'); M = [('ombre', self.E[-1].rasant, RENVOI), ('soleil', self.E[1].rasant, SOLEIL)]
        return ([dict(nom='%s-boutiques-%s' % (nom, k), mat='z-boutique-' + k, m=m) for k, m, _ in M if m.tri()] + [dict(nom=nom + '-boutiques-verre', mat='z-vitrine', m=self.E[1].verre, ordre=1)],
                [dict(nom='boutiques', l=L_FEUILLE, h=self.h, c=0, data=webp(np.ascontiguousarray(A[::-1]), 82), rep=0, aniso=8, srgb=1, type='image/webp'), dict(nom='boutiques-m', l=4, h=4, c=4, data=bytes((0, 190, 0, 255)) * 16, plans=1, rep=0, aniso=1), DV.texture()],
                [dict(nom='z-boutique-' + k, base='t38-vitres', tex=t, coul=[round(v * GAIN, 4) for v in c]) for k, m, c in M if m.tri()] + [DV.MATIERE])
