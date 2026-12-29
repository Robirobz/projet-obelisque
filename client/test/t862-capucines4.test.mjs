// T862 : le nom du 4, boulevard des Capucines, posé par sa devanture : entier sur la boutique, au-dessus du bandeau, lettres non étirées et assez fines.
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';

const racine = fileURLToPath(new URL('../..', import.meta.url));
const py = (code) => execFileSync('python3', ['-c', `import sys\nsys.path[:0]=['tools/lieux/commun','tools/map']\n${code}`], { cwd: racine, encoding: 'utf8' });
let ok = true; try { py('import numpy, PIL'); } catch { ok = false; }

describe.skipIf(!ok)('T862, 4 boulevard des Capucines', () => {
  it('nom entier, non étiré, au-dessus du bandeau', () => {
    const r = JSON.parse(py(`
import json
from unittest.mock import MagicMock
import numeros
N = numeros.charger('capucines').facades['cap4-cafe'].__globals__
N['BO'] = MagicMock(); N['BO'].garnir.return_value = (1, 2, 3, 4)
poses = []; N['aplat'] = lambda *a: None
F = MagicMock(); F.n, F.jour, F.t = (1, 0), (1, 0), (0, 1); F.etaler.return_value = 0; F.R.uv.return_value = (0, 1, 0, 1)
F.mur.side_effect = lambda a, b, z0, z1, d, nom: poses.append((nom, a, b, z0, z1))
N['cafe'](F, 0.0, 15.6, 4.6)
nom = [p for p in poses if p[0] == 'capucines004-nom']; im = N['images']()['capucines004-nom'][0]
print(json.dumps([len(nom), list(nom[0][1:]), list(im.shape[:2])]))
`));
    const [n, [a, b, z0, z1], [h, l]] = r;
    expect(n).toBe(1);
    expect(a).toBeGreaterThanOrEqual(0); expect(b).toBeLessThanOrEqual(15.6);
    expect(z0).toBeGreaterThanOrEqual(3.55);
    expect(Math.abs((l / (b - a)) / (h / (z1 - z0)) - 1)).toBeLessThan(0.03);
    expect(l / (b - a)).toBeGreaterThanOrEqual(49);
  });
});
