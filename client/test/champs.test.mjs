// T490 : le bas des Champs-Élysées (docs/lieux/champs.md) : on y entre et on y roule en voiture, jusqu'à la place Clemenceau et entre
// les deux palais ; silhouettes des palais ; le pont doré dans l'axe de l'avenue Winston-Churchill.
import * as THREE from 'three';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { fermerZone, ouvrirZone, stepClosures } from '@shared/world';
import { DEFAULT_CAR, IDLE_INPUT, makeCar, stepCar } from '@shared/car';
import { OSM_REF } from '@shared/map-data';
import { buildLointain, CHAMPS_ZONE } from '../src/lointain';
import { SH } from '../src/soleil';
import { PONT_OR, PONT_PRES, surPont } from '../src/decor/pont-or';
import { charger, preparer } from './lieu/index.mjs';

const ctx2d = () => new Proxy({}, { get: (_t, k) => k === 'getImageData' ? () => ({ data: new Uint8ClampedArray(4) }) : k === 'createLinearGradient' || k === 'createRadialGradient' ? () => ({ addColorStop() {} }) : k === 'measureText' ? () => ({ width: 1 }) : () => {} });
globalThis.document ??= { createElement: () => ({ width: 0, height: 0, style: {}, getContext: ctx2d, addEventListener() {} }) };
const { cat, paquet } = await charger('champs'), k = preparer(cat, paquet), DT = 1 / 60;
/** Le plus haut sommet (m) des volumes de pierre à moins de `r` m d'un point du jeu. */
function sommet(x, y, r) {
  let h = 0;
  for (const m of paquet.mailles) if (m.nom.startsWith('champs-pierre')) { const p = m.att.position.a; for (let i = 0; i < p.length; i += 3) if (Math.hypot(p[i] - x, -p[i + 2] - y) < r) h = Math.max(h, p[i + 1]); }
  return h;
}
/** Conduit de `x, y` vers des points de passage, au volant : rend le dernier point atteint et la plus grande vitesse. */
function conduire(x, y, cap, points) {
  const c = makeCar(x, y, cap); let i = 0, vmax = 0;
  for (let t = 0; t < 120 / DT && i < points.length; t++) {
    const [px, py] = points[i], d = Math.atan2(Math.sin(Math.atan2(py - c.y, px - c.x) - c.h), Math.cos(Math.atan2(py - c.y, px - c.x) - c.h)), v = Math.hypot(c.vx, c.vy); vmax = Math.max(vmax, v);
    stepCar(c, { ...IDLE_INPUT, handbrake: false, steer: Math.max(-1, Math.min(1, d * 2.5)), throttle: v < (Math.abs(d) > 0.3 ? 6 : 16) ? 1 : 0, brake: 0 }, DEFAULT_CAR, DT);
    if (Math.hypot(px - c.x, py - c.y) < 5) i++;
  }
  return { i, x: Math.round(c.x), y: Math.round(c.y), vmax };
}

describe('bas des Champs-Élysées', () => {
  beforeAll(() => { ouvrirZone({ nom: cat.nom, pietons: !!cat.pietons, ...paquet.sim }, cat.porte); for (let i = 0; i < 4 / DT; i++) stepClosures([], DT); });
  afterAll(() => fermerZone(cat.nom, cat.porte));
  it('en voiture : de la place à la place Clemenceau, puis entre les deux palais, et retour', () => {
    const aller = [[-125, -3], [-300, -5], [-500, -3], [-560, -4], [-573, -20], [-556, -62], [-526, -138]];
    const a = conduire(-90, -3.3, Math.PI, aller); expect(a, JSON.stringify(a)).toMatchObject({ i: aller.length }); expect(a.vmax).toBeGreaterThan(12);
    const retour = [[-300, 3], [-125, -2], [-92, -3]], b = conduire(-450, 3, 0, retour); expect(b, JSON.stringify(b)).toMatchObject({ i: retour.length });
  });
  it('à pied : les gazons, les allées et le pied des perrons sont atteints, pas l\'intérieur des palais', () => {
    const atteint = (x, y) => k.g[k.G.c(x, y)] === 2;
    for (const [x, y] of [[-300, 60], [-250, -60], [-520, -130], [-560, 20], [-480, -40]]) expect([x, y, atteint(x, y)]).toEqual([x, y, true]);
    for (const [x, y] of [[-440, -140], [-590, -150]]) expect([x, y, atteint(x, y)]).toEqual([x, y, false]);
  });
  it('silhouettes : dôme du Petit Palais vers 37 m, dôme de verre du Grand Palais vers 55 m', () => {
    expect(Math.abs(sommet(-468.5, -156.5, 6) - 37.2)).toBeLessThan(1); expect(Math.abs(sommet(-600.5, -205.9, 6) - 55.4)).toBeLessThan(1);
  });
  it('le pont à pylônes dorés est dans l\'axe de l\'avenue Winston-Churchill, entre les deux façades, et ne barre plus le porche', () => {
    expect(PONT_OR.x).toBeGreaterThan(-520); expect(PONT_OR.x).toBeLessThan(-500); expect(CHAMPS_ZONE).toBe(-606);
  });
});

/** Triangles des volumes de pierre et du mobilier (au sol du jeu : x, y, hauteur) dont le milieu passe le filtre. */
function faces(garde) {
  const r = [];
  for (const m of paquet.mailles) if (/^champs-(pierre|mobilier)/.test(m.nom)) { const p = m.att.position.a; for (let i = 0; i < m.idx.length; i += 3) {
    const q = [0, 1, 2].map(k => m.idx[i + k]).map(v => [p[3 * v], -p[3 * v + 2], p[3 * v + 1]]), c = [0, 1, 2].map(a => (q[0][a] + q[1][a] + q[2][a]) / 3); if (garde(...c)) r.push(c); } }
  return r;
}
/** Repère de la façade du Grand Palais : mètres le long du mur depuis les Champs-Élysées, mètres vers l'avenue. */
const facade = (x, y) => { const [ax, ay, bx, by] = [-591.1, -92.7, -516.8, -282.7], L = Math.hypot(bx - ax, by - ay), ux = (bx - ax) / L, uy = (by - ay) / L; return [(x - ax) * ux + (y - ay) * uy, (y - ay) * ux - (x - ax) * uy]; };

describe('T562 : les notables des Champs-Élysées', () => {
  it('Grand Palais : porche droit, trois baies entre deux massifs de pierre, groupes sculptés au faîte', () => {
    const F = faces((x, y) => { const [s, d] = facade(x, y); return s > 60 && s < 150 && d > -3 && d < 12; }).map(([x, y, h]) => [...facade(x, y), h]), n = (s0, s1, h0, h1, d0 = -3) => F.filter(([s, d, h]) => s > s0 && s < s1 && h > h0 && h < h1 && d > d0).length;
    // les trois baies sont vides jusqu'à l'architrave (droite, pas en arc), les colonnes entre elles sont là
    for (const [a, b] of [[90, 96], [101.5, 107], [112.8, 118.6]]) expect([a, n(a, b, 6, 17)]).toEqual([a, 0]);
    for (const x of [87.8, 97.7, 99.5, 109, 110.8, 120.6]) expect([x, n(x - 1, x + 1, 5, 17) > 10]).toEqual([x, true]);
    // les groupes : au-dessus de tout le reste du porche, sur les seuls massifs
    for (const m of [79.2, 129.2]) expect([m, n(m - 4, m + 4, 31, 42) > 150]).toEqual([m, true]);
    expect(n(92, 117, 34, 60)).toBe(0);
  });
  it('quadriges de bronze aux deux bouts du palais', () => {
    for (const s0 of [8.5, 195.5]) expect([s0, faces((x, y, h) => { const [s, d] = facade(x, y); return Math.abs(s - s0) < 8 && Math.abs(d) < 8 && h > 21.5 && h < 28; }).length > 300]).toEqual([s0, true]);
  });
  it('grille du Coq : porte de plus de 7 m, fermée au joueur ; théâtre Marigny à sa place, plus de front d\'immeubles', () => {
    expect(faces((x, y, h) => Math.abs(x + 533.1) < 1 && Math.abs(y - 109.8) < 1 && h > 7.2).length).toBeGreaterThan(20);
    for (const x of [-540, -533, -526]) { expect(k.g[k.G.c(x, 106.5)]).toBe(2); expect(k.g[k.G.c(x, 113)]).not.toBe(2); }
    expect(faces((x, y, h) => Math.hypot(x + 646.7, y - 86.9) < 34 && h > 5).length).toBeGreaterThan(150);
    const scene = new THREE.Scene(); buildLointain(scene, SH, 0xc4d4e4, OSM_REF.south.bankY, OSM_REF.south.farBankY); const p = scene.getObjectByName('lointain-ville').geometry.attributes.position.array; let n = 0;
    for (let i = 0; i < p.length; i += 3) if (p[i] > -768 && p[i] < -616 && -p[i + 2] > 38 && -p[i + 2] < 188 && p[i + 1] > 14.5) n++;
    expect(n).toBe(0);
  });
  it('Clemenceau et le marcheur : une copie chacun, sur un socle qui arrête, à la place du relevé', () => {
    for (const [nom, x, y, h] of [['clemenceau', -522.2, -53.6, 1.6], ['marcheur', -594.4, -39.4, 3.3]]) { const c = paquet.inst.find(i => i.nom === 'i-b-' + nom), q = [...(c.poses.a ?? c.poses)]; expect([nom, q.length, q[0], q[1], -q[2]].map(v => typeof v === 'number' ? Math.round(v * 10) / 10 : v)).toEqual([nom, 5, x, h, y]); expect([nom, k.g[k.G.c(x, y)]]).not.toEqual([nom, 2]); }
  });
  it('pont : aucun pylône entre l\'avenue et le porche ; ils ferment la vue au bout de l\'aile, avant l\'autre rive', () => {
    const bank = OSM_REF.south.bankY, X = [-1, 1].map(s => surPont(bank, s * PONT_OR.ecart, PONT_OR.culee)), [[ax, ay], [bx, by]] = [[-582, -108], [-531, -238]].map(([x, y]) => [x + 9.3, y + 3.6]);
    // de tout point de l'avenue où l'on marche, l'angle du porche et de ses massifs ne contient aucun des deux pylônes proches
    for (let y = -174; y <= -100; y += 4) for (let u = -14; u <= 14; u += 4) { const px = -522 - (y + 147) * 0.39 + u, dans = (x, yy) => Math.atan2(yy - y, x - px);
      const norme = a => (a + 2 * Math.PI) % (2 * Math.PI), d0 = norme(dans(ax, ay)), d1 = norme(dans(bx, by)); for (const [x, yy] of X) { const q = norme(dans(x, yy)); expect([px, y, q > Math.min(d0, d1) && q < Math.max(d0, d1)]).toEqual([px, y, false]); } }
    for (const [, y] of X) { expect(y).toBeLessThan(bank - 40); expect(y).toBeGreaterThan(OSM_REF.south.farBankY + 40); }
  });
  it('pont : léger depuis la place, entier de près, sans battre autour du seuil', () => {
    const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(); buildLointain(scene, SH, 0xc4d4e4, OSM_REF.south.bankY, OSM_REF.south.farBankY);
    const o = scene.getObjectByName('pont-dore'), g = o.geometry, a = d => { cam.position.set(PONT_OR.x + d, 0, -OSM_REF.south.bankY); cam.updateMatrixWorld(); o.onBeforeRender(null, scene, cam); return [g.drawRange.start, g.drawRange.count / 3].join(); };
    expect(o.frustumCulled).toBe(true); const loin = a(500), pres = a(100); expect(+loin.split(',')[1]).toBeLessThanOrEqual(130); expect(+pres.split(',')[1]).toBeGreaterThan(1500);
    // un pas de 20 cm de part et d'autre du seuil : un seul changement à l'aller, aucun au retour avant la marge
    const S = PONT_PRES.a, M = S + PONT_PRES.marge; a(500);
    expect([S + 0.2, S - 0.2, S + 0.2, S - 0.2, M - 0.2, M + 0.2, M - 0.2, S + 0.2].map(a)).toEqual([loin, pres, pres, pres, pres, loin, loin, loin]);
  });
});
