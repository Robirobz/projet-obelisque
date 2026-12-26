// T497 : le lieu `louvre` (docs/lieux/louvre.md) : cotes de la pyramide, bassins et verre qu'on ne traverse pas, axe de l'arc à
// l'Horloge libre, guichets praticables jusqu'à leur barrière.
import { describe, expect, it } from 'vitest';
import { charger, HORS_JEU, marcher, preparer } from './lieu/index.mjs';

const { cat, paquet } = await charger('louvre'), k = preparer(cat, paquet);
const A = 5 * Math.PI / 180;
/** Repère du palais (u vers l'est, v vers le nord, pyramide au centre) vers le jeu. */
const jeu = (u, v) => [1189.2 + u * Math.cos(A) - v * Math.sin(A), 23.4 + u * Math.sin(A) + v * Math.cos(A)];
const atteint = (g, u, v) => g[k.G.c(...jeu(u, v))] === 2;
/** Sommets d'un maillage dans le repère du palais, [u, v, hauteur]. */
function sommets(nom) {
  const m = paquet.mailles.find(q => q.nom === nom); expect(m, nom).toBeTruthy();
  const p = m.att.position.a, r = [];
  for (let i = 0; i < p.length; i += 3) { const x = p[i] - 1189.2, y = -p[i + 2] - 23.4; r.push([x * Math.cos(A) + y * Math.sin(A), y * Math.cos(A) - x * Math.sin(A), p[i + 1]]); }
  return r;
}

describe('louvre', () => {
  it('pyramide : 35,4 m de côté, 21,6 m de haut, trois pyramidions', () => {
    const V = sommets('louvre-verre'), G = V.filter(([u, v]) => Math.abs(u) < 18.5 && Math.abs(v) < 18.5);
    // en largeur (v) : à l'ouest, les joues de verre de l'entrée dépassent du pied
    const large = Math.max(...G.map(p => p[1])) - Math.min(...G.map(p => p[1]));
    expect(Math.abs(large - 35.4)).toBeLessThan(0.3);
    const haut = Math.max(...G.map(p => p[2]));
    expect(Math.abs(haut - 21.6)).toBeLessThan(0.3);
    for (const [u, v] of [[0, 45.6], [0, -45.6], [45.8, 0]]) expect(V.some(p => Math.hypot(p[0] - u, p[1] - v) < 0.3 && p[2] > 3), `pyramidion ${u}, ${v}`).toBe(true);
  });
  it('dôme de l\'Horloge à la cote de `carree`, seul dans ses maillages', () => {
    const h = n => Math.max(...sommets(n).map(p => p[2]));
    expect(Math.abs(Math.max(h('louvre-horloge'), h('louvre-horloge-dos')) - 42.1)).toBeLessThan(0.1);
    // rien au-dessus du faîte du fronton de ce pavillon dans les murs, qui restent quand `carree` est dessiné
    for (const n of ['louvre-mur-cour', 'louvre-mur-dos-cour']) expect(Math.max(...sommets(n).filter(p => p[0] > 125).map(p => p[2])), n).toBeLessThan(35.5);
  });
  it('verre et bassins arrêtent, et ce sont leurs solides qui arrêtent', () => {
    const points = [[0, 0], [12, 12], [0, 45.6], [25, 30], [25, -30], [-20.2, 30], [-20.2, -30], [0, 25], [0, -25], [27, 0]];
    for (const [u, v] of points) expect(atteint(k.g, u, v), `${u}, ${v}`).toBe(false);
    const sans = marcher(k.G, k.cat, k.monde.sim, k.monde.statics.filter(s => { const x = s.x - 1189.2, y = s.y - 23.4; return Math.hypot(x, y) > 52; }));
    for (const [u, v] of points) expect(atteint(sans, u, v), `sans solides : ${u}, ${v}`).toBe(true);
  });
  it('on va de la porte au passage de l\'Horloge, et au fond des guichets', () => {
    for (const [u, v] of [[-60, 0], [90, 0], [128, 1.1], [-137.7, -139], [-109.1, 143]]) expect(atteint(k.g, u, v), `${u}, ${v}`).toBe(true);
    // la barrière de l'Horloge est à la porte même de `carree`
    const c = HORS_JEU.find(z => z.nom === 'carree'), V = sommets('porte-carree'), m = [0, 1].map(i => (Math.min(...V.map(p => p[i])) + Math.max(...V.map(p => p[i]))) / 2), [x, y] = jeu(...m);
    expect(Math.hypot(x - c.x, y - c.y)).toBeLessThan(0.6);
    // au-delà des barrières
    for (const [u, v] of [[133, 1.2], [-137.7, -146], [-109.1, 150]]) expect(atteint(k.g, u, v), `${u}, ${v}`).toBe(false);
  });
});
