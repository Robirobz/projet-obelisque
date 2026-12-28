// Le tour de l'Opéra ouvert aux voitures (28 déc., demandé par Paul : la barrière du bout de la rue Scribe laissait passer à pied et
// arrêtait la voiture en pleine chaussée). Vrais paquets, vrai moteur des zones, vrai modèle de voiture.
import { afterAll, beforeAll, describe, expect, it, vi } from 'vitest';
vi.mock('../src/zones/inst', async o => ({ ...(await o()), monterCopies: () => ({ mailles: [], geometries: [], maj() {} }) }));
import { ZONES } from '@shared/zones';
import { brancher, poser, rouler } from './t550-conduite.mjs';
import { TRAJETS } from './t550-trajets.mjs';
beforeAll(() => brancher(vi)); afterAll(() => { vi.unstubAllGlobals(); vi.restoreAllMocks(); });
const G = ZONES.find(z => z.nom === 'garnier'), CHAINE = TRAJETS.find(t => t.nom === 'ouest, par le boulevard').chaine;
const BOULEVARD = [[288, 1090]], PORTE = [[292, 1066], [298, 1055]], SCRIBE = [[304, 1020], [309, 985], [315, 945]], AUBER = [[322, 934], [345, 929], [380, 919], [425, 906], [445, 908]],
  HALEVY = [[463, 925], [460, 950], [451, 1000], [443, 1046]], GLUCK = [[425, 1055], [380, 1064], [352, 1073.5]], EPINGLE = [[300, 1058], [308, 1064], [318, 1069.5], [330, 1073], [343, 1075.5]];
const env = l => [...l].reverse(), tour = async (points, v) => rouler(await poser(330, 1108, Math.PI + 0.248, v, CHAINE), points, v, { porte: [G.x, G.y] });
describe('en voiture autour de l\'Opéra', () => {
  it('le catalogue l\'ouvre aux voitures, au niveau de serveur qui les y admet', () => { expect([G.pietons, G.aCote, G.proto]).toEqual([undefined, true, 15]); });
  for (const v of [8, 14]) {
    it(`du boulevard, tout le tour à ${v} m/s : aucun choc`, async () => {
      const r = await tour([...BOULEVARD, ...PORTE, ...SCRIBE, ...AUBER, ...HALEVY, ...GLUCK], v); expect([r.chocs, r.arrive]).toEqual([[], true]);
    }, 60000);
    // l'épingle de la rue Gluck est étroite : on peut y frotter sa barrière, qui se voit ; nulle part ailleurs
    it(`l'autre sens à ${v} m/s : aucun choc hors de l'épingle, et la voiture ressort sur le boulevard`, async () => {
      const r = await tour([...BOULEVARD, PORTE[0], ...EPINGLE, ...env(GLUCK), ...env(HALEVY), ...env(AUBER), ...env(SCRIBE), ...env(PORTE), ...BOULEVARD], v);
      expect([r.chocs.filter(c => c.x > 348 || c.y < 1050), r.arrive]).toEqual([[], true]);
    }, 60000);
  }
});
