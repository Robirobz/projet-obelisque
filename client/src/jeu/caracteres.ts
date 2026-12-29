// Les personnages à caractère (T856a, shared/comportements/caracteres/) dans le jeu : leur état, et ce que le joueur vient de faire.
// Rien n'est envoyé : chaque téléphone a les siens, comme sa foule. Le pas est dans caracteres-pas.ts, qui lit aussi les voitures.
import { type Entree, entreeVide, faitTaire, makeCaracteres } from '@shared/comportements/caracteres/etat';
import { enNoel } from '../decor/noel';
import { peds } from './monde';

/** Leur état, lu par le rendu : geste, phrase, cap, cran de mémoire (caracteres/etat.ts). */
export const caracteres = makeCaracteres();
/** Ce que fait le joueur : rempli à chaque pas (caracteres-pas.ts), sauf les deux gestes notés ici quand ils arrivent. */
export const entree: Entree = entreeVide();
/** Chocs reçus par une voiture de la flotte : branché par explosions.ts, qui les compte. */
export const degats = { de: (_i: number): number => 0 };
/** Mon émoticône vient de partir (emoticones.ts). */
export function noteEmote(n: number): void { entree.emote = n; }
/** Mon klaxon vient de sonner (hud.ts). */
export function noteKlaxon(): void { entree.klaxon++; }
/** La caméra de l'image qui vient d'être dessinée (rendu.ts), par sa matrice : son troisième axe, changé de signe, est sa direction. */
export function noteCamera(m: ArrayLike<number>): void { entree.cx = m[12]; entree.cy = -m[14]; entree.cdx = -m[8]; entree.cdy = m[10]; }
/** L'un d'eux parle tout près : les promeneurs gardent leurs émoticônes. */
export const silence = (x: number, y: number): boolean => !enNoel() && faitTaire(caracteres, peds, x, y);
