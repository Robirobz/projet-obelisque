// Logique client de la rame banlieue visitable voie 2 (gare Saint-Lazare, PR 2).
// Monte la rame dynamique via `completerZone('lazare', ...)`, masque la coque statique `rame-v2-*`,
// gère les portes coulissantes (collisions + animation + audio) et alimente le bandeau HUD compte à rebours.
import * as THREE from 'three';
import { LAZARE_O, PORTES_Y, RAME_V2, cycleTrain, dansRame, lazareMonde, mondeLazare, presRame, solidesRame, type EtatCycleTrain } from '@shared/train';
import { poserRonds, type SolidShape } from '@shared/world';
import { ambianceRame, bipPortes, glissePortes } from '../audio-train';
import { monterRame, type RameDecors } from '../decor/train';
import { completerZone } from '../zones/zones';
import { nowMs } from './etat';
import { scene, walker } from './monde';

const { fixes: SOLIDES_FIXES, portes: SOLIDES_PORTES, aire: AIRE_RAME } = solidesRame();
const TOUS_SOLIDES: SolidShape[] = [...SOLIDES_FIXES, ...SOLIDES_PORTES];

let decors: RameDecors | null = null;
let montree = false;
let portesBloquees = true;
let dedans = false;
let dernierCycle: EtatCycleTrain = cycleTrain(0);
let dernierBip = -1;
let dernierSonGlisse: 'ouvert' | 'ferme' = 'ouvert';

/** Masque la coque statique `rame-v2-*` du paquet `lazare` pour éviter toute superposition avec la rame dynamique. */
function masquerStatique(): void {
  for (const nom of ['zone-lazare-rame-v2-brut', 'zone-lazare-rame-v2-metal']) {
    const o = scene.getObjectByName(nom);
    if (o) {
      o.visible = false;
      o.userData.eteint = true;
      o.userData.tue = true;
    }
  }
}

completerZone('lazare', {
  solides: () => TOUS_SOLIDES,
  aires: () => [AIRE_RAME],
  *mailles() {
    decors = yield* monterRame();
    return decors;
  },
  montrer(on) {
    montree = on;
    if (on) {
      masquerStatique();
      portesBloquees = true;
      dernierBip = -1;
    } else {
      // Remet les solides de portes avant fermeture pour garder un état propre au prochain chargement
      if (!portesBloquees) { poserRonds(SOLIDES_PORTES, true); portesBloquees = true; }
      dedans = false;
      ambianceRame(0);
    }
  },
});

export interface EtatTrain {
  montree: boolean;
  dedans: boolean;
  cycle: EtatCycleTrain;
  portesBloquees: boolean;
}

export function etatTrain(): EtatTrain {
  return { montree, dedans, cycle: dernierCycle, portesBloquees };
}

/** Si le joueur se tient pile dans l'encadrement d'une porte qui se ferme, le dégage doucement dedans ou sur le quai. */
function degagerSeuil(): void {
  const { lx, ly } = mondeLazare(walker.x, walker.y);
  const xSeuil = RAME_V2.xVoie - RAME_V2.hw;
  if (Math.abs(lx - xSeuil) > 0.55) return;
  if (!PORTES_Y.some(py => Math.abs(ly - py) < RAME_V2.porteDemi + 0.35)) return;
  const cibleX = lx >= xSeuil ? xSeuil + 0.62 : xSeuil - 0.62;
  const p = lazareMonde(cibleX, ly);
  walker.x = p.x;
  walker.y = p.y;
}

/** Un pas de simulation : met à jour le cycle horaire, les collisions des portes et l'audio. */
export function pasTrain(): void {
  if (!montree || !decors) {
    dedans = false;
    return;
  }
  const tSec = nowMs / 1000;
  const c = cycleTrain(tSec);
  dernierCycle = c;

  // Collisions des 3 doubles portes côté quai
  const bloquer = !c.passable;
  if (bloquer !== portesBloquees) {
    if (bloquer) degagerSeuil();
    poserRonds(SOLIDES_PORTES, bloquer);
    portesBloquees = bloquer;
  }

  dedans = dansRame(walker.x, walker.y, walker.z ?? 0);
  const proche = dedans || presRame(walker.x, walker.y);

  // Audio discret : ventilation intérieure, bip d'alerte et glissement pneumatique
  ambianceRame(dedans ? 1 : 0);
  if (proche) {
    const vol = dedans ? 1 : 0.45;
    if (c.phase === 'alerte') {
      const slot = Math.floor(c.dansCycle * 1.15);
      if (slot !== dernierBip) {
        dernierBip = slot;
        bipPortes(vol);
      }
      if (c.ouverture < 0.92 && dernierSonGlisse !== 'ferme') {
        dernierSonGlisse = 'ferme';
        glissePortes(true, vol);
      }
    } else if (c.phase === 'embarquement') {
      dernierBip = -1;
      if (c.ouverture > 0.08 && dernierSonGlisse !== 'ouvert') {
        dernierSonGlisse = 'ouvert';
        glissePortes(false, vol);
      }
    }
  }
}

const M_SUD = new THREE.Matrix4();
const M_NORD = new THREE.Matrix4();
// Direction locale +y de `lazare` dans le repère du rendu `(x, z, -y)` : (-sa, 0, -ca)
const DY_X = -LAZARE_O.sa;
const DY_Z = -LAZARE_O.ca;

/** À chaque image : fait coulisser les 6 vantaux et anime les voyants de porte. */
export function imageTrain(tSec: number): void {
  const d = decors;
  if (!d) return;
  for (const o of d.mobiles) o.visible = montree;
  if (!montree) return;

  const c = cycleTrain(tSec);
  const glisse = c.ouverture * RAME_V2.courseVantail;

  // Vantaux sud reculent vers -y, vantaux nord avancent vers +y
  M_SUD.makeTranslation(-DY_X * glisse, 0, -DY_Z * glisse);
  d.vantauxSud.matrix.copy(M_SUD);
  d.vantauxSud.matrixWorldNeedsUpdate = true;

  M_NORD.makeTranslation(DY_X * glisse, 0, DY_Z * glisse);
  d.vantauxNord.matrix.copy(M_NORD);
  d.vantauxNord.matrixWorldNeedsUpdate = true;

  // Voyants lumineux au-dessus des portes : vert fixe (ouvert), ambre clignotant (alerte), rouge fixe (fermé)
  if (c.phase === 'embarquement') {
    d.matVoyants.color.setHex(0x3ee880);
  } else if (c.phase === 'alerte') {
    const clignote = Math.floor(tSec * 6) % 2 === 0;
    d.matVoyants.color.setHex(clignote ? 0xffa826 : 0xe03430);
  } else {
    d.matVoyants.color.setHex(0xe03430);
  }
}
