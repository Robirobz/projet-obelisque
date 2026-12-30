// T776 : 1, rue du Havre (`numeros/havre_001.py`) : les deux noms à l'endroit, non étirés, nets ; les potences lisibles des deux sens ; la part de textures.
// Python ; sauté là où numpy et Pillow manquent.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const commun = path.resolve(import.meta.dirname, '../../tools/lieux/commun'), carte = path.resolve(import.meta.dirname, '../../tools/map');
// un front de pacotille : il note les faces des plaques [nom, largeur, hauteur, image retournée] et les potences
const SONDE = `import json, sys
sys.path[:0] = sys.argv[1:3]
import numeros
N = numeros.charger('havre'); I = N.images()
M = next(m for f, m in N.fichiers if f == 'havre_001.py')
VUS, POTENCES = [], []
M.drapeau = lambda F, s, z, nom, l, h, chant, *a: POTENCES.append([nom, l, h])
M.salle = M.creux = lambda *a: None
class F:
    def mur(s, a, b, z0, z1, d, nom, u=(0, 1), v=(0, 1)): VUS.append([nom, b - a, z1 - z0, u[1] <= u[0]])
    def __getattr__(s, q): return lambda *a, **k: 0
M.banque(F(), 0.0, 6.6, 4.2); M.esthete(F(), 0.0, 4.1, 4.2)
print(json.dumps([VUS, POTENCES, {k: [v[0].shape[1], v[0].shape[0]] for k, v in I.items() if k.startswith('hav001-')}]))`;
const r = spawnSync('python3', ['-c', SONDE, commun, carte], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const [vus, potences, images] = r.status === 0 ? JSON.parse(r.stdout) : [[], [], {}];

describe.skipIf(spawnSync('python3', ['-c', 'import numpy, PIL']).status !== 0)('1, rue du Havre', () => {
  it('le fichier se dessine', () => expect(r.stderr).toBe(''));

  it.each(['hav001-banque', 'hav001-esthete'])('%s : une face, à l’endroit, non étirée, nette', nom => {
    const faces = vus.filter(v => v[0] === nom);
    expect(faces.length).toBe(1);
    const [, l, h, miroir] = faces[0], [w, t] = images[nom];
    expect(miroir).toBe(false);
    expect(l / h / (w / t)).toBeGreaterThan(0.93);
    expect(l / h / (w / t)).toBeLessThan(1.07);
    expect(w / l).toBeGreaterThan(36);
  });

  it('une potence par boutique, aux proportions de sa plaque (la même image à l’endroit sur les deux faces)', () => {
    expect(potences.map(p => p[0]).sort()).toEqual(['hav001-carre', 'hav001-potence']);
    for (const [nom, l, h] of potences) expect(l / h).toBeCloseTo(images[nom][0] / images[nom][1], 1);
  });

  it('la part de textures tient (13 000 texels)', () => {
    expect(Object.values(images).reduce((s, [w, h]) => s + w * h, 0)).toBeLessThanOrEqual(13000);
  });
});
