// T776 : le 13, rue et place du Havre (`numeros/havre_013.py`), boutique d'angle à deux faces. La plaque du nom : à l'endroit, lisible, ni étirée ni floue, d’une
// seule couleur ; une sur chaque face, à sa taille ; l'affiche et l'écran sur la seule face de la rue.
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const racine = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../..');
const PY = `
import json, sys
sys.path[:0] = ['tools/lieux', 'tools/lieux/commun', 'tools/map', 'tools/lieux/commun/numeros']
import numpy as np, havre_013 as N
def poser(l):
    poses = []
    class F:
        E = R = None
        def __getattr__(self, n):
            def f(*a, **k):
                if n == 'mur': poses.append([a[5], a[0], a[1], a[2], a[3]])
                if n == 'carte': poses.append([a[0]])
                return 0
            return f
    N.FACADES['morganelle'](F(), 0.0, l, 3.55)
    return poses
im = np.asarray(N.images()['hav013-nom'][0], float); d = np.abs(im - im[1, 1]).sum(axis=2) > 120; ys, xs = np.nonzero(d)
rouge = int((d & (im[:, :, 0] - im[:, :, 2] > 60)).sum())
print(json.dumps(dict(t=[im.shape[1], im.shape[0]], l=[N.LN, N.HN], encre=[int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max()), float(d.mean())],
    rouge=rouge, rue=poser(7.3), place=poser(7.2), facades=sorted(N.FACADES), loin=sorted(N.LOIN), lignes=sorted(getattr(N, 'LIGNES', {})))))
`;
const R = JSON.parse(execFileSync('python3', ['-c', PY], { cwd: racine, encoding: 'utf8' }));
const [w, h] = R.t, [x0, x1, y0, y1, part] = R.encre;
const de = (poses, nom) => poses.filter(q => q[0] === nom).map(q => q.slice(1));

describe('T776 : 13 rue et place du Havre', () => {
  it('le nom tient dans sa plaque, large, contrasté, sans étirement', () => {
    expect(x0).toBeGreaterThan(0); expect(x1).toBeLessThan(w - 1); expect(y0).toBeGreaterThan(0); expect(y1).toBeLessThan(h - 1);
    expect(part).toBeGreaterThan(0.05); expect((x1 - x0) / w).toBeGreaterThan(0.85);
    expect(Math.abs((w / R.l[0]) / (h / R.l[1]) - 1)).toBeLessThan(0.05); expect(w / R.l[0]).toBeGreaterThan(70);
  });
  it('aucune lettre d’une autre couleur : ni logo ni quasi-copie', () => { expect(R.rouge).toBe(0); });
  it('une plaque par face, à sa taille, dans le front', () => {
    for (const [poses, l] of [[R.rue, 7.3], [R.place, 7.2]]) {
      const noms = de(poses, 'hav013-nom'); expect(noms.length).toBe(1);
      const [a, b, z0, z1] = noms[0]; expect(b - a).toBeCloseTo(R.l[0], 3); expect(z1 - z0).toBeCloseTo(R.l[1], 3); expect(a).toBeGreaterThan(0); expect(b).toBeLessThan(l);
    }
  });
  it('l’affiche et l’écran : rue du Havre seulement', () => {
    for (const nom of ['hav013-affiche', 'hav013-ecran']) { expect(de(R.rue, nom).length).toBe(1); expect(de(R.place, nom).length).toBe(0); }
  });
  it('pas de mannequin de série derrière les glaces', () => { for (const poses of [R.rue, R.place]) expect(poses.every(q => q[0].startsWith('hav013-'))).toBe(true); });
  it('la seule boutique dessinée est celle de la fiche', () => { expect(R.facades).toEqual(['morganelle']); expect(R.loin).toEqual(R.facades); expect(R.lignes).toEqual([]); });
});
