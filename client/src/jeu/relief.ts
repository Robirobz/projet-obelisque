// T594 : côté jeu des surfaces en pente (règles : shared/pentes.ts). Moi à pied ou sur un engin, les voitures que ce téléphone
// simule, ce qu'on voit de celles et de ceux des autres, et les effets d'une retombée. La hauteur des autres ne voyage pas : chaque
// téléphone la lit sous leur position (une voiture envoie la sienne en vol, dans les champs du looping).
import { atan2, cos, hypot, sin } from '@shared/maths';
import { planer, reliefAuto } from '@shared/car';
import { gradientPente, hauteurPente, pasRelief, razRelief, relief, type Gradient, type Relief } from '@shared/pentes';
import type { Pose } from '../people';
import { thud } from '../audio';
import { cars, DT, fx, meBody, walker } from './monde';
import { carOf } from '../tuning';
import { setShake, shake, nowMs } from './etat';
import { maTrott } from './trottinette';

/** Part du pas à pied qui avance à plat sur une pente. */
const PENTE_PIED = 0.65;
/** Arrivée sur la surface (m/s) à partir de laquelle on l'entend et la voit. */
const CHOC_RETOMBEE = 3;
const pied = relief(), gr: Gradient = { gx: 0, gy: 0 };
let porte = false;

/** Suis-je en l'air au-dessus d'une pente ou d'un envol ? */
export const enVol = (): boolean => pied.air || maTrott.rel.air;
/** Ma hauteur sur une pente ou au-dessus (m). */
export const maPente = (): number => walker.z ?? 0;

function retombee(x: number, y: number, z: number, choc: number): void {
  if (choc < CHOC_RETOMBEE) return;
  thud(Math.min(1, choc / 12)); setShake(Math.max(shake, Math.min(0.8, choc / 18)));
  for (let k = 0; k < 4; k++) fx.puff(x + cos(k * 1.6) * 0.9, y + sin(k * 1.6) * 0.9, nowMs, z);
}

/** Après mon pas, parti de (x0, y0). `roule` : sur un engin, qui a déjà fait son pas vertical. */
export function pasPied(x0: number, y0: number, roule: boolean): void {
  if (meBody.fly.ph !== 0) { walker.z = 0; razRelief(pied); porte = false; return; }
  if (roule) {
    walker.z = maTrott.rel.z; razRelief(pied); pied.z = maTrott.rel.z;
    retombee(walker.x, walker.y, maTrott.rel.z, maTrott.rel.choc); maTrott.rel.choc = 0;
  } else {
    if (walker.z !== pied.z) { razRelief(pied); pied.z = walker.z ?? 0; }
    if (!pied.air && hauteurPente(x0, y0) > 0) { walker.x = x0 + (walker.x - x0) * PENTE_PIED; walker.y = y0 + (walker.y - y0) * PENTE_PIED; }
    if (pied.z > 0 || hauteurPente(walker.x, walker.y) > 0) { pasRelief(pied, walker, x0, y0, false, DT); retombee(walker.x, walker.y, pied.z, pied.choc); }
    walker.z = pied.z;
  }
  // tout ce qui lit la hauteur d'un corps debout sur un dessus (niveaux des gestes, caméra, dessin, noms) lit celle-là
  const z = walker.z ?? 0;
  if (z > 0.02) { meBody.fly.alt = meBody.sur = z; porte = true; }
  else if (porte) { meBody.fly.alt = meBody.sur = 0; porte = false; }
}

type Auto = (typeof cars)[number];
const reliefs = new WeakMap<Auto, Relief>();
/** La hauteur de la voiture `c` sur une pente ou en l'air. */
export function reliefDe(c: Auto): Relief { let r = reliefs.get(c); if (!r) reliefs.set(c, r = relief()); return r; }
/** Avant stepCar : en l'air, elle plane et rien d'autre ne la mène. Vrai dans ce cas. */
export function pasEnVol(c: Auto, i: number): boolean {
  if (!reliefs.get(c)?.air) return false;
  planer(c.s, carOf(i), DT);
  return true;
}
/** Après le pas d'une voiture simulée ici : sa hauteur, la pente qui la retient, l'envol et la retombée. */
export function suivreRelief(c: Auto, menee: boolean): void {
  const s = c.s, r = reliefDe(c);
  if (r.z === 0 && !r.air && hauteurPente(s.x, s.y) === 0) { if (c.pose.r) poser(c, r, 0, 0); return; }
  if (reliefAuto(s, r, c.px, c.py, menee, DT)) {
    retombee(s.x, s.y, r.z, r.choc);
    // la caisse plonge sur ses ressorts, puis se relève
    if (r.choc >= CHOC_RETOMBEE) c.pitch = -Math.min(0.12, r.choc * 0.008);
  }
  if (r.air) poser(c, r, atan2(r.vz, Math.max(4, hypot(s.vx, s.vy))), 0);
  else { gradientPente(s.x, s.y, gr); inclinaison(gr, s.h); poser(c, r, vu.p, vu.r); }
}
const vu = { p: 0, r: 0 };
/** Cabré (nez en l'air) et roulis d'une caisse de cap h sur la pente `g`. */
export function inclinaison(g: Gradient, h: number): typeof vu {
  const f = g.gx * cos(h) + g.gy * sin(h), d = g.gx * sin(h) - g.gy * cos(h);
  vu.p = Math.atan(f); vu.r = -Math.atan(d * cos(vu.p));
  return vu;
}
// la pose rejoint la surface en un dixième de seconde : aucun saut d'une face à l'autre
function poser(c: Auto, r: Relief, p: number, roulis: number): void {
  const o = c.pose, k = Math.min(1, 12 * DT);
  if (r.z === 0 && !o.p && !o.r && !o.z) return;
  o.z0 = o.z; o.p0 = o.p; o.z = r.z;
  o.p += (p - o.p) * k; o.r = (o.r ?? 0) + (roulis - (o.r ?? 0)) * k;
  if (r.z === 0 && Math.abs(o.p) < 0.002 && Math.abs(o.r) < 0.002) o.p = o.r = 0;
}
/** La voiture d'un autre joueur : posée sur la pente, ou en vol à la hauteur `cz` qu'il envoie (le serveur la borne à 17 m). */
export function poseDistante(c: Auto, cz: number, cp: number): void {
  const r = reliefs.get(c); if (r) razRelief(r);
  const h = hauteurPente(c.s.x, c.s.y); if (h === 0 && cz === 0) return;
  const sol = cz <= h + 0.1 || h > 16.9 && cz > 16.9;
  c.pose.z = c.pose.z0 = sol ? h : cz;
  if (!sol) { c.pose.p = c.pose.p0 = cp; return; }
  gradientPente(c.s.x, c.s.y, gr); inclinaison(gr, c.s.h);
  c.pose.p = c.pose.p0 = vu.p; c.pose.r = vu.r;
}
/** Hauteur, sous ses pieds, d'un autre joueur à pied ou sur un engin. */
export const solDe = (r: { m: number; x: number; y: number }): number => r.m === 0 ? hauteurPente(r.x, r.y) : 0;

/** Le dessin d'un corps en (x, y), pieds à `z` : ombre sur la surface, jambes selon sa pente. */
export function surPente(q: Pose, x: number, y: number, z: number, saut = 0): Pose {
  const h = hauteurPente(x, y); if (h === 0 && z === 0) return q;
  q.floor = (q.floor ?? 0) + h; q.lift = Math.max(0, z - h) + saut;
  if (h > 0 && z - h < 0.05 && !q.trott) { gradientPente(x, y, gr); if (gr.gx || gr.gy) q.pente = { dz: 0, gx: gr.gx, gy: gr.gy }; }
  return q;
}

let leve = 0;
/** La caméra monte avec le sujet (voiture à la hauteur `z`) et ne passe jamais sous la surface ; sans à-coup, à `dt` s près. */
export function camPente(pos: { x: number; y: number; z: number }, vise: { y: number }, z: number, dt: number): void {
  const h = hauteurPente(pos.x, -pos.z), but = Math.max(z, h > 0 ? h + 1.5 - pos.y : 0);
  leve += (but - leve) * Math.min(1, dt * 8);
  if (leve < 0.01 && but === 0) { leve = 0; return; }
  pos.y += leve; vise.y += z > 0 ? leve : 0;
}
