// T776 : le 9, rue du Havre (`numeros/havre_009.py`). La plaque du nom : à l'endroit, lisible, ni étirée ni floue, et posée deux fois sur le bandeau ;
// pas de boutique ajoutée (Proman n'est pas dessiné : voir l'en-tête du fichier).
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const racine = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../..');
const PY = `
import json, sys
sys.path[:0] = ['tools/lieux', 'tools/lieux/commun', 'tools/map', 'tools/lieux/commun/numeros']
import numpy as np, boutiques as BO, havre_009 as N
poses = []
class F:
    E = R = None
    def __getattr__(self, n):
        def f(*a, **k):
            if n == 'mur': poses.append([a[4], a[5], a[0], a[1], a[2], a[3]])
            return 0
        return f
N.FACADES['carolombe'](F(), 0.0, 13.7, 4.0)
im = np.asarray(N.images()['hav009-nom'][0], float); d = np.abs(im - im[1, 1]).sum(axis=2) > 120; ys, xs = np.nonzero(d)
print(json.dumps(dict(t=[im.shape[1], im.shape[0]], l=[N.LN, N.HN], encre=[int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max()), float(d.mean())],
    noms=[q[2:] for q in poses if q[1] == 'hav009-nom'], facades=sorted(N.FACADES), loin=sorted(N.LOIN), lignes=sorted(getattr(N, 'LIGNES', {})))))
`;
const R = JSON.parse(execFileSync('python3', ['-c', PY], { cwd: racine, encoding: 'utf8' }));
const [w, h] = R.t, [x0, x1, y0, y1, part] = R.encre;

describe('T776 : 9 rue du Havre', () => {
  it('le nom tient dans sa plaque, large, contrasté, sans étirement', () => {
    expect(x0).toBeGreaterThan(0); expect(x1).toBeLessThan(w - 1); expect(y0).toBeGreaterThan(0); expect(y1).toBeLessThan(h - 1);
    expect(part).toBeGreaterThan(0.1); expect((x1 - x0) / w).toBeGreaterThan(0.8);
    expect(Math.abs((w / R.l[0]) / (h / R.l[1]) - 1)).toBeLessThan(0.05); expect(w / R.l[0]).toBeGreaterThan(70);
  });
  it('le nom est posé deux fois sur le bandeau, à sa taille, sans se recouvrir', () => {
    expect(R.noms.length).toBe(2);
    for (const [a, b, z0, z1] of R.noms) { expect(b - a).toBeCloseTo(R.l[0], 3); expect(z1 - z0).toBeCloseTo(R.l[1], 3); expect(a).toBeGreaterThan(0); expect(b).toBeLessThan(13.7); }
    expect(R.noms[1][0]).toBeGreaterThan(R.noms[0][1]);
  });
  it('la seule boutique dessinée est celle de la fiche', () => { expect(R.facades).toEqual(['carolombe']); expect(R.loin).toEqual(R.facades); expect(R.lignes).toEqual([]); });
});
