// Le monde du Grand Prix (T733), propre à ce téléphone : on y arrive par la cabine orange au bas des Champs-Élysées, au volant,
// en queue de grille. Les sept concurrents empruntent les premières voitures de la circulation (mêmes modèles, même rendu : aucun
// draw call de plus) ; le reste de la circulation et les voitures partagées sont mis de côté, puis rendus à la sortie.
import { DEFAULT_CAR, collideCars, stepCar, type CarInput, type CarState } from '@shared/car';
import { BARRIERE, BARRIERES, classement, feuxAllumes, grille, nouvelleCourse, piloter, PISTE, pose, projeter, stepCourse, TOURS, type Course } from '@shared/gp';
import { COURSE, devantPorte, ARRET, TOUTES_CABINES } from '@shared/passage';
import { STATICS } from '@shared/world';
import { decorGp, type DecorGp } from '../decor/gp';
import { fmtTime } from '@shared/lap';
import { ai, body, cars, DT, el, meBody, PED_N, peds, scene, shown, walker } from './monde';
import { ecarterFoule } from './foule';
import { ajouterUsageMonter, auVolant, driving, leaveCarTo, mode } from './voiture';
import { ding } from '../audio';
import { horsService } from './explosions';
import { hypot } from '@shared/maths';

// Rien ne s'exécute à l'import (cycle avec la voiture et le réseau) : tout se branche par `brancherGp`, depuis jeu/passage.ts
let decor: DecorGp, hud: HTMLElement, feux: HTMLElement, tour: HTMLElement, rangEl: HTMLElement, temps: HTMLElement, liste: HTMLElement;
const RANG_CACHE = -9500, PILOTES_IA = 7;
let actif = false, course: Course | null = null;
// la voiture partagée que je conduis en course : la première qui n'est pas une épave
let mienne = 0;
export const enGp = () => actif;

// Ce que le monde emprunte et rend : les places des voitures partagées et l'état de la circulation
let autosAvant: { x: number; y: number; h: number }[] = [], circuAvant: { x: number; y: number; h: number; v: number; gone: number }[] = [];
const autos: CarState[] = [], entrees: CarInput[] = Array.from({ length: PILOTES_IA }, () => ({ steer: 0, throttle: 0, brake: 0, handbrake: false }));

const surPisteLarge = (x: number, y: number): boolean => PISTE.some((p, i) => i % 3 === 0 && (x - p.x) ** 2 + (y - p.y) ** 2 < (BARRIERE + 1.5) ** 2);
/** Les promeneurs pris entre les barrières sont reposés juste derrière. */
function degager(): void {
  for (let i = 0; i < PED_N; i++) {
    if (!shown(i)) continue;
    const st = peds[i].st, n = projeter(st.x, st.y);
    if (Math.abs(n.ecart) > BARRIERE + 0.8) continue;
    const cote = (n.ecart < 0 ? -1 : 1) * (BARRIERE + 1.4);
    // entre les deux bras des Champs, le côté le plus proche peut tomber sur l'autre bras : on prend alors l'autre
    let q = pose(n.s, cote);
    if (Math.abs(projeter(q.x, q.y).ecart) <= BARRIERE + 0.8) q = pose(n.s, -cote);
    st.x = q.x; st.y = q.y;
  }
}

export function entrerGp(): void {
  if (actif) return; actif = true; course = null;
  autosAvant = cars.map(c => ({ x: c.s.x, y: c.s.y, h: c.s.h }));
  circuAvant = ai.map(a => ({ x: a.st.x, y: a.st.y, h: a.st.h, v: a.v, gone: a.gone }));
  cars.forEach((c, i) => poser(c.s, 0, RANG_CACHE - i * 20, 0));
  ai.forEach(a => { a.gone = 0; poser(a.st, 4000, 4000, 0); a.v = 0; });
  STATICS.push(...BARRIERES);
  decor.montrer(true); body.classList.add('gp'); ecarterFoule(surPisteLarge); degager();
}
export function sortirGp(): void {
  if (!actif) return; actif = false; course = null;
  for (const b of BARRIERES) { const i = STATICS.indexOf(b); if (i >= 0) STATICS.splice(i, 1); }
  cars.forEach((c, i) => { const q = autosAvant[i]; poser(c.s, q.x, q.y, q.h); c.px = q.x; c.py = q.y; c.ph = q.h; });
  ai.forEach((a, i) => { const q = circuAvant[i]; poser(a.st, q.x, q.y, q.h); a.v = q.v; a.gone = q.gone; });
  decor.montrer(false); body.classList.remove('gp'); hud.classList.remove('fini'); ecarterFoule(null);
}
function poser(s: CarState, x: number, y: number, h: number): void { s.x = x; s.y = y; s.h = h; s.vx = s.vy = s.vf = s.slip = s.steer = s.hit = 0; }

/** La grille et le décompte. */
function partir(): void {
  course = nouvelleCourse(); mienne = Math.max(0, cars.findIndex((_, i) => i < 6 && !horsService(i))); hud.classList.remove('fini'); dernier = '';
  course.grille.forEach((rang, k) => {
    const g = grille(rang);
    if (k === 0) { const c = cars[mienne]; poser(c.s, g.x, g.y, g.h); c.px = g.x; c.py = g.y; c.ph = g.h; }
    else poser(ai[k - 1].st, g.x, g.y, g.h);
  });
  decor.allumer(0);
  auVolant(mienne);
}

/** Un pas, après les voitures : attend la fin du passage (`libre`), puis fait courir. */
export function stepGp(libre: boolean): void {
  if (!actif) return;
  if (!course) { if (libre) partir(); return; }
  if (mode !== 'car' || driving !== mienne) auVolant(mienne);
  const c = course, moi = cars[mienne].s;
  autos.length = 0; autos.push(moi); for (let k = 0; k < PILOTES_IA; k++) autos.push(ai[k].st);
  if (c.ph === 'feux') { const g = grille(c.grille[0]); poser(moi, g.x, g.y, g.h); }
  for (let k = 1; k <= PILOTES_IA; k++) { const s = autos[k]; if (c.ph !== 'feux') stepCar(s, piloter(c, autos, k, DEFAULT_CAR, DT, entrees[k - 1]), DEFAULT_CAR, DT); ai[k - 1].v = hypot(s.vx, s.vy); }
  // mêmes chocs de carrosserie pour tous ; ni dégâts ni explosion en course
  for (let a = 0; a < autos.length; a++) for (let b = a + 1; b < autos.length; b++) collideCars(autos[a], autos[b], DEFAULT_CAR);
  stepCourse(c, autos, DT);
  decor.allumer(feuxAllumes(c));
  afficher(c);
}

// --- Affichage : feux, tour, place, meilleur tour, résultats ---
const ordinal = (n: number) => n === 1 ? '1er' : `${n}e`;
let dernier = '';
function afficher(c: Course): void {
  const moi = c.pilotes[0], ordre = classement(c), pos = ordre.indexOf(0) + 1;
  const feu = c.ph !== 'feux' && c.t < 1.2 ? 'PARTEZ' : moi.fini !== Infinity && c.ph !== 'fini' ? ordinal(pos) : '';
  const n = Math.min(TOURS, moi.tour + 1), chrono = moi.fini !== Infinity ? moi.fini : Math.max(0, c.t), rouges = feuxAllumes(c);
  const cle = `${feu}|${n}|${pos}|${c.ph}|${Math.floor(chrono * 10)}|${rouges}`;
  if (cle === dernier) return;
  // un bip par feu qui s'allume, un autre au vert
  const avant = dernier.split('|');
  if (rouges > Number(avant[5] ?? 0)) ding(false); else if (feu !== avant[0] && feu) ding(feu === 'PARTEZ');
  dernier = cle;
  feux.textContent = feu; tour.textContent = `TOUR ${n}/${TOURS}`; rangEl.textContent = `${ordinal(pos)} / ${c.pilotes.length}`;
  temps.textContent = fmtTime(chrono) + (moi.meilleur !== Infinity ? ` · meilleur ${fmtTime(moi.meilleur)}` : '');
  if (c.ph === 'fini' && !hud.classList.contains('fini')) {
    hud.classList.add('fini');
    liste.replaceChildren(...ordre.map(k => { const li = document.createElement('li'), p = c.pilotes[k];
      li.textContent = `${k === 0 ? 'Vous' : `Pilote ${k}`} — ${p.fini !== Infinity ? fmtTime(p.fini) : `tour ${Math.min(TOURS, p.tour + 1)}`}`; if (k === 0) li.className = 'moi'; return li; }));
  }
}

/** Au chargement : le décor (caché), l'écran et ses boutons. « Retour à Paris » pose le joueur à pied devant la cabine, d'où le
 *  passage le ramène (`rentrer`, fourni par jeu/passage.ts). MONTER ne sert à rien en course. */
export function brancherGp(rentrer: () => void): void {
  decor = decorGp(scene);
  hud = el('gp'); feux = el('gpFeux'); tour = el('gpTour'); rangEl = el('gpPlace'); temps = el('gpTemps'); liste = el('gpListe');
  const quitter = (): void => {
    if (!actif || !course) return;
    const cab = TOUTES_CABINES[COURSE], p = devantPorte(cab, ARRET);
    leaveCarTo(p.x, p.y, cab.h + Math.PI); meBody.down = meBody.stag = 0; walker.vx = walker.vy = 0; course = null;
    body.classList.remove('gp'); hud.classList.remove('fini'); rentrer();
  };
  el('gpEncore').addEventListener('click', () => { if (actif && course) partir(); });
  el('gpQuitter').addEventListener('click', quitter); el('gpRentrer').addEventListener('click', quitter);
  ajouterUsageMonter({ pret: () => false, prend: () => actif && course !== null, libelle: () => 'MONTER', aria: () => 'Monter en voiture', icone: 'monter' });
}
/** Ce que les autres joueurs voient de moi pendant la course : debout devant la cabine. */
export const etatAbsent = () => ({ m: 0, x: walker.x, y: walker.y, h: walker.h, steer: 0, tl: 0, z: 0, fy: 0, bh: 0 });
