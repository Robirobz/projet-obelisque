// T666 (en cours) : la porte entre la rue du Havre (`havre`, publié) et la rue d'Amsterdam (`amsterdam`, encore hors du jeu), à l'est de la
// gare. Le raccord lui-même (vues lointaines des deux côtés, barrière, lieux ouverts) n'est pas livré : docs/lieux/havre.md, « T666 ».
// Ce qui est vérifié ici, sur un catalogue d'essai : la porte donnée tient les règles des aires d'une chaîne avec l'aire livrée de `havre`.
import { beforeAll, describe, expect, it } from 'vitest';
import { ZONES } from '@shared/zones';
import { charger } from './lieu/index.mjs';
import { defautsChaine } from './lieu/chaine.mjs';

let A, C;
/** Les défauts de chaîne que nomment ces deux lieux, une fois ajoutés au catalogue du jeu (`a`, `c` : leurs entrées, modifiables). */
const essai = (a, c) => defautsChaine([...ZONES.filter(z => z.nom !== a.nom && z.nom !== c.nom), a, c], () => true).filter(t => /^(amsterdam|clichy) :/.test(t));
beforeAll(async () => { [A, C] = await Promise.all(['amsterdam', 'clichy'].map(charger)); });

describe('T666 : la porte de la rue d’Amsterdam dans la chaîne du jeu', () => {
  it('amsterdam derrière havre, clichy derrière amsterdam : barrière, porte -2, direction normée', () => {
    expect(A.cat).toMatchObject({ parent: 'havre', fermeture: 'barriere', porte: -2, sansPlace: 0, x: -127, y: 1228 }); expect(C.cat).toMatchObject({ parent: 'amsterdam', fermeture: 'barriere', porte: -2 });
    expect(Math.abs(Math.hypot(A.cat.nx, A.cat.ny) - 1)).toBeLessThan(1e-4); expect(ZONES.map(z => z.nom)).toContain('havre');
  });
  it('la chaîne tient les règles des aires avec l’aire livrée de havre (témoins : porte reculée de 3 m dans la rue de havre ; aire de l’enfant commencée à la porte)', () => {
    expect(essai(A.cat, C.cat)).toEqual([]);
    expect(essai({ ...A.cat, x: A.cat.x - A.cat.nx * 3, y: A.cat.y - A.cat.ny * 3 }, C.cat).length).toBeGreaterThan(0);
    const q = A.cat.aire[0], r = q[4] * Math.PI / 180, plusTard = [q[0] - Math.sin(r) * 1.5, q[1] + Math.cos(r) * 1.5, q[2], q[3] - 1.5, q[4]];
    expect(essai({ ...A.cat, aire: [plusTard, ...A.cat.aire.slice(1)] }, C.cat).length).toBeGreaterThan(0);
  });
});
