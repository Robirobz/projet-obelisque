// T776 : le 2, rue d'Amsterdam, angle 106 Saint-Lazare (`numeros/amsterdam_002.py`), un fichier pour `havre` et `amsterdam`. Le pan coupé porte le grand emblème. Le nom tient à l'endroit,
// sans étirement et net ; aucune plaque n'est déformée ; l'emblème en potence se lit des deux sens. Le fichier seul ; sauté sans python3, numpy ou Pillow.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const outils = path.resolve(import.meta.dirname, '../../tools/lieux');
const present = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import devantures_outils as DO
import numeros.amsterdam_002 as N
N.aplat = lambda *a: None
N.BO = MagicMock(); N.BO.garnir.return_value = (0, 0, 0, ())
images, r = N.images(), {}
for cle, l in (('marquis', 11.0), ('am-marquisam', 6.2), ('marquisangle', 2.8), ('marquisretour', 4.0)):
    F = MagicMock(); F.etaler.return_value = 0
    N.FACADES[cle](F, 0.0, l, 3.58)
    r[cle] = [(c.args[5], c.args[0], c.args[1], c.args[2], c.args[3], images[c.args[5]][0].shape[1::-1]) for c in F.mur.call_args_list]
print(json.dumps(r))`;
const lancer = () => {
  const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  expect(r.stderr).toBe('');
  return JSON.parse(r.stdout);
};

describe.skipIf(!present)('la devanture du 2, rue d’Amsterdam (T776)', () => {
  it('chaque face porte le nom dans sa largeur, à l’endroit, à 75 texels par mètre au moins', () => {
    const r = lancer();
    for (const [cle, l] of [['marquis', 11], ['am-marquisam', 6.2]]) {
      const noms = r[cle].filter(q => q[0].includes('-nom'));
      expect(noms.length).toBe(1);
      const [, a, b, , , [px]] = noms[0];
      expect(a).toBeGreaterThan(0); expect(b).toBeLessThan(l); expect(b).toBeGreaterThan(a); expect(px / (b - a)).toBeGreaterThan(75);
    }
  });
  it('le grand emblème est au pan coupé, et les plaques des deux faces tiennent en 40 000 points', () => {
    const r = lancer();
    expect(r.marquisangle.some(q => q[0].endsWith('-rond'))).toBe(true);
    expect(r.marquis.some(q => q[0].endsWith('-rond'))).toBe(false);
    const images = new Map(Object.values(r).flat().filter(q => !/-(brun|pierre|ombre)$/.test(q[0])).map(q => [q[0], q[5][0] * q[5][1]]));
    expect([...images.values()].reduce((a, b) => a + b, 0)).toBeLessThan(40000);
  });
  it('aucune plaque n’est étirée de plus de 5 %', () => {
    const r = lancer();
    for (const q of Object.values(r).flat()) {
      const [nom, a, b, z0, z1, [l, h]] = q;
      expect(Math.abs((l / (b - a)) / (h / (z1 - z0)) - 1), nom).toBeLessThan(0.05);
    }
  });
});
