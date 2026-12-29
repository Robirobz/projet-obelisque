// T776 : le 100, rue Saint-Lazare (`numeros/saint_lazare_100.py`). « BANQUE » est à l'endroit, dans la devanture, à peine étiré et net ;
// la potence se lit des deux sens. Le fichier du numéro seul, sans paquet ; sauté sans python3, numpy ou Pillow.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const outils = path.resolve(import.meta.dirname, '../../tools/lieux');
const present = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.saint_lazare_100 as N
import boutiques as BO
plaques = {n: q[0].shape[1::-1] for n, q in N.images().items()}
BO.garnir = MagicMock(return_value=(0, 0, 0, ())); BO.PROF = MagicMock(); BO.BOUTIQUES = MagicMock()   # la pièce vient du lieu
F = MagicMock(); F.q = lambda s, d, z: (s, d, z); F.t = F.n = F.jour = (1.0, 0.0); dernier = []; F.R.uv = lambda n, u0, u1, v0, v1: (dernier.append(n), (u0, u1, v0, v1))[1]
faces = []; F.E._verser.side_effect = lambda M, P, n, *a, **k: faces.append((dernier[-1], P, n, k['uv']))
N.FACADES['banque2'](F, 3.0, 15.0, 3.58)
murs = [(c.args[5], c.args[0], c.args[1], c.args[3] - c.args[2]) for c in F.mur.call_args_list]
print(json.dumps(dict(murs=murs, faces=faces, plaques=plaques)))`;
const lancer = () => {
  const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  expect(r.stderr).toBe('');
  return JSON.parse(r.stdout);
};

describe.skipIf(!present)('la devanture du 100, rue Saint-Lazare (T776)', () => {
  it('« BANQUE » est à l’endroit, dans la devanture, à peine étiré et à 60 texels par mètre au moins', () => {
    const { murs, plaques } = lancer();
    const poses = murs.filter(m => m[0] === 'stl100-nom');
    expect(poses.length).toBe(1);
    const [, a, b, h] = poses[0], [l, ph] = plaques['stl100-nom'];
    expect(a).toBeGreaterThanOrEqual(3); expect(b).toBeLessThanOrEqual(15); expect(b).toBeGreaterThan(a);
    expect(l / (b - a)).toBeGreaterThan(60); expect(Math.abs(l / (b - a) / (ph / h) - 1)).toBeLessThan(0.1);
  });
  it('la potence porte le signe à l’endroit sur ses deux faces', () => {
    const { faces } = lancer();
    // les faces de la potence : à `s` constant (le carré à plat devant la grille court le long de la façade)
    const signes = faces.filter(f => f[0] === 'stl100-signe' && f[1][0][0] === f[1][1][0]).sort((p, q) => p[1][0][0] - q[1][0][0]);
    expect(signes.length).toBe(2);
    signes.forEach(([, P, , uv], i) => {
      // vue de son côté (`-s` puis `+s`), la droite du lecteur va vers la rue puis vers le mur ; les u y croissent
      expect(Math.sign(P[1][1] - P[0][1])).toBe(i === 0 ? 1 : -1);
      expect(uv[1][0]).toBeGreaterThan(uv[0][0]);
    });
  });
});
