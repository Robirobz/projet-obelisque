// Le DRS du Grand Prix (T759), comme dans le règlement de la Formule 1 : le volet de l'aileron arrière ne s'ouvre que derrière un
// adversaire. À un point de détection, avant chaque ligne droite désignée, il faut passer une seconde au plus après une autre
// voiture ; le volet s'ouvre ensuite dans la ligne droite, sur ordre du pilote, et se referme s'il freine, s'il lève le pied, au
// bout de la ligne droite, ou s'il laisse filer celui qu'il suit. Une seule règle pour le joueur et ses concurrents.
import { F1_CAR, type CarConfig } from './car';
import { LONGUEUR, PILOTES, type Course } from './gp';

/** Écart au point de détection (s) : celui du règlement. */
export const ECART_DRS = 1;
/** L'adversaire est perdu au-delà (s) : une marge, pour que l'écart puisse respirer dans la ligne droite. */
export const ECART_PERDU = 1.3;
/** Gaz au-dessous desquels on a levé le pied, et ceux qu'il faut pour ouvrir ; frein qui referme. */
export const GAZ_LEVE = 0.2, GAZ_OUVRE = 0.4, FREIN_FERME = 0.05;
/** La monoplace volet ouvert : moins de traînée, donc plus de pointe et des reprises plus franches à haute vitesse. */
export const F1_DRS: CarConfig = { ...F1_CAR, maxSpeed: F1_CAR.maxSpeed * 1.1, accel: F1_CAR.accel * 1.4, drag: 0.02 };

/** Les chronos de passage : la piste coupée en secteurs d'environ 25 m. */
export const SECTEURS = Math.round(LONGUEUR / 25);
const PAS = LONGUEUR / SECTEURS;
export interface ZoneDrs { /** secteur dont l'entrée est le point de détection */ detection: number; /** abscisses où le volet peut être ouvert (m) */ de: number; a: number }
const zone = (detection: number, de: number, a: number): ZoneDrs => ({ detection: Math.round(detection / PAS), de, a });
/** Quatre lignes droites, dans l'ordre du tour : les trois endroits deux fois plus larges (T762), et la fin des Champs-Élysées avant le
 *  second bouquet de virages ; la détection est 70 m environ avant chacune. */
export const ZONES_DRS: ZoneDrs[] = [zone(486, 556, 745), zone(1031, 1102, 1223), zone(2170, 2240, 2415), zone(3330, 3401, 3536)];

/** Volet indisponible ; armé (adversaire détecté, la ligne droite est devant) ; prêt à s'ouvrir ; ouvert. */
export const INDISPONIBLE = 0, ARME = 1, PRET = 2, OUVERT = 3;
export interface Drs {
  etat: Uint8Array;
  /** la zone gagnée au point de détection, et l'adversaire suivi (−1 : aucun) */
  zone: Int8Array; cible: Int8Array;
  /** le volet a déjà servi dans cette zone (un concurrent ne l'ouvre qu'une fois) */
  servi: Uint8Array;
  /** heure du dernier passage de chaque pilote à l'entrée de chaque secteur, abscisse au pas précédent, secteur franchi à ce pas */
  passe: Float64Array; avant: Float64Array; franchi: Int16Array;
}
export const nouveauDrs = (n = PILOTES): Drs => ({
  etat: new Uint8Array(n), zone: new Int8Array(n).fill(-1), cible: new Int8Array(n).fill(-1), servi: new Uint8Array(n),
  passe: new Float64Array(n * SECTEURS).fill(-Infinity), avant: new Float64Array(n).fill(-1), franchi: new Int16Array(n).fill(-1),
});
/** Mètres de piste de `de` jusqu'à `s`, dans le sens de la course. */
const apres = (s: number, de: number): number => ((s - de) % LONGUEUR + LONGUEUR) % LONGUEUR;
const fermer = (d: Drs, k: number): void => { d.etat[k] = INDISPONIBLE; d.zone[k] = d.cible[k] = -1; d.servi[k] = 0; };

/** Un pas, après `stepCourse` ; `gaz` et `frein` : les commandes de chaque pilote. */
export function stepDrs(d: Drs, c: Course, gaz: ArrayLike<number>, frein: ArrayLike<number>, dt: number): void {
  const n = c.pilotes.length;
  // les passages de tout le monde d'abord : l'ordre des pilotes ne compte pas
  for (let k = 0; k < n; k++) {
    const s = c.pilotes[k].s, l = d.avant[k] < 0 ? 0 : apres(s, d.avant[k]), b = Math.floor(s / PAS) % SECTEURS;
    d.franchi[k] = -1;
    if (l > 0 && l < 20 && b !== Math.floor(d.avant[k] / PAS) % SECTEURS) { d.franchi[k] = b; d.passe[k * SECTEURS + b] = c.t - dt * (s - b * PAS) / l; }
    d.avant[k] = s;
  }
  for (let k = 0; k < n; k++) {
    const p = c.pilotes[k], b = d.franchi[k];
    if (c.ph !== 'course' || p.fini !== Infinity) { fermer(d, k); continue; }
    if (b >= 0) {
      const t = d.passe[k * SECTEURS + b];
      // le premier tour est couru sans DRS
      if (p.tour > 0) for (let z = 0; z < ZONES_DRS.length; z++) if (ZONES_DRS[z].detection === b) detecter(d, c, k, z, b, t);
      // celui qu'on suit s'est échappé ; s'il est derrière (on l'a doublé), son dernier passage ici date du tour d'avant
      if (d.cible[k] >= 0) { const e = t - d.passe[d.cible[k] * SECTEURS + b]; if (e > ECART_PERDU && e < 20) fermer(d, k); }
    }
    if (d.zone[k] < 0) continue;
    const z = ZONES_DRS[d.zone[k]], debut = z.detection * PAS, l = apres(p.s, debut);
    if (l >= apres(z.a, debut)) { fermer(d, k); continue; }
    if (l < apres(z.de, debut)) d.etat[k] = ARME;
    else if (d.etat[k] !== OUVERT) d.etat[k] = PRET;
    else if (frein[k] > FREIN_FERME || gaz[k] < GAZ_LEVE) d.etat[k] = PRET;
    // les concurrents (tous sauf le pilote 0) l'ouvrent d'eux-mêmes, une fois par ligne droite
    if (k > 0 && !d.servi[k]) ouvrirDrs(d, k, gaz[k], frein[k]);
  }
}
/** Au point de détection : une voiture en course y est-elle passée une seconde au plus avant le pilote k ? */
function detecter(d: Drs, c: Course, k: number, z: number, b: number, t: number): void {
  let qui = -1, mieux = -Infinity;
  for (let j = 0; j < c.pilotes.length; j++) {
    const u = d.passe[j * SECTEURS + b];
    if (j !== k && c.pilotes[j].fini === Infinity && u < t && u > mieux) { mieux = u; qui = j; }
  }
  fermer(d, k);
  if (qui >= 0 && t - mieux <= ECART_DRS) { d.etat[k] = ARME; d.zone[k] = z; d.cible[k] = qui; }
}
/** L'ordre du pilote : sans effet si le volet n'est pas prêt, ou s'il ne met pas les gaz. Vrai s'il vient de s'ouvrir. */
export function ouvrirDrs(d: Drs, k: number, gaz: number, frein: number): boolean {
  if (d.etat[k] !== PRET || gaz < GAZ_OUVRE || frein > FREIN_FERME) return false;
  d.etat[k] = OUVERT; d.servi[k] = 1; return true;
}
/** Les réglages de conduite de la monoplace du pilote k. */
export const reglageDrs = (d: Drs, k: number): CarConfig => d.etat[k] === OUVERT ? F1_DRS : F1_CAR;
