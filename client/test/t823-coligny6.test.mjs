// T823 : le 6, rue de l'Amiral-de-Coligny (`numeros/coligny_006.py`). Chaque nom tient dans sa boutique, à l'endroit, non étiré et net, et les glaces restent dégagées.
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
import devantures_outils as DO
import numeros.coligny_006 as N
aplats = []
N.aplat = lambda F, a, b, z0, z1, d, nom: d >= 0 and aplats.append((a, b, z0, z1))     # derrière la glace : le fond
images, r = N.images(), {}
for cle, l, nom in (('v_cafpy', 4.6, 'cafpy'), ('v_paristourisme', 4.6, 'paris'), ('v_fumoir', 14.0, 'fumoir')):
    F = MagicMock(); F.R.uv.return_value = (0, 1, 0, 1); aplats.clear()
    N.FACADES[cle](F, 10.0, 10.0 + l, 4.16)
    r[cle] = dict(s=(10.0, 10.0 + l), noms=[(*c.args[:4], [n * (c.args[k][1] - c.args[k][0] if len(c.args) > k else 1) for n, k in zip(images[c.args[5]][0].shape[1::-1], (6, 7))]) for c in F.mur.call_args_list if c.args[5] == 'coligny006-' + nom],
                  glaces=[c.args[:4] for c in F.verre.call_args_list], bois=list(aplats), loin=cle in N.LOIN)
print(json.dumps(r))`;
const lancer = () => {
  const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  expect(r.stderr).toBe('');
  return JSON.parse(r.stdout);
};

describe.skipIf(!present)('les trois devantures du 6, rue de l’Amiral-de-Coligny (T823)', () => {
  it('chaque boutique porte son nom, dans sa largeur, à l’endroit, sans étirement et à 80 texels par mètre au moins', () => {
    for (const [cle, { s, noms, loin }] of Object.entries(lancer())) {
      expect(loin).toBe(true);
      expect(noms.length).toBe(cle === 'v_paristourisme' ? 2 : 1);
      for (const [a, b, z0, z1, [l, h]] of noms) {
        expect(a).toBeGreaterThan(s[0]); expect(b).toBeLessThan(s[1]); expect(b).toBeGreaterThan(a); expect(z0).toBeGreaterThanOrEqual(2.6);
        expect(l / (b - a)).toBeGreaterThan(80); expect((l / (b - a)) / (h / (z1 - z0))).toBeCloseTo(1, 1);
      }
    }
  });
  it('aucun aplat ne bouche le milieu d’une glace', () => {
    for (const { glaces, bois } of Object.values(lancer())) {
      expect(glaces.length).toBeGreaterThan(1);
      for (const [a, b, z0, z1] of glaces) {
        const x = (a + b) / 2, z = (z0 + z1) / 2;
        expect(bois.filter(([c, d, e, f]) => c < x && x < d && e < z && z < f)).toEqual([]);
      }
    }
  });
});
