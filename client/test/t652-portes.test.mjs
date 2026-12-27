// T652, étape 5 : la porte `fayette`/`peletier` passée en voiture à 8 et 14 m/s, dans les deux sens (banc de porte-voiture.mjs, moteur et
// paquets réels) : le lieu d'après est ouvert avant la voiture, aucune barrière ne la freine, aucun choc, deux lieux chargés au plus, et aucune
// façade de vue lointaine n'est dessinée à moins de 35 m. Au retour, `fayette` refermé est rouvert de loin : c'est `retourA` au catalogue de
// `peletier` (sans lui, demandé à 60 m ou à 9 s de route, il s'ouvre à moins de 100 m de la porte : l'essai échoue).
import { afterAll, beforeAll, describe, expect, it, vi } from 'vitest';
vi.mock('../src/zones/inst', async o => ({ ...(await o()), monterCopies: () => ({ mailles: [], geometries: [], maj() {} }) }));
// décompresser une fois chaque paquet
vi.mock('../src/zones/paquet', async o => { const m = await o(), vus = new Map(); return { ...m, decompresser: async f => { const k = f.length + ':' + f[9]; if (!vus.has(k)) vus.set(k, await m.decompresser(f)); return vus.get(k); } }; });
import { brancher } from './t550-conduite.mjs';
import { cat, JUSQU_A_OPERA, passer } from './porte-voiture.mjs';
beforeAll(() => brancher(vi)); afterAll(() => { vi.unstubAllGlobals(); vi.restoreAllMocks(); });

/** La file libre de la rue La Fayette, 1,2 m à gauche de l'axe (piste cyclable à gauche, voitures garées à droite). Le retour part à plus de
 *  150 m de la porte : `fayette` s'est refermé pendant la halte. */
const FILE = -1.2, ALLER = [[-140, FILE], [100, FILE]], RETOUR = [[178, FILE], [-110, FILE]];
const AVANT = [...JUSQU_A_OPERA, 'fayette'], APRES = [...JUSQU_A_OPERA, [521.5, 1245.5, 'fayette', 26], 'peletier'];
/** Distance à la porte d'où le parent refermé doit être rouvert au retour (m) : au-delà de ce que donnent 60 m ou 9 s de route. */
const RETOUR_OUVERT = 100;

describe('T652 : la porte de la rue Le Peletier en voiture', () => {
  it('le catalogue ouvre la rue entière, chaque lieu derrière le précédent', () => {
    const rue = ['fayette', 'peletier', 'maubeuge1', 'maubeuge2', 'maubeuge3', 'maubeuge4'];
    expect(rue.slice(1).map(n => cat(n).parent)).toEqual(rue.slice(0, -1));
    expect(cat('peletier').retourA).toBe(170);
  });
  for (const v of [8, 14]) it(`fayette / peletier à ${v} m/s, aller et retour : ouverte à temps, sans frein ni choc, vue lointaine à plus de 35 m`, async () => {
    for (const [sens, points, chaine, vers] of [['aller', ALLER, AVANT, 'peletier'], ['retour', RETOUR, APRES, 'fayette']]) {
      const r = await passer({ nom: 'peletier', vers, chaine, points, v }), ou = `peletier ${sens} à ${v} m/s`;
      console.log(`${ou} : ouverte à ${r.ouverte?.toFixed(0)} m de la porte, vitesse la plus basse près d'elle ${r.vmin.toFixed(1)} m/s, façade lointaine dessinée au plus près à ${r.pres.toFixed(0)} m (${r.presDe})`);
      expect(r.deja, `${ou} : lieu d'arrivée déjà ouvert au départ`).toBe(false);
      expect([ou, r.chocs, r.arrive]).toEqual([ou, [], true]);
      expect(r.frein, ou).toBe(1); expect(r.attente, ou).toBe(0); expect(r.lieux, ou).toBeLessThanOrEqual(2);
      expect(r.ouverte, ou).toBeGreaterThan(sens === 'retour' ? RETOUR_OUVERT : v);
      expect(r.vmin, ou).toBeGreaterThan(v * 0.9);
      expect(Number.isFinite(r.pres), ou).toBe(true); expect(r.pres, ou).toBeGreaterThan(35);
    }
  }, 240000);
});
