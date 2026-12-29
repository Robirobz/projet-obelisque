// T764 : des courses entières à plusieurs téléphones, sans navigateur : la session de chacun (shared/gp-enligne.ts) et le code du
// serveur (server/gp.ts), reliés par un réseau simulé (retard, à-coups, coupures). Le temps est simulé : rien ne dépend de la machine.
// Le même code passe par de vraies connexions dans gp-salon.test.mjs.
import { describe, expect, it } from 'vitest';
import { F1_CAR, makeCar, stepCar } from '@shared/car';
import { classement, grille, LONGUEUR, pose, piloter, TOURS } from '@shared/gp';
import { SessionGp } from '@shared/gp-enligne';
import { AVANCE_MS, SIEGES } from '@shared/gp-salon';
import { ouvrirGp } from '../../server/gp.ts';

const DT = 1 / 60;
/** Le monde : un serveur, des téléphones aux horloges décalées, et des messages qui arrivent dans l'ordre, après `rtt`/2 ms et un à-coup. */
function monde({ rtt = 80, gigue = 30 } = {}) {
  const w = { t: 0, tel: [], files: [], g: 11 };
  const alea = () => (w.g = w.g * 16807 % 2147483647) / 2147483647;
  const poste = (lien, sens, f) => {
    if (lien.coupe) return;
    const a = Math.max(lien[sens] ?? 0, w.t + rtt / 2 + alea() * gigue, lien.bouche ?? 0); lien[sens] = a; w.files.push({ a, f, lien });
  };
  w.gp = ouvrirGp({
    texte: (p, o) => { const m = JSON.parse(JSON.stringify(o)); p.q.recus += JSON.stringify(o).length + 4; poste(p.lien, 'bas', () => p.q.s.recevoir(m)); },
    trame: (p, t) => { p.q.recus += t.length + 2; p.q.trames++; poste(p.lien, 'bas', () => p.q.s.trame(t, p.q.c, p.q.autos)); },
  });
  let id = 0;
  w.relie = q => { q.lien = {}; const p = q.p = { id: ++id, name: q.nom, ready: true, vu: w.t, actif: 0, cd: {}, q, lien: q.lien }; if (q.s.coupe) q.s.reliee(); return p; };
  w.coupe = q => { q.lien.coupe = true; const p = q.p; w.gp.quitte(p, w.t); q.s.coupee(); };
  w.ajoute = (nom, o = {}) => {
    const q = { nom, dec: (w.tel.length + 1) * 12345, c: null, autos: Array.from({ length: SIEGES }, () => makeCar(0, 0, 0)), entrees: Array.from({ length: 7 }, () => ({ steer: 0, throttle: 0, brake: 0, handbrake: false })), moi: { steer: 0, throttle: 0, brake: 0, handbrake: false }, pretA: 0, recus: 0, envoyes: 0, trames: 0, gele: false, ...o };
    q.s = new SessionGp(m => { const p = q.p, t = JSON.stringify(m); q.envoyes += t.length + 8; poste(q.lien, 'haut', () => { p.vu = w.t; w.gp.message(p, JSON.parse(t), w.t); }); }, () => w.t + q.dec);
    w.tel.push(q); w.relie(q); return q;
  };
  const pasTel = q => {
    const s = q.s; if (q.gele) return; s.sonder();
    if (s.ou !== 'course') { q.c = null; return; }
    if (!q.c) { q.c = s.course(); q.c.grille.forEach((r, k) => { const g = grille(r); Object.assign(q.autos[k], makeCar(g.x, g.y, g.h)); }); }
    const c = q.c;
    if (c.ph === 'feux') { const g = grille(c.grille[0]); Object.assign(q.autos[0], makeCar(g.x, g.y, g.h)); }
    else if (q.conduit) q.conduit(q); else stepCar(q.autos[0], piloter(c, q.autos, 0, F1_CAR, DT, q.moi), F1_CAR, DT);
    s.pas(c, q.autos, q.entrees, () => F1_CAR, () => false, w.t >= q.pretA, DT);
  };
  /** Avance de `ms` ; `chaque` est appelé après chaque pas. */
  w.avance = (ms, chaque) => {
    for (const fin = w.t + ms; w.t < fin;) {
      const avant = w.t; w.t += 1000 / 60;
      const dus = w.files.filter(m => m.a <= w.t); if (dus.length) { w.files = w.files.filter(m => m.a > w.t); for (const m of dus.sort((a, b) => a.a - b.a)) if (!m.lien.coupe) m.f(); }
      if (Math.floor(avant * 15 / 1000) !== Math.floor(w.t * 15 / 1000)) w.gp.tour(w.t);
      for (const q of w.tel) pasTel(q);
      if (chaque?.() === false) return;
    }
  };
  return w;
}
/** n téléphones, en course, `t` secondes après le vert. */
function enCourse(n, t, o) {
  const w = monde(o); for (let k = 0; k < n; k++) w.ajoute('ABCDEFGH'[k]).s.entrer(), w.avance(300);
  if (n < SIEGES) w.tel[0].s.lancer(); w.avance(AVANCE_MS + 400); const q = w.tel[0]; w.avance(20_000, () => q.c.t < t); return w;
}
/** Où la place `s` est montrée chez q. */
const vue = (q, s) => q.autos[q.s.rangLocal(s)];
const ecart = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
const pourcentile = (l, p) => l.sort((a, b) => a - b)[Math.floor(l.length * p)];

it('x',()=>{ const w=enCourse(2,-1),[a,b]=w.tel; for(let i=0;i<14;i++){ w.avance(200); console.log(JSON.stringify([a.c.t,a.autos[0].x,a.autos[0].y,a.autos[0].vx,a.autos[0].hit,a.c.pilotes[0].couru,b.autos[0].x,b.c.pilotes[0].couru,a.autos.map(c=>Math.round(c.x))])); } });