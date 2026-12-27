"""Carrefour Magenta / Dunkerque de la rue de Maubeuge (T655, `maubeuge3`) : la croisée de rues (`croisee.py`), plus ce que la fiche
décrit du carrefour. `carrefour` { `lignes` [[x0, y0, x1, y1, demi-largeur, plein, vide]] (peinture, tirets si `plein`), `refuges`
[[x, y, rayon]] (îlots en granit), `pistes` [[x0, y0, x1, y1, demi-largeur]] (traversées cyclables vertes), `usure` { `axe` [x, y, degrés], `files` [écarts à l'axe], `de`, `a`, `arrets` [[x, y]] } } ; pièces
`balises` (poteaux blancs à disque bleu des refuges), `fosses` (jardinières basses à bordure de granit), `colonne` (colonne d'affichage
nue), `crosses` (lampadaires à crosse du boulevard), `arceaux` (arceaux à vélos). Étape 3 : `carrefour.fleches` [[x, y, degrés, genre]] (0 tout droit,
1 ou -1 à gauche ou à droite, 2 ou -2 les deux), `velos` [[x, y, degrés]] (pictogramme et deux chevrons), `enrobe` { `gain`, `de`, `a` } (teinte de la chaussée). Ni nom, ni enseigne, ni affiche. Champs : docs/lieux/maubeuge3.md."""
import json
import math
import os

import numpy as np

import brouillon as B
import croisee as C
import mobilier_rue as MR

GRANIT, TERRE = (176, 172, 166), (74, 60, 46)
FEUILLES = ((62, 96, 50), (78, 112, 58), (54, 86, 48))
TETE = (0.32, 0.24, 0.16, 0.08)                    # demi-largeurs de la pointe d'une flèche peinte, par pas de 0,3 m
R_DISQUE, Z_DISQUE = 0.15, 1.13                   # disque bleu d'un poteau de refuge (étape 3 : 0,26 m se lisait comme un panneau)


def construire(nom, fiche):
    f = os.path.join(B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    return Magenta(nom, fiche, json.load(open(f, encoding='utf-8'))).rendre()


class Magenta(C.Croisee):
    # --------------------------------------------------------------- pièces
    def p_balises(self, q):
        """Poteau blanc d'un mètre coiffé d'un disque bleu, aux deux bouts d'un refuge : `liste` [[x, y, degrés du disque]]."""
        for x, y, cap in q['liste']:
            c, s = math.cos(math.radians(cap)), math.sin(math.radians(cap))
            self.F.prisme(x, y, 0.07, 0.06, 0, 1.0, 6, (226, 224, 216)); self.F.prisme(x, y, 0.075, 0.075, 0.45, 0.6, 6, (196, 44, 36))
            for k in (1, -1):
                o = (x + c * 0.07 * k, y + s * 0.07 * k); self.F.plan([(o[0] - s * R_DISQUE * math.cos(a) * k, o[1] + c * R_DISQUE * math.cos(a) * k, Z_DISQUE + R_DISQUE * math.sin(a)) for a in (i * math.pi / 4 for i in range(8))], (40, 86, 160), (c * k, s * k, 0))
            self.solide(x, y, 0.08, 0.08, 'zone-potelet', 1.0); self.prendre(x, y, 0.3); self.ombre(x, y, 0.08, 0.08, 1.4, 0.5)

    def p_colonne(self, q):
        """Colonne d'affichage sans affiche, sur un trottoir d'angle."""
        self.R.colonne(q['x'], q['y']); self.prendre(q['x'], q['y'], 1.4); self.ombre(q['x'], q['y'], 0.7, 0.7, 4.0, 0.7)

    def p_fosses(self, q):
        """Jardinière basse : bordure de granit de 16 cm, terre, arbustes taillés de hauteurs inégales. `liste` [[x, y, longueur]] le long de y."""
        for n, (x, y, lg) in enumerate(q['liste']):
            if not all(self.ok(x, y + k * lg / 3, 0.55) for k in (-1, 0, 1)): print('fosse refusée', x, y); continue
            h = lg / 2; self.F.bloc(x - 0.5, y - h, x + 0.5, y + h, 0, 0.16, GRANIT, 'hsnoe'); self.F.bloc(x - 0.36, y - h + 0.14, x + 0.36, y + h - 0.14, 0.16, 0.19, TERRE, 'h')
            k = max(2, int(lg / 1.3)); pas = (lg - 0.4) / k
            for i in range(k):
                r = (n * 7 + i * 5) % 9 / 9; a = y - h + 0.2 + pas * i; self.F.bloc(x - 0.3 + 0.05 * r, a + 0.04, x + 0.3 - 0.04 * r, a + pas - 0.04, 0.17, 0.5 + 0.38 * r, FEUILLES[(n + i) % 3], 'hsnoe')
            self.solide(x, y, 0.5, h, 'zone-jardiniere', 0.8); self.ombre(x, y, 0.5, h, 0.7, 0.5)
            for j in (-1, 0, 1): self.prendre(x, y + j * h * 0.8, 0.9)

    def p_crosses(self, q):
        """Lampadaire à crosse du boulevard : mât gris de 7,8 m, crosse vers la chaussée, lanterne plate. `liste` [[u, rive]] : abscisse le long de
        l'axe du boulevard (`carrefour.usure.axe`) et rive (1 ou -1) ; le mât se pose à 0,7 m de la bordure, où le trottoir commence."""
        ax, ay, cap = self.st['carrefour']['usure']['axe']; c, s = math.cos(math.radians(cap)), math.sin(math.radians(cap)); p = self.p
        for u, g in q['liste']:
            v = next((v for v in (6.0 + 0.2 * i for i in range(60)) if not p.lire(p.chaussee, ax + c * u - s * v * g, ay + s * u + c * v * g)), None)
            x, y = (ax + c * u - s * (v + 0.7) * g, ay + s * u + c * (v + 0.7) * g) if v is not None else (0, 0)
            if v is None or not self.ok(x, y, 0.3): print('crosse refusée', u, g); continue
            k = -g; lo = lambda d0, d1: (min(y + k * d0, y + k * d1), max(y + k * d0, y + k * d1))
            self.F.prisme(x, y, 0.17, 0.12, 0, 0.6, 6, (96, 102, 106)); self.F.prisme(x, y, 0.1, 0.06, 0.6, 7.3, 6, (112, 118, 122))
            for d0, d1, z0, z1 in ((0.0, 0.5, 7.28, 7.5), (0.4, 1.0, 7.5, 7.68), (0.9, 2.1, 7.68, 7.78)):
                a, b = lo(d0, d1); self.F.bloc(x - 0.05, a, x + 0.05, b, z0, z1, (112, 118, 122), 'hbsnoe')
            a, b = lo(1.55, 2.25); self.F.bloc(x - 0.17, a, x + 0.17, b, 7.6, 7.68, (60, 64, 68), 'hbsnoe')
            a, b = lo(1.62, 2.18); self.F.bloc(x - 0.12, a, x + 0.12, b, 7.57, 7.6, (236, 228, 204), 'b')
            self.solide(x, y, 0.17, 0.17, 'zone-reverbere', 7.8); self.prendre(x, y, 0.5); self.ombre(x, y, 0.15, 0.15, 7.8, 0.5)

    def p_arceaux(self, q):
        """Arceaux à vélos en rang : `liste` [[x, y, nombre, pas, barre le long de y ?]] ; chacun là où le trottoir est libre."""
        D = MR.deux_roues(self.F)
        for x, y, n, pas, en_y in q['liste']:
            for i in range(n):
                a, b = (x + pas * i, y) if en_y else (x, y + pas * i); hw, hh = (0.05, 0.4) if en_y else (0.4, 0.05)
                if self.p.lire(self.p.chaussee, a, b) or not self.ok(a, b, 0.4): print('arceau refusé', a, b); continue
                D.arceau(a, b, bool(en_y)); self.solide(a, b, hw, hh, 'zone-potelet', 0.84); self.prendre(a, b, 0.45); self.ombre(a, b, hw, hh, 0.8, 0.4)

    # --------------------------------------------------------------- sol
    def marquer(self):
        """Peinture du carrefour : chaque ligne de la fiche, par pas de 1 m, là où il y a de la chaussée."""
        p = self.p
        for x0, y0, x1, y1, demi, plein, vide in self.st.get('carrefour', {}).get('lignes', []):
            L = math.dist((x0, y0), (x1, y1)); u = ((x1 - x0) / L, (y1 - y0) / L); P = lambda s: (x0 + u[0] * s, y0 + u[1] * s); s = 0.0
            while s < L - 0.2:
                e = min(L, s + (plein or 1.0))
                if all(p.lire(p.chaussee, *P(k)) for k in (s, (s + e) / 2, e)): self.traits.append((P(s), P(e), demi, False))
                s = e + (vide if plein else 0.0)
        car = self.st.get('carrefour', {}); sur = lambda T: all(p.lire(p.chaussee, *q) for t in T for q in t[:2])
        for x, y, cap, genre in car.get('fleches', []):                           # flèches de file : fût, pointe en marches, branche de côté
            c, s = math.cos(math.radians(cap)), math.sin(math.radians(cap)); P = lambda u, v: (x + c * u - s * v, y + s * u + c * v)
            k = (genre > 0) - (genre < 0); droit = genre in (0, 2, -2); u1 = 2.2 if droit else 1.6; ub = 1.2 if droit else 1.6; T = [(P(0, 0), P(u1, 0), 0.075)]
            if droit: T += [(P(u1 + 0.3 * i, 0), P(u1 + 0.3 * (i + 1), 0), d) for i, d in enumerate(TETE)]
            if k: T += [(P(ub, 0), P(ub, k * 0.5), 0.075)] + [(P(ub, k * (0.5 + 0.25 * i)), P(ub, k * (0.75 + 0.25 * i)), d) for i, d in enumerate(TETE)]
            if sur(T): self.traits += [(a, b, d, False) for a, b, d in T]
            else: print('flèche refusée', x, y)
        for x, y, cap in car.get('velos', []):                                    # pictogramme de vélo (deux roues à huit pans, cadre) et deux chevrons devant
            c, s = math.cos(math.radians(cap)), math.sin(math.radians(cap)); P = lambda u, v: (x + c * u - s * v, y + s * u + c * v)
            R = [(0.4 + 0.38 * math.cos(i * math.pi / 4), 0.38 * math.sin(i * math.pi / 4)) for i in range(9)]
            T = [(P(a[0], w + a[1]), P(b[0], w + b[1]), 0.05) for w in (-0.62, 0.62) for a, b in zip(R, R[1:])]
            T += [(P(*a), P(*b), 0.05) for a, b in (((0.4, -0.62), (0.4, 0.0)), ((0.4, 0.0), (0.98, -0.25)), ((0.98, -0.25), (0.4, -0.62)), ((0.4, 0.0), (1.05, 0.44)), ((0.98, -0.25), (1.05, 0.44)), ((1.05, 0.44), (0.4, 0.62)))]
            T += [(P(1.9 + e, -0.4 * g), P(2.3 + e, 0), 0.06) for e in (0, 0.5) for g in (1, -1)]
            if sur(T): self.traits += [(a, b, d, False) for a, b, d in T]
            else: print('vélo peint refusé', x, y)

    def peindre_sol(self):
        """Avant la feuille de sol : la peinture du carrefour. Après : refuges en granit clair à joints, et usure du carrefour (bandes de
        roulement le long de l'axe du boulevard, reprises d'enrobé, film gras avant les lignes d'arrêt)."""
        self.marquer(); super().peindre_sol(); q = self.st.get('carrefour')
        if not q: return
        p, Fe = self.p, self.Fe; ch = Fe.lire(p, p.chaussee); util = Fe.rgb[..., 0] != 128; x, y = Fe.x, Fe.y
        e = q.get('enrobe')
        if e:                                                                     # étape 3 : l'enrobé du relevé, plus clair et plus chaud ; le gain monte depuis chaque porte, sans marche au raccord
            w = np.clip((y - e['de'][0]) / (e['de'][1] - e['de'][0]), 0, 1) * np.clip((e['a'][1] - y) / (e['a'][1] - e['a'][0]), 0, 1); m = ch & util
            Fe.rgb[m] *= 1 + (np.array(e['gain']) - 1) * w[m][:, None]
        for cx, cy, r in q.get('refuges', []):
            m = ~ch & util & (np.hypot(x - cx, y - cy) < r); joint = (((x + y * 0.31) % 1.0) < 0.07) | (((y - x * 0.31) % 0.5) < 0.05)
            Fe.rgb[m] *= np.array([1.16, 1.15, 1.12]); Fe.rgb[m & joint] *= 0.86
        for x0, y0, x1, y1, demi in q.get('pistes', []):                           # traversée cyclable peinte en vert, le long d'un passage
            L = math.dist((x0, y0), (x1, y1)); w = ((x1 - x0) / L, (y1 - y0) / L); a, b = (x - x0) * w[0] + (y - y0) * w[1], (y - y0) * w[0] - (x - x0) * w[1]
            m = ch & util & (a > 0) & (a < L) & (np.abs(b) < demi); Fe.rgb[m] = Fe.rgb[m] * 0.3 + np.array([58, 116, 84]) * 0.7
        us = q.get('usure')
        if not us: return
        ax, ay, cap = us['axe']; c, s = math.cos(math.radians(cap)), math.sin(math.radians(cap)); u, v = (x - ax) * c + (y - ay) * s, (y - ay) * c - (x - ax) * s
        ici = ch & util & (u > us['de']) & (u < us['a']) & (np.abs(v) < us['large']); f = np.ones(x.shape); r = np.random.RandomState(us.get('sel', 655))
        for o in us['files']:                                                     # deux traces de roues par file, plus sombres, un milieu un peu plus clair
            for k in (-0.8, 0.8): f *= 1 - 0.07 * np.exp(-((v - o - k) / 0.32) ** 2)
            f *= 1 + 0.03 * np.exp(-((v - o) / 0.3) ** 2)
        tons = (0.86, 0.9, 0.93, 1.07, 1.1)
        for _ in range(us.get('reprises', 14)):
            cu, cv, l, w, t = r.uniform(us['de'], us['a']), r.uniform(-us['large'], us['large']), r.uniform(2.5, 9), r.uniform(0.5, 1.6), tons[r.randint(len(tons))]
            if r.rand() < 0.5: l, w = w, l
            f[(np.abs(u - cu) < l / 2) & (np.abs(v - cv) < w / 2)] = t
        for bx, by in us.get('arrets', []):                                       # film gras où l'on attend le feu
            bu, bv = (bx - ax) * c + (by - ay) * s, (by - ay) * c - (bx - ax) * s; f *= 1 - 0.1 * np.exp(-((u - bu) / 3.0) ** 2 - ((v - bv) / 1.1) ** 2)
        Fe.rgb[ici] *= f[ici][:, None]
