// T711 (B997) : à la jonction de deux boîtes de l'aire des six lieux de la rue de Maubeuge, un joueur qui pousse droit, dans l'axe d'une
// des deux rues ou entre les deux, passe dans la boîte d'après : il ne se plante pas dans le coin d'un bout de boîte que la suivante ne
// couvre pas. Puis, avec le mobilier du paquet, la traversée du carrefour de Châteaudun à pied, dans les deux sens.
import { afterEach, describe, expect, it } from 'vitest';
import { boiteAire, desinscrire, inscrire, ZONES } from '@shared/zones';
import { boxU, boxV, fermerZone, ouvrirZone, staticGap } from '@shared/world';
import { DEFAULT_WALKER, makeWalker, stepWalker, WALKER_R } from '@shared/walker';
import { charger, monter } from './lieu/monde.mjs';

const RUE = ['fayette', 'peletier', 'maubeuge1', 'maubeuge2', 'maubeuge3', 'maubeuge4'], cat = n => ZONES.find(z => z.nom === n);
/** Toutes les boîtes de la rue, dans l'ordre où on les longe : [nom, boîte, cap de son axe] (l'axe long, du carrefour La Fayette au viaduc). */
const BOITES = RUE.flatMap(n => cat(n).aire.map((a, i) => [`${n} ${i + 1}`, boiteAire(a), (90 + (a[4] ?? 0)) * Math.PI / 180]));
/** Marche `s` secondes au cap `h` sans lâcher, et rend l'état. */
function pousser(x, y, h, s) { const w = makeWalker(x, y, h); for (let i = 0; i < s * 60; i++) stepWalker(w, Math.cos(h), Math.sin(h), DEFAULT_WALKER, [], 1 / 60); return w; }

const ouverts = []; afterEach(() => { for (const f of ouverts.splice(0)) f(); });

/** Les poches d'une jonction : départs dans la boîte `a`, à 8 m du bord de `b` au moins, sur toute sa largeur ; cinq caps de l'axe de `a` à
 *  celui de `b`. Une poche : 9 s plus tard on est arrêté sans être entré de 2 m dans `b`. */
function poches([na, a, ha], [nb, b, hb], sens) {
  const r = [], long = Math.min(a.hh - 1, 25), dedans = w => b.hw - Math.abs(boxU(b, w.x, w.y)) >= WALKER_R - 0.01 && b.hh - Math.abs(boxV(b, w.x, w.y)) > 2;
  const d = Math.atan2(Math.sin(hb - ha), Math.cos(hb - ha));
  // le point de l'axe de `a` le plus près de `b`
  let s0 = 0, best = 1e9; for (let s = -a.hh; s <= a.hh; s += 0.25) { const e = Math.hypot(a.x + Math.cos(ha) * s - b.x, a.y + Math.sin(ha) * s - b.y) - 0; if (e < best) { best = e; s0 = s; } }
  for (const lat of [-0.9, -0.45, 0, 0.45, 0.9]) for (const k of [0.5, 0.75, 1]) {
    const s = s0 - sens * long, l = lat * (a.hw - WALKER_R), x = a.x + Math.cos(ha) * s - Math.sin(ha) * l, y = a.y + Math.sin(ha) * s + Math.cos(ha) * l;
    const h = ha + d * k + (sens < 0 ? Math.PI : 0), w = pousser(x, y, h, 9);
    if (!dedans(w) && Math.hypot(w.vx, w.vy) < 0.3) r.push(`${na} vers ${nb}, de (${x.toFixed(1)} ; ${y.toFixed(1)}) au cap ${(h * 180 / Math.PI).toFixed(0)} : arrêt en (${w.x.toFixed(1)} ; ${w.y.toFixed(1)})`);
  }
  return r;
}

/** Poches connues, hors des deux lieux corrigés ici (docs/lieux/maubeuge.md, B1023) : redans de 0,3 à 0,9 m entre deux largeurs de rue, et le coin de deux virages. Une ligne de moins quand on en ferme une. */
const CONNUES = ['fayette 2 vers fayette 1', 'maubeuge1 3 vers maubeuge2 1', 'maubeuge2 1 vers maubeuge1 3', 'maubeuge3 1 vers maubeuge3 2', 'maubeuge3 2 vers maubeuge3 1', 'maubeuge3 3 vers maubeuge3 2', 'maubeuge4 1 vers maubeuge3 3', 'peletier 1 vers peletier 2'];

describe('T711 : aucune poche aux jonctions de la rue', () => {
  it('chaque jonction de deux boîtes se passe en poussant droit, dans les deux sens, sauf les poches connues', () => {
    for (const n of RUE) { inscrire({ nom: n, aire: cat(n).aire.map(boiteAire), solides: [], trottoirs: [] }); ouverts.push(() => desinscrire(n)); }
    const P = [];
    for (let i = 0; i + 1 < BOITES.length; i++) P.push(...poches(BOITES[i], BOITES[i + 1], 1), ...poches(BOITES[i + 1], BOITES[i], -1));
    expect(P.filter(p => !CONNUES.some(c => p.startsWith(`${c}, `)))).toEqual([]);
    expect(CONNUES.filter(c => !P.some(p => p.startsWith(`${c}, `)))).toEqual([]);
  });

  it('témoin : les boîtes d\'avant plantent le joueur au carrefour de Châteaudun et au carrefour Ambroise-Paré', () => {
    const avant = { maubeuge1: [[737.667, 1620.661, 7.0, 25.5, 9.9], [786.578, 1738.137, 7.45, 107.6, -28.4]], maubeuge4: [[1380.707, 2621.719, 7.85, 71.0, -21.3], [1389.034, 2814.997, 7.6, 132.5, 6.3]] };
    for (const [n, aire] of Object.entries(avant)) {
      inscrire({ nom: n, aire: aire.map(boiteAire), solides: [], trottoirs: [] }); ouverts.push(() => desinscrire(n));
      const [a, b] = aire.map((q, i) => [`${n} ${i + 1}`, boiteAire(q), (90 + q[4]) * Math.PI / 180]);
      expect(poches(b, a, -1).length, n).toBeGreaterThan(0);
    }
  });

  it('carrefour de Châteaudun, avec son mobilier : à pied vers le sud et vers le nord, sans lâcher la flèche', async () => {
    const { paquet } = await charger('maubeuge1'); ouvrirZone(paquet.sim, -2); ouverts.push(() => fermerZone('maubeuge1', -2));
    // le relecteur, planté en (741,8 ; 1640,5) : plein sud depuis (747 ; 1657) ; et de part et d'autre
    for (const [x, y] of [[745, 1658], [747, 1657], [749, 1655]]) for (const cap of [-90, -84]) { const w = pousser(x, y, cap * Math.PI / 180, 6); expect(w.y, `de ${x} ; ${y} au cap ${cap}, arrivé en ${w.x.toFixed(1)} ; ${w.y.toFixed(1)}`).toBeLessThan(1628); }
    for (const x of [735, 738]) for (const cap of [75, 62]) { const w = pousser(x, 1625, cap * Math.PI / 180, 8); expect(w.y, `de ${x} ; 1625 au cap ${cap}, arrivé en ${w.x.toFixed(1)} ; ${w.y.toFixed(1)}`).toBeGreaterThan(1655); }
  });
});

describe('T711 (B996) : les voitures garées de `maubeuge4` sont au bord du trottoir', () => {
  it('au moins 4,9 m de chaussée libre d\'un seul tenant tout le long de la seconde boîte', async () => {
    const { cat: c, paquet } = await charger('maubeuge4'), { sim } = monter(c, paquet), b = sim.aire[1];
    const dansPoly = (p, x, y) => { let d = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) if ((p[i][1] > y) !== (p[j][1] > y) && x < p[i][0] + (y - p[i][1]) * (p[j][0] - p[i][0]) / (p[j][1] - p[i][1])) d = !d; return d; };
    const pres = [];
    // du carrefour (22 m après le bas de la boîte) à 6 m du bout
    for (let v = -b.hh + 22; v < b.hh - 6; v += 1) {
      let l = 0, max = 0;
      for (let u = -b.hw; u <= b.hw; u += 0.1) {
        const x = b.x + u * b.ca - v * b.sa, y = b.y + u * b.sa + v * b.ca, bon = !sim.trottoirs.some(p => dansPoly(p, x, y)) && !sim.solides.some(s => Math.abs(s.x - x) < 9 && Math.abs(s.y - y) < 9 && staticGap(s, x, y) < 0);
        l = bon ? l + 0.1 : 0; max = Math.max(max, l);
      }
      if (max < 4.9) pres.push(`(${(b.x - v * b.sa).toFixed(0)} ; ${(b.y + v * b.ca).toFixed(0)}) : ${max.toFixed(1)} m`);
    }
    expect(pres).toEqual([]);
  });
});
