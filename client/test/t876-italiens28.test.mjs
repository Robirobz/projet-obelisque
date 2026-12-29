// T876 : les lettres du 26-28, boulevard des Italiens : posées une fois, dans leur boutique, non étirées, assez fines ; moins de 200 triangles par clef.
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';

const racine = fileURLToPath(new URL('../..', import.meta.url));
const py = (code) => execFileSync('python3', ['-c', `import sys\nsys.path[:0]=['tools/lieux/commun','tools/map']\n${code}`], { cwd: racine, encoding: 'utf8' });
let ok = true; try { py('import numpy, PIL'); } catch { ok = false; }

describe.skipIf(!ok)('T876, 26-28 boulevard des Italiens', () => {
  it('lettres entières, non étirées, et triangles sous le plafond', () => {
    const r = JSON.parse(py(`
import json
from unittest.mock import MagicMock
import numeros
N = numeros.charger('capucines'); G = N.facades['ita28-restaurant'].__globals__
im = G['images'](); out = []
for cle, w in (('ita28-restaurant', 11.4), ('ita28-restaurant-b', 8.0)):
    F = MagicMock(); F.t, F.jour = (0, 1), (1, 0); F.R.uv.return_value = (0, 1, 0, 1); poses = []
    F.mur.side_effect = lambda a, b, z0, z1, d, nom, *_: poses.append((nom, a, b, z0, z1))
    N.facades[cle](F, 0.0, w, 4.6)
    tri = 2 * (F.mur.call_count + F.plat.call_count + F.verre.call_count + F.E.rel.call_count + F.E._verser.call_count) + 10 * F.bloc.call_count
    noms = [(n, a, b, z0, z1, list(im[n][0].shape[:2])) for n, a, b, z0, z1 in poses if n.endswith(('-nom', '-angle', '-lambrequin'))]
    out.append([cle, w, tri, noms, F.E._verser.call_count])
print(json.dumps(out))
`));
    const attendus = { 'ita28-restaurant': ['italiens028-pierre-nom', 'italiens028-angle'], 'ita28-restaurant-b': ['italiens028-lambrequin'] };
    for (const [cle, w, tri, noms] of r) {
      expect(tri).toBeLessThanOrEqual(200);
      expect(noms.map((n) => n[0]).sort()).toEqual([...attendus[cle]].sort());
      for (const [, a, b, z0, z1, [h, l]] of noms) {
        expect(a).toBeGreaterThanOrEqual(0); expect(b).toBeLessThanOrEqual(w);
        expect(Math.abs((l / (b - a)) / (h / (z1 - z0)) - 1)).toBeLessThan(0.1);
        expect(l / (b - a)).toBeGreaterThanOrEqual(45);
      }
    }
    expect(r[1][4]).toBe(3); // la signature, entre deux pans de toile
  });
});
