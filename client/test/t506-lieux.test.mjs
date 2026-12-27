import { expect, it } from 'vitest';
import { lieuxDemandes } from './lieu/noms.mjs';
it('T506 : `--lieu` contrôle tous les noms donnés', () => {
  expect(lieuxDemandes(['--lieu', 'quai', 'galerie', '--jobs=2'])).toEqual(['quai', 'galerie']);
  expect(lieuxDemandes(['--lieu=quai,galerie', '--lieu', 'rohan', 'quai'])).toEqual(['quai', 'galerie', 'rohan']);
  expect(lieuxDemandes(['--fast'])).toEqual([]);
  expect(() => lieuxDemandes(['--lieu', '--jobs=2'])).toThrow('--lieu');
});
