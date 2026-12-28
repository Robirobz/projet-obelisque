import * as THREE from 'three';
import { garderZones, zonesGardees } from '../src/zones/zones';
import { decorGp } from '../src/decor/gp';
import { describe, expect, it } from 'vitest';
import { collideCars, F1_CAR, makeCar, stepCar, type CarInput, type CarState } from '@shared/car';
import { AXE, BARRIERE, BARRIERE_EP, BARRIERES, COULOIR, LIEUX, classement, DECOMPTE, DEPART_S, feuxAllumes, grille, LONGUEUR, nouvelleCourse, piloter, PILOTES, PISTE, PISTE_DEMI, pose, projeter, stepCourse, TOURS } from '@shared/gp';
import { laneDist, LANES, makeProps, staticGap, STATICS } from '@shared/world';
import { inscrire, desinscrire, horsAire, ZONES, nomPaquet } from '@shared/zones';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';
import { ARRET, COURSE, devantPorte, GIVREE, presPorte, SECRETE, TOUTES_CABINES } from '@shared/passage';

const DT = 1 / 60;
const textes = import.meta.glob('../public/zones/*.txt', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
const decor = () => [...STATICS.filter(s => s.tag !== 'gp' && s.tag !== 'cabine'), ...makeProps().map(p => ({ kind: 'circle' as const, x: p.x, y: p.y, r: p.r, tag: String(p.kind) }))];

function courir(secondes: number) {
  const c = nouvelleCourse(), autos: CarState[] = c.grille.map(r => { const g = grille(r); return makeCar(g.x, g.y, g.h); });
  const inp: CarInput[] = autos.map(() => ({ steer: 0, throttle: 0, brake: 0, handbrake: false }));
  let horsPiste = 0;
  // l'aire de course : sans elle, stepCar ramène les voitures sur la place
  inscrire(COULOIR);
  for (let i = 0; i < secondes / DT; i++) {
    autos.forEach((a, k) => stepCar(a, piloter(c, autos, k, F1_CAR, DT, inp[k]), F1_CAR, DT));
    for (let a = 0; a < autos.length; a++) for (let b = a + 1; b < autos.length; b++) collideCars(autos[a], autos[b], F1_CAR);
    stepCourse(c, autos, DT);
    for (const a of autos) horsPiste = Math.max(horsPiste, Math.abs(projeter(a.x, a.y).ecart));
  }
  desinscrire(COULOIR.nom);
  return { c, autos, horsPiste };
}

describe('grand prix : le circuit', () => {
  it('une boucle de 2 à 3 km sur les Champs-Élysées, un point par mètre, fermée', () => {
    expect(LONGUEUR).toBeGreaterThan(2000); expect(LONGUEUR).toBeLessThan(3000);
    PISTE.forEach((p, i) => { const q = PISTE[(i + 1) % LONGUEUR]; expect(Math.abs(Math.hypot(q.x - p.x, q.y - p.y) - 1)).toBeLessThan(0.15); });
    // du Rond-Point (x ≈ -900) au tour de l'Arc (x ≈ -2185), et tout l'Arc est contourné
    const xs = PISTE.map(p => p.x), ys = PISTE.map(p => p.y);
    expect(Math.max(...xs)).toBeLessThan(-960); expect(Math.min(...xs)).toBeLessThan(-2175);
    expect(Math.max(...ys)).toBeGreaterThan(50); expect(Math.min(...ys)).toBeLessThan(-55);
  });
  it('de longs virages : autour de l\'Arc, le cap tourne d\'au moins un demi-tour sur 250 m sans jamais serrer à moins de 20 m de rayon', () => {
    const cap = (i: number) => pose(i).h, tourne = (a: number, b: number) => Math.atan2(Math.sin(b - a), Math.cos(b - a));
    let large = 0;
    for (let s = 0; s < LONGUEUR; s += 5) {
      if (PISTE[s].x > -2030) continue;
      let t = 0; for (let k = 0; k < 250; k += 5) { const d = tourne(cap(s + k), cap(s + k + 5)); t += d; expect(Math.abs(d), `s=${s + k}`).toBeLessThan(5 / 20); }
      large = Math.max(large, Math.abs(t));
    }
    expect(large).toBeGreaterThan(Math.PI);
  });
  it('rien des quatre lieux traversés (arbres, bancs, potelets, bassins) sur la piste', async () => {
    const solides = [];
    for (const n of LIEUX) { const cat = ZONES.find(z => z.nom === n)!; solides.push(...lirePaquet(await decompresser(deBase64(textes[`../public/zones/${nomPaquet(cat)}`])), cat).sim.solides); }
    expect(solides.length).toBeGreaterThan(1500);
    let pire = Infinity;
    for (const o of solides) pire = Math.min(pire, Math.abs(projeter(o.x, o.y).ecart) - (o.kind === 'circle' ? o.r : Math.min(o.hw, o.hh)));
    expect(pire).toBeGreaterThan(PISTE_DEMI);
  });
  it('l\'aire de course contient toute la piste, que les lieux soient ouverts ou non', () => {
    inscrire(COULOIR);
    try { for (let s = 0; s < LONGUEUR; s += 2) for (const e of [-PISTE_DEMI, PISTE_DEMI]) { const p = pose(s, e); expect(horsAire(p.x, p.y, 1), `s=${s}`).toBeLessThanOrEqual(0); } }
    finally { desinscrire(COULOIR.nom); }
  });
  it('rien du décor de la place sur la piste ni dans les barrières', () => {
    const d = decor(); let pire = Infinity;
    for (let s = 0; s < LONGUEUR; s++) for (let e = -PISTE_DEMI; e <= PISTE_DEMI; e += 0.5) { const p = pose(s, e); for (const o of d) pire = Math.min(pire, staticGap(o, p.x, p.y)); }
    expect(pire).toBeGreaterThan(0);
  });
  it('les barrières sont jointives : on ne sort pas de la piste, même lancé droit dessus', () => {
    STATICS.push(...BARRIERES); inscrire(COULOIR);
    try {
      for (let s = 0; s < LONGUEUR; s += 23) for (const cote of [1, -1]) {
        const p = pose(s), a = makeCar(p.x, p.y, p.h + cote * 1.2);
        for (let i = 0; i < 90; i++) stepCar(a, { steer: 0, throttle: 1, brake: 0, handbrake: false }, F1_CAR, DT);
        expect(Math.abs(projeter(a.x, a.y).ecart), `s=${s} cote=${cote}`).toBeLessThan(PISTE_DEMI);
      }
    } finally { desinscrire(COULOIR.nom); for (const b of BARRIERES) STATICS.splice(STATICS.indexOf(b), 1); }
  });
  it('la grille est sur la chaussée nord de l\'avenue, au-dessus du Rond-Point, en quinconce derrière la ligne', () => {
    const g = Array.from({ length: PILOTES }, (_, k) => grille(k));
    g.forEach((a, i) => {
      expect(Math.abs(a.y - AXE)).toBeLessThan(13); expect(a.x).toBeLessThan(-1050); expect(Math.abs(Math.abs(a.h) - Math.PI)).toBeLessThan(0.05);
      expect(DEPART_S - projeter(a.x, a.y).s).toBeCloseTo(4 + i * 3, 0);
      expect(Math.sign(projeter(a.x, a.y).ecart)).toBe(i % 2 ? -1 : 1);
      for (const b of g.slice(i + 1)) expect(Math.hypot(a.x - b.x, a.y - b.y)).toBeGreaterThan(5.5);
    });
  });
  it('les barrières laissent la cabine dehors', () => {
    for (const b of BARRIERES) expect(staticGap(b, cab.x, cab.y)).toBeGreaterThan(0.6);
    expect(Math.abs(projeter(cab.x, cab.y).ecart)).toBeGreaterThan(BARRIERE + BARRIERE_EP + 0.6);
  });
});
const cab = TOUTES_CABINES[COURSE];

describe('grand prix : la course', () => {
  it('les cinq feux s\'allument un à un puis s\'éteignent au vert', () => {
    const c = nouvelleCourse(), g = c.grille.map(r => grille(r)), autos = g.map(p => makeCar(p.x, p.y, p.h)), vus = [feuxAllumes(c)];
    for (let i = 0; i < (DECOMPTE + 1) / DT; i++) { stepCourse(c, autos, DT); const n = feuxAllumes(c); if (n !== vus[vus.length - 1]) vus.push(n); }
    expect(vus).toEqual([0, 1, 2, 3, 4, 5, 0]); expect(c.ph).toBe('course');
  });
  it('rien ne bouge avant le vert', () => {
    const { autos } = courir(DECOMPTE - 0.1);
    autos.forEach((a, k) => { const g = grille(nouvelleCourse().grille[k]); expect(Math.hypot(a.x - g.x, a.y - g.y)).toBeLessThan(0.01); });
  });
  it('les concurrents bouclent les trois tours sans sortir de la piste, dans le désordre de leur adresse', () => {
    STATICS.push(...BARRIERES); inscrire(COULOIR);
    try {
      const { c, horsPiste } = courir(400);
      expect(horsPiste).toBeLessThan(PISTE_DEMI);
      for (const p of c.pilotes) { expect(p.tour).toBe(TOURS); expect(p.meilleur).toBeGreaterThan(45); expect(p.meilleur).toBeLessThan(90); }
      expect(c.ph).toBe('fini');
      const ordre = classement(c); expect(ordre.length).toBe(PILOTES);
      for (let i = 1; i < ordre.length; i++) expect(c.pilotes[ordre[i]].fini).toBeGreaterThanOrEqual(c.pilotes[ordre[i - 1]].fini);
      console.log('classement', ordre.join(' '), 'temps', ordre.map(k => c.pilotes[k].fini.toFixed(1)).join(' '), 'meilleurs', c.pilotes.map(p => p.meilleur.toFixed(1)).join(' '));
    } finally { desinscrire(COULOIR.nom); for (const b of BARRIERES) STATICS.splice(STATICS.indexOf(b), 1); }
  });
  it('rouler à l\'envers ne compte pas de tour', () => {
    const c = nouvelleCourse(), g = c.grille.map(r => grille(r)), autos = g.map(p => makeCar(p.x, p.y, p.h));
    // passés les feux : avant le vert, la course ne suit personne
    stepCourse(c, autos, DECOMPTE);
    let s = c.pilotes[0].s;
    for (let i = 0; i < 2000; i++) { s -= 0.5; const p = pose(s); autos[0].x = p.x; autos[0].y = p.y; stepCourse(c, autos, DT); }
    expect(c.pilotes[0].tour).toBe(0); expect(c.pilotes[0].couru).toBeLessThan(0);
  });
});

describe('grand prix : la cabine', () => {
  const c = TOUTES_CABINES[COURSE];
  it('au bas des Champs-Élysées, hors des voies, porte et abord dégagés', () => {
    expect(c.x).toBeLessThan(-85);
    expect(Math.min(...LANES.map(l => laneDist(l, c.x, c.y)))).toBeGreaterThan(3);
    const autres = [...STATICS.filter(s => !(s.kind === 'circle' && s.x === c.x && s.y === c.y)), ...decor()];
    for (const d of [0.1, ARRET, 1.6, 2.6]) { const p = devantPorte(c, d); for (const o of autres) expect(staticGap(o, p.x, p.y), o.tag).toBeGreaterThan(0.4); }
    expect(presPorte(devantPorte(c, ARRET).x, devantPorte(c, ARRET).y, COURSE)).toBe(true);
    for (const i of [SECRETE, GIVREE]) expect(presPorte(devantPorte(c, ARRET).x, devantPorte(c, ARRET).y, i)).toBe(false);
  });
  it('elle est solide', () => expect(STATICS.some(s => s.tag === 'cabine' && s.x === c.x && s.y === c.y)).toBe(true));
});

describe('grand prix : les lieux', () => {
  it('garde les quatre lieux de la course tant qu\'elle dure, et les rend ensuite', () => {
    expect(zonesGardees()).toBe(false);
    garderZones(LIEUX); expect(zonesGardees()).toBe(true);
    garderZones([]); expect(zonesGardees()).toBe(false);
  });
  it('le décor de la course n\'est pas pris pour une pièce de la place (que les lieux cessent de dessiner)', () => {
    const scene = new THREE.Scene(); decorGp(scene);
    for (const nom of ['gp-circuit', 'gp-feux']) expect(scene.getObjectByName(nom)!.userData.mobile, nom).toBe(true);
  });
});
