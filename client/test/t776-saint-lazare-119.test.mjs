// T776 : le 119, rue Saint-Lazare (`numeros/saint_lazare_119.py`) : le nom à l'endroit, non étiré, net, le M aussi sur les deux faces de sa potence,
// et la part de textures de la gare. Python ; sauté là où numpy et Pillow manquent.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const commun = path.resolve(import.meta.dirname, '../../tools/lieux/commun'), carte = path.resolve(import.meta.dirname, '../../tools/map');
// un front de pacotille : il note chaque face texturée [nom, largeur, hauteur, normale vers la rue, image retournée]
const CODE = `import json, math, sys
sys.path[:0] = sys.argv[1:3]
import numeros
N = numeros.charger('havre'); I = N.images(); P = N.facades['mcdonard']
import boutiques as BO
BO.BOUTIQUES['mcdonard'] = dict(metier='grill', pieces=None, rang0=0, fond=None, rang='T')
VUS = []
class R:
    def uv(s, nom, u0, u1, v0, v1): R.nom = nom; return u0, u1, v0, v1
class E:
    rasant, couverts = None, []
    def _verser(s, M, pts, n, lisse, uv):
        droite = (-n[1], n[0]); sens = (pts[1][0] - pts[0][0]) * droite[0] + (pts[1][1] - pts[0][1]) * droite[1]
        VUS.append([R.nom, math.dist(pts[0][:2], pts[1][:2]), pts[3][2] - pts[0][2], (sens > 0) == (uv[1][0] > uv[0][0])])
    def rel(s, *a): pass
class F:
    R, E, t, n, jour = R(), E(), (1, 0), (0, 1), (0, 1)
    def q(s, a, d, z): return (a, -d, z)
    def mur(s, a, b, z0, z1, d, nom, u=(0, 1), v=(0, 1)): VUS.append([nom, b - a, z1 - z0, u[1] > u[0] and b > a])
    def __getattr__(s, q): return lambda *a, **k: 0
P(F(), 0.0, 9.0, 4.6)
print(json.dumps([VUS, {k: [v[0].shape[1], v[0].shape[0]] for k, v in I.items() if k.startswith('119-')}]))`;
const r = spawnSync('python3', ['-c', CODE, commun, carte], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const [vus, images] = r.status === 0 ? JSON.parse(r.stdout) : [[], {}];
const lettres = vus.filter(v => ['119-mot', '119-store-mot', '119-m'].includes(v[0]));

describe.skipIf(spawnSync('python3', ['-c', 'import numpy, PIL']).status !== 0)('119, rue Saint-Lazare', () => {
  it('le fichier se dessine', () => expect(r.stderr).toBe(''));

  it('les deux noms, le M du bandeau et les deux faces de la potence se lisent à l\'endroit, non étirés et nets', () => {
    expect(lettres.map(v => v[0]).sort()).toEqual(['119-m', '119-m', '119-m', '119-mot', '119-store-mot']);
    for (const [nom, l, h, droit] of lettres) {
      const [w, t] = images[nom];
      expect(droit, nom).toBe(true);
      expect(l / h / (w / t), nom).toBeGreaterThan(0.93);
      expect(l / h / (w / t), nom).toBeLessThan(1.07);
      expect(w / l, nom).toBeGreaterThan(60);
    }
  });

  it('la part de textures tient (27 000 texels)', () => {
    expect(Object.values(images).reduce((s, [w, h]) => s + w * h, 0)).toBeLessThanOrEqual(27000);
  });
});
