// T942 : traversées `capucines` <-> `montmartre`, à pied et en voiture, puis jusqu'à `garnier` ; rue de Marivaux, sièges et voitures garées.
// Vrais paquets, vrai moteur des zones, marcheur et voiture du jeu. Porte : (783 ; 1126) ; `s` m le long de sa normale (vers `montmartre`), `d` m à droite.
import { afterAll, beforeAll, describe, expect, it, vi } from 'vitest';
vi.mock('../src/zones/inst', async o => ({ ...(await o()), monterCopies: () => ({ mailles: [], geometries: [], maj() {} }) }));
import { DEFAULT_CAR, makeCar, stepCar } from '@shared/car';
import { STATICS, poserRonds, staticGap } from '@shared/world';
import { dansAire, ZONES, zoneOuverte } from '@shared/zones';
import { ZONES_PROTO } from '@shared/proto';
import { DEFAULT_WALKER, makeWalker, stepWalker, WALKER_R } from '@shared/walker';
import { ALLURES, SPRINT } from '@shared/sprint';
import { degage } from '../src/jeu/lieu-memoire';
import { brancher, DT, H, pas, poser, rouler, zone } from './t550-conduite.mjs';
import { TRAJETS } from './t550-trajets.mjs';
import { charger } from './lieu/index.mjs';
import { monter } from './lieu/monde.mjs';
import { allures, chemin, depuisPorte, jugerTrajet, monterDuo, portesEntre, versPorte } from './lieu/passage.mjs';
import { depuis, passer } from './porte-voiture.mjs';

const M = ZONES.find(z => z.nom === 'montmartre');
const [PG] = portesEntre('garnier', 'capucines'), [P] = portesEntre('capucines', 'montmartre');
const porte = (s, d = 0) => depuisPorte(P, s, d), sd = w => versPorte(P, w.x, w.y);
// jusque dans `garnier`, puis `capucines`, puis son bout, le temps que `garnier` se libère
const CHAINE = [...TRAJETS.find(t => t.nom === 'ouest, par le boulevard').chaine, [298, 1055, 'garnier'], [...depuis('garnier', 20, 0), 'garnier'], [...depuis(PG, 20, 0), 'capucines'], [...porte(-60), 'capucines', 26]];
const LIEUX = ['opera', 'garnier', 'capucines', 'montmartre', 'haussmann', 'paix', 'fayette', 'poissonniere'];
const chargees = () => LIEUX.filter(n => zone(n) && !['repos', 'echec'].includes(zone(n).etat));
let sims, simsG, lieu;

beforeAll(async () => {
  brancher(vi);
  const [g, c, m] = await Promise.all(['garnier', 'capucines', 'montmartre'].map(n => charger(n)));
  simsG = monterDuo(g, c); sims = monterDuo(c, m); lieu = monter(m.cat, m.paquet);
}, 90_000);
afterAll(() => { H.roule = true; H.niveau = Infinity; vi.unstubAllGlobals(); vi.restoreAllMocks(); });

/** Un pas du jeu : moteur des zones puis marcheur, manette vers (mx, my). */
async function un(w, mx, my, vitesse = DEFAULT_WALKER.speed) {
  await pas(w);
  stepWalker(w, mx, my, { ...DEFAULT_WALKER, speed: vitesse }, [], DT);
}
/** Les deux lieux chargés et ouverts, puis un marcheur au point (x, y). */
async function aPied(x, y) {
  H.roule = false; H.niveau = Infinity;
  await poser(...porte(30), 0, 0, [...CHAINE, [...porte(20), 'montmartre']]);
  return makeWalker(x, y, 0);
}
/** Suit `points` ([x, y]) à pied ; échoue s'il n'avance plus ou saute, et rend le plus de lieux chargés et les sorties de l'aire. */
async function suivre(w, points, vitesse) {
  let i = 0, mieux = 0, depuisQuand = 0, lieux = 0; const ecarts = [];
  for (let k = 0; k < 60 * 900; k++) {
    while (i < points.length - 1 && Math.hypot(points[i][0] - w.x, points[i][1] - w.y) < 1.5) i++;
    const dx = points[i][0] - w.x, dy = points[i][1] - w.y, n = Math.hypot(dx, dy);
    if (i === points.length - 1 && n < 1) return { lieux, ecarts };
    const x = w.x, y = w.y; await un(w, dx / n, dy / n, vitesse);
    const saut = Math.hypot(w.x - x, w.y - y);
    if (saut > vitesse * DT + 0.1 || !dansAire(w.x, w.y, 0)) ecarts.push([+saut.toFixed(2), +w.x.toFixed(1), +w.y.toFixed(1)]);
    lieux = Math.max(lieux, chargees().length);
    if (i > mieux) { mieux = i; depuisQuand = k; } else if (k - depuisQuand > 90 + 60 * 2 / vitesse) throw new Error(`arrêté en (${w.x.toFixed(1)} ; ${w.y.toFixed(1)}), s/d ${sd(w).map(v => v.toFixed(1))}`);
  }
  throw new Error('trop long');
}

describe('T942 : la porte de Montmartre à pied', () => {
  // de -17 à 16,5 m : d'un mur à l'autre, trottoirs et chaussée ; les files qui butent sur le kiosque ou un poteau dessiné sont écartées
  it('toute la largeur se franchit droit dans les deux sens', async () => {
    const w = await aPied(...porte(-8)), ecarts = [], solides = sims.flatMap(q => q.solides);
    const nette = d => { for (let s = -6; s <= 3; s += 0.1) { const [x, y] = porte(s, d); if (solides.some(q => Math.hypot(q.x - x, q.y - y) < 9 && staticGap(q, x, y) < WALKER_R + 0.02)) return false; } return true; };
    const files = []; for (let d = -17; d <= 16.5; d += 0.5) if (nette(d)) files.push(d);
    expect(files.length).toBeGreaterThan(50);
    for (const d of files) for (const sens of [1, -1]) {
      Object.assign(w, makeWalker(...porte(sens > 0 ? -6 : 3, d), 0));
      const but = sens > 0 ? 3 : -6;
      for (let i = 0; i < 600 && sens * (sd(w)[0] - but) < 0; i++) await un(w, sens * P.nx, sens * P.ny);
      const [s, d1] = sd(w); if (sens * (s - but) < 0 || Math.abs(d1 - d) > 0.05) ecarts.push([d, sens, +s.toFixed(2), +d1.toFixed(2)]);
    }
    expect(JSON.stringify(ecarts)).toBe('[]');
  }, 200_000);

  it.each([1, -1])('en marchant vers la porte close (sens %s) : elle s\'ouvre à temps, rien de lointain sous le nez', async sens => {
    const points = [-20, -10, 0, 10, 20].map(s => [sens * s, 0]);
    const t = await passer({ nom: P, vers: sens > 0 ? 'montmartre' : 'capucines', chaine: [...CHAINE, sens > 0 ? 'capucines' : 'montmartre'], points, v: 0, pied: true });
    expect([jugerTrajet(t, 1.4).points, t.trop]).toEqual([[], '']);
  }, 200_000);

  it('serveur : un niveau trop bas, `montmartre` reste fermé ; au sien il s\'ouvre', async () => {
    expect(M.proto).toBe(20); expect(ZONES_PROTO).toBeGreaterThanOrEqual(M.proto);
    H.roule = false; H.niveau = Infinity;
    // `capucines` est au même niveau : ouverte avant, on abaisse le serveur loin de la porte de `montmartre`
    await poser(...porte(-90), 0, 0, [...CHAINE.slice(0, -1), [...porte(-90), 'capucines', 26]]);
    H.niveau = M.proto - 1;
    const w = makeWalker(...porte(-10), 0), pousser = async () => { for (let i = 0; i < 30 * 60; i++) await un(w, P.nx, P.ny); };
    H.demandes.length = 0; await pousser();
    expect(zoneOuverte('montmartre')).toBe(false); expect(H.demandes.filter(n => n.startsWith('montmartre-'))).toEqual([]);
    expect(sd(w)[0]).toBeGreaterThan(-1); expect(sd(w)[0]).toBeLessThan(0);
    H.niveau = M.proto; await pousser();
    expect(zoneOuverte('montmartre')).toBe(true); expect(sd(w)[0]).toBeGreaterThan(8);
    H.niveau = Infinity;
  }, 200_000);
});

/** Le chemin à pied de `a` à `b` sur une grille d'un demi-mètre, les lieux chargés : murs et mobilier contournés. */
function sentier(a, b) {
  const PAS = 0.5, xy = (i, j) => [a[0] + i * PAS, a[1] + j * PAS], vu = new Map([['0,0', null]]), file = [[0, 0]];
  for (let k = 0; k < file.length && k < 200_000; k++) {
    const [i, j] = file[k];
    if (Math.hypot(xy(i, j)[0] - b[0], xy(i, j)[1] - b[1]) < 0.6) { const r = []; for (let c = [i, j]; c; c = vu.get(`${c}`)) r.push(xy(...c)); return [...r.reverse(), b]; }
    for (const [u, v] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]]) { const c = [i + u, j + v], [x, y] = xy(...c); if (!vu.has(`${c}`) && dansAire(x, y, WALKER_R + 0.1) && degage(x, y)) { vu.set(`${c}`, [i, j]); file.push(c); } }
  }
  throw new Error(`pas de sentier de (${a.map(Math.round)}) à (${b.map(Math.round)})`);
}
/** Du fond de `montmartre` à 20 m dans `garnier`, par les deux portes : [x, y] tous les 2 m. */
function trajet(pied) {
  const R = chemin(P, sims, pied, 370), G = chemin(PG, simsG, pied, 200);
  // on passe d'un chemin à l'autre à 180 m après la porte de `garnier`
  const sg = q => versPorte(PG, q[0], q[1])[0];
  const haut = R.slice().reverse(), i = haut.findIndex((q, k) => k > R.length - R.porte && sg(q) < 190);
  const bas = G.slice().reverse(), j = bas.findIndex(q => sg(q) < sg(haut[i]) - 15);
  // à pied, le raccord des deux chemins contourne le mobilier ; en voiture ils se suivent (chaussée)
  const entre = pied ? sentier(haut[i], bas[j]) : [];
  return [...haut.slice(0, i), ...entre.filter((_, k) => k % 3 === 0), ...bas.slice(j)].filter(q => sg(q) > -20);
}

describe('T942 : du fond de `montmartre` à `garnier` et retour', () => {
  it.each([['en marchant', ALLURES.v], ['au sprint', SPRINT.v]])('à pied %s : sans arrêt, saut ni mur traversé, deux lieux au plus', async (_, v) => {
    await aPied(...porte(-180));
    const pts = trajet(true);
    expect(sd({ x: pts[0][0], y: pts[0][1] })[0]).toBeGreaterThan(340);
    expect(versPorte(PG, ...pts.at(-1))[0]).toBeLessThan(-15);
    const w = await aPied(...pts[0]);
    for (let i = 0; i < 60 * 3; i++) await un(w, 0, 0);
    const a = await suivre(w, pts, v), b = await suivre(w, pts.slice().reverse(), v);
    expect([...a.ecarts, ...b.ecarts]).toEqual([]);
    expect(Math.max(a.lieux, b.lieux)).toBeLessThanOrEqual(2);
  }, 280_000);

  it('en voiture : aller et retour sans choc, frein ni attente, deux lieux au plus', async () => {
    const R = trajet(false), A = allures(R, 14);
    for (const sens of [1, -1]) {
      H.roule = true; H.niveau = Infinity;
      const pts = sens > 0 ? R : R.slice().reverse(), v = sens > 0 ? A : A.slice().reverse();
      const h = Math.atan2(pts[3][1] - pts[0][1], pts[3][0] - pts[0][0]);
      const depart = sens > 0 ? [...CHAINE, [...porte(20), 'montmartre'], [...pts[0], 'montmartre', 26]] : [...CHAINE.slice(0, -2), [...pts[0], 'garnier', 26]];
      const s = await poser(...pts[0], h, 8, depart);
      let trop = 0;
      const r = await rouler(s, pts.slice(1).map((q, k) => [...q, v[k + 1]]).filter((_, k, T) => k % 2 === 0 || k === T.length - 1), 14, { porte: [P.x, P.y], apres: () => { if (chargees().length > 2) trop++; } });
      expect([r.chocs, r.arrive, r.frein, trop], `sens ${sens}`).toEqual([[], true, 1, 0]);
    }
  }, 280_000);
});

describe('T942 : en voiture sur la porte', () => {
  // la chaussée libre va de -6,5 à 7,5 m : de file en file, d'un bord à l'autre
  for (const v of [8, 14]) it(`à ${v} m/s : chaque file, dans les deux sens, sans choc ni attente`, async () => {
    const ecarts = [];
    for (const d of [-5.5, -2.5, 0.5, 3.5, 6]) for (const sens of [1, -1]) {
      const points = [-14, -7, 0, 7, 14, 21, 28].map(s => [sens > 0 ? s : 14 - s, d]);
      const t = await passer({ nom: P, vers: sens > 0 ? 'montmartre' : 'capucines', chaine: [...CHAINE, sens > 0 ? 'capucines' : 'montmartre'], points, v });
      const j = jugerTrajet(t, v).points;
      if (j.length || t.frein < 1 || Math.abs(versPorte(P, ...t.fin)[1] - d) > 0.3) ecarts.push([d, sens, ...j, t.frein]);
    }
    expect(ecarts).toEqual([]);
  }, 280_000);
});

// la première rue à droite, de son débouché (t = 0) vers son fond : elle repasse derrière la ligne de porte
const A = [15.5, 21.5], B = [-0.5, 47.5], L = Math.hypot(B[0] - A[0], B[1] - A[1]), U = [(B[0] - A[0]) / L, (B[1] - A[1]) / L];
const mari = (t, w = 0) => porte(A[0] + U[0] * t + U[1] * w, A[1] + U[1] * t - U[0] * w);

describe('T942 : rue de Marivaux', () => {
  it('à pied : du boulevard au fond, puis de chaque coin du fond on revient', async () => {
    const boulevard = porte(16, 3), w = await aPied(...boulevard);
    const axe = [...sentier(boulevard, mari(0, -1)), ...sentier(mari(0, -1), mari(27, -1))].filter((_, k) => k % 3 === 0), aller = await suivre(w, axe, ALLURES.v);
    expect(aller.ecarts).toEqual([]);
    for (const [t, l] of [[29, -2], [29, 1.5], [25, -4], [25, 2]]) {
      Object.assign(w, makeWalker(...porte(16, 3), 0));
      await suivre(w, axe, ALLURES.v);
      for (let i = 0; i < 4 * 60; i++) await un(w, mari(t, l)[0] - w.x, mari(t, l)[1] - w.y);
      expect((await suivre(w, [mari(t > 26 ? 26 : t, -1), ...axe.slice(0, -1).reverse()], ALLURES.v)).ecarts, `${t} ${l}`).toEqual([]);
    }
  }, 280_000);

  it('une voiture entre jusqu\'au fond et en ressort en marche arrière', async () => {
    H.roule = true; H.niveau = Infinity;
    const h = Math.atan2(mari(10, -1.75)[1] - mari(0, -1.75)[1], mari(10, -1.75)[0] - mari(0, -1.75)[0]);
    const s = await poser(...mari(2, -1.75), h, 0, [...CHAINE, [...porte(20), 'montmartre']]);
    const conduire = async (but, sens) => {
      for (let k = 0; k < 60 * 30; k++) {
        const reste = ((but[0] - s.x) * Math.cos(h) + (but[1] - s.y) * Math.sin(h)) * sens; if (reste < 0.5) return true;
        let e = Math.atan2(sens * (but[1] - s.y), sens * (but[0] - s.x)) - s.h; e = Math.atan2(Math.sin(e), Math.cos(e));
        const k1 = (sens * 3 - s.vf) * 0.8;
        stepCar(s, { steer: Math.max(-1, Math.min(1, sens * e * 2)), throttle: Math.max(0, Math.min(1, k1)), brake: Math.max(0, Math.min(1, -k1)), handbrake: false }, DEFAULT_CAR, DT);
        await pas(s);
      }
      return false;
    };
    expect(await conduire(mari(22, -1.75), 1)).toBe(true);
    // pleins gaz contre le fond : on s'y arrête, dans l'aire
    for (let k = 0; k < 4 * 60; k++) { stepCar(s, { steer: 0, throttle: 1, brake: 0, handbrake: false }, DEFAULT_CAR, DT); await pas(s); }
    expect(dansAire(s.x, s.y, 0)).toBe(true);
    expect(await conduire(mari(1, -1.75), -1)).toBe(true);
  }, 200_000);
});

describe('T942 : sièges et voitures garées de `montmartre`', () => {
  it('chaque siège : sa place debout est libre et se rejoint à pied depuis la porte', async () => {
    await aPied(...porte(10));
    const PAS = 0.5, libre = (x, y) => dansAire(x, y, WALKER_R) && degage(x, y), vu = new Set(['0,0']), file = [[0, 0]];
    const [x0, y0] = porte(10);
    for (let i = 0; i < file.length; i++) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const c = [file[i][0] + a, file[i][1] + b], x = x0 + c[0] * PAS, y = y0 + c[1] * PAS;
      if (!vu.has(`${c}`) && Math.hypot(x - x0, y - y0) < 420 && libre(x, y)) { vu.add(`${c}`); file.push(c); }
    }
    const pres = q => file.some(([i, j]) => Math.hypot(x0 + i * PAS - q.dx, y0 + j * PAS - q.dy) < 0.75);
    expect(lieu.sieges.length).toBeGreaterThan(10);
    expect(lieu.sieges.filter(q => !dansAire(q.dx, q.dy, 0) || !pres(q)).map(q => [Math.round(q.dx), Math.round(q.dy)])).toEqual([]);
  }, 200_000);

  it('chaque voiture garée, prise, quitte sa place de plus de 3 m', async () => {
    H.roule = true; H.niveau = Infinity;
    await poser(...porte(30), 0, 0, [...CHAINE, [...porte(20), 'montmartre']]);
    const bloquees = [];
    expect(lieu.garees.length).toBeGreaterThan(5);
    for (const p of lieu.garees) {
      const ronds = STATICS.filter(s => s.tag === 'garee' && p.ronds.some(r => Math.hypot(s.x - r.x, s.y - r.y) < 0.01));
      poserRonds(ronds, false);
      let loin = 0;
      for (const [throttle, brake] of [[1, 0], [0, 1]]) for (const steer of [0, 0.5, -0.5]) {
        const s = makeCar(p.x, p.y, p.h); for (let k = 0; k < 150; k++) stepCar(s, { steer, throttle, brake, handbrake: false }, DEFAULT_CAR, DT);
        loin = Math.max(loin, Math.hypot(s.x - p.x, s.y - p.y));
      }
      poserRonds(ronds, true);
      if (!(loin > 3) || ronds.length !== 3) bloquees.push([p.cle, +loin.toFixed(1), ronds.length]);
    }
    expect(bloquees).toEqual([]);
  }, 200_000);
});
