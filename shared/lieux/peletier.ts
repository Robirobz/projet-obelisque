// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/peletier/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 25, zone: {
  nom: "peletier",
  version: 8,
  octetsMax: 2097152,
  fermeture: "barriere",
  porte: -2,
  proto: 12,
  parent: "fayette",
  sansPlace: 0,
  x: 622.574,
  y: 1355.63,
  nx: 0.676251,
  ny: 0.736672,
  aire: [[687.683, 1426.856, 9.4, 99.5, -42.55], [750.453, 1547.29, 6.9, 51.95, 10.1]],
  carte: {"noms": [["Rue Le Peletier", 748, 1560], ["Rue La Fayette", 668, 1405]]},
  remplace: ["zone-fayette-loin-peletier-sol", "zone-fayette-loin-peletier-volumes", "zone-fayette-loin-peletier-feuilles"],
  repli: ["repli-sol", "repli-volumes"],
  retourA: 170,
  cedeA: 120,
  velos: [[686.16, 1414.95, -0.72], [684.18, 1412.7, -0.72]],
} };
