// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/vignon/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 29, zone: {
  nom: "vignon",
  version: 8,
  octetsMax: 2097152,
  fermeture: "barriere",
  porte: -2,
  proto: 13,
  parent: "tronchet",
  x: 13.5,
  y: 951.3,
  nx: 1.0,
  ny: 0.0,
  aire: [[51.986, 769.046, 5.575, 108.5, 16.2], [16.992, 881.342, 5.55, 12.4, 24.7], [99.704, 816.545, 4.6, 155.0, 12.1], [36.336, 959.569, 30.75, 4.325, 19.5], [97.348, 667.624, 35.95, 4.87, -0.2]],
  remplace: [],
  sansPlace: 0,
  carte: {"noms": [["Rue Vignon", 37, 793]]},
  voile: [{"recul": 120, "noms": ["t163-peinture", "t244-traces", "ombres-mobilier", "bordure", "eau-bassin", "t111-quai", "t38-seine"]}, {"recul": 200, "noms": ["t64-mosaique", "t64-cabines", "t64-porte", "noel-porte-cabine", "d5-balpierre", "d5-balustres", "d5-drapeaux", "ouv-lisses", "moto-bequille"]}],
  liens: [{"avec": "tronchet", "nom": "vignon", "x": 13.5, "y": 887.8, "nx": 1.0, "ny": 0.0}, {"avec": "madeleine", "x": 64.5, "y": 667.4, "nx": 1.0, "ny": 0.0}],
  velos: [[105.9, 799.0, 3.35], [71.2, 961.69, 3.35], [36.76, 962.35, 1.92]],
  annexes: [{"voisin": "tronchet", "version": 1}, {"voisin": "tronchet", "porte": "vignon", "version": 1}, {"voisin": "madeleine", "version": 1}],
} };
