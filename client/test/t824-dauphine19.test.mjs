// T824 : le 19, place Dauphine (`numeros/dauphine_019.py`). Le nom de chaque store va à l'endroit, sans étirement, à 80 texels par mètre au moins, et le tout tient en 40 triangles.
// Le fichier du numéro seul, sans paquet ; sauté sans python3, numpy ou Pillow.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const outils = path.resolve(import.meta.dirname, '../../tools/lieux');
const present = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.dauphine_019 as N
images, r = N.images(), {}
for cle, store in (('dauphine-27', 'dauphine019-store2'), ('dauphine-28', 'dauphine019-store1')):
    F = MagicMock(); F.R.uv.return_value = (0, 1, 0, 1); F.jour = (0, 1); F.q.side_effect = lambda s, d, z: (s, d, z)
    N.FACADES[cle](F, 10.0, 13.2, 3.45)
    m = [c for c in F.mur.call_args_list if c.args[5] == store]
    a, b, z0, z1 = m[0].args[:4]
    h, l = images[store][0].shape[:2]
    lunes = [(c.args[1], c.kwargs['uv']) for c in F.E._verser.call_args_list]
    r[cle] = dict(n=len(m), s=(a, b), z=(z0, z1), px=(l / (b - a), h / (z1 - z0)), uv=m[0].args[6:], lunes=lunes,
                  tri=2 * (F.mur.call_count + F.plat.call_count + F.joue.call_count + F.E._verser.call_count), loin=cle in N.LOIN)
print(json.dumps(r))`;
const lancer = () => {
  const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  expect(r.stderr).toBe('');
  return JSON.parse(r.stdout);
};

describe.skipIf(!present)('les deux devantures du 19, place Dauphine (T824)', () => {
  it('chaque store porte son nom à l’endroit, sans étirement, à 80 texels par mètre au moins', () => {
    for (const { n, s, z, px, uv, loin } of Object.values(lancer())) {
      expect(loin).toBe(true);
      expect(n).toBe(1);
      expect(uv).toEqual([]);                                   // la plaque entière, non retournée
      expect(s[1]).toBeGreaterThan(s[0]); expect(z[1]).toBeGreaterThan(z[0]);
      expect(px[0]).toBeGreaterThan(80); expect(px[0] / px[1]).toBeCloseTo(1, 1);
    }
  });
  it('les arcades se lisent à l’endroit et la boutique coûte 40 triangles au plus', () => {
    const r = lancer();
    let tri = 0;
    for (const { lunes, tri: t } of Object.values(r)) {
      tri += t;
      expect(lunes.length).toBeGreaterThan(0);
      for (const [points, uv] of lunes) for (let i = 1; i < points.length; i++) for (let j = i + 1; j < points.length; j++)
        expect((points[j][0] - points[i][0]) * (uv[j][0] - uv[i][0])).toBeGreaterThanOrEqual(0);
    }
    expect(tri).toBeLessThanOrEqual(40);
  });
});
