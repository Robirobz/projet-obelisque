// T594 : les surfaces en pente où l'on marche et roule (les pyramides du Louvre). Une surface est une donnée ; la hauteur et la
// pente en un point, puis le pas vertical d'un corps ou d'un engin (suivi, envol, retombée), sont communs à tous et déterministes,
// sans rendu. Pour un autre lieu : une entrée de plus dans PENTES, et le solide de son pied porte l'étiquette d'une surface.
import * as det from './maths';
import { G } from './looping';

/** Pyramide à base carrée : centre, angle (cosinus, sinus), demi-côté, hauteur du pied et montée jusqu'à la pointe (m) ;
 *  `porche` : toit plat d'une entrée, [u0, u1, demi-largeur, hauteur] dans le repère de la pyramide. */
export interface Pente { x: number; y: number; ca: number; sa: number; demi: number; bas: number; haut: number; porche?: readonly [number, number, number, number] }
/** Cotes de tools/lieux/commun/pyramide_louvre.py (pentes.test.ts les confronte au paquet du Louvre). */
const petite = (x: number, y: number): Pente => ({ x, y, ca: 0.766, sa: -0.6428, demi: 3.95, bas: 0.35, haut: 4.9 });
export const PENTES: readonly Pente[] = [
  { x: 1189.2, y: 23.4, ca: 0.9962, sa: 0.0872, demi: 17.7, bas: 0.28, haut: 21.32, porche: [-18.15, -14.8, 3.42, 3.42] },
  petite(1185.23, 68.83), petite(1193.17, -22.03), petite(1234.83, 27.39),
];
/** Étiquette du solide qui ferme le pied d'une surface pour qui ne peut pas y aller (promeneurs, circulation). */
export const estPente = (tag: string): boolean => tag === 'zone-pyramide';

/** Au-delà (m), un saut de hauteur en un pas n'est pas une pente mais une paroi : on ne la monte pas. */
const MUR = 0.6;
/** Plus lentement (m/s), un engin suit la surface même quand elle se dérobe. */
const V_ENVOL_MIN = 7;
/** Envol : vitesse verticale et horizontale les plus grandes (m/s). De la pointe de la grande pyramide, environ 60 m de vol. */
const VZ_ENVOL = 8, V_ENVOL = 18;

const lu = { u: 0, v: 0 };
function local(p: Pente, x: number, y: number): boolean {
  const dx = x - p.x, dy = y - p.y;
  if (Math.abs(dx) > 30 || Math.abs(dy) > 30) return false;
  lu.u = dx * p.ca + dy * p.sa; lu.v = dy * p.ca - dx * p.sa;
  return true;
}
const surPorche = (p: Pente) => p.porche !== undefined && lu.u >= p.porche[0] && lu.u <= p.porche[1] && Math.abs(lu.v) < p.porche[2];

/** Hauteur de la surface sous (x, y), 0 ailleurs. */
export function hauteurPente(x: number, y: number): number {
  for (let i = 0; i < PENTES.length; i++) {
    const p = PENTES[i]; if (!local(p, x, y)) continue;
    const d = Math.max(Math.abs(lu.u), Math.abs(lu.v)), h = d < p.demi ? p.bas + p.haut * (1 - d / p.demi) : 0;
    const q = surPorche(p) ? Math.max(h, p.porche![3]) : h;
    if (q > 0) return q;
  }
  return 0;
}
export interface Gradient { gx: number; gy: number }
/** Pente de la surface en (x, y) (montée par mètre, dans le monde) ; 0 à plat. */
export function gradientPente(x: number, y: number, out: Gradient): Gradient {
  out.gx = out.gy = 0;
  for (let i = 0; i < PENTES.length; i++) {
    const p = PENTES[i]; if (!local(p, x, y)) continue;
    const au = Math.abs(lu.u), av = Math.abs(lu.v), d = Math.max(au, av);
    if (surPorche(p) && (d >= p.demi || p.bas + p.haut * (1 - d / p.demi) < p.porche![3])) return out;
    if (d >= p.demi) continue;
    const k = -p.haut / p.demi;
    const gu = au >= av ? k * Math.sign(lu.u) : 0, gv = au >= av ? 0 : k * Math.sign(lu.v);
    out.gx = gu * p.ca - gv * p.sa; out.gy = gu * p.sa + gv * p.ca;
    return out;
  }
  return out;
}

/** La hauteur d'un corps ou d'un engin. `z` : ses pieds ou ses roues ; `air` : il vole ; `choc` : vitesse d'arrivée sur la surface à ce
 *  pas (m/s, perpendiculaire), 0 sinon. */
export interface Relief { z: number; vz: number; air: boolean; choc: number }
export const relief = (): Relief => ({ z: 0, vz: 0, air: false, choc: 0 });
export function razRelief(r: Relief): void { r.z = r.vz = r.choc = 0; r.air = false; }
const gr: Gradient = { gx: 0, gy: 0 };
export interface Mobile { x: number; y: number; vx: number; vy: number }

/** Après le pas horizontal parti de (x0, y0). `envol` : assez vite, il quitte la surface qui se dérobe (un engin, pas un piéton).
 *  Faux : une paroi (le flanc du porche) l'arrête, il est remis en (x0, y0). */
export function pasRelief(r: Relief, s: Mobile, x0: number, y0: number, envol: boolean, dt: number): boolean {
  r.choc = 0;
  let h = hauteurPente(s.x, s.y);
  if (h - r.z > MUR + 1.4 * det.hypot(s.x - x0, s.y - y0)) {
    s.x = x0; s.y = y0; s.vx = s.vy = 0; h = hauteurPente(x0, y0);
    if (!r.air) { r.z = h; r.vz = 0; return false; }
    if (h > r.z) r.z = h;
  }
  if (!r.air) {
    const vol = r.z + r.vz * dt - G * dt * dt / 2;
    // la surface se dérobe plus vite que la chute libre : il s'envole (engin lancé), ou tombe (le rebord d'un porche)
    const v = det.hypot(s.vx, s.vy);
    if (vol > h + 0.03 && (envol ? v > V_ENVOL_MIN : r.z - h > MUR)) {
      r.air = true; r.vz = Math.min(r.vz, VZ_ENVOL);
      if (envol && v > V_ENVOL) { s.vx *= V_ENVOL / v; s.vy *= V_ENVOL / v; }
      r.z = r.z + r.vz * dt;
    } else { r.vz = dt > 0 ? Math.max(-VZ_ENVOL * 3, Math.min(VZ_ENVOL * 3, (h - r.z) / dt)) : 0; r.z = h; }
    return true;
  }
  r.vz -= G * dt; r.z += r.vz * dt;
  if (r.z <= h) {
    gradientPente(s.x, s.y, gr);
    const approche = gr.gx * s.vx + gr.gy * s.vy - r.vz;
    r.choc = Math.max(0, approche) / Math.sqrt(1 + gr.gx * gr.gx + gr.gy * gr.gy);
    r.z = h; r.vz = gr.gx * s.vx + gr.gy * s.vy; r.air = false;
    // retombé : il repart avec la surface, sans s'envoler aussitôt
    if (h === 0) r.vz = 0;
  }
  return true;
}
/** Un corps qui survole (z au-dessus de `haut`) ne touche pas ce qui est plus bas que lui. */
export const survole = (z: number | undefined, haut: number): boolean => z !== undefined && z > 0.6 && haut < z;

/** Demi-empattement (m) : deux-roues et engins du parc, voitures. */
export const DEMI_ENGIN = 0.6, DEMI_AUTO = 1.2;
const bouts = { av: 0, ar: 0, sol: 0 };
// la surface sous les deux trains ; une marche (le mur du porche) n'est pas une pente, elle arrête et ne soulève pas
function sonder(x: number, y: number, h: number, demi: number): typeof bouts {
  const c = det.cos(h) * demi, s = det.sin(h) * demi, sol = hauteurPente(x, y), max = sol + 1.3 * demi + 0.4;
  const av = hauteurPente(x + c, y + s), ar = hauteurPente(x - c, y - s);
  bouts.sol = sol; bouts.av = av > max ? sol : av; bouts.ar = ar > max ? sol : ar;
  return bouts;
}
/** Hauteur où dessiner un véhicule posé : au pied d'une face, ses deux trains portent, aucune roue n'entre dans le pavé ni le verre. */
export function appui(x: number, y: number, h: number, demi: number): number {
  const b = sonder(x, y, h, demi);
  return Math.max(b.sol, (b.av + b.ar) / 2);
}
/** Tenue d'un véhicule de cap `h` posé en (x, y) : `p` cabré (rad, nez en l'air), `r` roulis (positif : le côté droit descend).
 *  `droit` : un deux-roues reste d'aplomb en travers d'une pente, son pilote le tient. */
export interface Assiette { p: number; r: number }
const ga: Gradient = { gx: 0, gy: 0 };
export function assiette(x: number, y: number, h: number, droit: boolean, out: Assiette, demi = DEMI_ENGIN): Assiette {
  gradientPente(x, y, ga);
  const cos = det.cos(h), sin = det.sin(h);
  const b = sonder(x, y, h, demi);
  out.p = det.atan2(b.av - b.ar, 2 * demi);
  out.r = droit ? 0 : -det.atan2((ga.gx * sin - ga.gy * cos) * det.cos(out.p), 1);
  return out;
}
