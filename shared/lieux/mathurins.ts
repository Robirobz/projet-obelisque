// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/mathurins/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 28, zone: {
  nom: "mathurins",
  version: 10,
  octetsMax: 2097152,
  fermeture: "barriere",
  porte: -2,
  proto: 13,
  x: -14.3,
  y: 941.6,
  nx: -0.9409,
  ny: -0.3387,
  aire: [[-114.966, 905.332, 110.0, 4.625, 19.8], [-91.341, 908.496, 5.3, 1.55, 19.8], [-169.481, 880.364, 3.75, 1.55, 19.8], [-172.656, 890.806, 4.8, 2.35, 19.8], [-223.336, 908.558, 5.72, 43.9, 14.2], [-223.229, 864.335, 9.25, 3.925, 19.8]],
  carte: {"noms": [["Rue des Mathurins", -108, 908], ["Rue Pasquier", -222, 912]]},
  remplace: ["zone-haussmann-repli-murs-dos"],
  parent: "tronchet",
  sansPlace: 0,
  voile: [{"recul": 120, "noms": ["t163-peinture", "t244-traces", "ombres-mobilier", "bordure", "eau-bassin", "t111-quai", "t38-seine"]}, {"recul": 200, "noms": ["t64-mosaique", "t64-cabines", "t64-porte", "noel-porte-cabine", "d5-balpierre", "d5-balustres", "d5-drapeaux", "ouv-lisses", "moto-bequille"]}],
  liens: [{"avec": "augustin", "x": -231.5, "y": 947.65, "nx": 0.2454, "ny": -0.9694}],
  annexes: [{"voisin": "tronchet", "version": 1}, {"voisin": "augustin", "version": 3, "portee": 320}],
} };
