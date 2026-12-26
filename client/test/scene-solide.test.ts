// T532 : sur la scène, on ne traverse ni la batterie, ni le clavier, ni l'ampli, ni les barres, ni les retours ; et l'on ne s'y coince pas.
import { describe, expect, it } from 'vitest';
import { makeBody, knockPed } from '@shared/peds';
import { staggerPed } from '@shared/punch';
import { makeWalker, WALKER_R } from '@shared/walker';
import { MIC, SINGER, STAGE, SUR_SCENE } from '@shared/concert';
import { makeGrimpe, stepEscalade, type Entour } from '@shared/escalade';
import { groundAt } from '@shared/world';
import { stageGeo } from '../src/concert';
import { foot } from '../src/tuning';

const DT = 1 / 60, Z = STAGE.z, Y0 = STAGE.y - STAGE.hh;
const rien: Entour = { voitures: [], cars: [], props: [], gens: [] };
const objets = [...Object.entries(SUR_SCENE).map(([nom, b]) => ({ nom, ...b })),
  { nom: 'chanteuse', x: SINGER.x, y: SINGER.y, hw: 0.3, hh: 0.3 }, { nom: 'micro', x: MIC.x, y: MIC.y, hw: 0.14, hh: 0.14 }];
/** Distance du centre (x, y) à la boîte (0 : dedans). */
const loin = (b: { x: number; y: number; hw: number; hh: number }, x: number, y: number) => Math.hypot(Math.max(0, Math.abs(x - b.x) - b.hw), Math.max(0, Math.abs(y - b.y) - b.hh));
/** L'objet dans lequel un corps debout en (x, y) entre de plus de `tol` m. */
const dans = (x: number, y: number, tol = 0.02) => objets.find(b => !['chanteuse', 'micro'].includes(b.nom) && loin(b, x, y) < WALKER_R - tol)?.nom;

function corps(x: number, y: number) {
  const p = makeBody(makeWalker(x, y, 0)), g = makeGrimpe();
  p.fly.alt = p.sur = Z; g.lx = x; g.ly = y;
  return { p, g };
}
/** Fait vivre le corps `s` secondes, stick (mx, my) ; rend le plus grand pas et les objets traversés. */
function vivre(c: ReturnType<typeof corps>, mx: number, my: number, s: number) {
  let saut = 0; const traverses = new Set<string>();
  for (let n = Math.round(s / DT); n > 0; n--) {
    const { x, y } = c.p.st;
    stepEscalade(c.g, c.p, mx, my, foot, rien, false, DT);
    saut = Math.max(saut, Math.hypot(c.p.st.x - x, c.p.st.y - y));
    const o = c.p.fly.alt >= Z - 0.05 && dans(c.p.st.x, c.p.st.y); if (o) traverses.add(o);
  }
  return { saut, traverses: [...traverses] };
}

describe('la scène et ses instruments (T532)', () => {
  it('le trajet relevé : de l\'est vers la chanteuse, on bute sur l\'ampli', () => {
    const c = corps(75.2, -77.1);
    const r = vivre(c, -1, 0, 3);
    expect(r.traverses).toEqual([]);
    expect(c.p.st.x).toBeGreaterThan(SUR_SCENE.ampli.x + SUR_SCENE.ampli.hw + WALKER_R - 0.02);
  });

  it('tout ce qui est dessiné à hauteur de corps sur le plateau est dans un solide', () => {
    const { geo } = stageGeo(), P = geo.getAttribute('position'), top = groundAt(STAGE.x, STAGE.y) + Z, hors: string[] = [];
    let vus = 0;
    for (let i = 0; i < P.count; i++) {
      const x = P.getX(i), y = -P.getZ(i), h = P.getY(i) - top;
      // la bande du fond (portique, toile, armoires) est un solide à part ; au-delà de 1,7 m, au-dessus des têtes
      if (h < 0.1 || h > 1.7 || Math.abs(x - STAGE.x) > STAGE.hw || y < Y0 + 0.72 || y > STAGE.y + STAGE.hh) continue;
      vus++;
      if (!objets.some(b => loin(b, x, y) < 0.07)) hors.push(`${x.toFixed(2)} ${y.toFixed(2)} ${h.toFixed(2)}`);
    }
    expect(vus).toBeGreaterThan(200);
    expect(hors.slice(0, 8)).toEqual([]);
  });

  it('en marchant de partout dans huit directions, rien n\'est traversé et aucun pas ne saute', () => {
    let saut = 0, n = 0; const traverses = new Set<string>();
    for (let x = STAGE.x - 4.8; x <= STAGE.x + 4.8; x += 0.8) for (let y = Y0 + 1.2; y <= STAGE.y + STAGE.hh - 0.1; y += 0.6) {
      if (objets.some(b => loin(b, x, y) < WALKER_R)) continue;
      for (let k = 0; k < 8; k++) {
        const r = vivre(corps(x, y), Math.cos(k * Math.PI / 4), Math.sin(k * Math.PI / 4), 1);
        saut = Math.max(saut, r.saut); r.traverses.forEach(o => traverses.add(o)); n++;
      }
    }
    expect(n).toBeGreaterThan(300);
    expect([...traverses]).toEqual([]);
    expect(saut).toBeLessThan(0.2);
  });

  it('aucune poche : toute place libre du plateau rejoint le bord de devant', () => {
    const PAS = 0.05, nx = Math.round(2 * STAGE.hw / PAS), ny = Math.round(2 * STAGE.hh / PAS);
    const libre = (i: number, j: number) => { const x = STAGE.x - STAGE.hw + i * PAS, y = Y0 + j * PAS;
      return y >= Y0 + 0.7 + WALKER_R && !objets.some(b => loin(b, x, y) < WALKER_R); };
    const vu = new Set<number>(), file: [number, number][] = [];
    for (let i = 0; i <= nx; i++) if (libre(i, ny)) { file.push([i, ny]); vu.add(i * 1000 + ny); }
    while (file.length) { const [i, j] = file.pop()!;
      for (const [a, b] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) if (a >= 0 && a <= nx && b >= 0 && b <= ny && !vu.has(a * 1000 + b) && libre(a, b)) { vu.add(a * 1000 + b); file.push([a, b]); } }
    let total = 0; for (let i = 0; i <= nx; i++) for (let j = 0; j <= ny; j++) if (libre(i, j)) total++;
    expect(total).toBeGreaterThan(1000);
    expect(vu.size).toBe(total);
  });

  it('jeté ou titubant vers un instrument, le corps s\'arrête contre lui, puis repart', () => {
    for (const [nom, b] of Object.entries(SUR_SCENE)) for (const tombe of [false, true]) {
      // depuis le public (le devant) pour ce qui est au fond, depuis le fond du plateau pour les retours
      const s = nom.startsWith('retour') ? -1 : 1, c = corps(b.x, b.y + s * (b.hh + 1.1));
      if (tombe) knockPed(c.p, 0, -s * 4); else staggerPed(c.p, 0, -s, 1);
      const r = vivre(c, 0, 0, 5);
      expect(r.saut, nom).toBeLessThan(0.2);
      if (c.p.fly.alt > 0) expect(dans(c.p.st.x, c.p.st.y, 0.05), nom).toBeUndefined();
      const { x, y } = c.p.st;
      vivre(c, 0, s, 0.5);
      expect(Math.hypot(c.p.st.x - x, c.p.st.y - y), nom).toBeGreaterThan(0.3);
    }
  });

  it('on monte toujours par les côtés et par devant, à côté des retours', () => {
    for (const [x, y, mx, my] of [[STAGE.x - STAGE.hw - 0.6, -75.8, 1, 0], [STAGE.x + STAGE.hw + 0.6, -75.8, -1, 0],
      [STAGE.x - 3, STAGE.y + STAGE.hh + 0.6, 0, -1], [STAGE.x + 3, STAGE.y + STAGE.hh + 0.6, 0, -1], [STAGE.x, STAGE.y + STAGE.hh + 0.6, 0.55, -1]]) {
      const p = makeBody(makeWalker(x, y, 0)), g = makeGrimpe();
      for (let n = 0; n < 150 && p.fly.alt < Z - 0.01; n++) stepEscalade(g, p, mx, my, foot, rien, false, DT) || (p.st.x += mx * DT, p.st.y += my * DT);
      expect(p.fly.alt, `${x} ${y}`).toBeCloseTo(Z, 2);
    }
  });
});
