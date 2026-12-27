// T658 : la place Vendôme lue dans son paquet : une seule ordonnance sur les dix fronts de l'octogone (le compte de travées du relevé, la corniche
// à l'égout mesuré, aucun mur plus haut que la frise), l'emprise de la colonne pleine et nue, une voie libre de chaque côté, les trémies fermées,
// la barrière de la porte, et le budget laissé aux étapes suivantes (façades, colonne, vie).
import { beforeAll, expect, it } from 'vitest';
import fs from 'node:fs';
import { charger } from './lieu/index.mjs';

const FICHE = JSON.parse(fs.readFileSync(new URL('../../tools/lieux/vendome/fiche.json', import.meta.url), 'utf8')), ST = FICHE.paquet.style, O = ST.ordonnance;
const [CX, CY, CAP] = ST.repere, A = (CAP - 90) * Math.PI / 180, ca = Math.cos(A), sa = Math.sin(A);
const lieu = (x, y) => [(x - CX) * ca + (y - CY) * sa, (y - CY) * ca - (x - CX) * sa];
// docs/details-vendome.md : travées comptées par front, niveaux de l'ordonnance (m)
const TRAVEES = { L: 27, C: 5, D: 9 }, EGOUT = 20.5, FRISE = 19.5, TRAVERSE = 4.59;
let L, S, F;
/** Rang du front le plus proche de (x, y), sa distance, sa profondeur derrière le mur (négative devant) et la distance du pied au bout du front. */
function front(x, y) {
  let r = [-1, Infinity];
  F.forEach(([x0, y0, x1, y1], k) => { const l = Math.hypot(x1 - x0, y1 - y0), s = ((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / l, p = ((y - y0) * (x1 - x0) - (x - x0) * (y1 - y0)) / l; if (s >= 0 && s <= l && Math.abs(p) < r[1]) r = [k, Math.abs(p), p, Math.min(s, l - s)]; });
  return r;
}
beforeAll(async () => {
  L = await charger('vendome'); F = O.fronts; S = [];
  for (const m of L.paquet.mailles) { const p = m.att.position.a, t = m.att.uv?.a; for (let i = 0; i < p.length; i += 3) { const [x, y] = lieu(p[i], -p[i + 2]); S.push([x, y, p[i + 1], m.nom, !!t && t[i / 3 * 2] * 23 > 11.55 && t[i / 3 * 2 + 1] * 46 < 2.5]); } }
}, 60_000);

it('dix fronts font le tour de l\'octogone, au pas d\'une travée de 3,9 à 4,4 m', () => {
  expect(F.length).toBe(10);
  let n = 0;
  for (const [x0, y0, x1, y1, g] of F) { const p = Math.hypot(x1 - x0, y1 - y0) / TRAVEES[g]; expect(p).toBeGreaterThan(3.9); expect(p).toBeLessThan(4.4); n += TRAVEES[g]; }
  expect(n).toBe(110);
});
it('chaque front porte son compte d\'arcades : deux sommets de traverse d\'entresol par travée', () => {
  const n = F.map(() => 0);
  for (const [x, y, z] of S) if (Math.abs(z - TRAVERSE) < 0.02) { const [k, d] = front(x, y); if (d < 1.9) n[k]++; }
  expect(n).toEqual(F.map(f => 2 * TRAVEES[f[4]]));
});
it('une seule corniche à l\'égout mesuré, aucun mur au-dessus de la frise', () => {
  // T659 : le tympan des frontons est une pièce peinte de l'atlas des murs (vendome_decor.py, `TYMPAN`), au-dessus de la corniche : il n'est pas un mur
  const haut = F.map(() => 0), corniche = F.map(() => 0);
  for (const [x, y, z, nom, tympan] of S) {
    const [k, , p, bout] = front(x, y); if (k < 0 || p > 0.05 || p < -1.4 || bout < 0.3) continue;
    if (nom.startsWith('vendome-murs') && !tympan) haut[k] = Math.max(haut[k], z);
    if (Math.abs(z - EGOUT) < 0.02) corniche[k]++;
  }
  for (const k of F.keys()) { expect(haut[k]).toBeGreaterThan(FRISE - 0.05); expect(haut[k]).toBeLessThan(FRISE + 0.05); expect(corniche[k]).toBeGreaterThanOrEqual(4); }
});
it('l\'emprise de la colonne est un solide ; les deux trémies sont fermées et solides', () => {
  const [x, y] = O.centre, c = O.colonne, sol = L.paquet.sim.solides.map(s => ({ ...s, p: lieu(s.x, s.y) }));
  const socle = sol.filter(s => Math.hypot(s.p[0] - x, s.p[1] - y) < 0.2);
  expect(socle.length).toBe(1); expect(Math.min(socle[0].hw, socle[0].hh)).toBeGreaterThan(c - 0.05); expect(Math.max(socle[0].hw, socle[0].hh)).toBeLessThan(c + 0.05);
  // T660 (Vendôme) : la colonne y est dessinée ; son fût cuit monte jusqu'au chapiteau, à 34,54 m (le bronze est une copie : t660-vendome.test.mjs)
  expect(Math.abs(Math.max(...S.filter(q => Math.abs(q[0] - x) < c - 0.1 && Math.abs(q[1] - y) < c - 0.1).map(q => q[2])) - 34.54)).toBeLessThan(0.05);
  for (const [rx, ry, hw, hh] of O.rampes) {
    expect(sol.filter(s => Math.hypot(s.p[0] - rx, s.p[1] - ry) < 0.2 && Math.abs(Math.max(s.hw, s.hh) - hh) < 0.05 && Math.abs(Math.min(s.hw, s.hh) - hw) < 0.05).length).toBe(1);
    expect(S.filter(q => Math.abs(q[0] - rx) < hw - 0.2 && Math.abs(q[1] - ry) < hh - 0.2 && q[2] > 0.9).length).toBeGreaterThanOrEqual(4);
  }
});
it('une voie de 6 m sans aucun solide passe de chaque côté de la colonne, d\'un bout à l\'autre de la place', () => {
  const sol = L.paquet.sim.solides.map(s => ({ p: lieu(s.x, s.y), r: Math.max(s.hw, s.hh) })).filter(s => s.p[1] > 160 - s.r && s.p[1] < 290 + s.r), [x] = O.centre, c = O.colonne;
  for (const cote of [-1, 1]) {
    let libre = false;
    for (let a = c + 0.5; a <= 24 && !libre; a += 0.5) libre = !sol.some(s => { const u = (s.p[0] - x) * cote; return u + s.r > a && u - s.r < a + 6; });
    expect(libre).toBe(true);
  }
});
// le budget laissé aux étapes suivantes est tenu par l'essai de la dernière étape faite (t659-vendome)
it('la barrière de la porte est bâtie', () => {
  expect(L.paquet.mailles.find(m => m.nom === 'porte').idx.length).toBeGreaterThan(0);
});
