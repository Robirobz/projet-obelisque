// Records absolus (leaderboard, T706) côté jeu : branche les envois (jeu/envois.ts) sur la page, la carte du pseudo et le serveur.
import type { EpreuveRec } from '@shared/records';
import { apiServeur, net } from '../net';
import { creerEnvois } from './envois';
import { demanderPseudo, montrerCode } from './fiche-pseudo';

declare const __BUILD__: string;
/** Sans stockage (navigation privée stricte, essais sans page) : rien n'est gardé, le jeu continue. */
const memoire = typeof localStorage === 'undefined' ? { getItem: () => null, setItem: () => {}, removeItem: () => {} } : localStorage;
export const envois = creerEnvois({
  api: typeof location === 'undefined' ? null : apiServeur(location.protocol, location.hostname, location.host),
  memoire, aller: (u, o) => fetch(u, o), version: typeof __BUILD__ === 'string' ? __BUILD__ : '?',
  alea: n => crypto.getRandomValues(new Uint8Array(n)),
  plusTard: (f, ms) => { setTimeout(f, ms); },
  demander: pris => demanderPseudo(envois, pris),
  reserve: montrerCode,
});
export const absolu = (id: EpreuveRec) => envois.absolu(id);
/** Mon dernier tour en voiture vient de battre le record absolu (affiché le temps de l'éclair du chrono). */
export const neuf = { tour: false };
export const noter = (id: EpreuveRec, t: number, trace: string | null): boolean => envois.noter(id, t, trace);
net.onRecords = l => envois.recevoir(l);
// de retour en ligne ou sur la page : ce qui attend repart sans attendre son heure
if (typeof addEventListener === 'function') {
  addEventListener('online', () => void envois.envoyer());
  addEventListener('visibilitychange', () => { if (!document.hidden) void envois.envoyer(); });
}
