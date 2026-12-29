// T776 : le 6, rue du Havre (`numeros/havre_006.py`) : le nom est à l'endroit, non étiré, net, dans sa baie, et les triangles restent sous le plafond de la
// boutique (docs/lieux/havre.md). Le fichier du numéro seul, sans paquet ; sauté sans python3, numpy ou Pillow.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const outils = path.resolve(import.meta.dirname, '../../tools/lieux');
const present = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.havre_006 as N
images, L, H = N.images(), 13.5, 3.85
F = MagicMock(); F.R.uv.return_value = (0, 1, 0, 1); F.q = lambda s, d, z: (s, d, z); F.n = (-1, 0); F.t = (1, 0)
F.etaler.return_value = 0
N.mandarine(F, 0.0, L, H)
murs = [c.args for c in F.mur.call_args_list]
tris = 2 * (len(murs) + F.pan.call_count + F.joue.call_count) + sum(len(c.args[1]) - 2 for c in F.E._verser.call_args_list)
print(json.dumps(dict(triangles=tris, absentes=[a[5] for a in murs if a[5] not in images], haut=max(a[3] for a in murs),
                      noms=[(*a[:4], images[a[5]][0].shape[1::-1], a[6:] == ()) for a in murs if a[5] == N.NOM])))`;

describe.skipIf(!present)('la devanture du 6, rue du Havre (T776)', () => {
  const r = present ? spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } }) : null;
  const lu = () => JSON.parse(r.stdout.slice(r.stdout.indexOf('{')));
  it('le nom est aux deux baies de côté, à l’endroit, sans étirement et à 79 texels par mètre au moins', () => {
    expect(r.stderr).toBe('');
    const { noms, absentes, haut } = lu();
    expect(absentes).toEqual([]); expect(noms.length).toBe(2); expect(haut).toBeLessThanOrEqual(3.85);
    for (const [a, b, z0, z1, [l, h], entiere] of noms) {
      expect(b).toBeGreaterThan(a); expect(entiere).toBe(true);
      expect(l / (b - a)).toBeGreaterThan(79); expect((l / (b - a)) / (h / (z1 - z0))).toBeCloseTo(1, 1);
    }
  });
  // hors intérieur (boîte, glace et pièces, repris tels quels) : 126 au dessin, sous les 193 de la devanture remplacée
  it('les triangles de la façade restent bas', () => { expect(lu().triangles).toBeLessThanOrEqual(130); });
});
