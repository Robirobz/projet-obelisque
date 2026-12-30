// T776 : le 117, rue Saint-Lazare (`numeros/saint_lazare_117.py`) : les deux noms à l'endroit, non étirés, nets, lisibles des deux côtés du caisson,
// et la part de textures. Python ; sauté là où numpy et Pillow manquent.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const commun = path.resolve(import.meta.dirname, '../../tools/lieux/commun'), carte = path.resolve(import.meta.dirname, '../../tools/map');
// un front de pacotille : il note chaque face texturée [nom, largeur, hauteur, sens (vers la rue 1, sinon le côté du flanc), image retournée]
const CODE = `import json, math, sys
sys.path[:0] = sys.argv[1:3]
import numeros
N = numeros.charger('havre'); I = N.images(); VUS = {}
class R:
    def uv(s, nom, u0, u1, v0, v1): R.nom = nom; return u0, u1, v0, v1
class E:
    rasant = None; couverts = []
    def rel(s, *a, **k): pass
    def _verser(s, M, pts, n, lisse, uv):
        x, y = pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]                   # du bord gauche au bord droit de l'image
        droite = (-n[1], n[0])                                                # la droite de qui regarde la face
        VUS[max(VUS)].append([R.nom, math.hypot(x, y), pts[2][2] - pts[1][2], n[0], (x * droite[0] + y * droite[1] < 0) != (uv[1][0] < uv[0][0])])
class F:
    R, E, t, n, jour = R(), E(), (1, 0), (0, -1), (0, -1)
    def q(s, a, d, z): return (a, -d, z)
    def mur(s, a, b, z0, z1, d, nom, u=(0, 1), v=(0, 1)): VUS[max(VUS)].append([nom, b - a, z1 - z0, 0, u[1] <= u[0] or b <= a])
    def __getattr__(s, q): return lambda *a, **k: 0
import boutiques as BO
BO.garnir = lambda q: (0, 0, 0, 0); BO.BOUTIQUES.setdefault('beykoz', {'rang': 'T'})
for i, (clef, l) in enumerate((('crousti', 8.0), ('beykoz', 5.2))): VUS[i] = []; N.facades[clef](F(), 0.0, l, 4.3)
print(json.dumps([VUS, {k: [v[0].shape[1], v[0].shape[0]] for k, v in I.items() if k.startswith('117-')}]))`;
const r = spawnSync('python3', ['-c', CODE, commun, carte], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const [vus, images] = r.status === 0 ? JSON.parse(r.stdout) : [{}, {}];
const faces = nom => Object.values(vus).flat().filter(v => v[0] === nom);

describe.skipIf(spawnSync('python3', ['-c', 'import numpy, PIL']).status !== 0)('117, rue Saint-Lazare', () => {
  it('le fichier se dessine', () => expect(r.stderr).toBe(''));

  it('chaque nom est là, jamais en miroir', () => {
    expect(faces('117-kfd').length).toBe(3);                      // le bandeau et les deux caissons du premier
    expect(faces('117-kfd-store').length).toBe(2); // deux des trois stores
    expect(faces('117-beykoz').map(v => v[3]).sort()).toEqual([-1, 0, 1]); // la face et les deux flancs
    expect(Object.values(vus).flat().filter(v => v[4]).map(v => v[0]).filter(n => /kfd|beykoz|doner/.test(n))).toEqual([]);
  });

  it('les noms ne sont pas étirés et restent nets de face', () => {
    for (const nom of ['117-kfd', '117-kfd-store', '117-beykoz', '117-doner']) {
      const [w, t] = images[nom];
      for (const [, l, h, cote] of faces(nom)) {
        if (cote) continue;
        expect(l / h / (w / t), nom).toBeGreaterThan(0.87);
        expect(l / h / (w / t), nom).toBeLessThan(1.13);
        expect(w / l, nom).toBeGreaterThan(30);
      }
    }
  });

  it('la part de textures tient (16 000 texels)', () => {
    expect(Object.values(images).reduce((s, [w, h]) => s + w * h, 0)).toBeLessThanOrEqual(16000);
  });
});
