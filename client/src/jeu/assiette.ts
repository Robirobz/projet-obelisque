// T594 : où dessiner un engin et son pilote sur une pente ou en vol : une seule règle pour les deux, pour qu'ils ne se séparent pas.
import { appui, assiette, DEMI_ENGIN, gradientPente, hauteurPente, type Assiette, type Gradient } from '@shared/pentes';
import { aDeuxRoues } from '@shared/trottinette';
import type { Pose } from '../people';

export interface PoseEngin { sol: number; tangage: number; roulis: number }
const a: Assiette = { p: 0, r: 0 }, out: PoseEngin = { sol: 0, tangage: 0, roulis: 0 };
/** Le maillage d'un engin en (x, y), cap h ; `z` : sa hauteur en vol (0 au sol). `tenue` : celle du pilote (absente : lue sous lui).
 *  null : à plat, rien à changer. */
export function enginSur(genre: number, x: number, y: number, h: number, z: number, tenue?: Assiette): PoseEngin | null {
  const s = appui(x, y, h, DEMI_ENGIN);
  if (s === 0 && z === 0) return null;
  const t = tenue ?? assiette(x, y, h, aDeuxRoues(genre), a);
  out.sol = Math.max(s, z); out.tangage = t.p; out.roulis = t.r;
  return out;
}
/** Le pilote penche comme son engin : cabré avec lui ; son roulis (vers la droite positif, comme Pose.trottRoulis à l'envers du
 *  maillage) suit le dévers. */
export function pencher(q: Pose, roulis: number, tenue: Assiette): void {
  q.trottTangage = tenue.p; q.trottRoulis = roulis - tenue.r; q.pente = undefined;
  // au pied d'une face il est levé avec l'engin (enginSur)
  const d = appui(q.x, q.y, q.h, DEMI_ENGIN) - hauteurPente(q.x, q.y);
  if (d > 0) q.lift = Math.max(q.lift ?? 0, d);
}
const gr: Gradient = { gx: 0, gy: 0 };
/** Le dessin d'un corps en (x, y), pieds à `z` : ombre sur la surface, jambes selon sa pente. */
export function surPente(q: Pose, x: number, y: number, z: number, saut = 0): Pose {
  const h = hauteurPente(x, y); if (h === 0 && z === 0) return q;
  q.floor = (q.floor ?? 0) + h; q.lift = Math.max(0, z - h) + saut;
  if (h > 0 && z - h < 0.05 && !q.trott) { gradientPente(x, y, gr); if (gr.gx || gr.gy) q.pente = { dz: 0, gx: gr.gx, gy: gr.gy }; }
  return q;
}
