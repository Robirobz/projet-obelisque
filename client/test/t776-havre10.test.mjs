// T776 : 10, rue du Havre (`numeros/havre_010.py`) : le nom une seule fois, à l'endroit, non étiré, net, au-dessus de l'entrée ; la part de textures.
// Python ; sauté là où numpy et Pillow manquent.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const commun = path.resolve(import.meta.dirname, '../../tools/lieux/commun'), carte = path.resolve(import.meta.dirname, '../../tools/map');
// un front de pacotille : il note les faces des plaques [nom, gauche, largeur, hauteur, image retournée]
const SONDE = `import json, sys
sys.path[:0] = sys.argv[1:3]
import numeros
N = numeros.charger('havre'); I = N.images()
VUS = []
class F:
    def mur(s, a, b, z0, z1, d, nom, u=(0, 1), v=(0, 1)): VUS.append([nom, a, b - a, z1 - z0, u[1] <= u[0]])
    def __getattr__(s, q): return lambda *a, **k: 0
N.facades['lynx'](F(), 0.0, 10.8, 3.87)
print(json.dumps([VUS, {k: [v[0].shape[1], v[0].shape[0]] for k, v in I.items() if k.startswith('hav010-')}]))`;
const r = spawnSync('python3', ['-c', SONDE, commun, carte], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const [vus, images] = r.status === 0 ? JSON.parse(r.stdout) : [[], {}];

describe.skipIf(spawnSync('python3', ['-c', 'import numpy, PIL']).status !== 0)('10, rue du Havre', () => {
  it('le fichier se dessine', () => expect(r.stderr).toBe(''));

  it('le nom : une face, à l’endroit, non étirée, nette, au-dessus de la baie d’entrée', () => {
    const faces = vus.filter(v => v[0] === 'hav010-nom');
    expect(faces.length).toBe(1);
    const [, a, l, h, miroir] = faces[0], [w, t] = images['hav010-nom'];
    expect(miroir).toBe(false);
    expect(l / h / (w / t)).toBeGreaterThan(0.93);
    expect(l / h / (w / t)).toBeLessThan(1.07);
    expect(w / l).toBeGreaterThan(50);
    expect(a).toBeGreaterThan(5.2);
    expect(a + l).toBeLessThan(10.2);
  });

  it('la part de textures tient (12 000 texels, soit moins de 0,05 Mio)', () => {
    expect(Object.values(images).reduce((s, [w, h]) => s + w * h, 0)).toBeLessThanOrEqual(12000);
  });
});
