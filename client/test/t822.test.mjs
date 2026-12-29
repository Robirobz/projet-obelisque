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
  it('le palais (étape 2) : on marche jusqu\'au mur, et ni potelet ni barrière ne longe la façade ou la grille de l\'Infante', () => {
    // du nord vers le sud : la première case atteinte est au pied du mur, ou de la grille ; rien n'est atteint derrière
    for (const [tag, xs] of [['zone-facade', [1200, 1240, 1290, 1315]], ['zone-grille', [1330, 1360, 1390]]]) for (const x of xs) {
      // sur 6 m de trottoir, une voiture garée n'en couvre que quatre ; le solide est 0,3 m derrière le parement
      const E = []; for (let d = -3; d <= 3; d++) { let y = -50; while (y > -140 && !pris(x + d, y)) y -= 0.1; E.push(ferme(tag, x + d, y)); }
      expect(Math.min(...E), `${tag} ${x}`).toBeLessThan(1.2);
    }
    // les potelets relevés sont à l'est de x 1400, devant l'axe du pont
    const cloture = k.monde.statics.filter(s => /potelet|barriere/.test(s.tag) && s.x > 1190 && s.x < 1398 && s.y > -112);
    expect(cloture.map(s => `${s.tag} ${s.x.toFixed(0)} ${s.y.toFixed(0)}`)).toEqual([]);
  });
  it('les fenêtres du palais sont en creux de 0,3 à 0,45 m, à chaque travée', () => {
    // [de, vers, pas d'une travée] : la Grande Galerie, l'aile sud de la cour Carrée
    for (const [a, b, pas] of [[[1094.4, -128.4], [1265, -109.8], 9.6], [[1346, -47.5], [1398, -41.1], 4.6]]) {
      const L = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L], vues = new Set();
      for (const m of paquet.mailles.filter(m => /^arts-mur/.test(m.nom))) {
        const P = m.att.position.a;
        for (let i = 0; i < P.length; i += 3) {
          const x = P[i] - a[0], y = -P[i + 2] - a[1], s = x * u[0] + y * u[1], creux = y * u[0] - x * u[1];
          if (s > 0 && s < L && P[i + 1] > 1 && P[i + 1] < 17 && creux > 0.3 && creux < 0.45) vues.add(Math.floor(s / pas));
        }
      }
      expect(vues.size, `travées creusées de ${a}`).toBeGreaterThanOrEqual(Math.floor(L / pas));
    }
  });
});
