// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/maubeuge1/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 32, zone: {
  nom: "maubeuge1",
  version: 7,
  octetsMax: 2097152,
  fermeture: "barriere",
  porte: -2,
  proto: 14,
  parent: "peletier",
  sansPlace: 0,
  x: 741.34,
  y: 1598.44,
  nx: -0.172,
  ny: 0.985,
  aire: [[737.667, 1620.661, 7.0, 25.5, 9.9], [785.983, 1737.037, 7.45, 108.85, -28.4], [860.158, 1874.957, 7.1, 50.75, -28.4]],
  carte: {"noms": [["Rue de Maubeuge", 810, 1783]]},
  remplace: ["zone-peletier-loin-maubeuge1-sol", "zone-peletier-loin-maubeuge1-volumes", "zone-peletier-loin-maubeuge1-mur", "zone-peletier-loin-maubeuge1-mur-dos", "zone-peletier-loin-maubeuge1-feuilles"],
  repli: ["repli-sol", "repli-volumes", "repli-mur", "repli-mur-dos"],
  velos: [[733.48, 1619.62, 3.31], [732.96, 1622.57, 3.31], [753.1, 1683.4, -0.5], [760.13, 1679.92, 2.64], [760.6, 1680.8, 2.64], [761.54, 1682.57, 2.64]],
} };
