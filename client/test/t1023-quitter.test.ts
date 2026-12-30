// T1023 : quitter la margelle, mesuré sur les os posés (banc sans navigateur), joueur et passant (même règle, `surPierre`) : les mains restent
// sur la pierre jusqu'à ce que les pieds soient au sol, sans saut, et la hauteur est de l'air (`lift`), pas un sol : l'ombre reste par terre.
import { beforeAll, describe, expect, it, vi } from 'vitest';
import { banc, type Banc } from './banc-pose';
import { B } from '../src/personnages/squelette';
import { surPierre } from '../src/personnages/assis';
import type { Pose } from '../src/people';
import { ASSISE_Z, descente, FY_ASSIS, placesDe, S_ASSIS, seLeverDe, SIEGES_PLACE } from '../../shared/siege';
import type { Assis } from '../../shared/comportements/assis';
import { STATICS, type SolidShape } from '../../shared/world';
import { MARGELLE_Z } from '../../shared/comportements/margelles';

// le reste du jeu n'entre pas dans ces poses
const vide = vi.hoisted(() => async () => (await import('./module-souple')).souple({ allCarStates: [], world: { props: [] }, crowd: {}, siegesPres: () => {} }));
vi.mock('../src/jeu/monde', vide); vi.mock('../src/zones/zones', vide); vi.mock('../src/jeu/foule', vide); vi.mock('../src/jeu/caracteres', vide); vi.mock('../src/jeu/calins', vide); vi.mock('../src/jeu/voiture', vide);
const { monSiege, poseMonSiege, poseSiegeDe } = await import('../src/jeu/siege');
const { poseLever, seLever } = await import('../src/jeu/vie-zones');

const DEBOUT = 0.75;
let k: Banc;
beforeAll(async () => { k = await banc(2); });

describe('T1023 : quitter la margelle', () => {
  for (const pf of [0, 1]) it(`profil ${pf}`, () => {
    const { P, J } = k; P.hide(0); P.look(0, pf, 0x808080);
    let saut = 0, avant: number[] | null = null, ecart = 0, vus = 0;
    for (let f = -30; f <= 90; f++) {
      const d = descente(MARGELLE_Z, Math.max(0, Math.min(1, f / 42))), q: Pose = { x: -DEBOUT * d.recul, y: 0, h: 0, phase: 0, speed: 0, sobre: true };
      surPierre(q, d, MARGELLE_Z, DEBOUT * (1 - d.recul));
      expect(q.floor).toBeUndefined(); expect(q.lift).toBe(d.levee);
      P.probe(0); P.pose(0, q, 100 + f / 60);
      const rel = [B.hand_r, B.hand_l].flatMap(b => [0, 1, 2].map(a => J[b * 3 + a] - J[B.pelvis * 3 + a]));
      if (avant) for (const o of [0, 3]) saut = Math.max(saut, Math.hypot(rel[o] - avant[o], rel[o + 1] - avant[o + 1], rel[o + 2] - avant[o + 2]));
      if (f > -20) avant = rel;
      if (d.mains > 0.98) for (const [i, b] of [B.hand_r, B.hand_l].entries()) { vus++;
        ecart = Math.max(ecart, Math.hypot(J[b * 3] + q.x + DEBOUT, J[b * 3 + 1] + d.levee - (MARGELLE_Z + 0.08), J[b * 3 + 2] - (i ? -0.23 : 0.23))); }
    }
    console.log(`profil ${pf} : saut ${saut.toFixed(3)} m, écart à la pierre ${ecart.toFixed(3)} m, ${vus} relevés`);
    expect(vus).toBeGreaterThan(4);
    expect(saut, 'les mains ne sautent pas').toBeLessThan(0.12);
    expect(ecart, 'les mains sur la pierre').toBeLessThan(0.02);
  });
  it('le joueur, chez lui et vu par un autre, suit la même règle', () => {
    const s = placesDe(SIEGES_PLACE, STATICS as SolidShape[])[0], neuve = (): Pose => ({ x: s.dx, y: s.dy, h: s.h, phase: 0, speed: 0 }), h = descente(s.z, 0.25).levee;
    expect(s.z).toBe(MARGELLE_Z); expect(h).toBeGreaterThan(0.2);
    monSiege.siege = s; monSiege.etat = S_ASSIS; monSiege.u = 1; let q = neuve(); poseMonSiege(q);
    expect([q.floor, q.lift]).toEqual([undefined, MARGELLE_Z - ASSISE_Z]);
    seLeverDe(monSiege); monSiege.u = 0.75; q = neuve(); poseMonSiege(q);
    expect(q.floor).toBeUndefined(); expect(q.lift).toBeCloseTo(h, 9); expect(q.pierre!.w).toBeGreaterThan(0.9);
    // un autre joueur : assis tant que sa hauteur le dit, puis il se lève en 0,4 s
    const r = { id: 7, x: s.dx, y: s.dy, fy: FY_ASSIS }; poseSiegeDe(r, neuve(), 1); poseSiegeDe(r, neuve(), 1); q = poseSiegeDe({ ...r, fy: 0 }, neuve(), 0.1);
    expect(q.floor).toBeUndefined(); expect(q.lift).toBeCloseTo(h, 9); expect(q.pierre!.w).toBeGreaterThan(0.9);
  });
  it('le passant aussi, place libre ou prise devant', () => {
    const s = placesDe(SIEGES_PLACE, STATICS as SolidShape[])[0], c = Math.cos(s.h), n = Math.sin(s.h);
    for (const cote of [0, 1.05]) { seLever(0, { x: s.x, y: s.y, h: s.h, levee: s.z } as Assis, { x: s.dx - n * cote, y: s.dy + c * cote });
      const q = poseLever(0, { x: s.dx - n * cote, y: s.dy + c * cote, h: s.h, phase: 0, speed: 0 });
      expect(q.floor).toBeUndefined(); expect(q.lift).toBeCloseTo(s.z - ASSISE_Z, 9); expect(Math.hypot(q.x - s.x, q.y - s.y)).toBeLessThan(1e-9); }
  });
});
