// T824, raccord (ii) : du quai d'`arts` au bout est de `pontneuf`, le Pont Neuf d'une rive à l'autre et la place Dauphine, avec le vrai moteur,
// les vrais paquets, le vrai marcheur et la vraie voiture. Le chemin entre deux repères est cherché sur une grille, dans les aires et hors des solides.
import { afterAll, beforeAll, describe, expect, it, vi } from 'vitest';
import { DEFAULT_WALKER } from '@shared/walker';
import { SPRINT } from '@shared/sprint';
import { ZONES } from '@shared/zones';
import { staticGap } from '@shared/world';
import { charger, lignee } from './lieu/index.mjs';
import { allures, libre, monterDuo, versPorte } from './lieu/passage.mjs';
import { depuis, passer } from './porte-voiture.mjs';
import { brancher, H } from './t550-conduite.mjs';

// les copies et la décompression ne jouent aucun rôle dans un trajet (comme t608)
vi.mock('../src/zones/inst', async o => ({ ...(await o()), monterCopies: () => ({ mailles: [], geometries: [], maj() {} }) }));
vi.mock('../src/zones/paquet', async o => { const m = await o(), vus = new Map(); return { ...m, decompresser: async f => { const k = f.length + ':' + f[9]; if (!vus.has(k)) vus.set(k, await m.decompresser(f)); return vus.get(k); } }; });

const cat = nom => ZONES.find(z => z.nom === nom), P = { ...cat('pontneuf'), a: 'arts', b: 'pontneuf' };
let sims;
beforeAll(async () => { brancher(vi); H.etapes = 2700; sims = monterDuo(await charger('arts'), await charger('pontneuf')); }, 120_000);
afterAll(() => { vi.unstubAllGlobals(); vi.restoreAllMocks(); H.etapes = 0; });

/** De repère en repère, sur une grille d'un demi-mètre (A*, une case serrée coûte plus) : des points tous les 4 m ; lève s'il n'y a aucun passage. */
function route(reperes, pied) {
  // les solides sont repris ici : `libre` ne voit ni les boîtes (`staticGap` vaut 0 dedans, jamais moins) ni un long solide loin de son milieu (B1397)
  const sol = sims.flatMap(q => q.solides), ouvert = libre(sims.map(q => ({ ...q, solides: [] })), pied), bon = (x, y) => ouvert(x, y) && !sol.some(q => Math.abs(q.x - x) < (q.r ?? Math.hypot(q.hw, q.hh)) + 0.1 && Math.abs(q.y - y) < (q.r ?? Math.hypot(q.hw, q.hh)) + 0.1 && staticGap(q, x, y) < 0.05), r = pied ? 0.55 : 1.3, large = 2.6, vus = new Map();
  const tient = (x, y, m) => bon(x, y) && [0, 1, 2, 3, 4, 5, 6, 7].every(k => bon(x + m * Math.cos(k * Math.PI / 4), y + m * Math.sin(k * Math.PI / 4)));
  const prix = (i, j) => { const k = i + ':' + j; if (!vus.has(k)) vus.set(k, !tient(i / 2, j / 2, r) ? 0 : tient(i / 2, j / 2, large) ? 1 : 3); return vus.get(k); };
  const tout = [];
  for (let n = 1; n < reperes.length; n++) {
    const [a, b] = [reperes[n - 1], reperes[n]].map(q => q.map(v => Math.round(v * 2))), h = (i, j) => Math.hypot(i - b[0], j - b[1]);
    const de = new Map([[a.join(), null]]), cout = new Map([[a.join(), 0]]), tas = [[h(...a), ...a]];
    let fin = null;
    while (tas.length && !fin && de.size < 400_000) {
      let m = 0; for (let k = 1; k < tas.length; k++) if (tas[k][0] < tas[m][0]) m = k;
      const [, i, j] = tas[m]; tas[m] = tas.at(-1); tas.pop();
      if (i === b[0] && j === b[1]) { fin = i + ',' + j; break; }
      for (const [u, v] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]]) {
        const p = prix(i + u, j + v), k = `${i + u},${j + v}`, c = cout.get(`${i},${j}`) + p * Math.hypot(u, v);
        if (p && !(cout.get(k) <= c)) { cout.set(k, c); de.set(k, [i, j]); tas.push([c + h(i + u, j + v), i + u, j + v]); }
      }
    }
    if (!fin) throw new Error(`aucun passage ${pied ? 'à pied' : 'en voiture'} de (${reperes[n - 1]}) à (${reperes[n]})`);
    const bout = []; for (let q = b; q; q = de.get(q.join())) bout.push([q[0] / 2, q[1] / 2]);
    bout.reverse(); tout.push(...bout.slice(tout.length ? 1 : 0));
  }
  // lissé sur 2 m de part et d'autre
  const lisse = tout.map((_, i) => { const k = Math.min(4, i, tout.length - 1 - i), q = tout.slice(i - k, i + k + 1); return [0, 1].map(c => q.reduce((t, v) => t + v[c], 0) / q.length); });
  return lisse.filter((_, i) => i % 8 === 0 || i === lisse.length - 1);
}

const bout = z => z.aire.flatMap(([x, y, , h, a = 0]) => [1, -1].map(q => [x - q * (h - 4) * Math.sin(a * Math.PI / 180), y + q * (h - 4) * Math.cos(a * Math.PI / 180)])).reduce((m, q) => (Math.hypot(q[0] - z.x, q[1] - z.y) > Math.hypot(m[0] - z.x, m[1] - z.y) ? q : m));
/** Chaque lieu de la chaîne depuis la place, jusqu'à `arts`, et `pontneuf` si l'on en part. */
const chaine = de => [...lignee(cat('arts')).slice(0, -1).flatMap(z => [[...depuis(z.nom, 20, 0), z.nom], [...bout(z), z.nom, 26]]), ...(de === 'arts' ? ['arts'] : [[...depuis('arts', 20, 0), 'arts'], [...bout(cat('arts')), 'arts', 26], 'pontneuf'])];

// le quai, de la Grande Galerie à la tête du Pont Neuf
const QUAI = [[1300, -119], [1420, -84], [1500, -63.6], [1580, -46], [1660, -33], [1736, -22]];
const BRAS = [[1746.5, -45], [1743, -130], [1741.5, -182]];
const TRAJETS = {
  'du quai d\'`arts` à la tête du pont': QUAI,
  'le Pont Neuf d\'une rive à l\'autre': [[1700, -27], [1746.5, -45], [1743, -130], [1741.5, -182], [1737, -230], [1735, -270], [1733, -298]],
  'du grand bras au bout est, par le quai des Orfèvres': [...BRAS, [1739.5, -212], [1768, -228], [1809, -250], [1850, -271.5]],
};
const DAUPHINE = [[1742, -195], [1776, -201], [1812, -196], [1848, -189], [1850, -215], [1836, -231], [1800, -212], [1776, -201], [1742, -195]];
const PIED = [['à pied', { pied: true, v: 6, allure: DEFAULT_WALKER.speed }], ['en sprint', { pied: true, v: 6, allure: SPRINT.v }]];
const VOITURE = [['à 8 m/s', { v: 8 }], ['à 14 m/s', { v: 14 }]];

// en voiture, on lève le pied avant un virage, comme un conducteur (`allures`)
async function faire(points, o, connus = []) {
  const V = o.pied ? null : allures(points, o.v);
  const de = points[0][0] < P.x ? 'arts' : 'pontneuf', vers = points.at(-1)[0] < P.x ? 'arts' : 'pontneuf';
  const t = await passer({ nom: 'pontneuf', vers, chaine: chaine(de), points: points.map(([x, y], i) => [...versPorte(P, x, y), V?.[i] ?? o.v]), ...o });
  expect(t.chocs.map(c => [Math.round(c.x), Math.round(c.y)])).toEqual(connus);
  expect(t.arrive, `arrêt en ${t.fin.map(Math.round)}`).toBe(true);
  expect([t.frein, t.trop]).toEqual([1, '']);
  return t;
}

describe('arts – pontneuf : traversées longues (T824)', () => {
  for (const [quoi, reperes] of Object.entries(TRAJETS)) for (const [comment, o] of [...PIED, ...VOITURE]) {
    it(`${quoi}, ${comment}, aller et retour`, async () => {
      const R = route(reperes, !!o.pied);
      // B1396 : au raccord du Pont Neuf et du quai des Orfèvres, l'aire a une encoche invisible ; à 14 m/s, à l'aller, la voiture y tape une fois.
      // Corrigée, cette attente rougit : la retirer.
      await faire(R, o, quoi.includes('Orfèvres') && o.v === 14 ? [[1759, -222]] : []); await faire([...R].reverse(), o);
    }, 300_000);
  }
  for (const [comment, o] of PIED) it(`le tour de la place Dauphine, ${comment}, dans les deux sens`, async () => {
    const R = route(DAUPHINE, true);
    await faire(R, o); await faire([...R].reverse(), o);
  }, 300_000);
  it('témoin : un mur en travers du quai ferme le passage', () => {
    const q = sims[1], mur = { kind: 'box', x: 1600, y: -42, hw: 0.5, hh: 30, ca: 1, sa: 0 };
    q.solides.push(mur);
    try { expect(() => route(QUAI, true)).toThrow('aucun passage'); } finally { q.solides.pop(); }
  }, 60_000);
});
