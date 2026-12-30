// T1052 : la cantine asiatique et le salon de thé, et leurs garnitures automatiques (docs/lieux/devantures-hd.md).
import { describe, expect, it } from 'vitest';
import { execFileSync, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const python = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0, DEPOT = fileURLToPath(new URL('../..', import.meta.url));
const lancer = code => JSON.parse(execFileSync('python3', ['-c', `import sys, json; sys.path[:0] = ['tools/lieux/commun', 'tools/map']\nimport garnitures as G\n${code}`], { cwd: DEPOT, encoding: 'utf8', timeout: 60000 }).trim().split('\n').pop());

describe.skipIf(!python)('T1052 : cantine asiatique et salon de thé', () => {
  it('chaque commerce va à son métier, et le marchand de thé n\'est pas le salon', () => {
    const r = lancer(`R = G.lire()
print(json.dumps([G.ranger({'boutique': b, 'commerce': c}, R) for b, c in (('x', 'comptoir-japonais'), ('pagode', 'comptoir-japonais'), ('pho', 'comptoir-japonais'), ('braises', 'comptoir-japonais'), ('x', 'salonthe'), ('x', 'the'))]))`);
    expect(r).toEqual([['asiatique', 'japon', null], ['asiatique', 'chine', null], ['asiatique', 'vietnam', null], ['asiatique', 'grillades', null], ['salonthe', 'salon', null], ['salonthe', 'marchand', null]]);
  });
  it('toute marchandise mesurée par une garniture est une pièce de son métier', () => {
    const r = lancer(`import importlib
print(json.dumps({n: [len(P), sorted(k for k in importlib.import_module('garnir_' + n).LARGE if k not in P)] for n in ('asiatique', 'salonthe') for P in [importlib.import_module('metier_' + n).PIECES]}))`);
    expect(r).toEqual({ asiatique: [38, []], salonthe: [34, []] });
  });
});
