// Records : les miens (gardés par chaque épreuve) et les records absolus, partagés par le serveur (shared/records.ts) et gardés ici d'une visite à l'autre.
import { IDS, lignes, PLANCHERS, ranger, rangerTout, tableau, type EpreuveRec, type Ligne } from '@shared/records';
import { net, sendRecords } from '../net';
import { me } from './monde';

const CLE = 'obelisque.absolus', T = tableau(), miens: Partial<Record<EpreuveRec, number>> = {};
/** Vrai dès qu'un serveur a donné son tableau, un jour : avant, « absolu » ne voudrait rien dire. */
let recu = false;
try { const o = JSON.parse(localStorage.getItem(CLE) ?? 'null') as unknown; if (Array.isArray(o)) { rangerTout(T, o); recu = true; } } catch { /* ignoré */ }
const garder = (): void => { if (recu) try { localStorage.setItem(CLE, JSON.stringify(lignes(T))); } catch { /* ignoré */ } };
/** Le meilleur temps du tableau, et de qui ; null tant qu'on n'en sait rien. */
export const absolu = (id: EpreuveRec): { nom: string; t: number } | null => { const q = recu ? T[id][0] : undefined; return q ? { nom: q[0], t: q[1] } : null; };
/** Mon record gardé sur ce téléphone, connu au chargement. */
export function poserMien(id: EpreuveRec, t: number): void { if (t >= PLANCHERS[id] && t < (miens[id] ?? Infinity)) miens[id] = t; }
const aMoi = (): Ligne[] => IDS.flatMap((id): Ligne[] => (miens[id] === undefined ? [] : [[id, me.name, miens[id]!]]));
/** Mon dernier tour en voiture vient de battre le record absolu (affiché le temps de l'éclair du chrono). */
export const neuf = { tour: false };
/** Je viens de finir : rend vrai si c'est le nouveau record absolu. */
export function noter(id: EpreuveRec, t: number): boolean {
  const avant = absolu(id); poserMien(id, t); if (net.online) sendRecords([[id, me.name, t]]);
  if (!recu || !ranger(T, id, me.name, t)) return false;
  garder(); return !!avant && t < avant.t;
}
net.onRecords = l => { recu = true; rangerTout(T, l); garder(); };
net.mesRecords = () => [...lignes(T), ...aMoi()];
