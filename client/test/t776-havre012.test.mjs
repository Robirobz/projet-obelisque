// T776 : le 12, rue du Havre (`numeros/havre_012.py`) : le caisson est à l'endroit, non étiré, net, au-dessus de la vitre ; les beignets restent dans la
// vitrine et les triangles restent bas. Le fichier du numéro seul, sans paquet ; sauté sans python3, numpy ou Pillow.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const outils = path.resolve(import.meta.dirname, '../../tools/lieux');
const present = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.havre_012 as N
images, L, H = N.images(), 10.2, 3.85
F = MagicMock(); F.R.uv.return_value = (0, 1, 0, 1); F.q = lambda s, d, z: (s, d, z); F.n = (-1, 0); F.t = (1, 0); F.jour = (-1, 0)
F.etaler.return_value = 0
N.croquignole(F, 0.0, L, H)
murs = [c.args for c in F.mur.call_args_list]
colles = [c.args[1] for c in F.E._verser.call_args_list]
tris = 2 * (len(murs) + F.pan.call_count + F.E.rel.call_count) + 6 + sum(len(p) - 2 for p in colles)
print(json.dumps(dict(triangles=tris, absentes=[a[5] for a in murs if a[5] not in images], haut=max(a[3] for a in murs),
                      s=[min(p[0] for q in colles for p in q), max(p[0] for q in colles for p in q)],
                      nom=[(*a[:4], images[a[5]][0].shape[1::-1], a[6:]) for a in murs if a[5] == N.NOM])))`;

describe.skipIf(!present)('la devanture du 12, rue du Havre (T776)', () => {
  const r = present ? spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } }) : null;
  const lu = () => JSON.parse(r.stdout.slice(r.stdout.indexOf('{')));
  it('le nom est une fois au-dessus de la vitre, à l’endroit, sans étirement et à 79 texels par mètre au moins', () => {
    expect(r.stderr).toBe('');
    const { nom, absentes, haut, s } = lu();
    expect(absentes).toEqual([]); expect(nom.length).toBe(1); expect(haut).toBeLessThanOrEqual(3.85);
    const [a, b, z0, z1, [l, h], [u, v]] = nom[0];
    expect(b).toBeGreaterThan(a); expect(u).toEqual([0, 1]); expect(z0).toBeGreaterThan(2.7);
    expect(l / (b - a)).toBeGreaterThan(79); expect((l / (b - a)) / (h * (v[1] - v[0]) / (z1 - z0))).toBeCloseTo(1, 1); expect(z1 - z0).toBeLessThan(0.75);
    expect(s[0]).toBeGreaterThanOrEqual(4.3); expect(s[1]).toBeLessThanOrEqual(8.9);
  });
  // hors intérieur (boîte, glace et pièces, repris tels quels) ; la devanture remplacée en coûtait 274 avec lui
  it('les triangles de la façade restent bas', () => { expect(lu().triangles).toBeLessThanOrEqual(130); });
});
