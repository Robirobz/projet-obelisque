// T594 : les pyramides du Louvre se montent à pied, en voiture et à vélo, et servent de tremplin (shared/pentes.ts), sur le vrai
// paquet du lieu : ses solides, ses bassins et ses murs.
import fs from 'node:fs';
import path from 'node:path';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';
import { gradientPente, hauteurPente, pasRelief, PENTES, relief } from '@shared/pentes';
import { DEFAULT_CAR, makeCar, planer, reliefAuto, reposer, stepCar } from '@shared/car';
import { DEFAULT_WALKER, makeWalker, sightBlocked, stepWalker } from '@shared/walker';
import { G_VELO } from '@shared/montures';
import { M_ROULE, makeMonture, pasTrott } from '@shared/trottinette';
import { fermerZone, ouvrirZone, STATICS } from '@shared/world';
import { dansAire, nomPaquet, ZONES } from '@shared/zones';

const DT = 1 / 60, Z = ZONES.find(z => z.nom === 'louvre');
const texte = fs.readFileSync(path.resolve(import.meta.dirname, '../public/zones', nomPaquet(Z)), 'utf8');
const paquet = lirePaquet(await decompresser(deBase64(texte)), Z, texte.length);
beforeAll(() => ouvrirZone(paquet.sim, Z.porte));
afterAll(() => fermerZone(Z.nom, Z.porte));

const P = PENTES[0], cos = Math.cos(0.0872), sin = Math.sin(0.0872);
/** Point du repère de la grande pyramide (u vers l'est, v vers le nord). */
const lieu = (u, v) => [P.x + u * P.ca - v * P.sa, P.y + u * P.sa + v * P.ca];
const EST = Math.atan2(P.sa, P.ca);
const gaz = throttle => ({ steer: 0, throttle, brake: 0, handbrake: false });
/** Le pas d'une voiture comme le jeu le fait (jeu/pas.ts, jeu/relief.ts). */
function rouler(s, r = relief(), n = 600, throttle = 1, vu) {
  let air = 0, haut = 0, loin = 0, choc = 0;
  for (let i = 0; i < n; i++) {
    const x0 = s.x, y0 = s.y;
    if (r.air) planer(s, DEFAULT_CAR, DT); else stepCar(s, gaz(throttle), DEFAULT_CAR, DT);
    if (reliefAuto(s, r, x0, y0, true, DT)) choc = Math.max(choc, r.choc);
    if (r.air) { air++; loin = Math.max(loin, Math.hypot(s.x - P.x, s.y - P.y)); }
    haut = Math.max(haut, r.z); vu?.(i);
  }
  return { r, air: air * DT, haut, loin, choc };
}
const voiture = (u, v, cap, vitesse = 0) => { const s = makeCar(...lieu(u, v), cap); s.vx = Math.cos(cap) * vitesse; s.vy = Math.sin(cap) * vitesse; return s; };

describe('pyramides : surfaces', () => {
  it('une surface par solide de pyramide du paquet, aux mêmes cotes', () => {
    const solides = STATICS.filter(s => s.tag === 'zone-pyramide');
    expect(solides.length).toBe(PENTES.length);
    for (const p of PENTES) {
      const s = solides.find(q => Math.hypot(q.x - p.x, q.y - p.y) < 0.02);
      expect(s).toBeDefined();
      expect(s.hw).toBeCloseTo(p.demi + 0.3, 2); expect(s.ca).toBeCloseTo(p.ca, 3); expect(s.sa).toBeCloseTo(p.sa, 3);
    }
    expect(hauteurPente(P.x, P.y)).toBeCloseTo(21.6, 2);
    expect(hauteurPente(...lieu(-18, 8))).toBe(0);
    const g = gradientPente(...lieu(-8, 2), { gx: 0, gy: 0 });
    expect(Math.atan(Math.hypot(g.gx, g.gy)) * 180 / Math.PI).toBeCloseTo(50.3, 1);
  });
  it('à pied : je monte jusqu\'en haut et je redescends ; un promeneur est arrêté au pied', () => {
    for (const grimpeur of [true, false]) {
      const s = makeWalker(...lieu(-24, 8), EST), r = relief(); if (grimpeur) s.z = 0;
      let haut = 0;
      for (let i = 0; i < 1200; i++) {
        const x0 = s.x, y0 = s.y;
        stepWalker(s, i < 500 ? cos : -cos, i < 500 ? sin : -sin, DEFAULT_WALKER, [], DT);
        if (grimpeur) { pasRelief(r, s, x0, y0, false, DT); s.z = r.z; expect(r.air).toBe(false); }
        haut = Math.max(haut, r.z);
        if (!grimpeur) expect(hauteurPente(s.x, s.y)).toBe(0);
      }
      if (grimpeur) { expect(haut).toBeGreaterThan(9); expect(r.z).toBe(0); }
    }
  });
  it('en voiture, lancée : elle monte, s\'envole, retombe loin, et finit posée dans la cour', () => {
    const s = voiture(-55, 8, EST, 20), a = rouler(s);
    expect(a.haut).toBeGreaterThan(11);
    expect(a.air).toBeGreaterThan(1.2); expect(a.air).toBeLessThan(5);
    expect(a.loin).toBeGreaterThan(20);
    expect(a.choc).toBeGreaterThan(5);
    expect(a.r.air).toBe(false); expect(dansAire(s.x, s.y, 0.9)).toBe(true);
  });
  it('par la pointe d\'une petite pyramide, elle vole aussi ; à plat, jamais', () => {
    const q = PENTES[1], cap = Math.atan2(q.sa, q.ca), s = makeCar(q.x - 20 * q.ca, q.y - 20 * q.sa, cap); s.vx = 14 * q.ca; s.vy = 14 * q.sa;
    const a = rouler(s, relief(), 300);
    expect(a.haut).toBeGreaterThan(3.5); expect(a.air).toBeGreaterThan(0.5);
    const plat = voiture(-45, -30, Math.PI + EST, 10), b = rouler(plat, relief(), 40);
    expect(b.haut).toBe(0); expect(b.air).toBe(0);
  });
  it('lente, elle ne décolle pas, reste à mi-pente frein à main, et redescend en marche arrière', () => {
    const s = voiture(-24, 8, EST), r = relief();
    const a = rouler(s, r, 150, 0.25);
    expect(a.air).toBeLessThan(0.6);
    const s2 = voiture(-24, 9, EST), r2 = relief();
    let i = 0; for (; i < 600 && r2.z < 6; i++) rouler(s2, r2, 1, 0.5);
    expect(r2.z).toBeGreaterThanOrEqual(6);
    for (let k = 0; k < 300; k++) { const x0 = s2.x, y0 = s2.y; stepCar(s2, { steer: 0, throttle: 0, brake: 1, handbrake: false }, DEFAULT_CAR, DT); reliefAuto(s2, r2, x0, y0, true, DT); }
    expect(r2.z).toBe(0);
  });
  it('de tous les caps et à toutes les vitesses, jamais hors de la cour ni coincée', () => {
    let essais = 0;
    for (let k = 0; k < 24; k++) for (const v of [6, 16, 34]) {
      const cap = k * Math.PI / 12, q = PENTES[k % 4], s = makeCar(q.x - Math.cos(cap) * (q.demi + 2), q.y - Math.sin(cap) * (q.demi + 2), cap);
      if (!dansAire(s.x, s.y, 2)) continue;
      s.vx = Math.cos(cap) * v; s.vy = Math.sin(cap) * v; reposer(s);
      const r = relief(); const dedans = () => { expect(dansAire(s.x, s.y, 0.5)).toBe(true); };
      // lancée gaz tenus, puis lâchés : elle finit par se poser
      rouler(s, r, 420, 0.8, dedans); rouler(s, r, 900, 0, dedans);
      expect(r.air).toBe(false); expect(reposer(s)).toBe(false); essais++;
    }
    expect(essais).toBeGreaterThan(50);
  });
  it('en l\'air elle passe les bassins ; au sol ils l\'arrêtent ; retombée dedans, elle est reposée à côté', () => {
    const au = z => { const s = voiture(-10, -45, EST + Math.PI / 2, 12); s.z = z; for (let i = 0; i < 90; i++) planer(s, DEFAULT_CAR, DT); return Math.hypot(s.x - lieu(-10, -45)[0], s.y - lieu(-10, -45)[1]); };
    expect(au(3)).toBeGreaterThan(15);
    expect(au(0)).toBeLessThan(8);
    const s = voiture(25, 8, EST);
    expect(reposer(s)).toBe(true); expect(reposer(s)).toBe(false); expect(dansAire(s.x, s.y, 0.9)).toBe(true);
  });
  it('à vélo : la pyramide se monte et fait tremplin ; sans hauteur (ancien corps), elle arrête', () => {
    for (const grimpeur of [true, false]) {
      const m = makeMonture(), s = makeWalker(...lieu(-40, 4), EST); if (grimpeur) s.z = 0;
      m.e = M_ROULE; m.genre = G_VELO; m.k = 0; m.v = 9.5;
      const a = { cars: [], props: [], gens: [], n: 0 };
      let haut = 0, air = 0, choc = 0;
      for (let i = 0; i < 900; i++) { pasTrott(m, [], s, cos, sin, a, DT); haut = Math.max(haut, m.rel.z); if (m.rel.air) air++; choc = Math.max(choc, m.rel.choc); }
      if (grimpeur) { expect(haut).toBeGreaterThan(14); expect(air * DT).toBeGreaterThan(1); expect(choc).toBeGreaterThan(5); expect(m.rel.air).toBe(false); expect(dansAire(s.x, s.y, 0.4)).toBe(true); }
      else expect(hauteurPente(s.x, s.y)).toBe(0);
    }
  });
  it('le flanc du porche d\'entrée est une paroi pour qui est au sol', () => {
    const s = voiture(-16.5, -7, EST + Math.PI / 2, 5), a = rouler(s, relief(), 60, 0.5);
    expect(a.haut).toBeLessThan(3);
    const v = (s.y - P.y) * P.ca - (s.x - P.x) * P.sa;
    expect(v).toBeLessThan(-3.3);
  });
  it('sur la pyramide on se voit (coups, câlins) ; de part et d\'autre d\'une petite, au sol, non', () => {
    expect(sightBlocked(...lieu(-8, 0), ...lieu(-8, 1.5))).toBe(false);
    const q = PENTES[1];
    expect(sightBlocked(q.x - 7, q.y, q.x + 7, q.y)).toBe(true);
  });
});
