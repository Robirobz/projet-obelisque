// B1111 : trouver la place libre d'un rebond, dans un bassin du Louvre, ne parcourt pas tous les solides du lieu à chaque point essayé (40 à 65 ms en
// un pas, un à-coup sur un téléphone). On compte les lectures de solides pendant le pas de la retombée, pas le temps, qui dépend de la machine.
import { beforeAll, expect, it } from 'vitest';
import { fixesPres, ouvrirZone, STATICS } from '@shared/world';
import { PENTES, relief } from '@shared/pentes';
import { DEFAULT_CAR, F1_CAR, makeCar, MOTO_CAR, planer, reliefAuto, stepCar } from '@shared/car';
import { makeWalker } from '@shared/walker';
import { GENRES } from '@shared/montures';
import { M_ROULE, makeMonture, pasTrott } from '@shared/trottinette';
import { ZONES } from '@shared/zones';
import { charger } from './lieu/index.mjs';

const DT = 1 / 60, autour = { cars: [], props: [], gens: [], n: 0 };
// relevé sur 24 départs par pyramide : 33 815 (voitures), 32 246 (engins) ; avant B1111 3 734 256 et 1 337 579
const PLAFOND = 60000;
let lus = 0;
beforeAll(async () => {
  const { paquet } = await charger('louvre');
  ouvrirZone(paquet.sim, ZONES.find(z => z.nom === 'louvre').porte);
  // chaque lecture du genre ou de l'étiquette d'un solide compte pour une
  for (const s of STATICS) for (const c of ['kind', 'tag']) { const v = s[c]; Object.defineProperty(s, c, { get() { lus++; return v; } }); }
  // la grille est refaite à l'ouverture d'un lieu, pas à la retombée
  fixesPres(0, 0);
});

/** Lectures du pas de chaque retombée qui rebondit, le long d'un vol. */
function retombees(r, pas) {
  const l = [];
  for (let i = 0; i < 400; i++) { const air = r.air, nb = r.nb ?? 0; lus = 0; pas(); if (air && r.air && (r.nb ?? 0) > nb) l.push(lus); }
  return l;
}
function departs() {
  const D = [];
  for (const p of PENTES) for (let k = 0; k < 24; k += 4) for (const o of [0, 0.7]) {
    const h = k * Math.PI / 12 + 0.07, R = p.demi + 5;
    D.push({ h, x: p.x - Math.cos(h) * R - Math.sin(h) * o * p.demi, y: p.y - Math.sin(h) * R + Math.cos(h) * o * p.demi });
  }
  return D;
}

it('voitures et moto : au plus 60 000 lectures de solides au pas d\'une retombée', () => {
  const l = [];
  for (const c of [DEFAULT_CAR, F1_CAR, MOTO_CAR]) for (const d of departs()) {
    const s = makeCar(d.x, d.y, d.h, c === MOTO_CAR), r = relief(); s.vx = 12 * Math.cos(d.h); s.vy = 12 * Math.sin(d.h);
    l.push(...retombees(r, () => { const x0 = s.x, y0 = s.y; if (r.air) planer(s, c, DT); else stepCar(s, { steer: 0, throttle: 1, brake: 0, handbrake: false }, c, DT); reliefAuto(s, r, x0, y0, true, DT); }));
  }
  expect(l.length).toBeGreaterThan(20); expect(Math.max(...l)).toBeLessThan(PLAFOND);
});

it('chaque engin : de même', () => {
  const l = [];
  for (let g = 0; g < GENRES.length; g++) for (const d of departs()) {
    const m = makeMonture(), w = makeWalker(d.x, d.y, d.h); m.e = M_ROULE; m.genre = g; m.v = 14; w.z = 0;
    l.push(...retombees(m.rel, () => pasTrott(m, [], w, Math.cos(d.h), Math.sin(d.h), autour, DT)));
  }
  expect(l.length).toBeGreaterThan(20); expect(Math.max(...l)).toBeLessThan(PLAFOND);
});
