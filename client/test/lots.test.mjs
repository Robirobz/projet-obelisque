// T725 : le partage des essais entre les machines de GitHub n'en perd aucun, n'en double aucun, et reste équilibré.
import { readdirSync, readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { DUREES, nomEssai, partage } from './lots.mjs';

const ICI = new URL('.', import.meta.url), FICHIERS = readdirSync(ICI, { recursive: true }).map(String).filter(f => /\.test\.\w+$/.test(f));
const CI = readFileSync(new URL('../../.github/workflows/publication.yml', ICI), 'utf8');
const N = +CI.match(/--lot=\$\{\{ matrix\.lot \}\}\/(\d+)/)[1];

describe('partage des essais en lots', () => {
  it('chaque fichier est dans un lot et un seul', () => {
    for (const n of [1, 3, N]) expect(partage(FICHIERS, n).flatMap(l => l.fichiers).sort()).toEqual([...FICHIERS].sort());
  });
  it('le partage ne dépend pas de l\'ordre des fichiers', () => {
    expect(partage([...FICHIERS].reverse(), N)).toEqual(partage([...FICHIERS].sort(), N));
  });
  it('les lots se valent, au plus long fichier près', () => {
    const t = partage(FICHIERS, N).map(l => l.total);
    expect(Math.max(...t) - Math.min(...t)).toBeLessThanOrEqual(Math.max(...FICHIERS.map(f => DUREES[nomEssai(f)] ?? 0)));
    expect(Math.max(...t) / Math.min(...t)).toBeLessThan(1.1);
  });
  it('GitHub lance tous les lots, de 1 à n', () => {
    expect(CI.match(/lot: \[([\d, ]+)\]/)[1].split(',').map(Number)).toEqual(Array.from({ length: N }, (_, i) => i + 1));
  });
});
