// T654 : passer une porte de la chaîne en voiture, dans les deux sens, avec le vrai moteur des zones, les vrais paquets et le vrai stepCar
// (banc de t550-conduite.mjs). Réutilisable pour toute porte : un trajet se décrit en mètres depuis la porte (`s` le long de sa normale,
// `d` à droite), sur la partie libre de la chaussée. L'essai qui l'importe a déjà branché le banc (`brancher`).
import { zoneOuverte, ZONES } from '@shared/zones';
import { H, poser, rouler } from './t550-conduite.mjs';

const LEVANT = 0.248;
/** De la place au boulevard Haussmann puis à `opera` : les lieux à ouvrir avant ceux de la rue La Fayette (points de t550-trajets.mjs). */
const bd = u => [u * Math.cos(LEVANT) + 2 * Math.sin(LEVANT), 1022.5 + u * Math.sin(LEVANT)];
export const JUSQU_A_OPERA = [[0, 150, 'royale'], [3, 425, 'madeleine'], [0, 640, 'tronchet'], [0, 940, 'haussmann'], [...bd(190), 'opera'], [...bd(390), 'opera', 26]];
/** Entrer dans le lieu `nom` par sa porte (20 m après : posé plus loin d'un coup, il ne se charge pas), puis s'arrêter 26 s à `s` m : le temps
 *  que le lieu d'avant se ferme (deux lieux chargés au plus). Deux étapes de chaîne. */
export const halte = (nom, s, d = 0) => [[...depuis(nom, 20, 0), nom], [...depuis(nom, s, d), nom, 26]];
export const cat = nom => { const z = ZONES.find(q => q.nom === nom); if (!z) throw new Error(`lieu absent du catalogue : ${nom}`); return z; };
/** Un point à `s` m après la porte du lieu `nom` et `d` m à droite de sa normale, en mètres du jeu. */
export const depuis = (nom, s, d) => { const c = cat(nom); return [c.x + c.nx * s + c.ny * d, c.y + c.ny * s - c.nx * d]; };
/** Roule `points` ([s, d] depuis la porte de `nom`, le premier est le départ) à `v` m/s ; `chaine` : les lieux à ouvrir avant, le dernier est
 *  celui du départ. Rend ce que mesure `rouler`, plus `deja` (le lieu d'arrivée était déjà ouvert au départ : l'essai ne dit alors rien du chargement), `ouverte` : à combien de mètres de la porte était la voiture quand le lieu d'arrivée
 *  (`vers`) s'est ouvert (négatif : elle l'avait déjà passée), et `attente` : le temps passé sous 1 m/s. */
export async function passer({ nom, vers, chaine, points, v, reseau = 0.5 }) {
  const P = points.map(([s, d]) => depuis(nom, s, d)), c = cat(nom), sens = points[1][0] > points[0][0] ? 1 : -1;
  const h = Math.atan2(P[1][1] - P[0][1], P[1][0] - P[0][0]), s = await poser(...P[0], h, v, [...chaine.slice(0, -1), [...depuis(chaine.at(-1), 20, 0), chaine.at(-1)], [...P[0], chaine.at(-1), 26]]);
  H.reseau = reseau; const deja = zoneOuverte(vers);
  let ouverte = null, attente = 0;
  const r = await rouler(s, P.slice(1), v, { porte: [c.x, c.y], apres: q => {
    if (ouverte === null && zoneOuverte(vers)) ouverte = -sens * ((q.x - c.x) * c.nx + (q.y - c.y) * c.ny);
    if (Math.hypot(q.vx, q.vy) < 1) attente += 1 / 60;
  } });
  H.reseau = 0.5;
  return { ...r, deja, ouverte, attente };
}
