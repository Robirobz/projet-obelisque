// L'agent au sifflet (T869a, docs/personnages-memorables.md §6) : il règle une circulation qui ne le regarde pas. Vous traversez à côté des
// bandes : sifflet, doigt sur vous puis sur le passage ; la fois d'après « Revenez. On recommence. » En voiture sur le trottoir ou le
// terre-plein : la main qui arrête. Sur les bandes, il retient pour vous une file imaginaire. La troisième faute, il dresse la contravention,
// recule pour la relire, se retrouve sur la chaussée hors du passage, se siffle et se la donne. Où marche le joueur : `Entree.sol` (sol.ts).
import * as det from '../../maths';
import type { Ped } from '../../peds';
import { surfaceAt } from '../../world';
import { alea, CALME, cap, type Caractere, type Caracteres, chezLui, type Conduite, cran, dire, type Entree, etape, geste, oublier, SOL_BANDES, SOL_CHAUSSEE, SOL_TROTTOIR, tourne, V_COURSE, V_MOTO, V_PIED, V_VOITURE, va } from './etat';
import { POSTES, AGENT } from './postes';
import { G, P } from './textes';

// Étapes (c.e). c.cas : sa faute (1 : en voiture) ; c.k : déjà sifflé, il attend qu'on en sorte ; c.reste : secondes sans faute ; c.note : la
// file de cette traversée est faite ; c.klaxons compte les coups de sifflet (pour le son) ; (c.ax, c.ay) : où il va.
export const CIRCULE = 0, SIFFLET = 1, FILE = 2, PROCES = 3, RELIT = 4, POUR_MOI = 5, APAISE = 6;
export const PORTEE = 28;                // m : de lui, les fautes qu'il voit
const SORTI = 1.5;                       // s hors de faute avant qu'il puisse resiffler
const PRET = 10;                         // m : plus loin, il s'approche, sans quitter le terre-plein
const APPROCHE = { x0: -22, x1: -12, y0: 26, y1: 44 };
/** Où il recule pour relire : sur la chaussée, à côté des bandes (y de 28 à 38), hors de la file des voitures (x = -29). */
export const RECUL = { x: -26.5, nord: 41, sud: 25 };
const POSTE = POSTES[AGENT];
const borne = (v: number, a: number, b: number): number => Math.max(a, Math.min(b, v));

/** 0 : rien à redire ; 1 : à pied sur la chaussée ; 2 : en voiture sur le trottoir ou le terre-plein. */
function faute(p: Ped, e: Entree): number {
  if (det.hypot(e.x - p.st.x, e.y - p.st.y) > PORTEE) return 0;
  if (e.vehicule === V_PIED) return e.sol === SOL_CHAUSSEE ? 1 : 0;
  if (e.vehicule !== V_VOITURE && e.vehicule !== V_COURSE && e.vehicule !== V_MOTO) return 0;
  // autour de lui il n'y a pas de « trottoir » au sens du sol : le terre-plein en tient lieu
  return e.sol === SOL_TROTTOIR || surfaceAt(e.x, e.y) === 'island' ? 2 : 0;
}
function siffle(c: Caractere): void { geste(c, G.SIFFLE); c.tg = 0; c.klaxons++; }
function rentre(c: Caractere): void { etape(c, CIRCULE); chezLui(c); }
/** S'approche du fautif sans descendre sur la chaussée. */
function approche(c: Caractere, p: Ped, e: Entree): void {
  if (det.hypot(e.x - p.st.x, e.y - p.st.y) > PRET) { c.ax = borne(e.x, APPROCHE.x0, APPROCHE.x1); c.ay = borne(e.y, APPROCHE.y0, APPROCHE.y1); va(c, c.ax, c.ay); }
}

export const conduiteAgent: Conduite = (s: Caracteres, c: Caractere, p: Ped, e: Entree, dt: number) => {
  const f = faute(p, e);
  c.reste = f ? 0 : c.reste + dt;
  if (c.reste > SORTI) c.k = 0;
  if (e.sol !== SOL_BANDES && c.reste > SORTI) c.note = 0;
  if (c.e === APAISE && (c.temps === 0 || c.te > CALME)) { oublier(c); etape(c, CIRCULE); }
  if (c.e === CIRCULE || c.e === FILE) {
    if (f && !c.k) {
      c.k = 1; c.cas = f - 1; cran(s, c);
      if (c.temps >= 3) etape(c, PROCES); else { etape(c, SIFFLET); siffle(c); }
      return;
    }
  }
  if (c.e === CIRCULE) {
    if (e.vehicule === V_PIED && e.sol === SOL_BANDES && !c.note && det.hypot(e.x - p.st.x, e.y - p.st.y) < PORTEE) { c.note = 1; etape(c, FILE); return; }
    c.face = POSTE.h;
    // la circulation à grands gestes, et la main qui arrête ce qui ne vient pas
    if (c.geste !== G.CIRCULATION && c.geste !== G.STOP) geste(c, G.CIRCULATION);
    else if (c.geste === G.CIRCULATION && c.tg > 4 + alea(c) * 4) { geste(c, G.STOP); c.klaxons++; }
    else if (c.geste === G.STOP && c.tg > 2) geste(c, G.CIRCULATION);
    return;
  }
  if (c.e === APAISE) { c.face = POSTE.h; if (c.geste !== G.CIRCULATION) geste(c, G.CIRCULATION); return; }
  if (c.e === FILE) {
    // face au nord : la file qu'il retient n'existe pas
    approche(c, p, e); c.face = Math.PI / 2; geste(c, G.FILE);
    const dit = c.derniere === P.CIRCULEZ && s.t - c.dite <= c.te;
    if (!dit && (tourne(c, p) || c.te > 1)) dire(s, c, P.CIRCULEZ, p, e);
    if (c.te > (dit ? 3.5 : 9)) rentre(c);
    return;
  }
  if (c.e === SIFFLET) {
    approche(c, p, e); c.face = cap(p, e.x, e.y);
    // le doigt sur vous d'abord, la suite une seconde et demie après
    if (c.te < 1.4) return;
    const id = c.cas === 1 ? P.UN_TROTTOIR : c.temps < 2 ? P.LE_PASSAGE : P.RECOMMENCE;
    // le doigt sur les bandes, la main qui arrête, ou « Revenez »
    if (id === P.LE_PASSAGE) c.face = cap(p, -30, 33);
    geste(c, id === P.UN_TROTTOIR ? G.STOP : id === P.LE_PASSAGE ? G.BANDES : G.REVENEZ);
    const dit = c.derniere === id && s.t - c.dite <= c.te;
    if (!dit) dire(s, c, id, p, e);
    // la phrase attend son tour (8 s entre deux), pas indéfiniment
    if (c.te > (dit ? 5 : 9)) rentre(c);
    return;
  }
  if (c.e === PROCES) {
    approche(c, p, e); c.face = cap(p, e.x, e.y); geste(c, G.PROCES);
    if (c.te > 3.5) { etape(c, RELIT); c.ax = RECUL.x; c.ay = p.st.y > 33 ? RECUL.nord : RECUL.sud; va(c, c.ax, c.ay); }
    return;
  }
  if (c.e === RELIT) {
    geste(c, G.RELIT); va(c, c.ax, c.ay); c.face = cap(p, c.ax + 4, c.ay);
    if (det.hypot(p.st.x - c.ax, p.st.y - c.ay) < 0.6) { etape(c, POUR_MOI); va(c, p.st.x, p.st.y); siffle(c); geste(c, G.POUR_MOI); }
    // empêché d'y aller : il la relira chez lui
    else if (c.te > 16) { etape(c, APAISE); chezLui(c); }
    return;
  }
  geste(c, G.POUR_MOI); va(c, c.ax, c.ay); dire(s, c, P.C_EST_POUR_MOI, p, e);
  if (c.te > 4) { etape(c, APAISE); chezLui(c); }
};
