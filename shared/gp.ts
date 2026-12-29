// Grand Prix (T733) : le circuit fermé autour de l'obélisque et les règles de la course. Pur et déterministe (ni rendu, ni
// horloge) : le tracé, les barrières (boîtes solides posées dans STATICS le temps du monde), la grille, les feux, le compte des
// tours, le classement et la conduite des concurrents. Les voitures roulent avec `stepCar`, comme toutes les autres.
import * as det from './maths';
import type { CarConfig, CarInput, CarState } from './car';
import type { BoxShape } from './world';
import { boiteAire, type ZoneSim } from './zones';

/** Demi-largeur de la piste, axe des barrières de chaque côté et leur demi-épaisseur (m). */
export const PISTE_DEMI = 4.5, BARRIERE = 5, BARRIERE_EP = 0.25;
export const TOURS = 3, PILOTES = 8;
/** Les lieux que court le circuit : chargés et gardés ouverts le temps de la course. */
export const LIEUX = ['rondpoint', 'elysees', 'georgev', 'etoile'];
/** Feux de départ : secondes de décompte avant le vert (les cinq feux s'allument un à un, un par seconde, puis s'éteignent). */
/** T736b : attente des lieux (s de jeu) au bout de laquelle la course part sans ceux qui manquent, et combien il en faut alors au moins :
 *  avec moins de la moitié du décor, on roulerait dans le blanc (T735). */
export const ATTENTE_LIEUX = 45, LIEUX_MIN = 2;
/** La course peut partir : tous ses lieux sont là, ou l'attente est finie et il y en a assez. */
export const peutPartir = (prets: number, attente: number): boolean => prets >= LIEUX.length || (attente >= ATTENTE_LIEUX && prets >= LIEUX_MIN);
/** Ce que l'écran dit pendant l'attente : le titre et la ligne dessous (`souci` : le dernier échec, '' si aucun). */
export function texteAttente(prets: number, attente: number, souci: string): [string, string] {
  const reste = Math.ceil(ATTENTE_LIEUX - attente), fin = souci && ` (${souci})`;
  return reste > 0 ? [`CIRCUIT ${prets}/${LIEUX.length}`, `Chargement du décor, encore ${reste} s au plus${fin}`]
    : ['CIRCUIT INDISPONIBLE', `Le décor n'arrive pas : revenez à Paris, ou patientez, il est redemandé${fin}`];
}
export const DECOMPTE = 6, FEUX = 5;
/** Le joueur arrivé, la course se clôt au plus tard tant de secondes après son drapeau. */
export const ATTENTE_FIN = 20;

// Les Champs-Élysées du Rond-Point à l'Étoile (carte annotée de l'owner), à vrais virages depuis T735 : l'aller et le retour ne
// tiennent plus chacun sur sa chaussée, ils serpentent ensemble d'une façade à l'autre. La course dégage son couloir (arbres,
// bancs, lampadaires : client/src/zones/deblai.ts) ; ce qui ne se déplace pas (façades, kiosques, bassins, l'Arc) reste dehors.
/** Axe de l'avenue ; les deux sens se suivent à deux fois BRAS l'un de l'autre, barrières dos à dos. */
export const AXE = -1.5, BRAS = 5.6;
type Sommet = readonly [x: number, y: number, rayon: number];
/** Là où l'aller et le retour serpentent ensemble : les sommets de la ligne à mi-chemin des deux, du Rond-Point vers l'Étoile. */
const SERPENT: readonly Sommet[] = [
  [-1150, AXE, 45], [-1190, 16.5, 48], [-1262, -18, 58], [-1332, 16, 58], [-1394, -17.5, 45], [-1432, -17.5, 24], [-1458, AXE, 24],
];
/** Les mêmes sommets pour un des deux sens, à `e` m de la ligne ; le rayon change d'autant. */
const longe = (e: number): Sommet[] => SERPENT.map(([x, y, r], i): Sommet => {
  const a = SERPENT[i - 1] ?? [x + 1, y], b = SERPENT[i + 1] ?? [x - 1, y], la = det.hypot(x - a[0], y - a[1]), lb = det.hypot(b[0] - x, b[1] - y);
  const ux = (x - a[0]) / la, uy = (y - a[1]) / la, vx = (b[0] - x) / lb, vy = (b[1] - y) / lb, k = e / (1 + ux * vx + uy * vy);
  return [x + (uy + vy) * k, y - (ux + vx) * k, r + e * Math.sign(ux * vy - uy * vx)];
});
/** Sommets du tracé, dans le sens de la course (contraire des aiguilles). */
const SOMMETS: readonly Sommet[] = [
  // la ligne droite de départ, puis les grandes courbes d'un trottoir à l'autre et une chicane serrée
  ...longe(BRAS),
  // la ligne droite, puis le trottoir nord : droite-gauche, chicane, longue courbe
  [-1612, AXE + BRAS, 32], [-1644, 23, 30], [-1690, 23, 28], [-1716, 2.5, 28], [-1775, 2.5, 60], [-1835, 22, 55], [-1895, AXE + BRAS, 60],
  // l'Étoile : on s'ouvre vers le nord, longue courbe, chicane derrière l'Arc, seconde courbe qui se referme
  [-2012, AXE + BRAS, 60], [-2080, 70, 60], [-2150, 72, 45], [-2199, 22, 23], [-2176, -4.5, 16], [-2197, -32, 25], [-2160, -76, 40], [-2085, -76, 60], [-2015, AXE - BRAS, 60],
  // le retour par le trottoir sud : longue courbe, chicane, ligne droite
  [-1880, AXE - BRAS, 60], [-1815, -24, 70], [-1680, -24, 30], [-1655, AXE - BRAS, 28], [-1630, AXE - BRAS, 28], [-1606, -22, 28], [-1570, -22, 30], [-1540, AXE - BRAS, 32],
  ...longe(-BRAS).reverse(),
  // l'épingle du Rond-Point, en goutte autour de son centre
  [-938, AXE - BRAS, 40], [-908, -19, 16], [-878, -18.5, 15], [-877, 15.5, 15], [-908, 16, 16], [-938, AXE + BRAS, 40],
];

export interface Point { x: number; y: number }
function trace(): Point[] {
  const N = SOMMETS.length, dense: Point[] = [], som = (i: number) => SOMMETS[(i + N) % N];
  // chaque sommet est remplacé par l'arc de son rayon, tangent aux deux côtés ; les côtés restent droits entre deux arcs
  for (let i = 0; i < N; i++) {
    const [ax, ay] = som(i - 1), [bx, by, r] = som(i), [cx, cy] = som(i + 1);
    const la = det.hypot(bx - ax, by - ay), lb = det.hypot(cx - bx, cy - by), ux = (bx - ax) / la, uy = (by - ay) / la, vx = (cx - bx) / lb, vy = (cy - by) / lb;
    const angle = det.atan2(ux * vy - uy * vx, ux * vx + uy * vy), t = r * Math.abs(det.sin(angle)) / (1 + det.cos(angle)), cote = Math.sign(angle);
    const ox = bx - ux * t - uy * r * cote, oy = by - uy * t + ux * r * cote, n = Math.max(1, Math.ceil(r * Math.abs(angle) / 0.2));
    for (let k = 0; k <= n; k++) { const a = angle * k / n, c = det.cos(a), s = det.sin(a), px = uy * r * cote, py = -ux * r * cote; dense.push({ x: ox + px * c - py * s, y: oy + px * s + py * c }); }
  }
  // un point tous les mètres d'arc
  const cumul: number[] = []; let total = 0;
  dense.forEach((p, i) => { const q = dense[(i + 1) % dense.length]; cumul.push(total); total += det.hypot(q.x - p.x, q.y - p.y); });
  const n = Math.round(total); let pts: Point[] = [];
  for (let k = 0, i = 0; k < n; k++) {
    const s = k * total / n; while (i < dense.length - 1 && cumul[i + 1] <= s) i++;
    const p = dense[i], q = dense[(i + 1) % dense.length], f = (s - cumul[i]) / (((i + 1 < dense.length ? cumul[i + 1] : total) - cumul[i]) || 1);
    pts.push({ x: p.x + (q.x - p.x) * f, y: p.y + (q.y - p.y) * f });
  }
  // la courbure entre et sort des virages en une dizaine de mètres au lieu de sauter
  for (let passe = 0; passe < 2; passe++) {
    const L = 5, avant = pts;
    pts = avant.map((_, k) => { let x = 0, y = 0; for (let j = -L; j <= L; j++) { const p = avant[(k + j + n) % n]; x += p.x; y += p.y; } return { x: x / (2 * L + 1), y: y / (2 * L + 1) }; });
  }
  return pts;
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

/** Courbure signée (1/m, positive à gauche) autour de l'abscisse s, prise sur 12 m. */
export function courbure(s: number): number {
  const a = pose(s - 6, 0, A).h, b = pose(s + 6, 0, B).h;
  return det.atan2(det.sin(b - a), det.cos(b - a)) / 12;
}

// Le point de piste le plus proche, par case de 2 m, à moins de PROCHE m de l'axe
const CASE = 2, PROCHE = 12, GX = -2240, GY = -110, GL = 700, GH = 110;
let cases: Int16Array | null = null;
/** Distance (m) à l'axe de la piste ; Infinity au-delà de 10 m. Sert à dégager le couloir (client/src/zones/deblai.ts). */
export function distancePiste(x: number, y: number): number {
  if (!cases) {
    cases = new Int16Array(GL * GH).fill(-1); const d2 = new Float32Array(GL * GH).fill(Infinity), n = PROCHE / CASE;
    PISTE.forEach((p, k) => {
      const ci = Math.floor((p.x - GX) / CASE), cj = Math.floor((p.y - GY) / CASE);
      for (let j = Math.max(0, cj - n); j <= Math.min(GH - 1, cj + n); j++) for (let i = Math.max(0, ci - n); i <= Math.min(GL - 1, ci + n); i++) {
        const d = (GX + (i + 0.5) * CASE - p.x) ** 2 + (GY + (j + 0.5) * CASE - p.y) ** 2, c = j * GL + i;
        if (d < d2[c]) { d2[c] = d; cases![c] = k; }
      }
    });
  }
  // les neuf cases autour : au creux d'un virage serré, le point le plus proche du centre de la case n'est pas celui de (x, y)
  const ci = Math.floor((x - GX) / CASE), cj = Math.floor((y - GY) / CASE); let m = Infinity;
  for (let j = Math.max(0, cj - 1); j <= Math.min(GH - 1, cj + 1); j++) for (let i = Math.max(0, ci - 1); i <= Math.min(GL - 1, ci + 1); i++) {
    const k = cases[j * GL + i]; if (k < 0) continue;
    for (let q = -3; q <= 3; q++) { const p = PISTE[mod(k + q)]; m = Math.min(m, (x - p.x) ** 2 + (y - p.y) ** 2); }
  }
  return m > 100 ? Infinity : Math.sqrt(m);
}

/** La ligne de départ et d'arrivée, en travers de la chaussée nord au-dessus du Rond-Point ; la grille est derrière elle. */
export const DEPART_S = projeter(-1080, AXE + BRAS).s;
/** Case de départ du rang k (0 : la pole) : en quinconce comme en Formule 1, chaque voiture 3 m derrière la précédente, de
 *  l'autre côté ; 6 m entre deux voitures d'une même file. */
export function grille(k: number): Pose {
  return pose(DEPART_S - 4 - k * 3, k % 2 ? -2.4 : 2.4);
}

/** Un tronçon de barrière : sa boîte solide, l'abscisse de son milieu et son côté (1 : à gauche de la course). */
export interface Troncon { s: number; cote: number; boite: BoxShape }
/** Un côté de barrière : des boîtes jointives (rien ne passe entre deux), longues en ligne droite, courtes en courbe. */
function chaine(e: number): Troncon[] {
  const out: Troncon[] = [], a: Pose = { x: 0, y: 0, h: 0 }, b: Pose = { x: 0, y: 0, h: 0 }, m: Pose = { x: 0, y: 0, h: 0 };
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
    out.push({ s: s + n / 2, cote: Math.sign(e), boite: { kind: 'box', x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, hw: l / 2 + 0.15, hh: BARRIERE_EP, ca: dx / l, sa: dy / l, tag: 'gp' } });
    s += n;
  }
  return out;
}
export const TRONCONS: Troncon[] = [...chaine(-BARRIERE), ...chaine(BARRIERE)];
export const BARRIERES: BoxShape[] = TRONCONS.map(t => t.boite);

/** L'aire où les voitures roulent le temps de la course : l'avenue et la place de l'Étoile, que leurs lieux soient
 *  ouverts ou non (les barrières tiennent la piste, rien n'y arrête une voiture). */
export const COULOIR: ZoneSim = {
  nom: 'gp-couloir', solides: [], trottoirs: [],
  aire: [boiteAire([-1445, -1, 595, 33]), boiteAire([-2122, -3.5, 95, 92])],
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
/** Ce que la courbe tire un concurrent vers l'intérieur, au plus (m). */
const CORDE = 1.6;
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
/** Un pas de course, après le déplacement des voitures (`autos[k]` : celle du pilote k). `pret` : les lieux du circuit sont là ; sans
 *  eux le décompte ne commence pas (T735 : la course partait au bout de 45 s, dans un monde blanc). */
export function stepCourse(c: Course, autos: CarState[], dt: number, pret = true): void {
  if (c.ph === 'feux' && !pret) { c.t = -DECOMPTE; return; }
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
  // sa ligne, tirée vers la corde de la courbe où il entre
  const k0 = courbure(n.s + 8);
  let ecart = p.ligne * 0.7 + Math.max(-CORDE, Math.min(CORDE, k0 * 80));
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
