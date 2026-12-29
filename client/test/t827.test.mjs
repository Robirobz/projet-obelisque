// T827 : la place rendue par `galerie` pour l'ouverture de `arts` (quai jusqu'au pont des Arts) : ce que le raccord demande au parent reste libre,
// et le sol n'a plus qu'un maillage de bordures et un de peinture, sur une seule feuille.
import { expect, it } from 'vitest';
import { charger, preparer } from './lieu/index.mjs';
import { controler, PLAFONDS } from './lieu/regles.mjs';

/** Raccord médian (`node test/lieu.mjs --raccord`) : ce que le parent garde pour la vue de son enfant. */
const RACCORD = { triangles: 4000, appels: 6 };

it('galerie garde la place du raccord vers l\'est', async () => {
  const { cat, paquet } = await charger('galerie'), r = controler(preparer(cat, paquet), ['budget-triangles', 'budget-appels']);
  expect(r['budget-triangles'].valeur).toBeLessThanOrEqual(PLAFONDS.triangles - RACCORD.triangles);
  expect(r['budget-appels'].valeur).toBeLessThanOrEqual(PLAFONDS.appels - RACCORD.appels);
});

it('bordures et peinture : un maillage chacune, d\'un bout à l\'autre du quai, sur la même feuille', async () => {
  const { paquet } = await charger('galerie'), M = paquet.mailles, X = m => { const p = m.att.position.a, x = []; for (let i = 0; i < p.length; i += 3) x.push(p[i]); return [x.reduce((a, b) => Math.min(a, b)), x.reduce((a, b) => Math.max(a, b))]; };
  for (const sorte of ['bordures', 'peinture']) {
    const l = M.filter(m => m.nom.startsWith(`galerie-${sorte}`)); expect(l.length, sorte).toBe(1);
    const [a, b] = X(l[0]); expect(a, sorte).toBeLessThan(600); expect(b, sorte).toBeGreaterThan(1040);
  }
  const feuilles = paquet.mats.filter(m => ['bordure', 'peinture'].includes(m.base)).map(m => m.tex.solCarte); expect(new Set(feuilles).size).toBe(1);
});
