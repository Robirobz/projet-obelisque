// T751 : le 41, rue Godot-de-Mauroy (`numeros/godot_041.py`). Les deux noms tiennent dans leur boutique, non étirés et nets, et les baies restent dégagées.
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
import numeros.godot_041 as N
aplats = []
N.aplat = lambda F, a, b, z0, z1, d, nom: aplats.append((cle, a, b, z0, z1))
N.BO = MagicMock()                       # la pièce (fond, objets) vient du lieu : ici seul le bois compte
N.BO.garnir.return_value = (0, 0, 0, ())
images, r = N.images(), {}
for cle, (_, s0, l, dessin, *_) in N.LIGNES.items():
    F = MagicMock(); F.etaler.return_value = 0; F.R.uv.return_value = (0, 1, 0, 1)
    N.FACADES[dessin](F, s0, s0 + l, 3.6)
    r[cle] = dict(s=(s0, s0 + l), noms=[(*c.args[:4], c.args[5], images[c.args[5]][0].shape[1::-1]) for c in F.mur.call_args_list if c.args[5] in ('godot041-planche', 'godot041-majouja')],
                  glaces=[c.args[:4] for c in F.verre.call_args_list], bois=[p[1:] for p in aplats if p[0] == cle])
print(json.dumps(r))`;
const lancer = () => {
  const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  expect(r.stderr).toBe('');
  return JSON.parse(r.stdout);
};

describe.skipIf(!present)('les deux devantures du 41, rue Godot-de-Mauroy (T751)', () => {
  it('chaque boutique porte son nom, dans sa largeur, à l’endroit, sans étirement et à 80 texels par mètre au moins', () => {
    const r = lancer();
    expect(Object.keys(r)).toEqual(['barque', 'pinson']);
    for (const { s, noms } of Object.values(r)) {
      expect(noms.length).toBe(1);
      const [a, b, z0, z1, , [l, h]] = noms[0];
      expect(a).toBeGreaterThan(s[0]); expect(b).toBeLessThan(s[1]); expect(b).toBeGreaterThan(a); expect(z0).toBeGreaterThan(2.6);
      expect(l / (b - a)).toBeGreaterThan(80); expect((l / (b - a)) / (h / (z1 - z0))).toBeCloseTo(1, 1);
    }
  });
  it('aucun bois ne bouche le milieu d’une glace', () => {
    for (const { glaces, bois } of Object.values(lancer())) {
      expect(glaces.length).toBeGreaterThan(1);
      for (const [a, b, z0, z1] of glaces) {
        const x = (a + b) / 2, z = (z0 + z1) / 2;
        expect(bois.filter(([c, d, e, f]) => c < x && x < d && e < z && z < f)).toEqual([]);
      }
    }
  });
});
