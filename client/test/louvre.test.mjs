// T497 : le lieu `louvre` (docs/lieux/louvre.md) : cotes de la pyramide, bassins et verre qu'on ne traverse pas, axe de l'arc à
// l'Horloge libre, guichets praticables jusqu'à leur barrière.
import { describe, expect, it } from 'vitest';
import { ZONES } from '@shared/zones';
import { charger, marcher, preparer } from './lieu/index.mjs';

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
  it('dôme de l\'Horloge à la cote de `carree`, seul dans ses maillages', async () => {
    const h = n => Math.max(...sommets(n).map(p => p[2]));
    // T505 : la crête du vrai pavillon, lue dans le paquet de `carree` : il ne change pas de forme quand la cour s'ouvre
    const vrai = (await charger('carree')).paquet.mailles.find(m => m.nom === 'carree-ouest-dos').att.position.a, crete = Math.max(...vrai.filter((_, i) => i % 3 === 1));
    expect(crete).toBeGreaterThan(43); expect(Math.abs(Math.max(h('louvre-horloge'), h('louvre-horloge-dos')) - crete)).toBeLessThan(0.05);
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
    const c = ZONES.find(z => z.nom === 'carree'), V = sommets('porte-carree'), m = [0, 1].map(i => (Math.min(...V.map(p => p[i])) + Math.max(...V.map(p => p[i]))) / 2), [x, y] = jeu(...m);
    expect(Math.hypot(x - c.x, y - c.y)).toBeLessThan(0.6);
    // au-delà des barrières
    for (const [u, v] of [[133, 1.2], [-137.7, -146], [-109.1, 150]]) expect(atteint(k.g, u, v), `${u}, ${v}`).toBe(false);
  });
  it('hommes illustres : posés sur les dés de la terrasse, tournés vers la cour ; le cavalier sur son socle', () => {
    const lots = paquet.inst.filter(l => l.nom.startsWith('i-homme-')), S = [];
    // une pose : x, hauteur, -y, tour, échelle
    for (const l of lots) for (let i = 0; i < l.poses.length; i += 5) { const x = l.poses[i] - 1189.2, y = -l.poses[i + 2] - 23.4; S.push([x * Math.cos(A) + y * Math.sin(A), y * Math.cos(A) - x * Math.sin(A), l.poses[i + 1], l.poses[i + 3] - A]); }
    expect(lots.length).toBe(5); expect(S.length).toBe(76);
    // l'image des dés : un dessus de mur à 9,05 m juste sous chaque statue
    const dessus = ['louvre-mur-place', 'louvre-mur-cour', 'louvre-mur-dos-cour', 'louvre-mur-dos-place', 'louvre-mur-ombre'].flatMap(sommets).filter(p => Math.abs(p[2] - 9.05) < 0.02);
    for (const [u, v, z] of S) { expect(z).toBeCloseTo(9.05, 2); expect(dessus.filter(p => Math.hypot(p[0] - u, p[1] - v) < 0.75).length, `dé sous ${u.toFixed(1)}, ${v.toFixed(1)}`).toBeGreaterThanOrEqual(4); }
    for (let i = 0; i < S.length; i++) for (let j = 0; j < i; j++) expect(Math.hypot(S[i][0] - S[j][0], S[i][1] - S[j][1])).toBeGreaterThan(2);
    // regard vers la cour, à 20 degrés près
    const nord = S.filter(p => Math.abs(p[1] - 63.3) < 0.6), sud = S.filter(p => Math.abs(p[1] + 64.3) < 0.6);
    expect(nord.length).toBeGreaterThan(15); expect(sud.length).toBeGreaterThan(15);
    for (const p of nord) expect(Math.sin(p[3])).toBeLessThan(-0.9);
    for (const p of sud) expect(Math.sin(p[3])).toBeGreaterThan(0.9);
    const c = paquet.inst.find(l => l.nom === 'i-cavalier').poses, haut = Math.max(...['louvre-mur-place', 'louvre-mur-cour', 'louvre-mur-dos-cour', 'louvre-mur-dos-place'].flatMap(sommets).filter(p => Math.hypot(p[0] + 62.5, p[1] + 16.8) < 2.5).map(p => p[2]));
    expect(Math.abs(c[1] - haut)).toBeLessThan(0.02);
  });
  it('la file et les visiteurs sont debout hors des solides, dans toute la profondeur', () => {
    const g = paquet.vie.gens.map(([x, y]) => { const a = x - 1189.2, b = y - 23.4; return [a * Math.cos(A) + b * Math.sin(A), b * Math.cos(A) - a * Math.sin(A)]; });
    expect(g.filter(([u, v]) => u > -39 && u < -21 && Math.abs(v - 2.2) < 0.8).length).toBe(16);
    for (const [u, v] of g) expect(atteint(k.g, u, v), `${u.toFixed(1)}, ${v.toFixed(1)}`).toBe(true);
    expect(g.some(p => p[0] < -100) && g.some(p => p[0] > 95)).toBe(true);
  });
  it('T505 : hommes illustres et cavalier dans le matériau lisse, le lointain à 160 triangles au moins', () => {
    const lots = paquet.inst.filter(l => l.nom.startsWith('i-homme-') || l.nom === 'i-cavalier'); expect(lots.length).toBe(6);
    // `vcFlat` rend chaque triangle plat : les statues s'y lisaient en papier froissé
    for (const l of lots) { expect(l.mat, l.nom).toBe('z-statue'); expect(l.niveaux.length).toBe(1); expect(l.niveaux[0][0]).toBe(''); }
    // T504 : le niveau léger des 76 statues et du cavalier est une seule copie, sous les figures fines
    const loin = paquet.inst.filter(l => l.mat === 'z-statue-loin'), m = paquet.mailles.find(q => q.nom === 'statues-loin'); expect(loin.length).toBe(1); expect(m.idx.length / 3 / 77).toBeGreaterThan(160);
    const [, , , , e] = loin[0].poses, P = m.att.position.a, bas = new Set(); expect(loin[0].poses.slice(0, 4).every((v, i) => i === 3 || Math.abs(v - [1189.2, 0, -23.4][i]) < 0.01)).toBe(true);
    for (let i = 1; i < P.length; i += 3) { expect(P[i]).toBeLessThan(3); if (Math.abs(P[i] * e - 9.05) < 0.4) bas.add(i); } expect(bas.size).toBeGreaterThan(76);
    expect(paquet.mats.find(q => q.nom === 'z-statue-loin').base).toBe('bois-arbre');
    expect(paquet.mats.find(m => m.nom === 'z-statue').base).toBe('bois-arbre');
  });
  it('T505 : aucun mur éclairé par le renvoi de la cour ne fait face au soleil (guichets)', () => {
    // le renvoi vaut 2,75 fois l'ombre : un mur de cette sorte tourné vers le soleil est surexposé
    const SOLEIL = { x: -0.7930, y: 0.5070, z: 0.3362 };                            // `VERS_SOLEIL`, tools/map/zones_outils.py, repère du rendu
    let n = 0;
    for (const m of paquet.mailles.filter(m => m.nom.startsWith('louvre-mur-dos'))) {
      const a = m.att.normal.a, e = Math.max(...a.slice(0, 3000).map(Math.abs)); for (let i = 0; i < a.length; i += 3) { n++; const d = (a[i] * SOLEIL.x + a[i + 1] * SOLEIL.y + a[i + 2] * SOLEIL.z) / e; if (d > 0.03) throw new Error(`${m.nom} ${i / 3} : ${d.toFixed(2)}`); }
    }
    expect(n).toBeGreaterThan(3000);
  });
  it('T505 : la galerie du sud est continue de l\'aile de Flore (`carrousel`, x = 1000) aux guichets', () => {
    const p = ['louvre-mur-place', 'louvre-mur-dos-place', 'louvre-mur-ombre'].flatMap(sommets).filter(q => q[1] < -108 && q[1] > -131 && q[2] > 15 && q[2] < 21);
    // une colonne de sommets tous les 6 m au plus, de l'aile de Flore au mur des guichets
    const u = [...new Set(p.map(q => Math.round(q[0] * 2) / 2))].filter(v => v > -202.5 && v < -170).sort((a, b) => a - b);
    expect(u[0]).toBeLessThan(-197); for (let i = 1; i < u.length; i++) expect(u[i] - u[i - 1], `${u[i - 1]}`).toBeLessThan(6);
  });
});
