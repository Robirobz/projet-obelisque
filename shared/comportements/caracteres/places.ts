// Les places (T856a) : le jeu a autant de personnages qu'on veut, mais six promeneurs seulement les jouent (RANGS, postes.ts). Les places
// vont aux personnages les plus proches du joueur ; une place ne change de main que si personne ne peut le voir. Qui perd la sienne garde
// son état (mémoire, étape) et le retrouve en revenant. Six personnages ou moins : chacun a la sienne et rien ici ne tourne.
import * as det from '../../maths';
import { zoneOuverte } from '../../zones';
import { free } from '../../actor';
import type { Ped } from '../../peds';
import { type Caractere, type Caracteres, type Entree, geste } from './etat';
import { poser, RANGS } from './postes';
import { G } from './textes';

export const HORS = 60;                  // m : plus près que cela du joueur, une place ne change jamais de main
export const MARGE = 15;                 // m : avance de qui tient déjà une place, pour ne pas en changer sans cesse
export const VUE = 180;                  // m : au-delà, un passant ne fait plus que quelques points à l'écran, même en face
const CONE = 0.42;                       // cosinus : à moins de 65° de l'axe de la caméra, il peut être dans l'image (marge comprise)
const TOUS = 30;                         // pas entre deux examens
const ordre: number[] = [], loin: number[] = [], voulu: boolean[] = [];

/** Personne ne peut voir ce point : à plus de HORS du joueur, et hors de l'image ou à plus de VUE de la caméra. */
export function cache(e: Entree, x: number, y: number): boolean {
  if (det.hypot(x - e.x, y - e.y) <= HORS) return false;
  const dx = x - e.cx, dy = y - e.cy, d = det.hypot(dx, dy), a = det.hypot(e.cdx, e.cdy);
  if (d <= HORS) return false;
  // caméra presque à la verticale : la direction au sol ne dit plus rien
  return d > VUE || (a > 0.3 && dx * e.cdx + dy * e.cdy < CONE * d * a);
}
/** Son poste existe-t-il en ce moment ? Une zone fermée n'a ni sol ni murs. */
const ouvert = (c: Caractere): boolean => c.poste.lieu === undefined || zoneOuverte(c.poste.lieu);
const libre = (s: Caracteres, c: Caractere, p: Ped, e: Entree): boolean => free(p) && p.lull <= 0 && !c.pris && c.reac <= 0 && s.parleur !== c.qui && cache(e, p.st.x, p.st.y);

/** Au plus un changement (deux places pour deux inséparables) tous les TOUS pas. */
export function stepPlaces(s: Caracteres, peds: Ped[], e: Entree): void {
  const n = s.c.length; if (n <= RANGS.length || ++s.examen < TOUS) return;
  s.examen = 0;
  for (let q = 0; q < n; q++) {
    const c = s.c[q], a = c.rang >= 0 ? peds[c.rang].st : c.poste;
    loin[q] = det.hypot(a.x - e.x, a.y - e.y) - (c.rang >= 0 ? MARGE : 0); voulu[q] = false; ordre[q] = q;
  }
  for (let q = 0; q < n; q++) { const a = s.c[q].poste.avec; if (a !== undefined) loin[q] = loin[a] = Math.min(loin[q], loin[a]); }
  // tri par insertion : une quinzaine de personnages, et l'ordre change peu
  for (let k = 1; k < n; k++) { const q = ordre[k]; let j = k - 1; while (j >= 0 && loin[ordre[j]] > loin[q]) { ordre[j + 1] = ordre[j]; j--; } ordre[j + 1] = q; }
  let pleines = 0;
  for (let k = 0; k < n; k++) {
    const q = ordre[k], a = s.c[q].poste.avec ?? -1, faut = a >= 0 ? 2 : 1;
    if (!voulu[q] && ouvert(s.c[q]) && (a < 0 || ouvert(s.c[a])) && pleines + faut <= RANGS.length) { voulu[q] = true; if (a >= 0) voulu[a] = true; pleines += faut; }
  }
  // qui attend une place, du plus proche au plus lointain ; `un` : le premier d'entre eux qui n'a pas d'inséparable
  let un: Caractere | null = null;
  for (let k = 0; k < n; k++) {
    const c = s.c[ordre[k]]; if (!voulu[c.qui] || c.rang >= 0 || !cache(e, c.poste.x, c.poste.y)) continue;
    const a = c.poste.avec === undefined ? null : s.c[c.poste.avec]; if (a && !cache(e, a.poste.x, a.poste.y)) continue;
    const v = cede(s, peds, e, false, -1);
    if (!a && v) { passe(s, v, c, peds); return; }
    // deux à placer : deux inséparables cèdent ensemble, ou deux personnages seuls
    const b = a ?? un; if (!b) { un = c; continue; }
    const d = cede(s, peds, e, true, -1), v1 = d ?? v, v2 = d ? s.c[d.poste.avec!] : v && cede(s, peds, e, false, v.qui);
    if (v1 && v2) { passe(s, v1, b, peds); passe(s, v2, c, peds); return; }
  }
}
/** Le plus lointain de ceux qui peuvent rendre leur place sans être vus : seul, ou avec son inséparable. */
function cede(s: Caracteres, peds: Ped[], e: Entree, deux: boolean, sauf: number): Caractere | null {
  for (let j = s.c.length - 1; j >= 0; j--) {
    const v = s.c[ordre[j]]; if (voulu[v.qui] || v.rang < 0 || v.qui === sauf || (v.poste.avec !== undefined) !== deux || !libre(s, v, peds[v.rang], e)) continue;
    if (!deux) return v;
    const a = s.c[v.poste.avec!]; if (libre(s, a, peds[a.rang], e)) return v;
  }
  return null;
}
function passe(s: Caracteres, de: Caractere, a: Caractere, peds: Ped[]): void {
  a.rang = de.rang; de.rang = -1; de.quitte = s.t; de.phrase = -1; de.pres = de.arrive = de.marche = false; de.loin = true; de.bloque = de.secours = de.essais = 0; geste(de, G.REPOS);
  // l'étape a continué de vieillir en son absence
  a.te += s.t - a.quitte; a.face = a.poste.h; a.bx = a.poste.x; a.by = a.poste.y; poser(peds[a.rang], a.poste);
}
