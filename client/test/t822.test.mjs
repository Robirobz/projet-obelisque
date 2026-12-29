// T822 : `arts` au bord de la Seine : on longe le quai et le tablier du pont des Arts, un solide ferme le bord, on ne va jamais sur l'eau, la pierre porte ses joints.
import { describe, expect, it } from 'vitest';
import { charger, preparer } from './lieu/index.mjs';

const { cat, paquet } = await charger('arts'), k = preparer(cat, paquet);
const pris = (x, y) => k.g[k.G.c(x, y)] === 2;
/** Distance d'un point au rectangle d'un solide. */
const ecart = (s, x, y) => { const c = s.ca ?? 1, n = s.sa ?? 0, u = x - s.x, v = y - s.y; return Math.hypot(Math.max(0, Math.abs(u * c + v * n) - s.hw), Math.max(0, Math.abs(v * c - u * n) - s.hh)); };
const ferme = (tag, x, y) => Math.min(...k.monde.statics.filter(s => s.tag === tag).map(s => ecart(s, x, y)));
/** L'axe OSM du pont, de (1416,8 ; -102,1) à (1436 ; -252,5). */
const axe = y => 1416.8 + (-102.1 - y) * 19.2 / 150.4;

describe('arts (T822)', () => {
  it('le tablier : 8 à 10 m praticables, et le garde-corps juste au bord', () => {
    for (const y of [-130, -160, -178, -200]) {
      const X = []; for (let d = -12; d <= 12; d += 0.1) if (pris(axe(y) + d, y)) X.push(d);
      const [a, b] = [X[0], X.at(-1)]; expect(b - a, `largeur ${y}`).toBeGreaterThan(8); expect(b - a, `largeur ${y}`).toBeLessThan(10);
      for (const d of [a, b]) expect(ferme('zone-balustrade', axe(y) + d, y), `bord ${y}`).toBeLessThan(1);
    }
  });
  it('le quai : le parapet au bord, et personne sur l\'eau', () => {
    for (const x of [1150, 1200, 1245]) {
      let y = -300; while (y < -140 && !pris(x, y)) y += 0.1;
      // le plus au sud où l'on se tienne : au pied du parapet
      expect(ferme('zone-parapet', x, y), `bord ${x}`).toBeLessThan(1);
    }
  });
  it('l\'eau, et la pierre avec ses joints (`aLocal`), sont dans le paquet', () => {
    const de = nom => paquet.mailles.find(m => m.nom === nom);
    expect(de('arts-seine').tri).toBeGreaterThan(0); expect(Object.keys(de('arts-quais').att)).toContain('aLocal');
  });
});
