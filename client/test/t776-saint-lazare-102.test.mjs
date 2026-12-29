// T776 : la devanture du 102, rue Saint-Lazare (`numeros/saint_lazare_102.py`) : nom à l'endroit, non étiré, net, dans son front.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const commun = path.resolve(import.meta.dirname, '../../tools/lieux/commun'), carte = path.resolve(import.meta.dirname, '../../tools/map');
const py = c => spawnSync('python3', ['-c', c, commun, carte], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const code = `
import json, sys
sys.path[:0] = sys.argv[1:3]
import numeros
M = dict((f, m) for f, m in numeros.charger('havre').fichiers)['saint_lazare_102.py']
I = M.images()
class R:
    def uv(self, *a): return a[1], a[2], a[3], a[4]
class E:
    rasant = None
    def _verser(self, *a, **k): pass
class F:
    jour = (0, 1); E = E(); R = R(); t = (1, 0); n = (0, 1)
    def __init__(self): self.murs = []
    def q(self, s, d, z): return (s, d, z)
    def mur(self, s0, s1, z0, z1, d, nom, u=(0, 1), v=(0, 1)): self.murs.append((s0, s1, z0, z1, nom, u, v))
    def __getattr__(self, n): return lambda *a, **k: None

r = {}
for cle, l in (('otocos', 3.4),):
    f = F(); M.FACADES[cle](f, 0.0, l, 4.0)
    r[cle] = [dict(nom=nom, s=[s0, s1], z=[z0, z1], u=list(u), px=[I[nom][0].shape[1], I[nom][0].shape[0]], v=list(v)) for s0, s1, z0, z1, nom, u, v in f.murs]
print(json.dumps(dict(images=sorted(I), loin=sorted(M.LOIN), lignes=M.LIGNES, poses=r, poids=sum(q[0].shape[0] * q[0].shape[1] for q in I.values()))))
`;

describe.skipIf(py('import numpy, PIL').status !== 0)('devanture du 102, rue Saint-Lazare (T776)', () => {
  const p = py(code), r = p.status === 0 ? JSON.parse(p.stdout) : null;
  it('se charge et dessine sa clef', () => {
    expect(p.stderr).toBe('');
    expect(r.loin).toEqual(['otocos']);
    expect(r.images.every(n => n.startsWith('stl102-'))).toBe(true);
  });

  it('le nom est à l’endroit, non étiré, net et dans son front', () => {
    for (const [cle, l, nom, n] of [['otocos', 3.4, 'stl102-nom', 1]]) {
      const q = r.poses[cle].filter(m => m.nom === nom);
      expect(q.length).toBe(n);
      for (const m of q) {
        const large = m.s[1] - m.s[0], haut = m.z[1] - m.z[0], vu = (m.u[1] - m.u[0]) * m.px[0];
        expect(m.u[1]).toBeGreaterThan(m.u[0]); expect(m.s[1]).toBeGreaterThan(m.s[0]);
        expect(large / haut / (vu / m.px[1])).toBeCloseTo(1, 1);
        expect(vu / large).toBeGreaterThan(55);
        expect(m.s[0]).toBeGreaterThanOrEqual(0); expect(m.s[1]).toBeLessThanOrEqual(l);
      }
    }
  });

  it('tient entre ses deux voisines', () => {
    const [[x], l] = r.lignes.otocos.place;
    expect(x - l / 2).toBeGreaterThanOrEqual(54.4 + 7.6 / 2); expect(x + l / 2).toBeLessThanOrEqual(68 - 12 / 2);
  });

  it('le poids des plaques reste sous 0,05 Mio de texels', () => {
    expect(r.poids * 4).toBeLessThan(0.05 * 1048576);
  });
});
