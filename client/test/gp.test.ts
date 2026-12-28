import { describe, expect, it } from 'vitest';
import { collideCars, DEFAULT_CAR, makeCar, stepCar, type CarInput, type CarState } from '@shared/car';
import { BARRIERE, BARRIERE_EP, BARRIERES, classement, DECOMPTE, DEPART_S, feuxAllumes, grille, LONGUEUR, nouvelleCourse, piloter, PILOTES, PISTE, PISTE_DEMI, pose, projeter, stepCourse, TOURS } from '@shared/gp';
import { laneDist, LANES, makeProps, staticGap, STATICS } from '@shared/world';
import { ARRET, COURSE, devantPorte, GIVREE, presPorte, SECRETE, TOUTES_CABINES } from '@shared/passage';

const DT = 1 / 60;
const decor = () => [...STATICS.filter(s => s.tag !== 'gp' && s.tag !== 'cabine'), ...makeProps().map(p => ({ kind: 'circle' as const, x: p.x, y: p.y, r: p.r, tag: String(p.kind) }))];

function courir(secondes: number) {
  const c = nouvelleCourse(), autos: CarState[] = c.grille.map(r => { const g = grille(r); return makeCar(g.x, g.y, g.h); });
  const inp: CarInput[] = autos.map(() => ({ steer: 0, throttle: 0, brake: 0, handbrake: false }));
  let horsPiste = 0;
  for (let i = 0; i < secondes / DT; i++) {
    autos.forEach((a, k) => stepCar(a, piloter(c, autos, k, DEFAULT_CAR, DT, inp[k]), DEFAULT_CAR, DT));
    for (let a = 0; a < autos.length; a++) for (let b = a + 1; b < autos.length; b++) collideCars(autos[a], autos[b], DEFAULT_CAR);
    stepCourse(c, autos, DT);
    for (const a of autos) horsPiste = Math.max(horsPiste, Math.abs(projeter(a.x, a.y).ecart));
  }
  return { c, autos, horsPiste };
}

describe('grand prix : le circuit', () => {
  it('une boucle de 400 à 800 m, un point par mètre, fermée', () => {
    expect(LONGUEUR).toBeGreaterThan(400); expect(LONGUEUR).toBeLessThan(800);
    PISTE.forEach((p, i) => { const q = PISTE[(i + 1) % LONGUEUR]; expect(Math.abs(Math.hypot(q.x - p.x, q.y - p.y) - 1)).toBeLessThan(0.15); });
  });
  it('rien du décor de la place sur la piste ni dans les barrières', () => {
    const d = decor(); let pire = Infinity;
    for (let s = 0; s < LONGUEUR; s++) for (let e = -PISTE_DEMI; e <= PISTE_DEMI; e += 0.5) { const p = pose(s, e); for (const o of d) pire = Math.min(pire, staticGap(o, p.x, p.y)); }
    expect(pire).toBeGreaterThan(0);
  });
  it('les barrières sont jointives : on ne sort pas de la piste, même lancé droit dessus', () => {
    STATICS.push(...BARRIERES);
    try {
      for (let s = 0; s < LONGUEUR; s += 9) for (const cote of [1, -1]) {
        const p = pose(s), a = makeCar(p.x, p.y, p.h + cote * 1.2);
        for (let i = 0; i < 90; i++) stepCar(a, { steer: 0, throttle: 1, brake: 0, handbrake: false }, DEFAULT_CAR, DT);
        expect(Math.abs(projeter(a.x, a.y).ecart), `s=${s} cote=${cote}`).toBeLessThan(PISTE_DEMI);
      }
    } finally { for (const b of BARRIERES) STATICS.splice(STATICS.indexOf(b), 1); }
  });
  it('la grille est sur l\'avenue des Champs-Élysées, à la hauteur de la cabine, en quinconce derrière la ligne', () => {
    const g = Array.from({ length: PILOTES }, (_, k) => grille(k)), cab = TOUTES_CABINES[COURSE];
    g.forEach((a, i) => {
      // dans l'axe de l'avenue (|y| < 13), à l'ouest de la place, tournée vers l'obélisque
      expect(Math.abs(a.y)).toBeLessThan(13); expect(a.x).toBeLessThan(-60); expect(Math.abs(a.h)).toBeLessThan(0.02);
      expect(DEPART_S - projeter(a.x, a.y).s).toBeCloseTo(4 + i * 3, 0);
      expect(Math.sign(projeter(a.x, a.y).ecart)).toBe(i % 2 ? -1 : 1);
      for (const b of g.slice(i + 1)) expect(Math.hypot(a.x - b.x, a.y - b.y)).toBeGreaterThan(5.5);
    });
    expect(Math.min(...g.map(a => Math.abs(a.x - cab.x)))).toBeLessThan(6);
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
    STATICS.push(...BARRIERES);
    try {
      const { c, horsPiste } = courir(150);
      expect(horsPiste).toBeLessThan(PISTE_DEMI);
      for (const p of c.pilotes) { expect(p.tour).toBe(TOURS); expect(p.meilleur).toBeGreaterThan(12); expect(p.meilleur).toBeLessThan(35); }
      expect(c.ph).toBe('fini');
      const ordre = classement(c); expect(ordre.length).toBe(PILOTES);
      for (let i = 1; i < ordre.length; i++) expect(c.pilotes[ordre[i]].fini).toBeGreaterThanOrEqual(c.pilotes[ordre[i - 1]].fini);
      console.log('classement', ordre.join(' '), 'temps', ordre.map(k => c.pilotes[k].fini.toFixed(1)).join(' '), 'meilleurs', c.pilotes.map(p => p.meilleur.toFixed(1)).join(' '));
    } finally { for (const b of BARRIERES) STATICS.splice(STATICS.indexOf(b), 1); }
  });
  it('rouler à l\'envers ne compte pas de tour', () => {
    const c = nouvelleCourse(), g = c.grille.map(r => grille(r)), autos = g.map(p => makeCar(p.x, p.y, p.h));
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
