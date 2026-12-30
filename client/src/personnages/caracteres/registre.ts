// Une ligne par personnage à caractère : son numéro (shared/comportements/caracteres/postes.ts) et son allure, un fichier de ce dossier.
// Qui n'a pas de ligne garde la tenue du promeneur qui le joue ; sa bulle marche quand même.
import { CHAISIERE, GARDIENNE, INFLUENCEUR, PIGEONS, POINTEUR, SERVEUR, TAXI, TIREUR, TOURISTE, VOITURIER } from '@shared/comportements/caracteres/postes';
import type { Allure } from './allure';
import { pointeur, tireur } from './boulistes';
import { chaisiere } from './chaisiere';
import { gardienne } from './gardienne';
import { influenceur } from './influenceur';
import { pigeons } from './pigeons';
import { serveur } from './serveur';
import { taxi } from './taxi';
import { touriste } from './touriste';
import { voiturier } from './voiturier';

export const ALLURES: Readonly<Record<number, Allure>> = {
  [SERVEUR]: serveur,
  [TOURISTE]: touriste,
  [TIREUR]: tireur,
  [POINTEUR]: pointeur,
  [TAXI]: taxi,
  [VOITURIER]: voiturier,
  [GARDIENNE]: gardienne,
  [CHAISIERE]: chaisiere,
  [INFLUENCEUR]: influenceur,
  [PIGEONS]: pigeons,
};
