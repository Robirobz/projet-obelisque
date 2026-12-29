// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/esplanade/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 45, zone: {
  nom: "esplanade",
  version: 4,
  octetsMax: 2097152,
  fermeture: "barriere",
  porte: -2,
  proto: 16,
  pietons: true,
  x: -264.7,
  y: -451.3,
  nx: -0.88478,
  ny: -0.46601,
  aire: [[-196.789, -610.44, 3.0, 26.0, 21.4], [-198.273, -970.613, 6.8, 4.8, 21.4], [-265.252, -800.526, 134.7, 181.0, 21.4], [-416.688, -736.68, 17.8, 66.7, 21.4], [-337.964, -590.046, 73.0, 44.5, 21.4], [-371.501, -526.394, 65.0, 28.0, 21.4], [-461.832, -564.48, 37.0, 24.5, 21.4], [-425.542, -659.274, 37.8, 12.0, 21.4], [-468.78, -628.423, 8.8, 34.5, 21.4], [-392.406, -501.828, 124.5, 4.5, 21.4], [-273.331, -456.237, 13.0, 7.5, 21.4]],
  carte: {"noms": [["Esplanade des Invalides", -297, -745]], "jardin": true},
  remplace: ["esplanade-loin", "esplanade-massifs", "zone-bourbon-bourbon-murs-dos"],
  voile: [{"recul": 120, "noms": ["t163-peinture", "t244-traces", "ombres-mobilier", "bordure", "eau-bassin", "t111-quai", "t38-seine"]}, {"recul": 200, "noms": ["t64-mosaique", "t64-cabines", "t64-porte", "noel-porte-cabine", "d5-balpierre", "d5-balustres", "d5-drapeaux", "ouv-lisses", "moto-bequille"]}],
  ecran: {"haut": 17, "baies": [[2.2, 5.0]]},
  parent: "bourbon",
  sansPlace: 0,
} };
