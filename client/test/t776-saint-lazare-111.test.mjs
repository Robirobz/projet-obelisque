// T776 : le 111, rue Saint-Lazare (`numeros/saint_lazare_111.py`, brasserie Garnier) : ses trois inscriptions à l'endroit, non étirées, nettes,
// et la part de textures (0,05 Mio au plus : marge du lieu). Python ; sauté là où numpy et Pillow manquent.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const commun = path.resolve(import.meta.dirname, '../../tools/lieux/commun'), carte = path.resolve(import.meta.dirname, '../../tools/map');
// un front de pacotille : il note chaque face texturée [nom, largeur, hauteur, normale vers la rue, image retournée]
const CODE = `import json, math, sys
sys.path[:0] = sys.argv[1:3]
import numeros
N = numeros.charger('havre'); I = N.images(); P = N.facades['garnier']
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
P(F(), 0.0, 11.0, 4.6)
print(json.dumps([VUS, {k: [v[0].shape[1], v[0].shape[0]] for k, v in I.items() if k.startswith('111-')}]))`;
const r = spawnSync('python3', ['-c', CODE, commun, carte], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const [vus, images] = r.status === 0 ? JSON.parse(r.stdout) : [[], {}];
const noms = ['111-nom', '111-service', '111-cartouche'];
// le nom du bandeau est posé en trois morceaux (le bord étiré de part et d'autre) : on juge le plus large de chaque image
const lettres = noms.map(n => vus.filter(v => v[0] === n).sort((a, b) => b[1] - a[1])[0]).filter(Boolean);

describe.skipIf(spawnSync('python3', ['-c', 'import numpy, PIL']).status !== 0)('111, rue Saint-Lazare', () => {
  it('le fichier se dessine', () => expect(r.stderr).toBe(''));

  it('le nom, le lambrequin et le cartouche se lisent à l\'endroit, non étirés et nets', () => {
    expect(lettres.map(v => v[0]).sort()).toEqual([...noms].sort());
    for (const [nom, l, h, droit] of lettres) {
      const [w, t] = images[nom];
      expect(droit, nom).toBe(true);
      expect(l / h / (w / t), nom).toBeGreaterThan(0.93);
      expect(l / h / (w / t), nom).toBeLessThan(1.07);
      expect(w / l, nom).toBeGreaterThan(29);
    }
  });

  it('la part de textures tient (9 800 texels, 0,05 Mio avec les mipmaps)', () => {
    expect(Object.values(images).reduce((s, [w, h]) => s + w * h, 0)).toBeLessThanOrEqual(9800);
  });
});
