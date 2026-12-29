// T874 : le 6, boulevard des Capucines (`numeros/capucines_006.py`). Les noms tiennent dans leur boutique, à l'endroit, non étirés et nets ; la boutique derrière les
// glaces du vêtement reste celle de la devanture ordinaire. Le fichier du numéro seul, sans paquet ; sauté sans python3, numpy ou Pillow.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const outils = path.resolve(import.meta.dirname, '../../tools/lieux');
const present = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.capucines_006 as N
N.BO = MagicMock()
N.BO.garnir.return_value = ('f', 's', 'm', ['p'])
N.BO.BOUTIQUES = {k: dict(bas=0.16, porte=0.5, rang='T', rang0=0) for k in N.FACADES}
N.BO.PROF = {'T': 0.6}
im = N.images(); r = {}
for cle, H, s in ((N.NOCI, 3.98, (10.0, 23.6)), (N.MANG, 3.73, (40.0, 52.6))):
    F = MagicMock(); F.etaler.return_value = 0; N.FACADES[cle](F, *s, H)
    r[cle] = dict(s=s, H=H, murs=[[*c.args[:4], c.args[5], list(c.args[6:]), list(im[c.args[5]][0].shape[1::-1])] for c in F.mur.call_args_list],
                  porte=F.porte.call_args.args[:2], pieces=F.etaler.call_count, verres=F.verre.call_count, loin=len(N.LOIN[cle]))
print(json.dumps(r))`;
const lancer = () => {
  const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  expect(r.stderr).toBe('');
  return JSON.parse(r.stdout);
};

describe.skipIf(!present)('le 6, boulevard des Capucines (T874)', () => {
  it('chaque nom est entier sur sa boutique, à l’endroit, sans étirement, net', () => {
    const r = lancer();
    for (const [cle, plaque, fois] of [['cap6-parfumerie', 'cap006-nocibay', 2], ['cap6-parfumerie', 'cap006-institut', 1], ['cap6-vetements', 'cap006-mangue', 1]]) {
      const { s, murs } = r[cle], M = murs.filter(m => m[4] === plaque);
      expect(M.length).toBe(fois);
      M.forEach(([a, b, z0, z1, , uv, [l, h]], i) => {
        expect(a).toBeGreaterThan(s[0]); expect(b).toBeLessThan(s[1]); expect(b).toBeGreaterThan(a);
        if (i) expect(a).toBeGreaterThan(M[i - 1][1]);
        expect(uv).toEqual([]);                                   // toute la plaque, de gauche à droite
        expect((l / (b - a)) / (h / (z1 - z0))).toBeCloseTo(1, 1);
        expect(l / (b - a)).toBeGreaterThanOrEqual(39);
      });
    }
  });
  it('les deux portes : à droite chez le parfumeur, au milieu chez le vêtement, qui garde sa boutique derrière ses glaces', () => {
    const r = lancer(), n = r['cap6-parfumerie'], m = r['cap6-vetements'];
    expect((n.porte[0] + n.porte[1]) / 2).toBeGreaterThan((n.s[0] + n.s[1]) / 2);
    expect((m.porte[0] + m.porte[1]) / 2).toBeCloseTo((m.s[0] + m.s[1]) / 2, 1);
    expect([m.verres, m.pieces, n.verres]).toEqual([2, 2, 0]);
  });
});
