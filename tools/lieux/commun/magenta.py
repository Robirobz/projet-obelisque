"""Carrefour Magenta / Dunkerque de la rue de Maubeuge (T655, `maubeuge3`) : la croisée de rues (`croisee.py`), plus ce que la fiche
décrit du carrefour. `carrefour` { `lignes` [[x0, y0, x1, y1, demi-largeur, plein, vide]] (peinture, tirets si `plein`), `refuges`
[[x, y, rayon]] (îlots en granit), `pistes` [[x0, y0, x1, y1, demi-largeur]] (traversées cyclables vertes), `usure` { `axe` [x, y, degrés], `files` [écarts à l'axe], `de`, `a`, `arrets` [[x, y]] } } ; pièces
`balises` (poteaux blancs à disque bleu des refuges), `fosses` (jardinières basses à bordure de granit), `colonne` (colonne d'affichage
nue). Ni nom, ni enseigne, ni affiche. Champs : docs/lieux/maubeuge3.md."""
import json
import math
import os

import numpy as np

import brouillon as B
import croisee as C

GRANIT, TERRE = (176, 172, 166), (74, 60, 46)
FEUILLES = ((62, 96, 50), (78, 112, 58), (54, 86, 48))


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
                o = (x + c * 0.07 * k, y + s * 0.07 * k); self.F.plan([(o[0] - s * 0.26 * math.cos(a) * k, o[1] + c * 0.26 * math.cos(a) * k, 1.24 + 0.26 * math.sin(a)) for a in (i * math.pi / 4 for i in range(8))], (40, 86, 160), (c * k, s * k, 0))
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

    def peindre_sol(self):
        """Avant la feuille de sol : la peinture du carrefour. Après : refuges en granit clair à joints, et usure du carrefour (bandes de
        roulement le long de l'axe du boulevard, reprises d'enrobé, film gras avant les lignes d'arrêt)."""
        self.marquer(); super().peindre_sol(); q = self.st.get('carrefour')
        if not q: return
        p, Fe = self.p, self.Fe; ch = Fe.lire(p, p.chaussee); util = Fe.rgb[..., 0] != 128; x, y = Fe.x, Fe.y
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
