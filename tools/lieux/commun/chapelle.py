"""Fin de la rue de Maubeuge (T656, `maubeuge4`) : la croisée de rues (`croisee.py`), plus ses volumes simples en couleurs de sommet, aux
bonnes proportions : annexe et halles de la gare, immeubles récents (hôpital, bureaux), passerelle au-dessus de la rue, viaduc du métro sans
rame. Ni nom, ni enseigne, ni œuvre. Le détail viendra plus tard. Champs : docs/lieux/maubeuge4.md."""
import json
import math
import os

import brouillon as B
import croisee as C
from repere import Repere, aire_s, dedans, dist_seg, oreilles
from volumes import contour

FER, SOCLE, VITRE = (74, 68, 64), (176, 166, 146), (74, 84, 94)


def construire(nom, fiche):
    f = os.path.join(B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    return Chapelle(nom, fiche, json.load(open(f, encoding='utf-8'))).rendre()


class Chapelle(C.Croisee):
    def v_sobre(self, v):
        """Immeuble à l'emprise du relevé (`dans`) : `haut`, `mur`, rez-de-chaussée `rdc`, étages de `etage` m, fenêtres de `large` m tous les
        `travee` m (0 : bandes continues), `arches` au rez-de-chaussée, `pignon` à verrière en plein cintre sur le plus long côté vu."""
        p = self.p; axe = self.st['axe']; h, mur = v['haut'], tuple(v['mur']); rdc, et, tr, lg = v.get('rdc', 4.2), v.get('etage', 3.1), v.get('travee', 3.2), v.get('large', 1.4)
        c = contour(p.immeubles[next(i for i in sorted(p.exclus) if dedans(p.immeubles[i][0], *v['dans'][0]))][0])
        if aire_s(c) < 0: c = c[::-1]
        self.masse(c, h); vus = []
        for a, b in zip(c, c[1:] + c[:1]):
            L = math.dist(a, b)
            if L < 0.6: continue
            t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (t[1], -t[0]); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            self.V.plan([(*a, 0), (*b, 0), (*b, h), (*a, h)], mur, (*n, 0))
            q = min(zip(axe, axe[1:]), key=lambda s: dist_seg(m, *s)); d = dist_seg(m, *q)
            vers = min(((q[0][0] + (q[1][0] - q[0][0]) * k / 20, q[0][1] + (q[1][1] - q[0][1]) * k / 20) for k in range(21)), key=lambda s: math.dist(s, m))
            if d > 75 or n[0] * (vers[0] - m[0]) + n[1] * (vers[1] - m[1]) < -0.2 * d or L < 3: continue
            vus.append((L, a, t, n))
            def baie(s0, s1, z0, z1, ton, e=0.05, cintre=False):
                P = lambda s, z: (a[0] + t[0] * s + n[0] * e, a[1] + t[1] * s + n[1] * e, z); r = (s1 - s0) / 2
                haut = [P((s0 + s1) / 2 + r * math.cos(k * math.pi / 4), z1 + r * math.sin(k * math.pi / 4)) for k in range(5)] if cintre else [P(s1, z1), P(s0, z1)]
                self.V.plan([P(s0, z0), P(s1, z0), *haut], ton, (*n, 0))
            nb = max(1, int(L / (tr or L))); pas = L / nb; z = rdc
            while z + et * 0.8 < h - 0.6:
                if tr:
                    for i in range(nb): baie(pas * (i + 0.5) - lg / 2, pas * (i + 0.5) + lg / 2, z + 0.7, z + et - 0.5, VITRE)
                else: baie(0.3, L - 0.3, z + 0.9, z + et - 0.35, VITRE)
                z += et
            baie(0.0, L, rdc - 0.35, rdc, SOCLE, 0.12); baie(0.0, L, h - 0.45, h + 0.5, SOCLE, 0.12)
            k = max(1, int(L / 5.2)); q_ = L / k
            for i in range(k):
                if v.get('arches'): baie(q_ * (i + 0.5) - 1.7, q_ * (i + 0.5) + 1.7, 0.4, rdc - 2.3, (104, 108, 112), 0.08, True)
                else: baie(q_ * i + 0.5, q_ * i + q_ - 0.5, 0.5, rdc - 0.8, VITRE, 0.08)
        for tri in oreilles(c): self.V.plan([(*c[i], h) for i in tri], (132, 134, 138), (0, 0, 1))
        if v.get('pignon') and vus:
            L, a, t, n = max(vus); w = min(L / 2 - 0.5, 15.0); s = L / 2
            P = lambda u, z, e: (a[0] + t[0] * u + n[0] * e, a[1] + t[1] * u + n[1] * e, z)
            self.V.plan([P(s - w, h, 0.15), P(s + w, h, 0.15), P(s, h + w * 0.42, 0.15)], mur, (*n, 0))
            r = w * 0.55; self.V.plan([P(s + r * math.cos(k * math.pi / 10), h - r * 0.55 + r * math.sin(k * math.pi / 10), 0.25) for k in range(11)], VITRE, (*n, 0))
            for k in range(1, 6):
                u, z = math.cos(k * math.pi / 6), math.sin(k * math.pi / 6); o = h - r * 0.55
                self.V.plan([P(s - 0.12 * z, o + 0.12 * u, 0.32), P(s + r * u - 0.12 * z, o + r * z + 0.12 * u, 0.32), P(s + r * u + 0.12 * z, o + r * z - 0.12 * u, 0.32), P(s + 0.12 * z, o - 0.12 * u, 0.32)], SOCLE, (*n, 0))

    def p_pont(self, q):
        """Passerelle fermée de `a` à `b`, crème, deux niveaux d'arcades vitrées, du dessous `z0` au sommet `z1`."""
        a, b = q['a'], q['b']; L = math.dist(a, b); w = q['large'] / 2; z0, z1 = q['z0'], q['z1']; R = Repere(self.V, *a, math.atan2(b[1] - a[1], b[0] - a[0]))
        creme, pierre = (222, 212, 188), (196, 184, 160); h = (z1 - z0 - 1.0) / 2
        R.bloc(0, -w, L, w, z0, z1, creme, 'hbsnoe')
        for z in (z0, z0 + 0.5 + h, z1 - 0.4): R.bloc(0, -w - 0.2, L, w + 0.2, z, z + 0.4, pierre, 'hbsn')
        nb = max(3, round(L / 2.4)); p = L / nb
        for s in (-1, 1):
            for k in range(2):
                zb = z0 + 0.7 + k * (h + 0.1); zt = zb + h - 1.2
                for i in range(nb):
                    x = p * (i + 0.5); r = p * 0.33
                    R.plan([(x - r, s * (w + 0.04), zb), (x + r, s * (w + 0.04), zb), *[(x + r * math.cos(j * math.pi / 4), s * (w + 0.04), zt + r * math.sin(j * math.pi / 4)) for j in range(5)]], VITRE, (0, s, 0))

    def p_viaduc(self, q):
        """Viaduc du métro aérien, sans rame : deux poutres à treillis de `z0` à `z1` de `a` à `b`, colonnes à socle tous les `pas` m, pylône de
        pierre au mètre `pylone`."""
        a, b = q['a'], q['b']; L = math.dist(a, b); w = 3.6; z0, z1 = 5.2, 8.2; R = Repere(self.V, *a, math.atan2(b[1] - a[1], b[0] - a[0]))
        R.bloc(0, -w, L, w, z0 + 0.3, z0 + 0.6, FER, 'hbsn')
        nb = round(L / 3.0); p = L / nb
        for y in (-w, w):
            for z in (z0, z1 - 0.3): R.bloc(0, y - 0.12, L, y + 0.12, z, z + 0.3, FER, 'hbsnoe')
            for i in range(nb):
                for u, v in ((i * p, i * p + p), (i * p + p, i * p)):
                    for s in (-1, 1): R.plan([(u - 0.13, y + s * 0.02, z0 + 0.3), (u + 0.13, y + s * 0.02, z0 + 0.3), (v + 0.13, y + s * 0.02, z1 - 0.3), (v - 0.13, y + s * 0.02, z1 - 0.3)], FER, (0, s, 0))
        for k in range(int(L / q['pas']) + 1):
            x = k * q['pas'] + 2.0
            if x > L or abs(x - q['pylone']) < 6: continue
            for y in (-w, w):
                R.bloc(x - 0.6, y - 0.6, x + 0.6, y + 0.6, 0, 1.2, SOCLE, 'hsnoe'); R.bloc(x - 0.25, y - 0.25, x + 0.25, y + 0.25, 1.2, z0, FER, 'snoe'); R.bloc(x - 0.6, y - 0.45, x + 0.6, y + 0.45, z0 - 0.35, z0, FER, 'bsnoe')
        x = q['pylone']
        for y in (-w - 0.9, w + 0.9):
            R.bloc(x - 1.3, y - 1.0, x + 1.3, y + 1.0, 0, 1.8, SOCLE, 'hsnoe'); R.bloc(x - 0.95, y - 0.75, x + 0.95, y + 0.75, 1.8, 9.6, (206, 196, 174), 'snoe'); R.bloc(x - 1.35, y - 1.05, x + 1.35, y + 1.05, 9.6, 10.4, SOCLE, 'hbsnoe'); R.bloc(x - 0.6, y - 0.5, x + 0.6, y + 0.5, 10.4, 11.6, (206, 196, 174), 'hsnoe')
