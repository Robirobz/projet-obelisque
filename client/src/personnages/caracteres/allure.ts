// L'allure d'un personnage à caractère (T856b) : ce qu'un fichier de ce dossier décrit pour lui, et rien d'autre. Sa tenue suit le
// personnage et non le promeneur qui le joue ; ses gestes sont peints dans une posture que personnages/caractere.ts fond d'un geste à
// l'autre ; ses objets sont des morceaux d'un maillage commun à tous (objets.ts). Recette : docs/domaines/personnages.md.
import type * as THREE from 'three';
import type { Caractere } from '@shared/comportements/caracteres/etat';
import type { Ped } from '@shared/peds';

/** Tenue portée tant qu'il joue ce personnage. */
export interface Habit {
  /** Corps du paquet (0 à 7 : h1, f1, h2, h3, f2, h4, h5 en short, f3 en jupe), et profil de secours quand le paquet manque. */ corps: number; profil: number;
  /** Cheveux et peau : rang dans les `variantes` de ce corps (FOULE, foule.ts), sinon ils changeraient avec le promeneur. */ coiffure: number;
  /** Teintes moyennes du haut et du bas, en RVB linéaire. */ haut: readonly [number, number, number]; bas: readonly [number, number, number];
  /** Code de motif du haut (motifs.ts) : 0 uni ; 4,7 sur un gris moyen : torse presque noir, manches blanches. */ motif: number;
}

/** Une posture : des nombres, fondus un à un vers ceux du geste. Par bras (droit à 0, gauche à BRAS) : poids, poignet devant, hauteur et
 *  écart (m, pour un corps de 1,75 m, écart positif de son côté), coude (-1 rentré, 1 en dehors), vrille et flexion de la main (rad). */
export const BRAS = 7, BUSTE = 14, TETE = 17, RECUL = 20, POSTURE_N = 21;
export type Posture = Float32Array;
function bras(p: Posture, o: number, x: number, y: number, z: number, coude: number, vrille: number, flex: number): void {
  p[o] = 1; p[o + 1] = x; p[o + 2] = y; p[o + 3] = z; p[o + 4] = coude; p[o + 5] = vrille; p[o + 6] = flex;
}
export const droite = (p: Posture, x: number, y: number, z: number, coude = 0, vrille = 0, flex = 0): void => bras(p, 0, x, y, z, coude, vrille, flex);
export const gauche = (p: Posture, x: number, y: number, z: number, coude = 0, vrille = 0, flex = 0): void => bras(p, BRAS, x, y, z, coude, vrille, flex);
/** Buste : penché en avant, tourné vers sa gauche, incliné vers sa droite (rad). Les jambes restent à la marche ; le bassin : `recul`. */
export function buste(p: Posture, avant: number, tourne = 0, cote = 0): void { p[BUSTE] = avant; p[BUSTE + 1] = tourne; p[BUSTE + 2] = cote; }
/** Tête, en plus du buste : baissée (négatif : menton levé), tournée vers sa gauche, inclinée vers sa droite (rad). */
export function tete(p: Posture, bas: number, tourne = 0, cote = 0): void { p[TETE] = bas; p[TETE + 1] = tourne; p[TETE + 2] = cote; }

/** Bassin en retrait (m), pieds sur place : s'adosser, s'incliner. Les genoux et la hauteur suivent. */
export function recul(p: Posture, m: number): void { p[RECUL] = m; }

/** Un geste : la posture voulue à l'âge `tg` (s) ; `p` arrive à zéro (bras à la marche). `t` : horloge (s), pour ce qui se répète ;
 *  `cap` : cap du corps tel qu'il est dessiné (rad), pour tendre la main vers un point du monde. */
export type Geste = (p: Posture, tg: number, t: number, cap?: number) => void;

/** Où sont les os du promeneur qui le joue, à l'image en cours. */
export interface Corps {
  /** Matrice de l'os (du corps au repos vers le monde) ; elle est relue à chaque appel, ne pas la garder. */ os(b: number): THREE.Matrix4;
  /** Place d'un os dans le monde. */ place(b: number, out: THREE.Vector3): THREE.Vector3;
  /** Creux de la main et direction de l'avant-bras (unitaire) : `droite` ou gauche. */ main(droite: boolean, creux: THREE.Vector3, dir: THREE.Vector3): void;
}
/** Un objet : une place dans le maillage commun, à poser à chaque image (sinon il n'est pas dessiné). */
export interface Objet { poser(m: THREE.Matrix4): void }
export interface Atelier {
  /** Ajoute un objet rigide (géométrie à couleurs de sommets, `colored` de decor/outils.ts), autour de son origine. */ objet(g: THREE.BufferGeometry): Objet;
  /** Ajoute un vêtement : une grille recousue sur chaque nouveau corps, déformée par les os donnés, `large` × `haut` sommets. */
  vetement(v: Vetement): void;
}
/** Vêtement : `coudre` range la place (repère du corps au repos, avant +x, sa gauche -z) et les poids des os de chaque sommet. */
export interface Vetement { large: number; haut: number; couleur: (i: number, j: number) => number; os: readonly number[]; coudre(m: Mesures, i: number, j: number, out: THREE.Vector3, poids: number[]): void }
/** Mesures d'un corps au repos : à la hauteur y, avant, arrière et demi-largeur du tronc et des jambes (bras exclus). */
export interface Mesures { R: readonly THREE.Vector3[]; tranche(y: number): { avant: number; arriere: number; cote: number } }

export interface Allure {
  habit: Habit;
  /** Les gestes qu'il fait, par numéro (`G`, textes.ts) ; un geste absent laisse la posture de repos. */ gestes: Readonly<Record<number, Geste>>;
  /** Appelé une fois au chargement : crée ses objets, rend ce qui les pose à chaque image où on le voit. */
  objets?(a: Atelier): (c: Caractere, k: Corps, p: Ped, dt: number) => void;
  /** Ce qui reste en place sans lui (le lumineux sur son toit) : posé même quand il est hors du champ ou de l'autre côté du mur. */ fixes?(a: Atelier): (c: Caractere) => void;
  /** Son bruit : appelé quand le geste commence, avec le volume (0 à 1, distance comprise). */ son?(geste: number, volume: number): void;
}
/** Jambe d'appui (Pose.maintien) de tous les personnages à l'arrêt : la même quel que soit le promeneur, sinon le bassin recule d'une
 *  dizaine de centimètres chez un sur deux et la main n'atteint plus la table. */
export const APPUI = 1;
