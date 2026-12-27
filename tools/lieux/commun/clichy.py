"""Place de Clichy (T619) : le sol de la place d'après le relevé et les photos (docs/details-clichy.md), au-dessus de la croisée.
Anneau à trois files autour du terre-plein rond, piste cyclable au bord, enrobé gris usé, trottoirs et îlots de granit gris à
bordure claire, pied du monument assombri, ombres réchauffées, candélabres du terre-plein. Constructeur `clichy`, de ce seul lieu."""
import json, math, os

import numpy as np
from PIL import Image, ImageFilter

import brouillon as B
import croisee as CR
import plan_lieu as PLN
from mobilier_rue import rue

CENTRE = (18.5, 430.0)                            # le monument, dans le repère du lieu
ILOT, FILES, PISTE = 10.2, (13.8, 17.4), 21.0     # rayon du terre-plein, lignes de files, bord intérieur de la piste (m, au plan)
SEUIL = (386.0, 10.0)                             # la rue garde son sol jusqu'à y = 386 m, la place a le sien 10 m plus loin
ENROBE, GRANIT = (0.875, 0.862, 0.835), (0.875, 0.855, 0.81)
BOUT = 9.5                                        # profondeur, depuis le bord du cadre, des immeubles qui ferment les voies
CANDELABRES = [(-6.1, -5.3), (6.1, -5.3), (6.1, 5.3), (-6.1, 5.3)]


def construire(nom, fiche):
    f = os.path.join(B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    return Clichy(nom, fiche, json.load(open(f, encoding='utf-8'))).rendre()


class Clichy(CR.Croisee):
    def __init__(self, nom, fiche, d):
        super().__init__(nom, fiche, d); vu, ep = self.p.se_voit, self.p.epaisseur; self.p.se_voit = lambda r: vu(r) or self.vu_de_la_place(r)
        # un front de plus de 6 m sur un îlot mince (7 m au plus : la pointe entre deux rues) restait un mur nu sous son toit
        self.p.epaisseur = lambda *r: max(ep(*r), 7.2) if math.dist(r[:2], r[2:4]) > 6 and self.vu_de_la_place(r) else ep(*r)

    def vu_de_la_place(self, r):
        """Un front que le plan dit caché (un mur nu et son toit) garde sa façade s'il se voit de l'anneau par-dessus la chaussée :
        sans cela, de grands pans aveugles dominaient la place au débouché des rues de côté."""
        p = self.p; yeux = [(CENTRE[0] + d * math.cos(k * math.tau / 12), CENTRE[1] + d * math.sin(k * math.tau / 12)) for d in (12, 19, 26) for k in range(12)]
        x0, x1, _, y1 = p.cadre; mx, my = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        if min(mx - x0, x1 - mx, y1 - my) < BOUT: return True                      # les immeubles de `batis` qui ferment les voies au bord du cadre
        for s in (0.2, 0.5, 0.8):
            a = (r[0] + (r[2] - r[0]) * s + r[4] * 2.0, r[1] + (r[3] - r[1]) * s + r[5] * 2.0)
            for b in yeux:
                L = math.dist(a, b)
                if L < 150 and (b[0] - a[0]) * r[4] + (b[1] - a[1]) * r[5] > 0.15 * L and not any(p.lire(p.bati, a[0] + (b[0] - a[0]) * k / L, a[1] + (b[1] - a[1]) * k / L) for k in np.arange(0.0, L, 1.5)): return True
        return False

    def voirie(self):
        """Marquage de la place : files de l'anneau en tirets, piste cyclable à ligne discontinue et doubles chevrons."""
        super().voirie(); p = self.p; cx, cy = CENTRE; zebres = [(a, b) for a, b, _, raye in self.traits if raye]
        libre = lambda q, m=3.4: p.lire(p.chaussee, *q) and all(B.dist(q, a, b) > m for a, b in zebres)
        for r in FILES:
            n = int(math.tau * r / 7.5); P = lambda a, d=0.0: (cx + (r + d) * math.cos(a), cy + (r + d) * math.sin(a))
            for k in range(n):
                a0, a1 = k * math.tau / n, k * math.tau / n + 3.0 / r
                if all(libre(P(a, d)) for a in (a0, a1) for d in (-1.6, 0.0, 1.6)): self.traits.append((P(a0), P(a1), 0.06, False))
        for q in self.d.get('cyclables', []):
            g = [tuple(v) for v in PLN.points(q)]; s = 0.0
            for a, b in zip(g, g[1:]):
                L = math.dist(a, b)
                if L < 0.5: continue
                t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); n = (-t[1], t[0]); P = lambda u, v: (a[0] + t[0] * u + n[0] * v, a[1] + t[1] * u + n[1] * v)
                ici = lambda q_: q_[1] > SEUIL[0] + 6 and math.dist(q_, CENTRE) < 45 and libre(q_, 2.7)
                u = (-s) % 2.4
                while u + 1.2 <= L:
                    v = 0.85 if math.dist(P(u, 0.85), CENTRE) < math.dist(P(u, -0.85), CENTRE) else -0.85      # la ligne du côté des voitures
                    if ici(P(u, v)) and ici(P(u + 1.2, v)) and p.lire(p.chaussee, *P(u + 0.6, v * 2.2)): self.traits.append((P(u, v), P(u + 1.2, v), 0.05, False))
                    u += 2.4
                u = (4.0 - s) % 11.0
                while u + 1.0 <= L:
                    if all(ici(P(u + e, v)) for e in (0.0, 1.0) for v in (-0.6, 0.6)):
                        for e in (0.0, 0.55): self.traits += [(P(u + e, v), P(u + e + 0.42, 0.0), 0.05, False) for v in (-0.45, 0.45)]
                    u += 11.0
                s += L

    def meubler_rue(self):
        for u, v in CANDELABRES:                                                    # candélabres de fonte du terre-plein (photo a637d124)
            x, y = CENTRE[0] + u, CENTRE[1] + v
            if self.ok(x, y, 0.3): F, s, m = self.boite(0.0)(x, y); rue(F, s, m).reverbere(0.0, 0.0); self.prendre(x, y, 0.5); self.ombre(x, y, 0.1, 0.1, 5.4, 0.6)
        super().meubler_rue()

    def peindre_sol(self):
        """Le sol de la place : la croisée d'abord, puis, passé le seuil, un enrobé gris sans les plaques qui le faisaient lire en
        dallage, poli sous les roues des trois files de l'anneau, rapiécé ; trottoirs et îlots gris, bordure de granit claire,
        fil d'eau sombre ; le pied du monument assombri ; l'ombre des immeubles réchauffée et adoucie."""
        super().peindre_sol(); p, Fe = self.p, self.Fe; ch, util = Fe.lire(p, p.chaussee), Fe.rgb[..., 0] != 128
        w = (np.clip((Fe.y - SEUIL[0]) / SEUIL[1], 0, 1) * util)[..., None]; R = np.hypot(Fe.x - CENTRE[0], Fe.y - CENTRE[1])
        lum = Fe.rgb @ np.array([0.299, 0.587, 0.114]); ici = ch & util & (Fe.y > SEUIL[0])
        if not ici.any(): return
        moy = float(np.median(lum[ici])); neuf = (moy + (lum - moy) * 0.6)[..., None] * np.array(ENROBE)
        files = [(ILOT + FILES[0]) / 2, (FILES[0] + FILES[1]) / 2, (FILES[1] + PISTE) / 2]; anneau = ch & (R < PISTE + 0.3)
        tr = sum(np.exp(-((R - r - e) / 0.42) ** 2) for r in files for e in (-0.85, 0.85)) * anneau; gras = sum(np.exp(-((R - r) / 0.35) ** 2) for r in files) * anneau
        neuf *= (1 + 0.075 * tr - 0.05 * gras)[..., None]
        g = np.random.RandomState(619)                                              # rapiéçages et tranchées rebouchées
        for _ in range(22):
            a, d = g.rand() * math.tau, 11.5 + g.rand() * 22; x, y = CENTRE[0] + d * math.cos(a), CENTRE[1] + d * math.sin(a); rot = g.rand() * math.pi
            hw, hh = (0.5 + g.rand() * 0.5, 3 + g.rand() * 7) if g.rand() < 0.45 else (1 + g.rand() * 1.8, 1.4 + g.rand() * 3)
            u, v = (Fe.x - x) * math.cos(rot) + (Fe.y - y) * math.sin(rot), (Fe.y - y) * math.cos(rot) - (Fe.x - x) * math.sin(rot)
            neuf[(abs(u) < hw) & (abs(v) < hh)] *= 0.88 if g.rand() < 0.6 else 1.08
        trottoir = (lum * 1.0)[..., None] * np.array(GRANIT)
        Fe.rgb[...] = Fe.rgb * (1 - w) + np.where(ch[..., None], neuf, trottoir) * w
        place = (w[..., 0] > 0.5)
        Fe.masque[..., 3] = np.where(ch & place, np.clip(tr * 170, 0, 190).astype(np.uint8), Fe.masque[..., 3])
        for x0, y0, x1, y1, nx, ny in self.aretes:                                  # bordure de granit claire, fil d'eau sombre
            d = (Fe.x - x0) * nx + (Fe.y - y0) * ny; b = place & (Fe.x >= min(x0, x1) - 0.2) & (Fe.x <= max(x0, x1) + 0.2) & (Fe.y >= min(y0, y1) - 0.2) & (Fe.y <= max(y0, y1) + 0.2)
            Fe.rgb[b & ~ch & (d <= 0) & (d > -0.5)] *= 1.09; Fe.rgb[b & ch & (d > 0) & (d < 0.6)] *= 0.86
        pied = place & ~ch & (R < ILOT + 1); Fe.rgb[pied] *= (1 - 0.3 * np.clip(1 - (R - 3.9) / 2.2, 0, 1) ** 1.5)[pied][:, None]
        doux = np.asarray(Image.fromarray((np.clip(Fe.ombre, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4)), float) / 255
        Fe.rgb *= 1 + (doux[..., None] * w) * np.array([0.07, 0.02, -0.07]); Fe.rgb[~util] = 128
