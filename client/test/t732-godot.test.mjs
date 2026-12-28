// T732 : le 8, rue Godot-de-Mauroy, la maison jaune de `vignon` (`maisons_mauroy.py`) : à sa place, entière au-dessus des boutiques, vitrines dégagées.
import { describe, expect, it } from 'vitest';
import { charger } from './lieu/index.mjs';

const { paquet } = await charger('vignon');
/** Mètres le long de l'axe de la rue depuis la rue de Sèze, et en travers (l'est est positif). */
const axe = (x, y) => [-0.2075 * (x - 131) + 0.9782 * (y - 668), 0.9782 * (x - 131) + 0.2075 * (y - 668)];
/** Triangles qui lisent les cases de la maison dans l'atlas de façades (23 × 46 m ; 3,12 à 9,18 m par 24,04 à 28,48 m) : sommets [s, d, z]. */
const jaunes = paquet.mailles.filter(m => m.att.uv && /murs/.test(m.nom)).flatMap(m => {
  const P = m.att.position.a, U = m.att.uv.a, r = [];
  for (let i = 0; i < m.idx.length; i += 3) {
    const t = [0, 1, 2].map(j => m.idx[i + j]);
    if (t.every(v => { const u = U[2 * v] * 23, w = U[2 * v + 1] * 46; return u > 3.09 && u < 9.21 && w > 24 && w < 28.51; })) r.push(t.map(v => [...axe(P[3 * v], -P[3 * v + 2]), P[3 * v + 1]]));
  }
  return r;
});
const bornes = k => [Math.min(...jaunes.flat().map(q => q[k])), Math.max(...jaunes.flat().map(q => q[k]))];
/** Le mur jaune couvre-t-il le point (s, z) du front ? À 2 cm près : les positions du paquet sont arrondies. */
const couvre = (s, z) => jaunes.some(t => {
  const c = t.map((a, i) => { const b = t[(i + 1) % 3]; return ((b[0] - a[0]) * (z - a[2]) - (b[2] - a[2]) * (s - a[0])) / Math.hypot(b[0] - a[0], b[2] - a[2]); });
  return c.every(v => v >= -0.02) || c.every(v => v <= 0.02);
});

describe('la maison jaune du 8, rue Godot-de-Mauroy (T732)', () => {
  it('elle tient entre ses deux mitoyens, côté est, jusqu\'à 14,6 m, et nulle part ailleurs', () => {
    expect(jaunes.length).toBeGreaterThan(0);
    const [s0, s1] = bornes(0), [d0] = bornes(1), [, z1] = bornes(2);
    expect(s0).toBeCloseTo(19, 0); expect(s1).toBeCloseTo(32, 0); expect(d0).toBeGreaterThan(4); expect(z1).toBeCloseTo(14.6, 1);
  });
  it('le mur est plein du dessus des devantures à l\'attique, la corniche (12,16 à 12,48 m) à part', () => {
    const trous = []; for (let s = 19.3; s < 31.8; s += 0.37) for (let z = 4.1; z < 14.5; z += 0.31) if ((z < 12.16 || z > 12.48) && !couvre(s, z)) trous.push([s.toFixed(2), z.toFixed(2)]);
    expect(trous).toEqual([]);
  });
  it('ni les deux vitrines ni la porte ne sont murées, le mur les entoure', () => {
    for (const s of [20, 21.2, 22.4, 23.95, 25.8, 28.3, 31]) expect(couvre(s, 1.5), `s ${s}`).toBe(false);
    expect(couvre(23.15, 1.5), 'témoin : le jambage').toBe(true);
  });
});
