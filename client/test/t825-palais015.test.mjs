// T825 : Stratto et Le Soleil d'or (`numeros/palais_015.py`) : sur le paquet, rien à l'envers ni en miroir, les enseignes nettes et non étirées.
import { describe, expect, it } from 'vitest';
import { charger } from './lieu/index.mjs';

const { paquet } = await charger('orfevres');
const moins = (a, b) => a.map((v, i) => v - b[i]);
const plus = (a, b) => a.map((v, i) => v + b[i]);
const croix = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const tex = paquet.tex.find(t => t.nom === 'boutiques'), m = paquet.mailles.find(k => k.nom === 'orfevres-boutiques-ombre');
// le paquet est rebâti par l'agent qui assemble : sans aucune devanture dessinée dedans, rien à vérifier
// les quadrilatères texturés : bord du bas (0→1), bord de gauche (0→3) ; les joues, à un sommet doublé, sont laissées
const quads = [];
for (let i = 0; m && i + 5 < m.idx.length; i += 6) {
  const k = [...new Set(m.idx.slice(i, i + 6))].sort((a, b) => a - b); if (k.length !== 4) continue;
  const P = k.map(j => [0, 1, 2].map(c => m.att.position.a[3 * j + c])), U = k.map(j => [0, 1].map(c => m.att.uv.a[2 * j + c]));
  if (P.some((p, j) => P.slice(j + 1).some(q => Math.hypot(...moins(p, q)) < 0.02))) continue;
  const s = plus(moins(P[1], P[0]), moins(P[2], P[3])).map(v => v / 2), h = plus(moins(P[3], P[0]), moins(P[2], P[1])).map(v => v / 2);
  const du = U[1][0] - U[0][0], dv = U[3][1] - U[0][1], l = Math.hypot(...s), ht = Math.hypot(...h);
  quads.push({ s, h, du, dv, l, ht, n: croix(s, h), y: P[0][1], du_m: Math.abs(du) * tex.l / l, dv_m: Math.abs(dv) * tex.h / ht, quai: Math.abs(s[0]) > Math.abs(s[2]) });
}

describe.skipIf(!m)('T825 : les devantures du Soleil d\'or et de Stratto', () => {
  it('se lisent à l\'endroit depuis la chaussée, sur les deux rues', () => {
    expect(quads.filter(q => q.quai).length).toBeGreaterThan(5);
    expect(quads.filter(q => !q.quai).length).toBeGreaterThan(15);
    for (const q of quads) {
      expect(q.du).toBeGreaterThan(0); expect(q.dv).toBeGreaterThan(0); expect(q.h[1]).toBeGreaterThan(0);
      // vu de la chaussée : le boulevard regarde les x négatifs, le quai les z positifs du rendu
      expect(q.quai ? q.n[2] : -q.n[0]).toBeGreaterThan(0);
    }
  });
  // les enseignes : (largeur, hauteur développée, combien)
  const enseignes = { 'le nom sur le quai': [9.38, 0.78, 1], 'SOLEIL D\'OR': [1.84, 0.44, 1], Stratto: [3.5, 1.25, 1] };
  for (const [nom, [l, h, n]] of Object.entries(enseignes)) it(`${nom} : posée, nette, non étirée`, () => {
    const r = quads.filter(q => Math.abs(q.l - l) < 0.12 && Math.abs(q.ht - h) < 0.12);
    console.log(nom, r.map(q => [q.du_m.toFixed(0), q.dv_m.toFixed(0)]));
    expect(r.length).toBe(n);
    for (const q of r) { expect(Math.min(q.du_m, q.dv_m)).toBeGreaterThan(40); expect(q.dv_m / q.du_m).toBeGreaterThan(0.65); expect(q.dv_m / q.du_m).toBeLessThan(1.5); }
  });
});
