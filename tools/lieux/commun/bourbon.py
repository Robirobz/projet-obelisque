"""`bourbon` (T783) : pont de la Concorde, palais Bourbon, quai d'Orsay. Un brouillon (`brouillon.py`) dont le nord du cadre est la Seine :
aucune façade de bout de rue n'y ferme le bord, la rive droite est celle des lieux voisins. Cotes : docs/details-bourbon.md."""
import json, os

import brouillon as BR

RIVE = -338.0                                                                  # parapet de la rive gauche


class Bourbon(BR.Brouillon):
    def bouts(self):
        """Les façades nues des bords du cadre, sur la rive gauche seulement : au-dessus du fleuve elles coupaient les rues de `quai` et de `champs` (T715)."""
        r = []
        for x0, y0, x1, y1, nx, ny in super().bouts():
            if min(y0, y1) >= RIVE: continue
            r.append((x0, min(y0, RIVE), x1, min(y1, RIVE), nx, ny))
        return r


def construire(nom, fiche):
    f = os.path.join(BR.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    sim, vie, mailles, *reste = Bourbon(nom, fiche, json.load(open(f, encoding='utf-8'))).rendre(); return (sim, vie, BR.CA.retirer(nom, mailles), *reste)
