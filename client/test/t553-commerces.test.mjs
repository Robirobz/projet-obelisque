// T553 : les commerces de la rue Tronchet, lus dans le paquet du lieu et dans sa fiche ; sans eux (paquet v9), aucun des quatre premiers essais ne passe.
import fs from 'node:fs';
import { beforeAll, describe, expect, it } from 'vitest';
import { charger } from './lieu/index.mjs';

const lire = f => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8');
const COMMERCES = JSON.parse(lire('tools/lieux/tronchet/fiche.json')).paquet.style.commerces.map(([cote, y0, y1, cle]) => ({ cote, y0, y1, cle }));
/** Commerces sans enseigne : fermés, à louer, ou derrière une façade de pierre. */
const MUETS = ['ferme1', 'ferme2', 'gris', 'louer'];
const NOMMES = COMMERCES.filter(c => !MUETS.includes(c.cle));
let P, faces, relief, verre;

/** Les rectangles d'un maillage (deux triangles à la suite, quatre sommets), avec leurs lectures de texture. */
function rectangles(m) {
  const p = m.att.position.a, u = m.att.uv?.a, r = [];
  for (let i = 0; i + 5 < m.idx.length; i += 3) {
    const a = m.idx[i], v = [0, 1, 2, 3].map(k => a + k);
    if (new Set(Array.from(m.idx.slice(i, i + 6))).size !== 4 || Math.max(...m.idx.slice(i, i + 6)) !== a + 3) continue;
    r.push({ m: m.nom, P: v.map(k => [p[3 * k], -p[3 * k + 2], p[3 * k + 1]]), U: u ? v.map(k => [u[2 * k], u[2 * k + 1]]) : [] }); i += 3;
  }
  return r;
}
const bornes = (Q, k) => [Math.min(...Q.map(q => q[k])), Math.max(...Q.map(q => q[k]))];
const du = (c, [x0, x1], [y0, y1]) => c.cote * (x0 + x1) > 0 && Math.min(y0, y1) > c.y0 - 0.6 && Math.max(y0, y1) < c.y1 + 0.6;
const long = Q => Math.hypot(Q[1][0] - Q[0][0], Q[1][1] - Q[0][1]);
/** Les noms d'un commerce : grands rectangles debout, à hauteur de bandeau, dont la lecture est plus longue que haute (le fond tiré à côté lit un texel). */
const noms = c => faces.filter(f => { const z = bornes(f.P, 2); return du(c, bornes(f.P, 0), bornes(f.P, 1)) && z[0] > 2.2 && z[1] - z[0] > 0.3 && z[1] - z[0] < 0.75 && long(f.P) > 1.2 && Math.abs(f.U[1][0] - f.U[0][0]) * 1024 > 30 && bornes(f.P, 0)[1] - bornes(f.P, 0)[0] < long(f.P); });

beforeAll(async () => {
  P = (await charger('tronchet')).paquet;
  faces = P.mailles.filter(m => /-boutiques-(ombre|soleil)$/.test(m.nom)).flatMap(rectangles);
  relief = P.mailles.filter(m => /-(mobilier\d?|boutiques-(ombre|soleil))$/.test(m.nom));
  verre = P.mailles.filter(m => m.nom.endsWith('-boutiques-verre')).flatMap(rectangles);
});

/** Un triangle opaque coupe-t-il le segment A-B ? */
function coupe(A, B) {
  const d = B.map((v, k) => v - A[k]);
  for (const m of relief) {
    const p = m.att.position.a;
    for (let i = 0; i < m.idx.length; i += 3) {
      const [a, b, c] = [0, 1, 2].map(k => { const v = m.idx[i + k]; return [p[3 * v], -p[3 * v + 2], p[3 * v + 1]]; });
      if (Math.min(a[1], b[1], c[1]) > Math.max(A[1], B[1]) || Math.max(a[1], b[1], c[1]) < Math.min(A[1], B[1])) continue;
      const e = b.map((v, k) => v - a[k]), f = c.map((v, k) => v - a[k]), h = [d[1] * f[2] - d[2] * f[1], d[2] * f[0] - d[0] * f[2], d[0] * f[1] - d[1] * f[0]], D = e[0] * h[0] + e[1] * h[1] + e[2] * h[2];
      if (Math.abs(D) < 1e-9) continue;
      const s = A.map((v, k) => v - a[k]), u = (s[0] * h[0] + s[1] * h[1] + s[2] * h[2]) / D, q = [s[1] * e[2] - s[2] * e[1], s[2] * e[0] - s[0] * e[2], s[0] * e[1] - s[1] * e[0]], v = (d[0] * q[0] + d[1] * q[1] + d[2] * q[2]) / D, t = (f[0] * q[0] + f[1] * q[1] + f[2] * q[2]) / D;
      if (u >= 0 && v >= 0 && u + v <= 1 && t > 0 && t < 1) return true;
    }
  }
  return false;
}

describe('T553 : commerces de la rue Tronchet', () => {
  it('chaque commerce a son enseigne, entière entre ses piles, à l’endroit et sans étirement', () => {
    expect(NOMMES.length).toBe(46);
    for (const c of NOMMES) {
      const N = noms(c); expect(N.length, c.cle).toBeGreaterThan(0);
      for (const { P: Q, U } of N) {
        const y = bornes(Q, 1), tex = P.tex.find(t => t.nom === 'boutiques'); expect(y[0], c.cle).toBeGreaterThan(c.y0 - 0.01); expect(y[1], c.cle).toBeLessThan(c.y1 + 0.01);
        // vu de la rue, le nom se lit de gauche à droite et de bas en haut
        expect((Q[1][1] - Q[0][1]) * c.cote, c.cle).toBeLessThan(0); expect(U[1][0] - U[0][0], c.cle).toBeGreaterThan(0); expect(U[3][1] - U[0][1], c.cle).toBeGreaterThan(0);
        const forme = long(Q) / (Q[3][2] - Q[0][2]), lue = (U[1][0] - U[0][0]) * tex.l / ((U[3][1] - U[0][1]) * tex.h); expect(Math.abs(forme / lue - 1), c.cle).toBeLessThan(0.2);
      }
    }
  });
  it('aucun store, drapeau ni corniche ne passe devant le nom, vu de 8 m à hauteur de caméra, à moins de 1,5 m du mur (témoin : une planche posée devant se voit)', () => {
    const cache = c => noms(c).reduce((n, { P: Q }) => { for (let k = 0.05; k < 1; k += 0.1) for (const z of [0.2, 0.5, 0.8]) { const B = [0, 1, 2].map(i => Q[0][i] + (Q[1][i] - Q[0][i]) * k + (Q[3][i] - Q[0][i]) * z), x = B[0] - c.cote * 0.02; n += coupe([x - c.cote * 1.5, B[1], B[2] + (2.4 - B[2]) * 1.5 / 8], [x, B[1], B[2]]); } return n; }, 0);
    for (const c of NOMMES) expect(cache(c), c.cle).toBe(0);
    const c = NOMMES[0], [{ P: Q }] = noms(c), x = Q[0][0] - c.cote * 0.5; relief.push({ nom: 'planche', att: { position: { a: [[x, c.y0, 0], [x, c.y1, 0], [x, c.y1, 9], [x, c.y0, 9]].flatMap(([a, b, z]) => [a, z, -b]) } }, idx: [0, 1, 2, 0, 2, 3] });
    expect(cache(c)).toBeGreaterThan(0); relief.pop();
  });
  it('chaque commerce a une glace et, derrière elle, un fond de 50 cm au moins', () => {
    for (const c of COMMERCES) {
      const V = verre.filter(f => du(c, bornes(f.P, 0), bornes(f.P, 1))); expect(V.length, c.cle).toBeGreaterThan(0);
      const mur = Math.max(...V.map(f => -c.cote * f.P[0][0])), F = faces.filter(f => du(c, bornes(f.P, 0), bornes(f.P, 1)) && bornes(f.P, 2)[1] - bornes(f.P, 2)[0] > 1.5 && mur + c.cote * f.P[0][0] > 0.5); expect(F.length, `fond de ${c.cle}`).toBeGreaterThan(0);
    }
  });
  it('deux voisins ne montrent jamais la même vitrine, et aucune matière de plus', () => {
    const vu = c => faces.filter(f => du(c, bornes(f.P, 0), bornes(f.P, 1)) && bornes(f.P, 2)[1] - bornes(f.P, 2)[0] > 1.5).map(f => f.U[0][1].toFixed(3) + ' ' + f.U[3][1].toFixed(3) + ' ' + f.U[0][0].toFixed(1)).sort().join();
    const objets = c => { const r = new Set(); for (const m of P.mailles.filter(k => /-boutiques-(ombre|soleil)$/.test(k.nom))) { const p = m.att.position.a, u = m.att.uv.a; for (let v = 0; v < p.length / 3; v++) if (p[3 * v] * c.cote > 0 && -p[3 * v + 2] > c.y0 && -p[3 * v + 2] < c.y1 && p[3 * v + 1] < 2) r.add(`${u[2 * v].toFixed(3)} ${u[2 * v + 1].toFixed(3)}`); } return [...r].sort().join() + vu(c); };
    for (const g of [-1, 1]) { const L = COMMERCES.filter(c => c.cote === g).map(objets); expect(L.length).toBeGreaterThan(20); for (let i = 1; i < L.length; i++) expect(L[i] !== L[i - 1], `commerce ${i} du côté ${g}`).toBe(true); }
    for (const m of P.mats.filter(k => /boutique|vitrine/.test(k.nom))) expect(['t38-vitres', 'nappe-eau']).toContain(m.base);
  });
  it('aucun vrai nom dans le jeu, et chaque nom inventé en diffère de deux lettres au moins', () => {
    const table = lire('docs/lieux/commerces.md').split('\n').filter(l => /^\| .+ \| .+ \| .+ \|$/.test(l) && l.split('|').length === 8 && !/Réel|octets|\d+ \/ \d+/.test(l)).flatMap(l => { const c = l.split('|').slice(1, -1).map(v => v.trim().replaceAll('*', '')); return [[c[0], c[1]], [c[2], c[3]], [c[4], c[5]]]; }).filter(([a]) => a);
    expect(table.length).toBeGreaterThan(80);
    const nu = s => s.normalize('NFD').replace(/[^A-Za-z0-9]/g, '').toLowerCase();
    const ecart = (a, b) => { let L = Array.from({ length: b.length + 1 }, (_, j) => j); for (let i = 1; i <= a.length; i++) { const M = [i]; for (let j = 1; j <= b.length; j++) M[j] = Math.min(L[j] + 1, M[j - 1] + 1, L[j - 1] + (a[i - 1] !== b[j - 1])); L = M; } return L[b.length]; };
    for (const [vrai, jeu] of table) expect(ecart(nu(vrai), nu(jeu)), `${vrai} / ${jeu}`).toBeGreaterThanOrEqual(2);
    expect(ecart('fnac', 'fnoc')).toBe(1);
    const code = ['enseignes_rue', 'boutiques', 'pieces_vitrine', 'enseignes_luxe', 'boutiques_luxe', 'pieces_luxe', 'malesherbes'].map(f => lire(`tools/lieux/commun/${f}.py`)).join('\n'), paquet = ['tronchet', 'royale', 'madeleine'].map(n => JSON.stringify(JSON.parse(lire(`tools/lieux/${n}/fiche.json`)).paquet.style.commerces)).join('\n') + JSON.stringify(P.mailles.map(m => m.nom).concat(P.tex.map(t => t.nom), P.mats.map(m => m.nom)));
    // les mots courants (« Orange », « Paul ») ne sont cherchés que comme texte d'enseigne
    const enseignes = [...code.matchAll(/\bE\((['"])(.+?)\1, /g)].map(m => nu(m[2])); expect(enseignes.length).toBeGreaterThan(60);
    // le vrai nom en entier, pas au début d'un nom plus long (« L'Éclusette »)
    const entier = v => new RegExp(`(?<!\\p{L})${v.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?!\\p{L})`, 'iu'); expect(entier('Fauchon').test('chez FAUCHON.')).toBe(true);
    for (const [vrai] of table) { expect(enseignes, vrai).not.toContain(nu(vrai)); if (vrai.length > 6) for (const t of [code, paquet]) expect(entier(vrai).test(t), vrai).toBe(false); }
  });
});
