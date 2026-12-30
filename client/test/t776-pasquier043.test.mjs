// T776 : le 43, rue Pasquier (`numeros/pasquier_043.py`), un seul dessin pour `havre` (15,2 m) et `pepiniere` (4 m, la tranche 8,2 à 12,2 m du même mur) :
// le nom est à l'endroit, entier, non étiré, net, au même endroit du mur dans les deux lieux, sous l'entablement et au-dessus de la marquise.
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
import numeros.pasquier_043 as N
images, H, r = N.images(), 3.58, {}
for lieu, s0, s1 in (('havre', 0.36, 15.56), ('pepiniere', 8.56, 12.56)):
    F = MagicMock(); F.R.uv.return_value = (0, 1, 0, 1); F.q = lambda s, d, z: (s, d, z); F.jour = (1, 0); F.etaler.return_value = 0
    N.starbrick(F, s0, s1, H)
    murs = [c.args for c in F.mur.call_args_list]
    nom = [(a[0] - s0 + (0 if lieu == 'havre' else 8.2), a[1] - a[0], a[2], a[3], a[6:] == ()) for a in murs if a[5] == 'pasquier043-nom']
    r[lieu] = dict(nom=nom, haut=max(a[3] for a in murs), dehors=[a for a in murs if a[0] < s0 - 0.01 or a[1] > s1 + 0.01],
                   absentes=[a[5] for a in murs if a[5] not in images], triangles=2 * len(murs) + sum(len(c.args[1]) - 2 for c in F.E._verser.call_args_list))
r['texels'] = images['pasquier043-nom'][0].shape[1::-1]
print(json.dumps(r))`;

describe.skipIf(!present)('la devanture du 43, rue Pasquier (T776)', () => {
  const r = present ? spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } }) : null;
  const lu = () => JSON.parse(r.stdout.slice(r.stdout.indexOf('{')));
  it('le nom est entier, non étiré, net, et au même endroit du mur dans les deux lieux', () => {
    expect(r.stderr).toBe('');
    const { havre, pepiniere, texels: [l, h] } = lu();
    for (const q of [havre, pepiniere]) {
      expect(q.absentes).toEqual([]); expect(q.dehors).toEqual([]); expect(q.haut).toBeLessThanOrEqual(3.58); expect(q.nom.length).toBe(1);
      const [, large, z0, z1, entier] = q.nom[0];
      expect(large).toBeGreaterThan(0); expect(entier).toBe(true); expect(z0).toBeGreaterThan(2.84);
      expect(l / large).toBeGreaterThan(55); expect((l / large) / (h / (z1 - z0))).toBeCloseTo(1, 1);
    }
    expect(havre.nom[0][0]).toBeCloseTo(pepiniere.nom[0][0], 2);
  });
  // hors intérieur (boîte, glace et pièces, repris tels quels) : bien sous les 283 de la devanture remplacée
  it('les triangles de la façade restent bas', () => { const { havre, pepiniere } = lu(); expect(havre.triangles).toBeLessThanOrEqual(80); expect(pepiniere.triangles).toBeLessThanOrEqual(60); });
});
