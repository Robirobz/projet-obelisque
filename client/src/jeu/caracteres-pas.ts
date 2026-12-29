// Le pas des personnages à caractère (T856a) : le seul endroit où leur est passé ce que fait le joueur (`Entree`).
import { V_COURSE, V_MOTO, V_PIED, V_TROTT, V_VOITURE } from '@shared/comportements/caracteres/etat';
import { stepCaracteres } from '@shared/comportements/caracteres/pas';
import { TAXI_GAREE } from '@shared/comportements/caracteres/postes';
import { hypot } from '@shared/maths';
import { F1_SLOT, MOTO_SLOT } from '@shared/proto';
import { PARKED } from '@shared/world';
import { enNoel } from '../decor/noel';
import { caracteres, degats, entree as e } from './caracteres';
import { AI_N, camera, cars, DT, pedGo, peds, pedVus, walker } from './monde';
import { enTrott } from './trottinette';
import { driving, mode } from './voiture';

/** Juste après stepNpcs (pas.ts) : leur consigne passe avant toute autre. */
export function pasCaracteres(): void {
  if (!enNoel()) {
    const auVolant = mode === 'car', st = auVolant ? cars[driving].s : walker;
    e.x = st.x; e.y = st.y; e.h = st.h; e.v = hypot(st.vx, st.vy);
    e.vehicule = auVolant ? (driving === F1_SLOT ? V_COURSE : driving === MOTO_SLOT ? V_MOTO : V_VOITURE) : enTrott() ? V_TROTT : V_PIED;
    e.voiture = auVolant ? driving : -1; e.chocs = auVolant ? degats.de(driving) : 0;
    e.taxiChocs = degats.de(cars.length + AI_N + TAXI_GAREE); e.taxiLa = !PARKED[TAXI_GAREE].vide;
    // la caméra de l'image d'avant : le troisième axe de sa matrice, changé de signe, est sa direction
    const m = camera.matrixWorld.elements; e.cx = m[12]; e.cy = -m[14]; e.cdx = -m[8]; e.cdy = m[10];
    stepCaracteres(caracteres, peds, pedVus, pedGo, e, DT);
  }
  e.emote = -1; e.klaxon = 0;
}
