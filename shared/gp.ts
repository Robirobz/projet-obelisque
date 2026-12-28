// Grand Prix (T733) : le circuit fermé autour de l'obélisque et les règles de la course. Pur et déterministe (ni rendu, ni
// horloge) : le tracé, les barrières (boîtes solides posées dans STATICS le temps du monde), la grille, les feux, le compte des
// tours, le classement et la conduite des concurrents. Les voitures roulent avec `stepCar`, comme toutes les autres.
import * as det from './maths';
import type { CarConfig, CarInput, CarState } from './car';
import type { StaticShape } from './world';
import { boiteAire, type ZoneSim } from './zones';

/** Demi-largeur de la piste, axe des barrières de chaque côté et leur demi-épaisseur (m). */
export const PISTE_DEMI = 4.5, BARRIERE = 5, BARRIERE_EP = 0.25;
export const TOURS = 3, PILOTES = 8;
/** Les lieux que court le circuit : chargés et gardés ouverts le temps de la course. */
export const LIEUX = ['rondpoint', 'elysees', 'georgev', 'etoile'];
/** Feux de départ : secondes de décompte avant le vert (les cinq feux s'allument un à un, un par seconde, puis s'éteignent). */
export const DECOMPTE = 6, FEUX = 5;
/** Le joueur arrivé, la course se clôt au plus tard tant de secondes après son drapeau. */
export const ATTENTE_FIN = 20;

// Les Champs-Élysées du Rond-Point à l'Étoile (T734, carte annotée de l'owner). On monte l'avenue par la chaussée nord (vers
// l'ouest, -x), on fait le tour de l'Arc dans le sens de la circulation (une longue courbe de 60 m de rayon), on redescend par la
// chaussée sud et on fait demi-tour en épingle au bord du Rond-Point. Deux chicanes à l'aller, deux au retour.
/** Axe de l'avenue et demi-écart des deux chaussées : leurs barrières tiennent entre les deux rangées d'arbres. */
export const AXE = -1.5, BRAS = 7.2;
const NORD = AXE + BRAS, SUD = AXE - BRAS;
/** Une chicane sur la chaussée d'axe y : un coup vers le terre-plein, un coup vers le trottoir, en 70 m ; `sens` : le cap (±1 en x). */
const chicane = (x: number, y: number, sens: number): [number, number][] => {
  const dedans = y > AXE ? -1 : 1;
  return [[x - 40 * sens, y], [x - 16 * sens, y + dedans * 2.2], [x + 16 * sens, y - dedans * 0.9], [x + 40 * sens, y]];
};
/** Points de passage, dans le sens de la course ; la courbe (Catmull-Rom) les traverse tous. */
const PASSAGE: readonly [number, number][] = [
  [-1000, NORD], [-1040, NORD], [-1150, NORD], ...chicane(-1300, NORD, -1), [-1450, NORD], [-1570, NORD], ...chicane(-1650, NORD, -1),
  [-1800, NORD], [-1940, 5.4], [-2010, 5.6], [-2040, 8], [-2064, 26], [-2088, 46], [-2124, 56], [-2155, 49], [-2176, 31],
  [-2185, -3], [-2176, -37], [-2155, -56], [-2124, -63], [-2088, -53], [-2064, -33], [-2040, -12], [-2010, -9], [-1940, SUD],
  [-1840, SUD], ...chicane(-1730, SUD, 1), [-1570, SUD], [-1450, SUD], ...chicane(-1300, SUD, 1), [-1150, SUD], [-1040, SUD],
  [-1000, SUD], [-986, AXE - 8.2], [-975, AXE - 5.6], [-971, AXE], [-975, AXE + 5.6], [-986, AXE + 8.2],
];

export interface Point { x: number; y: number }
function trace(): Point[] {
  const dense: Point[] = [], N = PASSAGE.length, q = (i: number): Point => { const [x, y] = PASSAGE[(i + N) % N]; return { x, y }; };
  const mel = (a: Point, b: Point, ta: number, tb: number, t: number): Point => {
    const u = (t - ta) / (tb - ta); return { x: a.x + (b.x - a.x) * u, y: a.y + (b.y - a.y) * u };
  };
  for (let i = 0; i < N; i++) {
    const p0 = q(i - 1), p1 = q(i), p2 = q(i + 1), p3 = q(i + 2), pas = (a: Point, b: Point) => Math.sqrt(det.hypot(b.x - a.x, b.y - a.y));
    const t1 = pas(p0, p1), t2 = t1 + pas(p1, p2), t3 = t2 + pas(p2, p3), n = Math.ceil(det.hypot(p2.x - p1.x, p2.y - p1.y) / 0.1);
    for (let k = 0; k < n; k++) {
      const t = t1 + (t2 - t1) * k / n, a1 = mel(p0, p1, 0, t1, t), a2 = mel(p1, p2, t1, t2, t), a3 = mel(p2, p3, t2, t3, t);
      dense.push(mel(mel(a1, a2, 0, t2, t), mel(a2, a3, t1, t3, t), t1, t2, t));
    }
  }
  // un point tous les mètres d'arc (à 10 cm près)
  let total = 0; const cumul = dense.map((p, i) => { const r = dense[(i + 1) % dense.length], c = total; total += det.hypot(r.x - p.x, r.y - p.y); return c; });
  const n = Math.round(total), out: Point[] = [];
  for (let k = 0, i = 0; k < n; k++) { const s = k * total / n; while (i < dense.length - 1 && cumul[i + 1] <= s) i++; out.push(dense[i]); }
  return out;
}
export const PISTE: Point[] = trace();
/** Longueur d'un tour (m) : un point de PISTE par mètre. */
export const LONGUEUR = PISTE.length;
const mod = (a: number) => ((a % LONGUEUR) + LONGUEUR) % LONGUEUR;

export interface Pose { x: number; y: number; h: number }
/** Point et cap de la piste à l'abscisse s, décalé de `ecart` m vers la gauche du sens de course (l'intérieur). */
export function pose(s: number, ecart = 0, out: Pose = { x: 0, y: 0, h: 0 }): Pose {
  const u = mod(s), i = Math.floor(u), f = u - i, a = PISTE[i], b = PISTE[(i + 1) % LONGUEUR];
  const dx = b.x - a.x, dy = b.y - a.y, l = det.hypot(dx, dy) || 1;
  out.x = a.x + dx * f - dy / l * ecart; out.y = a.y + dy * f + dx / l * ecart; out.h = det.atan2(dy, dx);
  return out;
}

export interface Projection { s: number; ecart: number }
/** Abscisse et écart d'un point. `indice` : abscisse du pas précédent (on cherche autour), absent : tout le tour. */
export function projeter(x: number, y: number, indice = -1, out: Projection = { s: 0, ecart: 0 }): Projection {
  const de = indice < 0 ? 0 : Math.floor(indice) - 30, n = indice < 0 ? LONGUEUR : 61;
  let bi = 0, bd = Infinity;
  for (let k = 0; k < n; k++) { const i = mod(de + k), p = PISTE[i], d = (x - p.x) ** 2 + (y - p.y) ** 2; if (d < bd) { bd = d; bi = i; } }
  const p = PISTE[bi], q = PISTE[(bi + 1) % LONGUEUR], dx = q.x - p.x, dy = q.y - p.y, l = det.hypot(dx, dy) || 1;
  const t = ((x - p.x) * dx + (y - p.y) * dy) / l;
  out.s = mod(bi + Math.max(-0.5, Math.min(0.5, t))); out.ecart = ((y - p.y) * dx - (x - p.x) * dy) / l;
  return out;
}

/** La ligne de départ et d'arrivée, en travers de la chaussée nord au-dessus du Rond-Point ; la grille est derrière elle. */
export const DEPART_S = projeter(-1100, NORD).s;
/** Case de départ du rang k (0 : la pole) : en quinconce comme en Formule 1, chaque voiture 3 m derrière la précédente, de
 *  l'autre côté ; 6 m entre deux voitures d'une même file. */
export function grille(k: number): Pose {
  return pose(DEPART_S - 4 - k * 3, k % 2 ? -2.4 : 2.4);
}

/** Un côté de barrière : des boîtes jointives (rien ne passe entre deux), longues en ligne droite, courtes en courbe. */
function chaine(e: number): StaticShape[] {
  const out: StaticShape[] = [], a: Pose = { x: 0, y: 0, h: 0 }, b: Pose = { x: 0, y: 0, h: 0 }, m: Pose = { x: 0, y: 0, h: 0 };
  for (let s = 0; s < LONGUEUR;) {
    let n = Math.min(12, LONGUEUR - s);
    pose(s, e, a);
    for (; n > 2; n -= 1) {
      pose(s + n, e, b); pose(s + n / 2, e, m);
      const dx = b.x - a.x, dy = b.y - a.y;
      if (Math.abs((m.y - a.y) * dx - (m.x - a.x) * dy) / (det.hypot(dx, dy) || 1) < 0.08) break;
    }
    pose(s + n, e, b);
    const dx = b.x - a.x, dy = b.y - a.y, l = det.hypot(dx, dy);
    out.push({ kind: 'box', x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, hw: l / 2 + 0.15, hh: BARRIERE_EP, ca: dx / l, sa: dy / l, tag: 'gp' });
    s += n;
  }
  return out;
}
export const BARRIERES: StaticShape[] = [...chaine(-BARRIERE), ...chaine(BARRIERE)];

/** L'aire où les voitures roulent le temps de la course : l'avenue et la place de l'Étoile, que leurs lieux soient
 *  ouverts ou non (les barrières tiennent la piste, rien n'y arrête une voiture). */
export const COULOIR: ZoneSim = {
  nom: 'gp-couloir', solides: [], trottoirs: [],
  aire: [boiteAire([-1495, AXE, 535, 16]), boiteAire([-2110, -3, 100, 72])],
};

export interface Pilote {
  /** Abscisse sur la piste au pas précédent, et mètres courus depuis la ligne (négatif sur la grille). */
  s: number; couru: number;
  /** Tours bouclés, chrono au début du tour en cours, meilleur tour et temps à l'arrivée (Infinity : aucun). */
  tour: number; debut: number; meilleur: number; fini: number;
  /** Adresse (0,85 à 1), écart visé quand la piste est libre, temps passé arrêté et fin d'une marche arrière. */
  adresse: number; ligne: number; bloque: number; recul: number;
}
export type Phase = 'feux' | 'course' | 'fini';
export interface Course { ph: Phase; /** secondes depuis le vert (négatif : les feux) */ t: number; pilotes: Pilote[]; /** rang de grille de chaque pilote */ grille: number[] }

// Adresse et trajectoire des sept concurrents (le pilote 0 est le joueur, qui part en queue de grille)
const ADRESSE = [1, 0.99, 0.97, 0.95, 0.93, 0.91, 0.89, 0.87], LIGNE = [0, 1.6, -0.8, 0.6, -1.8, 1, -1.4, 0.2];
const RANGS = [7, 0, 1, 2, 3, 4, 5, 6];

export function nouvelleCourse(): Course {
  const pilotes = RANGS.map((rang, k): Pilote => {
    const g = grille(rang), s = projeter(g.x, g.y).s;
    const couru = s - DEPART_S - (s > DEPART_S ? LONGUEUR : 0);
    return { s, couru, tour: 0, debut: 0, meilleur: Infinity, fini: Infinity, adresse: ADRESSE[k], ligne: LIGNE[k], bloque: 0, recul: 0 };
  });
  return { ph: 'feux', t: -DECOMPTE, pilotes, grille: RANGS.slice() };
}

const PR: Projection = { s: 0, ecart: 0 };
/** Un pas de course, après le déplacement des voitures (`autos[k]` : celle du pilote k). */
export function stepCourse(c: Course, autos: CarState[], dt: number): void {
  c.t += dt;
  if (c.ph === 'feux') { if (c.t < 0) return; c.ph = 'course'; }
  c.pilotes.forEach((p, k) => {
    const a = autos[k], n = projeter(a.x, a.y, p.s, PR);
    let d = n.s - p.s; if (d > LONGUEUR / 2) d -= LONGUEUR; else if (d < -LONGUEUR / 2) d += LONGUEUR;
    p.s = n.s; p.couru += d;
    if (p.fini === Infinity && p.couru >= (p.tour + 1) * LONGUEUR) {
      p.tour++; p.meilleur = Math.min(p.meilleur, c.t - p.debut); p.debut = c.t;
      if (p.tour >= TOURS) p.fini = c.t;
    }
  });
  const moi = c.pilotes[0];
  if (c.ph === 'course' && moi.fini !== Infinity && (c.pilotes.every(p => p.fini !== Infinity) || c.t - moi.fini >= ATTENTE_FIN)) c.ph = 'fini';
}

/** Nombre de feux rouges allumés au portique : 0 puis un de plus par seconde jusqu'à cinq, tous éteints au vert. */
export const feuxAllumes = (c: Course): number => c.ph === 'feux' ? Math.max(0, Math.min(FEUX, Math.floor(c.t + DECOMPTE))) : 0;

/** Les indices des pilotes, du premier au dernier : les arrivés par leur temps, puis les autres par mètres courus. */
export function classement(c: Course): number[] {
  const p = c.pilotes;
  return p.map((_, k) => k).sort((a, b) => p[a].fini !== p[b].fini ? p[a].fini - p[b].fini : p[b].couru - p[a].couru);
}
export const place = (c: Course, k = 0) => classement(c).indexOf(k) + 1;

/** Le tracé juste devant : vitesse à ne pas dépasser (m/s) pour le virage le plus serré des `loin` prochains mètres. */
function vitesseSure(s: number, loin: number, lat: number): number {
  let v = Infinity;
  for (let d = 0; d < loin; d += 5) {
    const a = pose(s + d, 0, A).h, b = pose(s + d + 8, 0, B).h, tourne = Math.abs(det.atan2(det.sin(b - a), det.cos(b - a)));
    if (tourne < 0.02) continue;
    // ce qu'on peut encore perdre en freinant d'ici là (15 m/s² : en deçà des freins)
    const w = lat * 8 / tourne; v = Math.min(v, Math.sqrt(w + 2 * 15 * Math.max(0, d - 4)));
  }
  return v;
}
const A: Pose = { x: 0, y: 0, h: 0 }, B: Pose = { x: 0, y: 0, h: 0 }, VISE: Pose = { x: 0, y: 0, h: 0 }, PA: Projection = { s: 0, ecart: 0 }, PB: Projection = { s: 0, ecart: 0 };

/** La conduite du concurrent k (k ≥ 1) : suivre sa ligne, lever le pied avant les virages, déboîter pour doubler, reculer s'il est coincé. */
export function piloter(c: Course, autos: CarState[], k: number, cfg: CarConfig, dt: number, out: CarInput): CarInput {
  const p = c.pilotes[k], a = autos[k], n = projeter(a.x, a.y, p.s, PA);
  out.handbrake = false; out.steer = 0; out.throttle = 0; out.brake = 0;
  if (c.ph === 'feux') return out;
  const v = a.vx * det.cos(a.h) + a.vy * det.sin(a.h);
  if (p.recul > 0) {
    p.recul -= dt; out.brake = 1; out.steer = n.ecart > 0 ? 0.6 : -0.6; return out;
  }
  p.bloque = v < 1 && c.t > 1 ? p.bloque + dt : 0;
  if (p.bloque > 1.2) { p.bloque = 0; p.recul = 1; }
  let ecart = p.ligne;
  // une voiture juste devant, à peu près sur la même ligne : on passe de l'autre côté
  for (let j = 0; j < autos.length; j++) {
    if (j === k) continue;
    const o = projeter(autos[j].x, autos[j].y, c.pilotes[j].s, PB);
    let d = o.s - n.s; if (d > LONGUEUR / 2) d -= LONGUEUR; else if (d < -LONGUEUR / 2) d += LONGUEUR;
    if (d > 0 && d < 6 + Math.max(0, v) * 0.45 && Math.abs(o.ecart - ecart) < 2.3) ecart = o.ecart > 0 ? o.ecart - 2.6 : o.ecart + 2.6;
  }
  ecart = Math.max(-2.9, Math.min(2.9, ecart));
  const vise = pose(n.s + 5 + Math.max(0, v) * 0.35, ecart, VISE);
  const cap = det.atan2(vise.y - a.y, vise.x - a.x) - a.h, angle = det.atan2(det.sin(cap), det.cos(cap));
  // l'angle de roues qui mène au point visé, rapporté à ce que le volant permet à cette vitesse
  const l = Math.max(3, det.hypot(vise.x - a.x, vise.y - a.y)), roues = det.atan2(2 * cfg.wheelbase * det.sin(angle), l);
  out.steer = Math.max(-1, Math.min(1, roues * (1 + Math.abs(v) / cfg.steerFalloff) / cfg.steerMax));
  // après l'arrivée, on fait son tour d'honneur au pas
  const sure = p.fini !== Infinity ? 9 : Math.min(cfg.maxSpeed * (0.62 + 0.3 * p.adresse), vitesseSure(n.s, 130, 15 * p.adresse * p.adresse));
  if (v < sure) out.throttle = Math.min(1, p.adresse + 0.02); else if (v > sure + 1.5) out.brake = Math.min(1, (v - sure) / 6);
  return out;
}
