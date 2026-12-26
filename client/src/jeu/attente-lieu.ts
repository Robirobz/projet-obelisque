// T531 : ce que coûtera l'unité `lieu` du chargement (la zone du dernier lieu joué, rouverte derrière l'écran, T481) : calcul pur.
import { porteEnVue, PORTES, rangEn, ZONES } from '@shared/zones';

/** Où le dernier lieu joué est retenu (souvenir.ts). */
export const CLE_LIEU = 'obelisque.lieu';
/** Zones à rouvrir pour jouer en (x, y) : la sienne, puis sa parente (ou une zone liée, T500) si leur porte se voit de là. Vide : sur la place. */
export function zonesDuLieu(x: number, y: number): number[] {
  const k = rangEn(x, y, -1); if (k < 0) return [];
  // la première de ses portes, celle de la parente d'abord, puis les liens
  const d = PORTES.find((q, i) => q.a >= 0 && (i === k || (i >= ZONES.length && (q.a === k || q.b === k))) && porteEnVue(x, y, q));
  return !d ? [k] : [k, d.a === k ? d.b : d.a];
}
/** Au plus, en tout (jeu/zones.ts). */
export const LIEU_MAX_MS = 15000;
/** Une zone, paquet en main : décodage et chantier, au barème (vitesse 1 du processeur ; 435 ms sur l'iPhone d'essai, à 0,7). Barrière
 *  entre deux zones : elle met 1,2 s à s'enfoncer (LIEN_S, zones.ts) avant que la seconde s'inscrive. */
const ZONE_MS = 620, BARRIERE_MS = 1200;
/** Poids d'un paquet de zone (1,6 à 2,0 Mo), et débit supposé tant que le réseau n'a rien montré (octets par ms). */
export const PAQUET_ZONE = 1.8e6;
const DEBIT_SUPPOSE = 1000;
/** `arrive` : le paquet est dans le téléphone ou décodé ; `recu` : octets déjà reçus ; `ouverte` : plus rien à faire. */
export interface ZoneAttendue { arrive: boolean; recu: number; ouverte: boolean }
/** Temps qui reste (ms) : `fixe`, et `fil`, qui suit la vitesse du processeur. `debit` : octets par ms, 0 si inconnu. */
export function attenteLieu(l: readonly ZoneAttendue[], debit: number): { fixe: number; fil: number } {
  const reste = l.filter(z => !z.ouverte), octets = reste.reduce((s, z) => s + (z.arrive ? 0 : Math.max(0, PAQUET_ZONE - z.recu)), 0);
  return { fixe: Math.min(LIEU_MAX_MS, octets / (debit || DEBIT_SUPPOSE) + (l.length > 1 && reste.length ? BARRIERE_MS : 0)), fil: ZONE_MS * reste.length };
}
