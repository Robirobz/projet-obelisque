// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/notredame/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 64, zone: {
  nom: "notredame",
  version: 2,
  octetsMax: 2097152,
  fermeture: "grille",
  porte: -1,
  proto: 2,
  x: 2270.0,
  y: -360.4,
  nx: 0.99942,
  ny: -0.034,
  carte: {"noms": [["Notre-Dame", 2500, -343], ["Parvis Notre-Dame", 2378, -348]]},
  remplace: [],
  voile: [{"recul": 120, "noms": ["t163-peinture", "t244-traces", "ombres-mobilier", "bordure", "eau-bassin", "t111-quai", "t38-seine"]}, {"recul": 200, "noms": ["t64-mosaique", "t64-cabines", "t64-porte", "noel-porte-cabine", "d5-balpierre", "d5-balustres", "d5-drapeaux", "ouv-lisses", "moto-bequille"]}],
  coiffes: [{"sur": "zone-table", "demi": 1.2, "z": 2.55}],
  aire: [[2283.5, -360.0, 16.5, 6.0], [2291.5, -343.5, 8.5, 54.5], [2286.75, -262.0, 5.75, 30.0], [2367.0, -343.0, 70.0, 54.0], [2537.0, -390.0, 103.0, 7.0], [2608.0, -342.0, 32.0, 44.0], [2537.0, -294.5, 103.0, 6.5], [2428.0, -262.0, 5.0, 30.0]],
  pietons: true,
  velos: [[2424.2, -246.9, -0.0], [2424.2, -249.9, -0.0], [2298.1, -340.2, 0.16], [2295.94, -315.31, 0.16], [2296.1, -316.3, 0.16], [2296.41, -318.28, 0.16]],
} };
