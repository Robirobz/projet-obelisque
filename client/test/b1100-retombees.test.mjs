// B1100 : retombé d'un envol, aucun corps (voiture, engin) n'est porté en un pas plus loin que sa vitesse ne l'explique, à une poussée ordinaire près ;
// personne ne rebondit sans fin, ne finit dans l'eau ni dans un solide, et l'on repart de là où l'on s'arrête.
import { beforeAll, expect, it } from 'vitest';
import { ouvrirZone, staticGap, STATICS } from '@shared/world';
import { estPente, PENTES, relief } from '@shared/pentes';
import { DEFAULT_CAR, F1_CAR, makeCar, MOTO_CAR, planer, reliefAuto, stepCar } from '@shared/car';
import { ecartBassin, makeWalker } from '@shared/walker';
import { GENRES } from '@shared/montures';
import { descendre, M_DESCEND, M_ROULE, makeMonture, pasTrott } from '@shared/trottinette';
import { ZONES } from '@shared/zones';
import { charger } from './lieu/index.mjs';

const DT = 1 / 60, autour = { cars: [], props: [], gens: [], n: 0 };
// m par pas : la plus longue poussée d'un contact au sol (RENTRE de car.ts) ; avant B1100 il s'y ajoutait jusqu'à 3,5 m
const TOLERE = 0.25;
beforeAll(async () => {
  const { paquet } = await charger('louvre');
  // seuls comptent les solides autour des pyramides : sans les autres, le balayage va dix fois plus vite
  STATICS.splice(0);
  ouvrirZone({ ...paquet.sim, solides: paquet.sim.solides.filter(s => Math.hypot(s.x - 1200, s.y - 23) < 130) }, ZONES.find(z => z.nom === 'louvre').porte);
});

/** `pas()` jusqu'à 1 s au sol après le dernier envol : le plus long saut inexpliqué (m), les retombées, les rebonds de suite (un seul doit suffire), et comment cela finit. */
function suivre(st, r, vitesse, pas) {
  let vole = false, saut = 0, ou = '', poses = 0, suite = 0, sol = 0, i = 0;
  for (; i < 900 && sol < (vole ? 60 : 160); i++) {
    const x0 = st.x, y0 = st.y, air = r.air, v0 = vitesse(); pas();
    const e = Math.hypot(st.x - x0, st.y - y0) - Math.max(v0, vitesse()) * DT;
    if (r.air) { vole = true; sol = 0; } else sol++;
    // un départ peut être dans un solide : on ne juge qu'à partir de l'envol
    if (vole && e > saut) { saut = e; ou = `pas ${i}`; }
    if (air && !r.air) poses++;
    suite = Math.max(suite, r.nb ?? 0);
  }
  return { vole, saut, ou, poses, suite, fini: !r.air && i < 900 };
}
const horsSolides = st => STATICS.every(s => estPente(s.tag) || staticGap(s, st.x, st.y) > 0);
function voiture(c, x, y, h, v) {
  const s = makeCar(x, y, h, c === MOTO_CAR), r = relief(); s.vx = v * Math.cos(h); s.vy = v * Math.sin(h);
  const mener = (throttle, brake) => () => { const x0 = s.x, y0 = s.y; if (r.air) planer(s, c, DT); else stepCar(s, { steer: 0, throttle, brake, handbrake: false }, c, DT); reliefAuto(s, r, x0, y0, true, DT); };
  return { s, r, mener, vitesse: () => Math.hypot(s.vx, s.vy) };
}
function engin(g, x, y, h) {
  const m = makeMonture(), w = makeWalker(x, y, h); m.e = M_ROULE; m.genre = g; m.v = 14; w.z = 0;
  return { m, w, vitesse: () => Math.max(m.v, Math.hypot(w.vx, w.vy)), pas: (mx, my) => pasTrott(m, [], w, mx, my, autour, DT) };
}
/** Départs autour de chaque pyramide : cap, décalage (part du demi-côté). */
function departs(caps, decales) {
  const D = [];
  for (const [i, p] of PENTES.entries()) for (let k = 0; k < caps; k++) for (const o of decales) {
    const h = k * 2 * Math.PI / caps + 0.07, R = p.demi + 5;
    D.push({ nom: `pyramide ${i} cap ${k} décalé ${o}`, h, x: p.x - Math.cos(h) * R - Math.sin(h) * o * p.demi, y: p.y - Math.sin(h) * R + Math.cos(h) * o * p.demi });
  }
  return D;
}

it('le cas relevé : la voiture de course retombée dans un bassin en sort en volant, d\'un seul rebond', () => {
  const { s, r, mener, vitesse } = voiture(F1_CAR, 1247.97, 22.69, 9.0114, 18.67), f = suivre(s, r, vitesse, mener(1, 0));
  expect(f.saut, f.ou).toBeLessThan(TOLERE); expect(f.suite).toBe(1); expect(f.fini).toBe(true); expect(ecartBassin(s.x, s.y)).toBeGreaterThan(0);
});

it('voitures et moto lancées par les pyramides : ni saut, ni rebond sans fin, ni eau, ni solide', () => {
  const fautes = []; let vols = 0, rebonds = 0;
  for (const [nom, c] of [['voiture', DEFAULT_CAR], ['course', F1_CAR], ['moto', MOTO_CAR]]) for (const v of [12, 19]) for (const d of departs(24, [0])) {
    const { s, r, mener, vitesse } = voiture(c, d.x, d.y, d.h, v), f = suivre(s, r, vitesse, mener(1, 0)); if (!f.vole) continue;
    vols++; if (f.poses > 1) rebonds++;
    if (f.saut > TOLERE || f.suite > 1 || !f.fini || ecartBassin(s.x, s.y) <= 0 || !horsSolides(s)) fautes.push([nom, v, d.nom, +f.saut.toFixed(2), f.ou, f.suite, f.fini, +ecartBassin(s.x, s.y).toFixed(2)].join(' '));
  }
  expect(fautes).toEqual([]); expect(vols).toBeGreaterThan(350); expect(rebonds).toBeGreaterThan(50);
}, 120000);

it('chaque engin lancé par les pyramides : de même, et l\'on peut toujours en descendre', () => {
  const fautes = []; let vols = 0, rebonds = 0;
  for (let g = 0; g < GENRES.length; g++) for (const d of departs(24, [0])) {
    const { m, w, vitesse, pas } = engin(g, d.x, d.y, d.h), c = Math.cos(d.h), n = Math.sin(d.h), f = suivre(w, m.rel, vitesse, () => pas(c, n)); if (!f.vole) continue;
    vols++; if (f.poses > 1) rebonds++; descendre(m);
    if (f.saut > TOLERE || f.suite > 1 || !f.fini || m.e !== M_DESCEND || ecartBassin(w.x, w.y) <= 0 || !horsSolides(w)) fautes.push([GENRES[g].nom, d.nom, +f.saut.toFixed(2), f.ou, f.suite, f.fini, +ecartBassin(w.x, w.y).toFixed(2)].join(' '));
  }
  expect(fautes).toEqual([]); expect(vols).toBeGreaterThan(350); expect(rebonds).toBeGreaterThan(25);
}, 120000);
