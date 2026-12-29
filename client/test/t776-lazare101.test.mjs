// T776 : les devantures du 101, rue Saint-Lazare (`numeros/saint_lazare_101.py`) : noms à l'endroit, non étirés, nets, dans leur front, plaques légères.
import { spawnSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const commun = path.resolve(import.meta.dirname, '../../tools/lieux/commun'), carte = path.resolve(import.meta.dirname, '../../tools/map');
const py = c => spawnSync('python3', ['-c', c, commun, carte], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const code = `
import json, sys
sys.path[:0] = sys.argv[1:3]
import numeros
M = dict((f, m) for f, m in numeros.charger('havre').fichiers)['saint_lazare_101.py']
I = M.images()
class R:
    def uv(self, *a): return a[1], a[2], a[3], a[4]
class E:
    rasant = None
    def __getattr__(self, n): return lambda *a, **k: None
class Verre:
    def face(self, *a, **k): pass
E.verre = Verre()
class F:
    jour = (0, 1); E = E(); R = R(); t = (1, 0); n = (0, 1); aere = 1.0
    def __init__(self): self.murs = []
    def q(self, s, d, z): return (s, d, z)
    def mur(self, s0, s1, z0, z1, d, nom, u=(0, 1), v=(0, 1)): self.murs.append((s0, s1, z0, z1, nom, u, v, d))
    def __getattr__(self, n): return lambda *a, **k: None
r = {}
for cle, l in (('flambelle', 9.0), ('libre', 6.4)):
    f = F(); M.FACADES[cle](f, 0.0, l, 4.6)
    r[cle] = [dict(nom=nom, s=[s0, s1], z=[z0, z1], d=d, u=list(u), v=list(v), px=[I[nom][0].shape[1], I[nom][0].shape[0]]) for s0, s1, z0, z1, nom, u, v, d in f.murs]
print(json.dumps(dict(images=sorted(I), loin=sorted(M.LOIN), ligne=M.LIGNES['libre']['metier'], poses=r, poids=sum(q[0].shape[0] * q[0].shape[1] for q in I.values()))))
`;

describe.skipIf(py('import numpy, PIL').status !== 0)('devantures du 101, rue Saint-Lazare (T776)', () => {
  const p = py(code), r = p.status === 0 ? JSON.parse(p.stdout) : null;
  it('se chargent et dessinent leurs deux clefs', () => {
    expect(p.stderr).toBe('');
    expect(r.loin).toEqual(['flambelle', 'libre']);
    expect(r.ligne).toBe('telephones');
    expect(r.images.every(n => n.startsWith('stl101-'))).toBe(true);
  });

  it('chaque nom est posé une fois, à l’endroit, peu étiré, net et dans son front', () => {
    for (const [cle, l, nom] of [['flambelle', 9.0, 'stl101-store'], ['flambelle', 9.0, 'stl101-marquise'], ['flambelle', 9.0, 'stl101-caumartin'], ['flambelle', 9.0, 'stl101-neon'], ['flambelle', 9.0, 'stl101-cinema'], ['libre', 6.4, 'stl101-free']]) {
      const q = r.poses[cle].filter(m => m.nom === nom);
      expect(q.length, nom).toBe(1);
      const [m] = q, large = m.s[1] - m.s[0], haut = m.z[1] - m.z[0], vu = (m.u[1] - m.u[0]) * m.px[0];
      expect(m.u[1]).toBeGreaterThan(m.u[0]); expect(large).toBeGreaterThan(0);
      const etire = large / haut / (vu / ((m.v[1] - m.v[0]) * m.px[1]));
      expect(etire, nom).toBeGreaterThan(0.85); expect(etire, nom).toBeLessThan(1.18);
      expect(vu / large, nom).toBeGreaterThan(22);
      expect(m.s[0]).toBeGreaterThanOrEqual(0); expect(m.s[1]).toBeLessThanOrEqual(l);
    }
  });

  it('les plaques pèsent moins de 14 000 texels en tout', () => {
    expect(r.poids).toBeLessThan(14000);
  });
});
