// T736 (docs/lieux/devantures-hd.md) : la devanture en haute définition d'une boutique, chargée quand le joueur s'en approche. Ici, sans
// rendu : la distance, ce qu'il faut charger, montrer ou rendre, et ce qu'un paquet a le droit de peser. Le reste est dans zones.ts.
import { hypot } from '@shared/maths';
import { PRES, type PresCat } from '@shared/zones';
import type { PaquetZone } from './paquet';

/** `repos` : rien en mémoire ; `charge` : en téléchargement ; `chantier` : monté par tranches ; `prete` : peut être montrée ; `echec` :
 *  la devanture simple reste, jusqu'à ce que le joueur s'éloigne ou que le lieu se ferme. */
export type EtatPres = 'repos' | 'charge' | 'chantier' | 'prete' | 'echec';
/** Une devanture vue par la règle. `d` : distance du joueur (m), infinie si son lieu n'est pas montré ; `montree` : dessinée en ce moment.
 *  Écrits par la règle : `ordre`, et `voulue`, à dessiner dans cette image. */
export interface Proche { d: number; etat: EtatPres; montree: boolean; ordre: '' | 'charger' | 'rendre'; voulue: boolean }

/** Distance au pied de la devanture, un segment : une vitrine de 13 m longée au bord est aussi proche qu'en son milieu. */
export function distancePres(c: PresCat, x: number, y: number): number {
  const u = Math.max(-c.demi, Math.min(c.demi, (y - c.y) * c.nx - (x - c.x) * c.ny));
  return hypot(x - c.x + u * c.ny, y - c.y - u * c.nx);
}
/** La règle, à chaque image, pour toutes les devantures ensemble (aucune allocation). Une seule en route à la fois, la plus proche d'abord.
 *  `permis` : les zones ont le droit de charger ; `coupees` : aucune n'est montrée (photos avant et après), le chargement continue.
 *  Montrée sous MONTRE, retirée au-delà de CACHE ; à plus de MONTREES, une nouvelle ne prend la place d'une montrée qu'en étant plus proche
 *  de toute cette marge : à égale distance, rien ne bat. */
export function reglerPres(l: readonly Proche[], vitesse: number, permis: boolean, coupees = false): void {
  let route = false, suivante: Proche | null = null;
  for (const p of l) {
    p.voulue = false; p.ordre = '';
    if (p.d > PRES.LIBERE) { if (p.etat !== 'repos') p.ordre = 'rendre'; }
    else if (p.etat === 'charge' || p.etat === 'chantier') route = true;
    else if (p.etat === 'repos' && p.d < PRES.CHARGE && (!suivante || p.d < suivante.d)) suivante = p;
  }
  if (suivante && !route && permis && vitesse < PRES.VITESSE) suivante.ordre = 'charger';
  if (coupees) return;
  for (let n = 0; n < PRES.MONTREES; n++) {
    let mieux: Proche | null = null, m = 0;
    for (const p of l) {
      if (p.voulue || p.etat !== 'prete' || !(p.montree ? p.d <= PRES.CACHE : p.d < PRES.MONTRE)) continue;
      const v = p.d - (p.montree ? PRES.CACHE - PRES.MONTRE : 0);
      if (!mieux || v < m || (v === m && p.montree && !mieux.montree)) { mieux = p; m = v; }
    }
    if (!mieux) return;
    mieux.voulue = true;
  }
}
/** Ce qu'un paquet de devanture dépasse ou n'a pas le droit de porter, ou '' (le moteur le refuse, `lieu.mjs` le signale). */
export function refusPres(q: PaquetZone): string {
  const tri = q.mailles.reduce((n, m) => n + m.idx.length / 3, 0);
  return q.inst.length || q.mailles.some(m => m.modele) ? 'ni modèle ni copie'
    : q.mailles.length > PRES.APPELS ? `${q.mailles.length} appels sur ${PRES.APPELS}`
    : tri > PRES.TRIANGLES ? `${tri} triangles sur ${PRES.TRIANGLES}`
    : q.gpu > PRES.TEXTURES ? `textures ${(q.gpu / 1048576).toFixed(2)} Mio sur ${PRES.TEXTURES / 1048576}` : '';
}
