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
  it('le palais (étape 2) : on marche jusqu\'au mur, et ni potelet ni barrière ne longe la façade', () => {
    // du nord vers le sud : la première case atteinte est au pied du mur, rien n'est atteint derrière
    for (const x of [1200, 1240, 1290, 1315]) {
      // sur 6 m de trottoir, une voiture garée n'en couvre que quatre ; le solide est 0,3 m derrière le parement
      const E = []; for (let d = -3; d <= 3; d++) { let y = -50; while (y > -140 && !pris(x + d, y)) y -= 0.1; E.push(ferme('zone-facade', x + d, y)); }
      expect(Math.min(...E), `pied du mur ${x}`).toBeLessThan(1.2);
    }
    // plus à l'est, la clôture reste jusqu'au raccord : `galerie` y dresse encore son mur (T715)
    const cloture = k.monde.statics.filter(s => /potelet|barriere/.test(s.tag) && s.x > 1190 && s.x < 1320 && s.y > -112);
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
  // étape 3 : les édifices notables
  const piece = nom => paquet.mailles.find(m => m.nom === nom);
  // points d'une maille dans le repère de l'Institut : u le long de la façade, v vers le fleuve, z la hauteur
  const C = [1443.55, -315.4], A = [0.992, 0.126];
  const repere = nom => { const P = piece(nom).att.position.a, R = []; for (let i = 0; i < P.length; i += 3) { const x = P[i] - C[0], y = -P[i + 2] - C[1]; R.push([x * A[0] + y * A[1], y * A[0] - x * A[1], P[i + 1]]); } return R; };
  it('l\'Institut : coupole dans l\'axe du pont, tambour et lanterne, deux ailes symétriques', () => {
    const R = [...repere('arts-institut'), ...repere('arts-institut-dos')].filter(p => p[2] > 0.5 && p[1] < 45);
    const haut = R.filter(p => p[2] > 20 && Math.abs(p[0]) < 12);
    expect(Math.max(...haut.map(p => p[2]))).toBeGreaterThan(40); expect(Math.max(...haut.map(p => p[2]))).toBeLessThan(47);
    // la lanterne tombe sur l'axe du tablier prolongé, à un mètre près
    const l = haut.filter(p => p[2] > 38), u = l.reduce((t, p) => t + p[0], 0) / l.length, v = l.reduce((t, p) => t + p[1], 0) / l.length;
    const x = C[0] + u * A[0] - v * A[1], y = C[1] + u * A[1] + v * A[0];
    expect(Math.abs(x - axe(y))).toBeLessThan(1);
    // rien au-dessus des combles hors de la coupole : la silhouette est la sienne
    expect(Math.max(...R.filter(p => Math.abs(p[0]) > 15).map(p => p[2]))).toBeLessThan(28);
    const g = Math.min(...R.map(p => p[0])), d = Math.max(...R.map(p => p[0]));
    expect(d - g).toBeGreaterThan(80); expect(Math.abs(d + g)).toBeLessThan(6);
  });
  it('le tablier : des lames sur toute sa longueur et sa largeur, à plat', () => {
    // dans l'atlas du palais, au ras du sol, entre les deux bouts du pont : une face sous chaque mètre de l'axe et de ses côtés
    const m = piece('arts-institut'), P = m.att.position.a, T = [];
    for (let t = 0; t < m.idx.length; t += 3) { const q = [0, 1, 2].map(k => m.idx[t + k] * 3); if (q.every(j => Math.abs(P[j + 1]) < 0.2)) T.push(q.map(j => [P[j], -P[j + 2]])); }
    const dans = (x, y) => T.some(([a, b, c]) => { const f = (p, q) => (q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0]), s = [f(a, b), f(b, c), f(c, a)]; return s.every(e => e >= -1e-3) || s.every(e => e <= 1e-3); });
    const vides = []; for (let y = -105; y >= -249; y -= 1) for (const e of [-4.5, -2, 0.3, 2, 4.5]) if (!dans(axe(y) + e, y)) vides.push(`${y} ${e}`);
    expect(vides).toEqual([]);
  });
  it('le verre du garde-corps longe les deux bords, transparent, et les bancs sont des solides', () => {
    const m = piece('arts-verre'), P = m.att.position.a, cotes = [new Set(), new Set()];
    for (let i = 0; i < P.length; i += 3) { const y = -P[i + 2], e = P[i] - axe(y); expect(Math.abs(e)).toBeGreaterThan(4); expect(P[i + 1]).toBeLessThan(1.2); cotes[e > 0 ? 1 : 0].add(Math.round(y / 5)); }
    for (const c of cotes) expect(c.size).toBeGreaterThanOrEqual(28);
    expect(paquet.mats.find(q => q.nom === 'z-verre').opac).toBeLessThan(0.5);
    const bancs = k.monde.statics.filter(s => /banc/.test(s.tag) && s.y < -105 && s.y > -250);
    expect(bancs.length).toBeGreaterThan(3); for (const b of bancs) expect(Math.abs(b.x - axe(b.y))).toBeLessThan(1.5);
  });
});
