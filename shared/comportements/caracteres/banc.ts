// La dame du banc (T867) : votre style. S'asseoir et se relever : assis.ts.
// Conduite à écrire : en attendant, il tient son poste et rien d'autre.
import type { Siege } from '../../siege';
import type { Conduite } from './etat';

/** Le milieu du premier banc des Champs-Élysées : (dx, dy) est son poste (client/test/caracteres-socle.test.ts, sur le vrai paquet). */
export const SIEGE_BANC: Siege = { x: -114.96, y: -15.81, h: Math.PI / 2, z: 0.46, dx: -114.96, dy: -14.96 };

export const conduiteBanc: Conduite = () => {};
