// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/bourbon/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 37, zone: {
  nom: "bourbon",
  version: 1,
  octetsMax: 2097152,
  fermeture: "lisses",
  porte: 1,
  proto: 2,
  x: 0,
  y: -170.3,
  nx: 0,
  ny: -1,
  aire: [[0.0, -256.65, 17.9, 86.35], [-13.5, -357.4, 88.5, 19.6], [-184.2, -410.4, 99.0, 11.5, 26.57], [68.0, -406.0, 7.5, 34.0]],
  carte: {"noms": [["Pont de la Concorde", 0, -260], ["Quai d'Orsay", -150, -410]]},
  remplace: ["pont-loin", "bourbon-loin", "bourbon-massifs", "esplanade-loin"],
  voile: [{"recul": 120, "noms": ["t163-peinture", "t244-traces", "ombres-mobilier", "bordure", "eau-bassin", "t111-quai", "t38-seine"]}, {"recul": 200, "noms": ["t64-mosaique", "t64-cabines", "t64-porte", "noel-porte-cabine", "d5-balpierre", "d5-balustres", "d5-drapeaux", "ouv-lisses", "moto-bequille"]}],
  ecran: {"haut": 17, "baies": [[2.2, 6.4]]},
  pietons: true,
  velos: [[-88.2, -337.99, -1.57], [-91.2, -338.01, -1.57], [73.4, -427.8, 3.22]],
} };
