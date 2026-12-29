// T776 : la brasserie du 113-115, rue Saint-Lazare (`numeros/saint_lazare_113.py`) : le nom à l'endroit, non étiré, net, lisible des deux sens sur ses caissons,
// et la part de textures de la première vague de la gare. Python ; sauté là où numpy et Pillow manquent.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const commun = path.resolve(import.meta.dirname, '../../tools/lieux/commun'), carte = path.resolve(import.meta.dirname, '../../tools/map');
// un front de pacotille : il note chaque face texturée [nom, largeur, hauteur, normale vers la rue, bord gauche, image retournée]
const CODE = `import json, math, sys
sys.path[:0] = sys.argv[1:3]
import numeros
N = numeros.charger('havre'); I = N.images(); P = N.facades['morillard']
VUS = []
class R:
    def uv(s, nom, u0, u1, v0, v1): R.nom = nom; return u0, u1, v0, v1
class E:
    rasant = None
    def _verser(s, M, pts, n, lisse, uv):
        if len(pts) == 4: VUS.append([R.nom, math.dist(pts[0][:2], pts[1][:2]), pts[3][2] - pts[0][2], n[1], pts[0][0], uv[1][0] <= uv[0][0]])
class F:
    R, E, t, n = R(), E(), (1, 0), (0, 1)
    def q(s, a, d, z): return (a, d, z)
    def mur(s, a, b, z0, z1, d, nom, u=(0, 1), v=(0, 1)): VUS.append([nom, b - a, z1 - z0, 1, a, u[1] <= u[0]])
    def __getattr__(s, q): return lambda *a, **k: 0
P(F(), 0.0, 11.4, 4.6)
print(json.dumps([VUS, {k: [v[0].shape[1], v[0].shape[0]] for k, v in I.items() if k.startswith('113-')}]))`;
const r = spawnSync('python3', ['-c', CODE, commun, carte], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const [vus, images] = r.status === 0 ? JSON.parse(r.stdout) : [[], {}];
const lettres = vus.filter(v => v[0].startsWith('113-c') && v[0] !== '113-carte');

describe.skipIf(spawnSync('python3', ['-c', 'import numpy, PIL']).status !== 0)('113-115, rue Saint-Lazare', () => {
  it('le fichier se dessine', () => expect(r.stderr).toBe(''));

  it('neuf caissons épellent le nom sur leurs deux pans, vus de la rue, jamais en miroir', () => {
    const rangs = [...lettres].sort((a, b) => a[4] - b[4]);
    expect(rangs.map(v => v[0].at(-1)).join('')).toBe([...'MORILLARD'].map(c => c + c).join(''));
    expect(lettres.every(v => v[3] > 0 && !v[5])).toBe(true);
  });

  it('les lettres et les mots ne sont pas étirés et restent nets', () => {
    const noms = vus.filter(v => /^113-(c.$|mot|salon)/.test(v[0]));
    expect(noms.length).toBe(21);
    for (const [nom, l, h] of noms) {
      const [w, t] = images[nom];
      expect(l / h / (w / t), nom).toBeGreaterThan(0.93);
      expect(l / h / (w / t), nom).toBeLessThan(1.07);
      expect(w / l, nom).toBeGreaterThan(65);
    }
  });

  it('la part de textures tient (27 000 texels)', () => {
    expect(Object.values(images).reduce((s, [w, h]) => s + w * h, 0)).toBeLessThanOrEqual(27000);
  });
});
