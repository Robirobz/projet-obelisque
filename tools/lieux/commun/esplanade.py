"""Esplanade des Invalides (T784) : le brouillon commun, avec les emprises des bâtiments pris dans l'aire (aérogare, pavillons) pleines, un arbre du relevé sur deux (les quinconces en ont trop pour le budget) et les
pelouses du relevé données à la vie (`vie.pelouses`), que le brouillon d'une rue de pierre ne remplit pas."""
import json, math, os

import brouillon as B
import gare as GA
import plan_lieu as PLN
from repere import Repere

PAS_BARRIERE = 5.8                 # m
# coin d'un pavillon bas du quai qui déborde dans le quai praticable de `bourbon` (T715) : à recouper au raccord (T788)
PAVILLON_DU_QUAI = [-252.5, -460.1]
ECART_ARBRES = 6.9                 # m : les quinconces sont à 5 m, leurs diagonales à 7 m restent


class Esplanade(B.Brouillon):
    def fermer_rue(self, u, w):
        """Barrières de ville à travées larges : le bord de l'aire fait plus d'un kilomètre."""
        GA.barriere(Repere(self.F, *u, math.atan2(w[1] - u[1], w[0] - u[0]), self.solide), math.dist(u, w), pas=PAS_BARRIERE)

    def arbres_releve(self, x0, x1, y0, y1):
        gardes = []
        for a in sorted(self.d['ville']['arbres'], key=lambda a: (round(a['p'][1]), a['p'][0])):
            if all(math.dist(a['p'], b['p']) >= ECART_ARBRES for b in gardes): gardes.append(a)
        self.d = {**self.d, 'ville': {**self.d['ville'], 'arbres': gardes}}
        super().arbres_releve(x0, x1, y0, y1)
        self.vertes = [c for c, _ in self.p.contours(self.p.herbe, 0.5, 25.0)]
        # l'aire ne s'arrête que sur ses bords : un bâtiment pris dedans se traverserait
        for c, _ in self.p.immeubles:
            x0, x1, y0, y1 = (f(q[i] for q in c) for i in (0, 1) for f in (min, max))
            x, y = (x0 + x1) / 2, (y0 + y1) / 2
            # une boîte à la boîte englobante (les emprises sont dans l'axe), leurs murs débordent les bandes de `remplir`
            if any(PLN.dans_boite(b, x, y, -3) for b in self.aire): self.solide(x, y, (x1 - x0) / 2 + 0.2, (y1 - y0) / 2 + 0.2, 'zone-pavillon', 8.0)


def construire(nom, fiche):
    f = os.path.join(B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    d = json.load(open(f, encoding='utf-8'))
    d['batiments'] = [b for b in d['batiments'] if PAVILLON_DU_QUAI not in b['s']]
    return Esplanade(nom, fiche, d).rendre()
