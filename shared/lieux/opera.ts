// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/opera/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 15, zone: {
  nom: "opera",
  version: 10,
  octetsMax: 2097152,
  fermeture: "barriere",
  porte: -2,
  proto: 4,
  x: 201.959,
  y: 1073.524,
  nx: 0.969445,
  ny: 0.245307,
  aire: [[239.773, 1083.273, 42.05, 14.575, 14.2], [301.798, 1099.252, 25.0, 14.85, 14.2], [347.172, 1111.533, 25.0, 14.075, 14.2], [378.842, 1119.881, 10.75, 13.75, 14.2], [398.22, 1124.218, 13.4, 14.3, 14.2], [294.008, 1071.338, 7.0, 13.3, 14.2]],
  carte: {"noms": [["Opéra Garnier", 235, 1082]]},
  remplace: ["zone-haussmann-loin-opera-sol", "zone-haussmann-loin-opera-volumes", "zone-haussmann-loin-opera-mur", "zone-haussmann-loin-opera-mur-dos", "zone-haussmann-loin-opera-magasin"],
  parent: "haussmann",
  sansPlace: 0,
  repli: ["repli-sol", "repli-volumes", "repli-mur", "repli-mur-dos", "repli-magasin"],
  velos: [[361.3, 1106.4, -1.3], [400.0, 1115.3, -1.36], [398.05, 1114.88, -1.36]],
} };
