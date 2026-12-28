// T553, T557, T570 : les commerces de la rue Tronchet, de la rue du Havre, du boulevard Haussmann et de la place Saint-Augustin, lus dans le paquet du lieu, sa fiche et ses rangées ; sans eux (tronchet v9, havre v7, haussmann v13, augustin v7), aucun des quatre premiers essais ne passe.
import fs from 'node:fs';
import { beforeAll, describe, expect, it } from 'vitest';
import { charger } from './lieu/index.mjs';

const lire = f => fs.readFileSync(new URL('../../' + f, import.meta.url), 'utf8');
/** Commerces sans enseigne : un rideau de fer baissé (T571 : les autres locaux vides annoncent leur ouverture). */
const MUETS = ['ferme2',
  // T696 : `trouville` est à cheval sur la porte x -1465 ; la coupe de T686 n'en garde que 4,2 m de devanture, sans enseigne : en jeu, une petite boutique sans nom (à réécrire, `champs-reste.md`)
  'trouville'];
/** Lieu : [commerces, dont ceux à enseigne]. */
const LIEUX = { tronchet: [50, 49], havre: [24, 24], haussmann: [25, 25], augustin: [36, 36], georgev: [42, 41] };
/** Un mur à commerces hors de `rangees.json`, repère du lieu [x0, y0, x1, y1] : le pied des maisons du grand magasin de l'est du boulevard. */
const AUSSI = { haussmann: [[-15.2, 207.3, -15.4, 296]] };
const FICHES = Object.fromEntries(Object.keys(LIEUX).map(nom => [nom, JSON.parse(lire(`tools/lieux/${nom}/fiche.json`)).paquet.style]));

/** Les commerces d'un lieu, chacun dans le repère de son mur : `m` son milieu, `t` le long du mur, `n` vers la rue (repère du jeu), `l` sa longueur. */
function commerces(nom) {
  const st = FICHES[nom], [ox, oy, cap] = st.repere ?? [0, 0, 90], a = (cap - 90) * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
  const jeu = (x, y) => [ox + x * c - y * s, oy + x * s + y * c], lieu = (x, y) => [(x - ox) * c + (y - oy) * s, (y - oy) * c - (x - ox) * s];
  const murs = JSON.parse(lire(`tools/lieux/${nom}/rangees.json`)).rangees.map(r => ({ a: r.slice(0, 2), b: r.slice(2, 4), n: r.slice(4, 6), A: lieu(...r.slice(0, 2)), B: lieu(...r.slice(2, 4)), N: [r[4] * c + r[5] * s, r[5] * c - r[4] * s] }));
  for (const [x0, y0, x1, y1] of AUSSI[nom] ?? []) murs.push({ a: jeu(x0, y0), b: jeu(x1, y1), n: [c, s], A: [x0, y0], B: [x1, y1], N: [1, 0] });
  return st.commerces.map(q => {
    const cle = q.at(-1); let mur, p, l;
    if (q.length === 4) {
      const [g, y0, y1] = q, y = (y0 + y1) / 2, x = w => w.A[0] + (w.B[0] - w.A[0]) * (y - w.A[1]) / (w.B[1] - w.A[1]);
      mur = murs.filter(w => g * w.N[0] < -0.9 && Math.min(w.A[1], w.B[1]) < y && y < Math.max(w.A[1], w.B[1]) && g * x(w) > 0).sort((u, v) => Math.abs(x(u)) - Math.abs(x(v)))[0]; p = jeu(x(mur), y); l = y1 - y0;
    } else {
      p = jeu(...q[0]); l = q[1]; const d = w => Math.abs((p[0] - w.a[0]) * w.n[0] + (p[1] - w.a[1]) * w.n[1]), k = w => ((p[0] - w.a[0]) * (w.b[0] - w.a[0]) + (p[1] - w.a[1]) * (w.b[1] - w.a[1])) / Math.hypot(w.b[0] - w.a[0], w.b[1] - w.a[1]) ** 2;
      mur = murs.filter(w => d(w) < 2 && k(w) > 0 && k(w) < 1).sort((u, v) => d(u) - d(v))[0];
    }
    const L = Math.hypot(mur.b[0] - mur.a[0], mur.b[1] - mur.a[1]), t = [(mur.b[0] - mur.a[0]) / L, (mur.b[1] - mur.a[1]) / L], e = (p[0] - mur.a[0]) * mur.n[0] + (p[1] - mur.a[1]) * mur.n[1];
    return { cle, l, t, n: mur.n, m: [p[0] - mur.n[0] * e, p[1] - mur.n[1] * e], cote: q.length === 4 ? q[0] : 0, y: q[1] };
  });
}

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
/** Les points dans le repère du mur : le long, vers la rue, hauteur. */
const mur = (c, Q) => Q.map(([x, y, z]) => [(x - c.m[0]) * c.t[0] + (y - c.m[1]) * c.t[1], (x - c.m[0]) * c.n[0] + (y - c.m[1]) * c.n[1], z]);
const du = (c, Q) => { const M = mur(c, Q), s = bornes(M, 0), d = bornes(M, 1); return d[0] > -3 && d[1] < 4 && s[0] > -c.l / 2 - 0.6 && s[1] < c.l / 2 + 0.6; };
const long = Q => Math.hypot(Q[1][0] - Q[0][0], Q[1][1] - Q[0][1]);

/** Un triangle opaque de `relief` coupe-t-il le segment A-B ? */
function coupe(relief, A, B) {
  const d = B.map((v, k) => v - A[k]);
  for (const m of relief) {
    const p = m.att.position.a;
    for (let i = 0; i < m.idx.length; i += 3) {
      const [a, b, c] = [0, 1, 2].map(k => { const v = m.idx[i + k]; return [p[3 * v], -p[3 * v + 2], p[3 * v + 1]]; });
      if ([0, 1].some(k => Math.min(a[k], b[k], c[k]) > Math.max(A[k], B[k]) || Math.max(a[k], b[k], c[k]) < Math.min(A[k], B[k]))) continue;
      const e = b.map((v, k) => v - a[k]), f = c.map((v, k) => v - a[k]), h = [d[1] * f[2] - d[2] * f[1], d[2] * f[0] - d[0] * f[2], d[0] * f[1] - d[1] * f[0]], D = e[0] * h[0] + e[1] * h[1] + e[2] * h[2];
      if (Math.abs(D) < 1e-9) continue;
      const s = A.map((v, k) => v - a[k]), u = (s[0] * h[0] + s[1] * h[1] + s[2] * h[2]) / D, q = [s[1] * e[2] - s[2] * e[1], s[2] * e[0] - s[0] * e[2], s[0] * e[1] - s[1] * e[0]], v = (d[0] * q[0] + d[1] * q[1] + d[2] * q[2]) / D, t = (f[0] * q[0] + f[1] * q[1] + f[2] * q[2]) / D;
      if (u >= 0 && v >= 0 && u + v <= 1 && t > 0 && t < 1) return true;
    }
  }
  return false;
}

describe.each(Object.entries(LIEUX))('T553, T557, T570 : commerces du lieu %s', (nom, [nombre, avecNom]) => {
  let P, faces, moities, relief, verre; const COMMERCES = commerces(nom), NOMMES = COMMERCES.filter(c => !MUETS.includes(c.cle));
  /** Les noms d'un commerce : grands rectangles debout, à hauteur de bandeau, dont la lecture est plus longue que haute (le fond tiré à côté lit un texel). */
  const noms = c => faces.filter(f => { const z = bornes(f.P, 2); return du(c, f.P) && z[0] > 2.2 && z[1] - z[0] > 0.3 && z[1] - z[0] < 0.75 && long(f.P) > 1.2 && Math.abs(f.U[1][0] - f.U[0][0]) * 1024 > 30 && Math.abs(mur(c, f.P)[1][0] - mur(c, f.P)[0][0]) > 0.99 * long(f.P); });
  beforeAll(async () => {
    P = (await charger(nom, false)).paquet;
    faces = P.mailles.filter(m => /-boutiques-(ombre|soleil)$/.test(m.nom)).flatMap(rectangles);
    // un fond peut n'avoir gardé que celle de ses deux moitiés qu'on voit (T570, caches.py)
    moities = P.mailles.filter(m => /-boutiques-(ombre|soleil)$/.test(m.nom)).flatMap(m => { const p = m.att.position.a, r = []; for (let i = 0; i < m.idx.length; i += 3) r.push([0, 1, 2].map(k => { const v = m.idx[i + k]; return [p[3 * v], -p[3 * v + 2], p[3 * v + 1]]; })); return r; });
    relief = P.mailles.filter(m => /-(mobilier\d?|volumes|boutiques-(ombre|soleil|relief))$/.test(m.nom));
    verre = P.mailles.filter(m => /^(\w+-boutiques|haussmann)-verre$/.test(m.nom)).flatMap(rectangles);
  });
  it('chaque commerce a son enseigne, entière entre ses piles, à l’endroit et sans étirement', () => {
    expect(COMMERCES.length).toBe(nombre); expect(NOMMES.length).toBe(avecNom);
    for (const c of NOMMES) {
      const N = noms(c); expect(N.length, c.cle).toBeGreaterThan(0);
      for (const { P: Q, U } of N) {
        const M = mur(c, Q), y = bornes(M, 0), tex = P.tex.find(t => t.nom === 'boutiques'); expect(y[0], c.cle).toBeGreaterThan(-c.l / 2 - 0.03); expect(y[1], c.cle).toBeLessThan(c.l / 2 + 0.03);
        // vu de la rue, le nom se lit de gauche à droite et de bas en haut
        const droite = [-c.n[1], c.n[0]]; expect((Q[1][0] - Q[0][0]) * droite[0] + (Q[1][1] - Q[0][1]) * droite[1], c.cle).toBeGreaterThan(0); expect(U[1][0] - U[0][0], c.cle).toBeGreaterThan(0); expect(U[3][1] - U[0][1], c.cle).toBeGreaterThan(0);
        const forme = long(Q) / (Q[3][2] - Q[0][2]), lue = (U[1][0] - U[0][0]) * tex.l / ((U[3][1] - U[0][1]) * tex.h); expect(Math.abs(forme / lue - 1), c.cle).toBeLessThan(0.2);
      }
    }
  });
  it('aucun store, drapeau ni corniche ne passe devant le nom, vu de 8 m à hauteur de caméra, à moins de 1,5 m du mur (témoin : une planche posée devant se voit)', () => {
    const cache = c => noms(c).reduce((n, { P: Q }) => { for (let k = 0.05; k < 1; k += 0.1) for (const z of [0.2, 0.5, 0.8]) { const B = [0, 1, 2].map(i => Q[0][i] + (Q[1][i] - Q[0][i]) * k + (Q[3][i] - Q[0][i]) * z), o = d => [B[0] + c.n[0] * d, B[1] + c.n[1] * d]; n += coupe(relief, [...o(1.52), B[2] + (2.4 - B[2]) * 1.5 / 8], [...o(0.02), B[2]]); } return n; }, 0);
    for (const c of NOMMES) expect(cache(c), c.cle).toBe(0);
    const c = NOMMES[0], [{ P: Q }] = noms(c), o = s => [0, 1].map(k => Q[0][k] + c.n[k] * 0.5 + c.t[k] * s); relief.push({ nom: 'planche', att: { position: { a: [[...o(-20), 0], [...o(20), 0], [...o(20), 9], [...o(-20), 9]].flatMap(([a, b, z]) => [a, z, -b]) } }, idx: [0, 1, 2, 0, 2, 3] });
    expect(cache(c)).toBeGreaterThan(0); relief.pop();
  });
  it('chaque commerce a une glace et, derrière elle, un fond de 50 cm au moins', () => {
    for (const c of COMMERCES) {
      const V = verre.filter(f => du(c, f.P)); expect(V.length, c.cle).toBeGreaterThan(0);
      const glace = Math.max(...V.map(f => mur(c, f.P)[0][1])), F = moities.filter(t => du(c, t) && bornes(t, 2)[1] - bornes(t, 2)[0] > 1.5 && glace - bornes(mur(c, t), 1)[1] > 0.5); expect(F.length, `fond de ${c.cle}`).toBeGreaterThan(0);
    }
  });
  it('deux voisins ne montrent jamais la même vitrine, et aucune matière de plus', () => {
    const vu = c => { const r = new Set(); for (const m of P.mailles.filter(k => /-boutiques-(ombre|soleil)$/.test(k.nom))) { const p = m.att.position.a, u = m.att.uv.a; for (let v = 0; v < p.length / 3; v++) { const [[s, d, z]] = mur(c, [[p[3 * v], -p[3 * v + 2], p[3 * v + 1]]]); if (Math.abs(s) < c.l / 2 && d > -3 && d < 0.05 && z < 3.2) r.add(`${u[2 * v].toFixed(3)} ${u[2 * v + 1].toFixed(3)}`); } } return r; };
    // voisins : sur le même mur, moins de 12 m entre leurs bouts ; une maison à cheval sur un angle (`frenac`, `frenac2`) peut se répéter
    const S = COMMERCES.map(vu); let paires = 0;
    COMMERCES.forEach((a, i) => COMMERCES.forEach((b, j) => { if (j <= i || a.cle.replace(/\d$/, '') === b.cle.replace(/\d$/, '') || a.n[0] * b.n[0] + a.n[1] * b.n[1] < 0.99 || Math.abs(mur(a, [[...b.m, 0]])[0][1]) > 1 || Math.hypot(a.m[0] - b.m[0], a.m[1] - b.m[1]) - (a.l + b.l) / 2 > 12) return; paires++; expect(S[i].size, a.cle).toBeGreaterThan(3); const neuf = [...S[j]].filter(k => !S[i].has(k)).length; expect(neuf / S[j].size, `${a.cle} / ${b.cle}`).toBeGreaterThan(0.2); }));
    expect(paires).toBeGreaterThan(nombre / 2);
    for (const m of P.mats.filter(k => /boutique|vitrine/.test(k.nom))) expect(['t38-vitres', 'nappe-eau']).toContain(m.base);
  });
});

describe('T553, T557 : les noms', () => {
  it('aucun vrai nom dans le jeu, et chaque nom inventé en diffère de deux lettres au moins', () => {
    const table = lire('docs/lieux/commerces.md').split('\n').filter(l => /^\| .+ \| .+ \| .+ \|$/.test(l) && l.split('|').length === 8 && !/Réel|octets|\d+ \/ \d+/.test(l)).flatMap(l => { const c = l.split('|').slice(1, -1).map(v => v.trim().replaceAll('*', '')); return [[c[0], c[1]], [c[2], c[3]], [c[4], c[5]]]; }).filter(([a]) => a);
    expect(table.length).toBeGreaterThan(80);
    // T616 : le tableau de l'avenue (`docs/details-elysees.md`, |x|Réel|Jeu|L|Teintes|) passe les mêmes essais ; « Lune » pour son vrai nom y échouait à l'oreille
    const avenue = lire('docs/details-elysees.md').split('\n').filter(l => /^\|-\d+ [NS]\|/.test(l)).map(l => l.split('|').slice(2, 4).map(v => v.trim())); expect(avenue.length).toBeGreaterThanOrEqual(42); table.push(...avenue);
    // T624 : celui de `georgev` (`docs/details-georgev.md`, | x | Côté | Métier | Réel | Jeu | m | Teintes |)
    const georgev = lire('docs/details-georgev.md').split('\n').filter(l => /^\| -\d+ \| [NS] \|/.test(l)).map(l => l.split('|').slice(4, 6).map(v => v.trim())); expect(georgev.length).toBeGreaterThanOrEqual(39); table.push(...georgev);
    // T625 : le tableau du Rond-Point (`docs/details-rondpoint.md`, | x ; y | Métier | Réel | Jeu | Date |)
    const rond = lire('docs/details-rondpoint.md').split('\n').filter(l => /^\| -\d+ ; -?\d+/.test(l)).map(l => l.split('|').slice(3, 5).map(v => v.trim())); expect(rond.length).toBeGreaterThanOrEqual(22); table.push(...rond);
    const nu = s => s.normalize('NFD').replace(/[^A-Za-z0-9]/g, '').toLowerCase();
    const ecart = (a, b) => { let L = Array.from({ length: b.length + 1 }, (_, j) => j); for (let i = 1; i <= a.length; i++) { const M = [i]; for (let j = 1; j <= b.length; j++) M[j] = Math.min(L[j] + 1, M[j - 1] + 1, L[j - 1] + (a[i - 1] !== b[j - 1])); L = M; } return L[b.length]; };
    for (const [vrai, jeu] of table) expect(ecart(nu(vrai), nu(jeu)), `${vrai} / ${jeu}`).toBeGreaterThanOrEqual(2);
    // T714 : le théâtre de la rue des Mathurins (`docs/details-mathurins.md`, | s | Métier | Réel | Jeu | …) portait son vrai nom
    const salle = lire('docs/details-mathurins.md').split('\n').filter(l => /^\| [\d,–]+ N \| théâtre \(36\)/.test(l)).map(l => l.split('|').slice(3, 5).map(v => v.trim())); expect(salle.length).toBe(1); table.push(...salle);
    // T571 : et de deux sons, à peu près : « Gérard Dorelle » et « Krispy Crumb » différaient assez à l'œil, pas à l'oreille
    const son = v => nu(v).replace(/in$/, '5').replace(/eaux?|aux?/g, 'o').replace(/ou|oo/g, 'u').replace(/ph/g, 'f').replace(/qu|ck|c(?![eiyh])|q/g, 'k').replace(/c(?=[eiy])/g, 's').replace(/y/g, 'i').replace(/h|(?<=m)b$/g, '').replace(/ai|ei/g, 'e').replace(/ee/g, 'i').replace(/(.)\1+/g, '$1').replace(/e?s?$/, '');
    for (const [vrai, jeu] of table) expect(ecart(son(vrai), son(jeu)), `à l'oreille, ${vrai} / ${jeu} : ${son(vrai)} / ${son(jeu)}`).toBeGreaterThanOrEqual(2);
    for (const [a, b] of [['Gérard Darel', 'Gérard Dorelle'], ['Krispy Kreme', 'Krispy Crumb'], ['Petit Bateau', 'Petit Bato'], ['Saint James', 'Saint-Jacques'], ['Pop Mart', 'Pop Martin']]) expect(ecart(son(a), son(b)), b).toBeLessThan(2);
    expect(ecart('fnac', 'fnoc')).toBe(1);
    const code = ['enseignes_rue', 'boutiques', 'pieces_vitrine', 'enseignes_luxe', 'boutiques_luxe', 'pieces_luxe', 'malesherbes', 'boutiques_boulevard', 'clichy', 'boutiques_avenue', 'boutiques_georgev', 'boutiques_rondpoint'].map(f => lire(`tools/lieux/commun/${f}.py`)).join('\n'), fiches = Object.values(FICHES).concat(['royale', 'madeleine', 'elysees', 'georgev', 'rondpoint'].map(n => JSON.parse(lire(`tools/lieux/${n}/fiche.json`)).paquet.style.commerces)).map(f => JSON.stringify(f)).join('\n');
    // les mots courants (« Orange », « Paul ») ne sont cherchés que comme texte d'enseigne
    const enseignes = [...code.matchAll(/\bE\((['"])(.+?)\1, /g)].map(m => nu(m[2])); expect(enseignes.length).toBeGreaterThan(60);
    // le vrai nom en entier, pas au début d'un nom plus long (« L'Éclusette »)
    const entier = v => new RegExp(`(?<!\\p{L})${v.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?!\\p{L})`, 'iu'); expect(entier('Fauchon').test('chez FAUCHON.')).toBe(true);
    for (const [vrai] of table) { expect(enseignes, vrai).not.toContain(nu(vrai)); if (vrai.length > 6) for (const t of [code, fiches]) expect(entier(vrai).test(t), vrai).toBe(false); }
  });
});

it('T623 : aucun commerce de l’avenue ne récrit celui d’un autre lieu', () => {
  const dir = new URL('../../tools/lieux/commun/', import.meta.url), clefs = s => [...s.matchAll(/'([\w-]+)': (?:[EB]\(|\(None, dict|\(\()/g)].map(m => m[1]);
  const ici = new Set(clefs(lire('tools/lieux/commun/boutiques_avenue.py')));
  const autres = fs.readdirSync(dir).filter(f => /^(boutiques|enseignes|galerie).*\.py$/.test(f) && f !== 'boutiques_avenue.py').flatMap(f => clefs(lire('tools/lieux/commun/' + f)));
  expect(ici.size).toBeGreaterThan(30);
  expect(autres.filter(k => ici.has(k))).toEqual([]);
});
