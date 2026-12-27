// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/fayette/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 16, zone: {
  nom: "fayette",
  version: 7,
  octetsMax: 2097152,
  fermeture: "barriere",
  porte: -2,
  proto: 9,
  parent: "opera",
  sansPlace: 0,
  retourA: 170,
  x: 411.2,
  y: 1127.5,
  nx: 0.969445,
  ny: 0.245307,
  aire: [[420.409, 1129.827, 12.5, 14.3, 14.2], [521.482, 1245.495, 10.0, 149.5, -42.55]],
  carte: {"noms": [["Rue La Fayette", 521, 1244]]},
  remplace: ["zone-opera-loin-fayette-sol", "zone-opera-loin-fayette-bordures-20", "zone-opera-loin-fayette-volumes", "zone-opera-loin-fayette-feuilles"],
  repli: ["repli-sol", "repli-volumes", "repli-feuilles"],
} };
