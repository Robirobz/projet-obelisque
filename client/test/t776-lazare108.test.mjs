// T776 : le 108-110, rue Saint-Lazare (`numeros/saint_lazare_108.py`) : les noms tiennent dans leur arcade, non étirés et nets, et les triangles restent sous
// les plafonds par boutique (docs/lieux/havre.md). Le fichier du numéro seul, sans paquet ; sauté sans python3, numpy ou Pillow.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const outils = path.resolve(import.meta.dirname, '../../tools/lieux');
const present = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.saint_lazare_108 as N
images, p, r = N.images(), 4.6, {}
for cle, i, j in (('painjour', 2, 3), ('pharmacie', 4, 5), ('quai', 8, 11), ('verres', 13, 16)):
    F = MagicMock(); F.R.uv.return_value = (0, 1, 0, 1); F.R.etals = []; F.q = lambda s, d, z: (s, d, z); F.n = (0, 1); F.t = (1, 0)
    F.arches = [((k + 0.5) * p - 1.5, (k + 0.5) * p + 1.5) for k in range(i, j + 1)]
    N.FACADES[cle](F, i * p, (j + 1) * p, 5.5)
    murs = [c.args for c in F.mur.call_args_list]
    faces = [c.args[1] for c in F.E._verser.call_args_list]
    r[cle] = dict(s=(i * p, (j + 1) * p), triangles=2 * len(murs) + sum(len(f) - 2 for f in faces), absentes=[a[5] for a in murs if a[5] not in images],
                  noms=[(*a[:4], images[a[5]][0].shape[1::-1]) for a in murs if a[5].split('-')[1] in ('pharma', 'lambrequin', 'pain', 'quai', 'parevent', 'drings')])
print(json.dumps(r))`;

describe.skipIf(!present)('les devantures du 108-110, rue Saint-Lazare (T776)', () => {
  const r = present ? spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } }) : null;
  it('chaque nom tient dans ses arcades, sans étirement et à 80 texels par mètre au moins', () => {
    expect(r.stderr).toBe('');
    for (const { s, noms, absentes } of Object.values(JSON.parse(r.stdout))) {
      expect(absentes).toEqual([]); expect(noms.length).toBeGreaterThan(0);
      for (const [a, b, z0, z1, [l, h]] of noms) {
        expect(a).toBeGreaterThan(s[0]); expect(b).toBeLessThan(s[1]);
        expect(l / (b - a)).toBeGreaterThan(80); expect((l / (b - a)) / (h / (z1 - z0))).toBeCloseTo(1, 1);
      }
    }
  });
  it('les triangles restent sous le plafond de chaque boutique', () => {
    const plafonds = { painjour: 80, pharmacie: 96, quai: 110, verres: 110 };
    for (const [cle, { triangles }] of Object.entries(JSON.parse(r.stdout))) expect([cle, triangles <= plafonds[cle], triangles]).toEqual([cle, true, expect.any(Number)]);
  });
});
