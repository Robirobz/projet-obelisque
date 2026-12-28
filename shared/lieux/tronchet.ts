// Fichier généré par `python3 tools/lieux/lieu.py` depuis tools/lieux/tronchet/fiche.json : ne pas modifier à la main.
import type { ZoneCat } from '../zones';

export const lieu: { rang: number; zone: ZoneCat } = { rang: 3, zone: {
  nom: "tronchet",
  version: 23,
  octetsMax: 2097152,
  fermeture: "barriere",
  porte: -2,
  proto: 3,
  x: 0.0,
  y: 662.0,
  nx: 0.0,
  ny: 1.0,
  aire: [[-0.025, 665.5, 13.475, 6.5], [1.25, 678.8, 12.55, 9.8], [0.0, 822.8, 14.0, 137.2], [7.05, 835.0, 7.05, 32.0]],
  carte: {"noms": [["Rue Tronchet", 0, 810]]},
  remplace: ["zone-madeleine-loin-tronchet-murs", "zone-madeleine-loin-tronchet-murs-dos", "zone-madeleine-loin-tronchet-murs-b", "zone-madeleine-loin-tronchet-murs-dos-b", "zone-madeleine-loin-tronchet-sol", "zone-madeleine-loin-tronchet-arbres", "zone-madeleine-loin-tronchet-fond"],
  parent: "madeleine",
  sansPlace: 0,
  masque: [[44, 662.3, 72, 673]],
  repli: ["repli-eglise", "repli-eglise-dos", "repli-arbres", "repli-mobilier", "repli-sol", "repli-murs", "repli-murs-dos", "repli-murs-b", "repli-murs-dos-b"],
  carrefour: ["vignon", "mathurins", "haussmann"],
  velos: [[7.72, 868.8, 3.14], [-9.21, 726.5, 3.14], [8.5, 922.8, 0.02], [7.7, 690.5, 3.14], [7.7, 691.5, 3.14], [7.7, 693.5, 3.14]],
  annexes: [{"voisin": "mathurins", "version": 3, "portee": 150}, {"voisin": "vignon", "version": 3, "portee": 150}, {"voisin": "vignon", "porte": "vignon", "version": 2}],
} };
