// T504 : la vraie boucle du Louvre, à pied : place, rue de Rivoli, guichets de Rohan, cour Napoléon, guichets du Carrousel, quai, place ; et
// du jardin à la rue par la cour. Vrai moteur, vrai catalogue, vraies aires et vrais solides (`lieu/chaine-reelle.mjs`). Pas d'écran.
import { describe, expect, it, vi } from 'vitest';

const M = vi.hoisted(() => ({ cars: [], pedSt: [{ x: 0, y: 0 }], remotes: [], net: { online: false } }));
vi.mock('../src/jeu/monde', () => ({ cars: M.cars, pedSt: M.pedSt, PED_N: 1 }));
vi.mock('../src/jeu/reseau', () => ({ remotes: M.remotes }));
vi.mock('../src/net', () => ({ net: M.net }));
vi.mock('../src/jeu/explosions', () => ({ placeLibre: () => true, aSaPlace: () => {} }));
import { DEFAULT_WALKER, makeWalker } from '@shared/walker';
import { SPRINT } from '@shared/sprint';
import { PORTES, ZONES } from '@shared/zones';
import { aller, B, DT, jardin, NOMS, rang, rester, toutes, vues } from './lieu/chaine-reelle.mjs';

const BOUCLE = [[104, 165], [140, 179], [560, 179], [760, 178], [1040, 177], [1067, 170], [1068, 158], [1070, 138], [1072, 122], [1080, 100], [1088, 60], [1092, 0], [1086, -14], [1078, -60], [1064, -100], [1063, -116], [1064.5, -131], [1062, -152], [1030, -158], [900, -168], [610, -176], [560, -172], [200, -172], [112, -168], [60, -150]];
const TOUR = ['rivoli', 'rohan', 'louvre', 'galerie', 'quai'], place = async () => { const s = makeWalker(60, 150, 0); await rester(s, 1); return s; };

describe('la boucle du Louvre', () => {
  for (const [nom, v] of [['en marchant', DEFAULT_WALKER.speed], ['en sprint', SPRINT.v]]) it(`${nom}, dans les deux sens : aucun piège, une barrière attendue 2,5 s au plus, deux lieux dessinés au plus, rien ne part en vue`, async () => {
    const s = await place(), ordre = [], coince = []; let max = 0, attente = 0, pire = 0, av = null, n = 0;
    // presque immobile : contre la barrière d'une porte qui n'a pas fini de s'ouvrir, c'est une attente, bornée ; ailleurs, un piège
    B.voir = () => {
      max = Math.max(max, vues().length); if (B.ici !== ordre.at(-1)) ordre.push(B.ici);
      if (av && n++ > 60 && Math.hypot(s.x - av[0], s.y - av[1]) < 0.3 * v * DT) { if (PORTES.some(p => Math.abs((s.x - p.x) * p.nx + (s.y - p.y) * p.ny) < 1 && Math.hypot(s.x - p.x, s.y - p.y) < 22)) attente++; else coince.push([Math.round(s.x), Math.round(s.y)].join()); } else { pire = Math.max(pire, attente); attente = 0; }
      av = [s.x, s.y];
    };
    for (const [P, T] of [[BOUCLE, TOUR], [[...BOUCLE].reverse(), [...TOUR].reverse()]]) {
      ordre.length = 0; n = 0; const r = await aller(s, P, v); expect(r.saut).toBeLessThan(v * DT * 1.05 + 0.01); expect(ordre.filter(k => k >= 0).map(k => NOMS[k])).toEqual(T);
    }
    expect(coince.length, coince.join(' ')).toBeLessThan(5); expect(pire * DT).toBeLessThan(2.5);
    expect(max).toBe(2); expect(B.retraits).toEqual([]);
  }, 120000);
  it('du jardin à la rue de Rivoli et au quai, par la cour', async () => {
    const s = await jardin(), axe = [[620, 0], [642, 26], [690, 26], [706, 0], [975, 0.8], [1008, 3], [1016, -20], [1072, -20]];
    await aller(s, [...axe, ...BOUCLE.slice(4, 10).reverse()], 12); expect(NOMS[B.ici]).toBe('rohan'); await aller(s, [...BOUCLE.slice(5, 17)], 12); expect(NOMS[B.ici]).toBe('galerie');
  }, 60000);
  it('à chaque image, derrière chaque porte, le vrai lieu ou son image : jamais les deux, jamais aucun', async () => {
    const s = await place(), faux = new Set(); let vu = 0;
    B.voir = () => { const V = vues(); vu++; for (const [a, b] of [['louvre', 'rohan'], ['louvre', 'galerie'], ['rohan', 'louvre'], ['galerie', 'louvre']]) if (V.includes(a) && toutes(a, `loin-${b}`) !== +!V.includes(b)) faux.add(`${a} vers ${b}, x ${Math.round(s.x / 10) * 10}`); };
    await aller(s, BOUCLE, 12); await aller(s, [...BOUCLE].reverse(), 12); expect(vu).toBeGreaterThan(5000); expect([...faux]).toEqual([]);
  }, 60000);
  it('témoin : le paquet de Rohan absent, la porte tient et l\'on n\'atteint pas la cour', async () => {
    const s = await place(); B.bloque = 'rohan'; await expect(aller(s, BOUCLE.slice(0, 9), 12)).rejects.toThrow(/arrêté/); expect(NOMS[B.ici]).toBe('rivoli');
  }, 60000);
  it('les quatre lieux sont ouverts et leurs six portes dans le graphe', () => {
    expect(TOUR.filter(n => ZONES[rang(n)].horsJeu)).toEqual([]);
    const P = PORTES.map(p => [p.a < 0 ? 'place' : NOMS[p.a], NOMS[p.b]].sort().join()); for (const [a, b] of [['place', 'rivoli'], ['rivoli', 'rohan'], ['rohan', 'louvre'], ['louvre', 'galerie'], ['galerie', 'quai'], ['quai', 'place']]) expect(P).toContain([a, b].sort().join());
  });
});
