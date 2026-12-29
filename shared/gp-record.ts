// L'épreuve « meilleur tour » du Grand Prix au leaderboard (T765) : son nom et son temps plancher, tirés du tracé lui-même, sans
// aucun chiffre recopié. Si le tracé change (longueur ou largeur), le nom change : un tableau neuf s'ouvre tout seul, et les anciens
// temps restent en base sans être montrés (docs/domaines/reseau.md).
import { courbure, demi, LONGUEUR } from './gp';
import { F1_DRS } from './drs';

/** Le plus court chemin d'un tour (m) : chaque mètre d'axe vu de la corde la plus intérieure de la piste (majorant de ce qu'on gagne). */
let court = 0, large = 0;
for (let s = 0; s < LONGUEUR; s++) { court += Math.max(0, 1 - Math.abs(courbure(s)) * demi(s)); large += demi(s); }
/** Plancher (s) : ce chemin à la pointe de la monoplace volet ouvert, et 5 % de plus (un choc peut pousser au-delà de la pointe). */
export const PLANCHER_GP = Math.floor(court / (1.05 * F1_DRS.maxSpeed));
export const EPREUVE_GP = `gp-${LONGUEUR}-${Math.round(large / 10)}` as `gp-${number}-${number}`;
