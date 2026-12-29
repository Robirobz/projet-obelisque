// Une ligne par personnage à caractère : son numéro (shared/comportements/caracteres/postes.ts) et son allure, un fichier de ce dossier.
// Qui n'a pas de ligne garde la tenue du promeneur qui le joue ; sa bulle marche quand même.
import { SERVEUR } from '@shared/comportements/caracteres/postes';
import type { Allure } from './allure';
import { serveur } from './serveur';

export const ALLURES: Readonly<Record<number, Allure>> = {
  [SERVEUR]: serveur,
};
