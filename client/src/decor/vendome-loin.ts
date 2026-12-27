// T692 : les quatre îlots peints de la ville lointaine (`lointain-ville`) qui tiennent la place Vendôme, la rue de Castiglione et le début de la rue
// de la Paix, que le lieu `vendome` remplace par les siens. Comme `rive-loin` (T503) : `vendome-loin` n'a aucun triangle, c'est l'interrupteur que
// zones.ts cache et montre ; tant que le lieu est fermé, la place et la rue de Rivoli gardent leur lointain tel quel, sans appel de dessin de plus.
import * as THREE from 'three';
import { PLIS, plierVille, trianglesDans } from './rive-loin';

/** La colonne d'îlots de x 340 à 530 (`fond`, lointain.ts), de la rue du Mont-Thabor (y 272) au nord de la rue de la Paix (y 640) : un îlot
 *  part s'il tient en entier dans ce rectangle (repère du jeu). Les rues de traverse du relevé sont dans le paquet. */
export const VENDOME_LOIN = { x: [339, 531], y: [271, 641] } as const;
export const trianglesVendome = (g: THREE.BufferGeometry): number[] => trianglesDans(g, VENDOME_LOIN);
PLIS['vendome-loin'] = trianglesVendome;

export function vendomeLoin(scene: THREE.Scene): void { const piece = plierVille(scene, trianglesVendome); if (piece) piece.name = 'vendome-loin'; }
