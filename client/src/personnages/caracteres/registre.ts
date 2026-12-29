// Une ligne par personnage à caractère : son numéro (shared/comportements/caracteres/postes.ts) et son allure, un fichier de ce dossier.
// Qui n'a pas de ligne garde la tenue du promeneur qui le joue ; sa bulle marche quand même.
import { POINTEUR, SERVEUR, TIREUR, TOURISTE } from '@shared/comportements/caracteres/postes';
import type { Allure } from './allure';
import { pointeur, tireur } from './boulistes';
import { serveur } from './serveur';
import { touriste } from './touriste';

export const ALLURES: Readonly<Record<number, Allure>> = {
  [SERVEUR]: serveur,
  [TOURISTE]: touriste,
  [TIREUR]: tireur,
  [POINTEUR]: pointeur,
};
