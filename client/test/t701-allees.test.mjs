// T701 : allées taillées, haies et encadrements du Rond-Point, lus dans le paquet. Chaque essai tombe sur rondpoint v13 : houppiers en
// boules au-dessus de l'avenue, bacs gris sous les haies, pelouse sous les rangs, aile du théâtre à un seul niveau de baies sans cadre.
import { beforeAll, describe, expect, it } from 'vitest';
import { charger } from './lieu/index.mjs';

describe('T701 : le Rond-Point, allées, haies, théâtre', () => {
  let M, P;
  beforeAll(async () => {
    P = (await charger('rondpoint')).paquet; M = {};
    // par maillage, un triangle : [[x, y du jeu, hauteur] × 3]
    for (const m of P.mailles) { const p = m.att?.position?.a; if (!p) continue; const L = M[m.nom.replace(/^zone-/, '')] = []; for (let k = 0; k < m.idx.length; k += 3) L.push([0, 1, 2].map(j => { const i = m.idx[k + j] * 3; return [p[i], -p[i + 2], p[i + 1]]; })); }
  });
  const de = re => Object.entries(M).filter(([n]) => re.test(n)).flatMap(([, L]) => L);
  const bas = t => Math.min(...t.map(v => v[2])), haut = t => Math.max(...t.map(v => v[2])), milieu = t => [0, 1, 2].map(k => (t[0][k] + t[1][k] + t[2][k]) / 3);

  it('les quatre rangs de l’avenue sont des rideaux : sur 180 m, un dessous de feuilles entre 5 et 5,6 m sans trou de plus de 3 m, et rien ne descend sous 4 m', () => {
    // le dessous d'un bloc : des triangles couchés, à 5,35 m
    const F = de(/^rondpoint-platanes/), plats = F.filter(t => haut(t) - bas(t) < 0.05 && bas(t) > 5 && haut(t) < 5.6);
    for (const [y0, y1] of [[13, 19], [32, 39], [-20, -14], [-35, -29]]) {
      const l = plats.filter(t => { const y = milieu(t)[1]; return y > y0 && y < y1; }).map(t => [Math.min(...t.map(v => v[0])), Math.max(...t.map(v => v[0]))]);
      const vides = []; for (let x = -820; x < -640; x++) if (!l.some(([a, b]) => a <= x && x <= b)) vides.push(x);
let suite = 0, pire = 0; for (let x = -820; x < -640; x++) { suite = vides.includes(x) ? suite + 1 : 0; pire = Math.max(pire, suite); }
      expect(pire, `rang y ${y0} à ${y1}, plus long trou (m)`).toBeLessThanOrEqual(3); expect(vides.length, `rang y ${y0} à ${y1}, mètres sans feuilles`).toBeLessThanOrEqual(30);
    }
    expect(F.filter(t => { const [x, y] = milieu(t); return x > -820 && x < -640 && y > -40 && y < 39 && haut(t) > 2 && bas(t) < 4; }).length).toBe(0);
  });

  it('chaque tronc d’un rang porte son solide, et un seul', () => {
    const inst = P.inst.find(i => /platanes$/.test(i.nom)), S = P.sim.solides.filter(s => s.tag === 'zone-arbre'); let n = 0;
    for (let k = 0; k < inst.poses.length; k += 5) {
      const x = inst.poses[k], y = -inst.poses[k + 2]; if (x < -830 || x > -610 || Math.abs(y) > 40) continue;
      n++; expect(S.filter(s => Math.hypot(s.x - x, s.y - y) < 0.1).length, `tronc (${x.toFixed(1)}, ${y.toFixed(1)})`).toBe(1);
    }
    expect(n).toBeGreaterThan(60);
  });

  it('la haie du bord nord sort de terre : ses feuilles descendent à 2 cm du sol, sur toute sa longueur', () => {
    const S = P.sim.solides.filter(s => s.tag === 'zone-jardiniere' && Math.abs(s.y - 130) < 2 && s.x > -850 && s.x < -606 && Math.max(s.hw, s.hh) > 5); expect(S.length).toBeGreaterThan(0);
    const F = de(/^rondpoint-platanes/).filter(t => haut(t) < 1.7 && haut(t) > 1.3 && bas(t) < 0.02 && Math.abs(milieu(t)[1] - 130) < 2);
    for (const s of S) { const d = Math.max(s.hw, s.hh); for (let x = s.x - d + 0.5; x < s.x + d - 0.5; x += 1) expect(F.some(t => Math.min(...t.map(v => v[0])) <= x && x <= Math.max(...t.map(v => v[0]))), `haie en x ${x.toFixed(1)}`).toBe(true); }
  });

  it('l’aile du théâtre : huit fenêtres sur deux niveaux à l’ouest, chacune son vitrage entre deux jambages en saillie de 7 cm', () => {
    // façade ouest à x -811,2 : vitrages 22 cm derrière, encadrements 7 cm devant
    const T = de(/^rondpoint-mobilier/).filter(t => milieu(t)[1] > -119.5 && milieu(t)[1] < -83), plan = x => T.filter(t => t.every(v => Math.abs(v[0] - x) < 0.012));
    const vitres = plan(-810.98), cadres = plan(-811.27);
    for (const [za, zb] of [[1.15, 2.75], [4, 5.4]]) {
      const v = new Set(vitres.filter(t => Math.abs(bas(t) - za) < 0.02 && Math.abs(haut(t) - zb) < 0.02).map(t => Math.round((Math.min(...t.map(q => q[1])) + Math.max(...t.map(q => q[1]))) / 2 * 20) / 20)); expect(v.size, `vitrages à ${za} m`).toBe(8);
      for (const y of v) expect(cadres.filter(t => Math.abs(bas(t) - za) < 0.02 && Math.abs(haut(t) - zb) < 0.02 && Math.abs(Math.abs(milieu(t)[1] - y) - 0.67) < 0.12).length, `jambages en y ${y}`).toBe(4);
    }
  });
});
