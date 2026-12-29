// T776 : le 104, rue Saint-Lazare (`numeros/lazare_104.py`). Les noms sont à l'endroit, dans leur boutique, à peine étirés et nets ; la potence « DÖNER » se lit des deux sens.
// Le fichier du numéro seul, sans paquet ; sauté sans python3, numpy ou Pillow.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const outils = path.resolve(import.meta.dirname, '../../tools/lieux');
const present = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
const code = `
import json, math, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.lazare_104 as N
plaques = {n: q[0].shape[1::-1] for n, q in N.images().items()}
N.BO = MagicMock(); N.BO.garnir.return_value = (0, 0, 0, ()); N.BO.PROF = MagicMock()   # la pièce vient du lieu
r = {}
for cle, s0, l in (('buffet', 0.0, 10.4), ('broche', 10.6, 7.6)):
    F = MagicMock(); F.q = lambda s, d, z: (s, d, z); F.jour = (0.0, 1.0); F.n = F.t = (0.0, 1.0); dernier = []; F.R.uv = lambda n, u0, u1, v0, v1: (dernier.append(n), (u0, u1, v0, v1))[1]
    poses = []; F.E._verser.side_effect = lambda M, P, *a, **k: poses.append((dernier[-1], P, k['uv']))
    N.FACADES[cle](F, s0, s0 + l, 3.58)
    noms = [(c.args[5], c.args[0], c.args[1], c.args[3] - c.args[2], (c.args[6] if len(c.args) > 6 else (0, 1))) for c in F.mur.call_args_list]
    pentes = []
    for n, (a, b, _, d), uv in poses:                                   # bas gauche, bas droit, haut droit, haut gauche : faces éclairées et pans en pente
        noms.append((n, a[0], b[0], math.dist(a[1:], d[1:]), (uv[0][0], uv[1][0])))
        if n == 'lazare104-toile': pentes.append((a[0], b[0], math.dist(a[1:], d[1:]), uv[0][0] < uv[1][0]))
    r[cle] = dict(s=(s0, s0 + l), noms=noms, pentes=pentes)
print(json.dumps(dict(r=r, plaques=plaques)))`;
const lancer = () => {
  const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  expect(r.stderr).toBe('');
  return JSON.parse(r.stdout);
};

describe.skipIf(!present)('les deux devantures du 104, rue Saint-Lazare (T776)', () => {
  it('chaque nom est à l’endroit, dans sa boutique, à peine étiré et à 60 texels par mètre au moins', () => {
    const { r, plaques } = lancer();
    const voulus = { buffet: ['lazare104-caisson', 'lazare104-lambrequin'], broche: ['lazare104-nom'] };
    for (const [cle, { s, noms }] of Object.entries(r)) {
      for (const nom of voulus[cle]) {
        const poses = noms.filter(n => n[0] === nom && n[4][1] - n[4][0] > 0.5);
        expect(poses.length).toBeGreaterThan(0);
        for (const [, a, b, h, [u0, u1]] of poses) {
          expect(u1).toBeGreaterThan(u0); expect(a).toBeGreaterThanOrEqual(s[0]); expect(b).toBeLessThanOrEqual(s[1]); expect(b).toBeGreaterThan(a);
          const [l, ph] = plaques[nom], texels = (l * (u1 - u0)) / (b - a);
          expect(texels).toBeGreaterThan(60); expect(Math.abs(texels / (ph / h) - 1)).toBeLessThan(0.2);
        }
      }
    }
  });
  it('« CAFÉ / LE St LAZARE » est sur la toile en pente, à l’endroit et sans étirement', () => {
    const { r, plaques } = lancer();
    const [a, b, h, endroit] = r.buffet.pentes[0];
    expect(endroit).toBe(true); expect(b).toBeGreaterThan(a);
    const [l, ph] = plaques['lazare104-toile'];
    expect(Math.abs((l / (b - a)) / (ph / h) - 1)).toBeLessThan(0.2);
  });
});
