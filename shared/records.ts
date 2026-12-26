// Records absolus : les trois meilleurs temps de chaque épreuve, tous joueurs confondus. Le serveur les tient en mémoire seulement (offre gratuite :
// ni disque ni base) ; chaque téléphone garde le dernier tableau reçu et le lui rend à la connexion : il se reconstitue donc après un redémarrage.
import { cleanName } from './names';
import { MIN_LAP_S } from './proto';

/** Épreuves et temps le plus court admis (s) : en dessous, ce n'est pas une vraie course. */
export const PLANCHERS = { tour: MIN_LAP_S, etoiles: 10, sprint: 90, individuelle: 170, groupe: 105, vitesse: 38 } as const;
export type EpreuveRec = keyof typeof PLANCHERS;
export const RECORDS_N = 3, TEMPS_MAX = 3600;
export const IDS = Object.keys(PLANCHERS) as EpreuveRec[];
/** Par épreuve, du meilleur au moins bon : [pseudo, secondes], un pseudo une seule fois. */
export type Tableau = Record<EpreuveRec, [string, number][]>;
export type Ligne = [EpreuveRec, string, number];
export const tableau = (): Tableau => ({ tour: [], etoiles: [], sprint: [], individuelle: [], groupe: [], vitesse: [] });

/** Range un temps ; vrai si le tableau change. Pseudo refusé, épreuve inconnue ou temps invraisemblable : rien. */
export function ranger(t: Tableau, id: unknown, nom: unknown, s: unknown): boolean {
  if (typeof id !== 'string' || !IDS.includes(id as EpreuveRec) || typeof s !== 'number' || !(s >= PLANCHERS[id as EpreuveRec] && s <= TEMPS_MAX)) return false;
  const n = cleanName(nom); if (!n) return false;
  const l = t[id as EpreuveRec], v = Math.round(s * 100) / 100, i = l.findIndex(q => q[0] === n);
  if (i >= 0) { if (l[i][1] <= v) return false; l.splice(i, 1); }
  let k = 0; while (k < l.length && l[k][1] <= v) k++;
  if (k >= RECORDS_N) return false;
  l.splice(k, 0, [n, v]); l.length = Math.min(l.length, RECORDS_N); return true;
}
/** Range des lignes venues d'ailleurs (réseau, téléphone), de forme quelconque ; vrai si le tableau change. */
export function rangerTout(t: Tableau, l: unknown): boolean {
  let change = false; if (Array.isArray(l)) for (const q of l.slice(0, IDS.length * (RECORDS_N + 1))) if (Array.isArray(q) && ranger(t, q[0], q[1], q[2])) change = true;
  return change;
}
export const lignes = (t: Tableau): Ligne[] => IDS.flatMap(id => t[id].map(([n, s]): Ligne => [id, n, s]));
