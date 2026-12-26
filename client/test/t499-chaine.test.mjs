// T499 : la vraie chaîne du jardin à la cour Carrée (tuileries → carrousel → louvre → carree), jouée avec le vrai moteur, le vrai
// catalogue et les vraies aires et solides des paquets ; leurs maillages gardent leur nom, réduits à un triangle. Pas d'écran.
import { afterAll, beforeAll, beforeEach, describe, expect, it, vi } from 'vitest';
import * as THREE from 'three';
import { readFileSync } from 'node:fs';
import { deflateSync, inflateSync } from 'node:zlib';

const M = vi.hoisted(() => ({ cars: [], pedSt: [{ x: 0, y: 0 }], remotes: [], net: { online: false } }));
vi.mock('../src/jeu/monde', () => ({ cars: M.cars, pedSt: M.pedSt, PED_N: 1 }));
vi.mock('../src/jeu/reseau', () => ({ remotes: M.remotes }));
vi.mock('../src/net', () => ({ net: M.net }));
vi.mock('../src/jeu/explosions', () => ({ placeLibre: () => true, aSaPlace: () => {} }));
import { makeCar, stepCar } from '@shared/car';
import { stepClosures } from '@shared/world';
import { DEFAULT_WALKER, makeWalker, stepWalker } from '@shared/walker';
import { AIRES_V, LOIN_M, porteEnVue, PORTES, porteVers, rangEn, versAire, VUE_M, ZONES } from '@shared/zones';
import { car as REGLAGE } from '../src/tuning';
import { SPRINT } from '@shared/sprint';
import { brancherZones, etatZones, gareesOuvertes, imageZones, pasZones } from '../src/zones/zones';
import { zoneOccupee } from '../src/jeu/zones-mobiles';

const DT = 1 / 60, rang = n => ZONES.findIndex(z => z.nom === n), CHAINE = ['tuileries', 'carrousel', 'louvre', 'carree'], [T, C, L, K] = CHAINE.map(rang), NOMS = ZONES.map(z => z.nom);
// l'axe : grande allée, tour du bassin rond, rampe de la terrasse, sous l’arc, tour du rond-point, au sud de la pyramide, passage de l'Horloge, cour
const TRAJET = [[560, 0], [620, 0], [642, 26], [690, 26], [706, 0], [778, 0], [800, 0], [930, 0.8], [975, 0.8], [1008, 3], [1016, -20], [1072, -20], [1100, 0], [1140, -10], [1160, -31.6], [1205, -31], [1250, -8], [1296, 33.2], [1322, 36.3], [1345, 39], [1385, 58]];
/** L'entête du vrai paquet d'un lieu. */
function paquetDe(nom) {
  const b = inflateSync(Buffer.from(readFileSync(new URL(`../public/zones/${nom}-v${ZONES[rang(nom)].version}.txt`, import.meta.url), 'utf8'), 'base64').subarray(4)); return JSON.parse(b.subarray(8, 8 + b.readUInt32LE(4)));
}
/** Le vrai paquet, ses maillages réduits à un triangle du matériau de la place ; `sans` : l'étiquette des solides oubliés (témoins). */
function leger(nom, sans) {
  const d = paquetDe(nom);
  const o = Buffer.alloc(9 * 4 * 3 + 12); [0, 1, 2].forEach(i => o.writeUInt32LE(i, 108 + 4 * i));
  const noms = [...d.mailles.filter(m => !m.modele).map(m => m.nom), ...(d.inst ?? []).filter(i => i.nom.startsWith('repli')).map(i => i.nom)];
  const doc = { ...d, sim: { ...d.sim, solides: d.sim.solides.filter(q => q.tag !== sans) }, tex: [], mats: [], inst: [], mailles: noms.map(m => ({ nom: m, mat: 'vcFlatP', att: { position: [0, 9, 3], normal: [36, 9, 3], color: [72, 9, 3] }, idx: [108, 3], u32: true, tri: 1, ombre: 0, ordre: 0 })) };
  let j = Buffer.from(JSON.stringify(doc)); while (j.length % 4) j = Buffer.concat([j, Buffer.from(' ')]);
  const t = Buffer.alloc(8); t.write('ZON1'); t.writeUInt32LE(j.length, 4); const brut = Buffer.concat([t, j, o]), l = Buffer.alloc(4); l.writeUInt32LE(brut.length); return Buffer.concat([l, deflateSync(brut, { level: 1 })]).toString('base64');
}
const camera = new THREE.PerspectiveCamera(), PLACE = ['lointain-ville', 'rivoli-loin', 'quai-loin', 'tuileries-loin', 'tuileries-massifs', 'louvre-loin', 'louvre-massifs', 'banc-de-la-place'];
let scene, t = 0, ici = -1, heure = 0, retard = 0.3, force = false, bloque = '', sans = '', voir = null, avant = [], retraits = [];
beforeAll(() => {
  scene = new THREE.Scene(); const mat = new THREE.MeshBasicMaterial(); mat.name = 'vcFlatP'; scene.add(new THREE.Mesh(new THREE.BufferGeometry(), mat));
  for (const nom of PLACE) { const m = new THREE.Mesh(new THREE.BoxGeometry(4, 3, 4), new THREE.MeshBasicMaterial()); m.name = nom; m.position.set(0, 0, -40); scene.add(m); }
  scene.updateMatrixWorld(true); vi.stubGlobal('location', { search: '?zonebase=http://essai/', protocol: 'http:' }); vi.stubGlobal('document', { baseURI: 'http://essai/' });
  const packs = new Map();
  vi.stubGlobal('fetch', async u => { const nom = u.split('/').pop().split('-v')[0], pret = t + retard; while (t < pret) await new Promise(r => setImmediate(r)); if (nom === bloque) return new Response('', { status: 404 }); const cle = nom + sans; if (!packs.has(cle)) packs.set(cle, leger(nom, sans)); return new Response(packs.get(cle)); });
  vi.stubGlobal('DecompressionStream', undefined); vi.spyOn(performance, 'now').mockImplementation(() => (heure = Math.max(heure + 0.1, t * 1000)));
  brancherZones({ scene, renderer: { initTexture() {}, compileAsync: async () => {} }, camera, veille: () => {} });
});
afterAll(() => { vi.unstubAllGlobals(); vi.restoreAllMocks(); });
const E = k => etatZones()[k], vues = () => NOMS.filter((_, k) => E(k).vue), dessine = n => { const o = scene.getObjectByName(n); return !!o && o.visible && o.layers.test(camera.layers); };
const pieces = (nom, debut) => { const r = []; scene.traverse(o => { if (o.name.startsWith(`zone-${nom}-${debut}`)) r.push(o); }); return r; }, toutes = (nom, debut) => { const p = pieces(nom, debut); expect(p.length, `${nom}-${debut}`).toBeGreaterThan(0); return p.every(o => o.visible) ? 1 : p.some(o => o.visible) ? 0.5 : 0; };
function pas(s) {
  t += DT; ici = rangEn(s.x, s.y, ici); pasZones(t, s.x, s.y, s.vx, s.vy, true, force, zoneOccupee(s, t, force));
  const v = Math.hypot(s.vx, s.vy) || 1; camera.position.set(s.x - 3 * s.vx / v, 2.9, -(s.y - 3 * s.vy / v)); scene.updateMatrixWorld(); imageZones(false); stepClosures([], DT);
  const e = etatZones(); for (let k = 0; k < e.length; k++) { if (avant[k] && !e[k].vue) { const p = PORTES[porteVers(k, ici)], d = Math.hypot(p.x - s.x, p.y - s.y); if (d < VUE_M && porteEnVue(s.x, s.y, p)) retraits.push([NOMS[k], Math.round(d)]); } avant[k] = e[k].vue; }
  voir?.(s);
}
const souffler = async () => { for (let i = 0; i < 3; i++) await new Promise(r => setImmediate(r)); };
/** Marche vers chaque point, comme le stick poussé vers lui ; renvoie le plus grand pas, et les pas où le joueur n'avance presque pas. */
async function aller(s, points, v) {
  let saut = 0, retenu = 0, ou = '';
  for (const [x, y] of points) for (let n = 0; Math.hypot(x - s.x, y - s.y) > 0.5; n++) {
    if (n > 60 * 240) throw new Error(`arrêté en (${s.x.toFixed(1)}, ${s.y.toFixed(1)}) vers (${x}, ${y})`);
    const d = Math.hypot(x - s.x, y - s.y), x0 = s.x, y0 = s.y; stepWalker(s, (x - s.x) / d, (y - s.y) / d, { ...DEFAULT_WALKER, speed: v }, [], DT); const m = Math.hypot(s.x - x0, s.y - y0); saut = Math.max(saut, m); if (n > 60 && m < 0.3 * v * DT) { retenu++; ou = `(${s.x.toFixed(1)}, ${s.y.toFixed(1)})`; }
    pas(s); if (n % 4 === 0) await souffler();
  }
  return { saut, retenu, ou };
}
async function rester(s, sec) { s.vx = s.vy = 0; for (let i = 0; i < sec / DT; i++) { pas(s); if (i % 20 === 0) await souffler(); } }
beforeEach(async () => { M.cars.length = 0; voir = null; bloque = sans = ''; retard = 0.3; force = true; ici = -1; await rester(makeWalker(-60, -100, 0), 0.1); force = false; retraits = []; expect(vues()).toEqual([]); });
/** Mise en place : le jardin ouvert depuis la place, puis le joueur posé dans sa Grande Allée. Ensuite il ne fait que marcher. */
async function jardin() { const s = makeWalker(100, 0, 0); await rester(s, 3); s.x = 480; await aller(s, [[560, 0]], 12); await rester(s, 0.5); return s; }

/** À chaque image, une seule vue de chaque chose, la vraie zone ou son image : ce qui manque ou se double, à l'aller et au retour. */
async function doublons(s) {
  const faux = new Set(); let vu = 0;
  voir = () => { if (ici < 0) return; vu++; const V = vues(), dire = m => faux.add(`${m} (x ${Math.round(s.x / 10) * 10})`);
    if (V.includes('tuileries') && !V.includes('carrousel') && toutes('tuileries', 'loin-carrousel') !== 1) dire('jardin sans suite');
    if (V.includes('tuileries') && V.includes('carrousel') && toutes('tuileries', 'loin-carrousel')) dire('suite du jardin en double');
    if (V.includes('carrousel') && toutes('carrousel', 'loin-louvre') !== +!V.includes('louvre')) dire('palais');
    if (V.includes('carrousel') && toutes('carrousel', 'repli') !== +!V.includes('tuileries')) dire('obélisque');
    if (V.includes('louvre') && toutes('louvre', 'repli') !== +!V.includes('carrousel')) dire('arc');
    if (V.includes('louvre') && (toutes('louvre', 'loin-carree') !== +!V.includes('carree') || toutes('louvre', 'louvre-horloge') !== +!V.includes('carree'))) dire('cour Carrée');
    if (V.includes('carree') && toutes('carree', 'repli') !== +!V.includes('louvre')) dire('cour Napoléon');
    // la place et le jardin partent ensemble ; la ville et le jardin de loin restent, sauf dans la cour fermée
    const place = V.includes('tuileries') || ici === T; if (dessine('banc-de-la-place') !== place) dire('place'); if (dessine('tuileries-loin') !== (!place && ici !== K)) dire('jardin de loin'); if (dessine('lointain-ville') !== (ici !== K)) dire('ville'); if (V.includes('carrousel') === dessine('louvre-loin')) if (place) dire('Louvre de la place'); };
  await aller(s, TRAJET, 12); await aller(s, [...TRAJET].reverse(), 12); expect(vu).toBeGreaterThan(5000); return faux;
}

describe('du jardin à la cour Carrée', () => {
  for (const [nom, v] of [['en marchant', DEFAULT_WALKER.speed], ['en sprint', SPRINT.v]]) it(`${nom}, aller et retour : jamais arrêté, jamais déplacé, deux lieux dessinés au plus, rien ne part en vue`, async () => {
    const s = await jardin(), rangs = new Set(); let max = 0; retraits = []; voir = () => { rangs.add(ici); max = Math.max(max, vues().length); };
    for (const P of [TRAJET, [...TRAJET].reverse()]) { rangs.clear(); const r = await aller(s, P, v); expect(r.saut).toBeLessThan(v * DT * 1.05 + 0.01); expect(r.retenu, r.ou).toBeLessThan(5); expect([...rangs].sort((a, b) => a - b)).toEqual([T, C, L, K].sort((a, b) => a - b)); }
    expect(max).toBe(2); expect(retraits).toEqual([]);
  }, 60000);
  it('à chaque porte, tout droit et de biais, d\'un bord à l\'autre de la gorge : rien n\'arrête, le bord fait glisser', async () => {
    const s = await jardin(), pris = [], P = [[C, 5, [560, 0], []], [L, 8, [975, 0.8], TRAJET.slice(1, 8)], [K, 1.3, [1296, 33.2], TRAJET.slice(9, 16)]];
    for (const [k, demi, avant, chemin] of P) {
      await aller(s, [...chemin, avant], 12); const z = ZONES[k], a = Math.atan2(z.ny, z.nx), en = (d, l) => [z.x + z.nx * d - z.ny * l, z.y + z.ny * d + z.nx * l]; await aller(s, [en(-8, 0)], 6); await rester(s, 3);
      for (const l of [-1, -0.6, 0, 0.6, 1].map(q => q * demi)) for (const biais of [-0.35, 0, 0.35]) for (const sens of [1, -1]) {
        const h = a + biais + (sens < 0 ? Math.PI : 0); [s.x, s.y] = en(sens * (k === K ? -4 : -3), l); s.vx = s.vy = 0;
        for (let i = 0; i < 90; i++) { stepWalker(s, Math.cos(h), Math.sin(h), { ...DEFAULT_WALKER, speed: 7 }, [], DT); pas(s); }
        const d = ((s.x - z.x) * z.nx + (s.y - z.y) * z.ny) * sens; if (d < 3) pris.push(`${z.nom} ${l.toFixed(1)} m, biais ${biais}, sens ${sens} : ${d.toFixed(1)} m`);
      }
      await aller(s, [en(2, 0)], 6);
    }
    expect(pris).toEqual([]);
  }, 60000);
  it('demi-tour à chaque porte, trois fois : rien ne recharge, les deux lieux restent', async () => {
    const s = await jardin(); let k = 0;
    for (const [fin, a, b, deux] of [[1, [598, 0], [582, 0], ['tuileries', 'carrousel']], [10, [1008, 3], [992, 3], ['carrousel', 'louvre']], [15, [1326, 36.8], [1314, 35.4], ['louvre', 'carree']]]) {
      await aller(s, [...TRAJET.slice(k, fin).filter(p => p[0] < a[0] - 12), b, a], 9); k = fin; await rester(s, 2);
      let n = 0; const etats = () => deux.map(z => E(rang(z)).etat).join(); voir = () => { if (vues().join() !== deux.join() || /repos|charge|chantier/.test(etats())) n++; };
      for (let i = 0; i < 3; i++) await aller(s, [b, a], 7); voir = null; expect(n, deux.join()).toBe(0);
    }
  }, 60000);
  it('à chaque image, une seule vue de chaque chose : la vraie zone, ou son image, jamais les deux ni aucune', async () => { expect([...await doublons(await jardin())]).toEqual([]); }, 60000);
  it('les deux rues tirées de la ville lointaine paraissent et partent avec elle, du jardin au Louvre, sauf là où leur vrai lieu est dessiné (T501, T502, T504)', async () => {
    const s = await jardin(), f = new Set(), vu = new Set(); voir = () => { const v = dessine('lointain-ville'); vu.add(v); for (const n of ['rivoli-loin', 'quai-loin']) if (dessine(n) !== (v && !vues().some(z => ZONES[rang(z)].remplace?.includes(n)))) f.add(`${n} à x = ${Math.round(s.x)}`); };
    await aller(s, TRAJET, 12); voir = null; expect([...f].slice(0, 3)).toEqual([]); expect(vu.size).toBe(2);
  }, 60000);
  it('témoin : sans `horizon`, la ville et le jardin de loin manquent derrière la place du Carrousel', async () => {
    const z = ZONES[C], h = z.horizon; delete z.horizon;
    try { const f = [...await doublons(await jardin())].join(); expect(f).toContain('jardin de loin'); expect(f).toContain('ville'); expect(f).not.toContain('arc'); } finally { z.horizon = h; }
  }, 60000);
  it(`frontière des ${LOIN_M} m, image par image, dans un sens et dans l'autre : une bascule à l'aller, une au retour, sans battement`, async () => {
    const s = await jardin(); await aller(s, [...TRAJET.slice(1, 5), [760, 0]], 12); const h = []; let av = null; voir = () => { const n = +vues().includes('tuileries') + 2 * +dessine('banc-de-la-place') + 4 * +dessine('tuileries-loin') + 8 * toutes('carrousel', 'repli'); if (n !== av) h.push([Math.round(s.x * 10) / 10, n]); av = n; };
    await aller(s, [[768, 0], [772, 0]], 3); for (let i = 0; i < 6; i++) await aller(s, [[i % 2 ? 771 : 768.5, 0]], 2); await aller(s, [[706, 0], [690, -26]], 3);
    expect(h.map(v => v[1])).toEqual([3, 12, 3]); expect(h[1][0]).toBeGreaterThan(769.8); expect(h[1][0]).toBeLessThan(770.3); expect(h[2][0]).toBeLessThan(740.1); expect(h[2][0]).toBeGreaterThan(715);
  }, 60000);
  it('un paquet qui manque : la barrière tient, l\'image du palais reste, et l\'on revient au jardin', async () => {
    const s = await jardin(); bloque = 'louvre'; await aller(s, TRAJET.slice(1, 9), 12);
    for (let i = 0; i < 60 * 8; i++) { stepWalker(s, 1, Math.sign(3 - s.y) * 0.3, { ...DEFAULT_WALKER, speed: 7 }, [], DT); pas(s); if (i % 4 === 0) await souffler(); }
    expect(s.x).toBeLessThan(1000.1); if (!vues().includes('louvre')) expect(toutes('carrousel', 'loin-louvre')).toBe(1);
    await aller(s, TRAJET.slice(0, 9).reverse(), 12); expect(ici).toBe(T);
  }, 60000);
});

/** Chaque voiture garée, conduite au hasard une minute et demie : jusqu'où elles vont [ouest, est, sud, nord], et aucune ne reste coincée vingt secondes. */
async function rouler() {
  const s = await jardin(); await aller(s, TRAJET.slice(1, 13), 14); const P = gareesOuvertes(); expect(P.length).toBe(6);
  let r = 1; const alea = () => (r = (r * 16807) % 2147483647) / 2147483647; const bornes = [Infinity, -Infinity, Infinity, -Infinity];
  for (const p of P) {
    const c = makeCar(p.x, p.y, p.h); let gaz = 1, vire = 0, lent = 0, loin = 0, ancre = [p.x, p.y, 0];
    for (let i = 0; i < 60 * 90; i++) {
      if (i % 50 === 0) { vire = alea() * 2 - 1; if (alea() < 0.2) gaz = -gaz; }
      // arrêtée une demi-seconde : le joueur change de sens et braque
      lent = Math.hypot(c.vx, c.vy) < 0.4 ? lent + 1 : 0; if (lent > 30) { gaz = -gaz; vire = alea() * 2 - 1; lent = 0; }
      stepCar(c, { steer: vire, throttle: Math.max(0, gaz), brake: Math.max(0, -gaz), handbrake: false }, REGLAGE, DT); loin = Math.max(loin, Math.hypot(c.x - p.x, c.y - p.y));
      for (const [k, q] of [[0, c.x], [2, c.y]]) { bornes[k] = Math.min(bornes[k], q); bornes[k + 1] = Math.max(bornes[k + 1], q); }
      if (Math.hypot(c.x - ancre[0], c.y - ancre[1]) > 6) ancre = [c.x, c.y, i];
      if (i - ancre[2] > 60 * 20) throw new Error(`coincée en (${c.x.toFixed(1)}, ${c.y.toFixed(1)}), cap ${c.h.toFixed(1)}`);
    }
    expect(loin, `sortie de sa place (${p.x}, ${p.y})`).toBeGreaterThan(40);
  }
  return bornes;
}

it('la pyramide est entière dans son image, vue du jardin du Carrousel : verre et châssis au même plan, aucun ne cache l\'autre au tri', () => {
  const tri = (nom, m) => paquetDe(nom).mailles.find(q => q.nom === m)?.tri; for (const m of ['verre', 'chassis']) { expect(tri('louvre', `louvre-${m}`)).toBeGreaterThan(20); expect(tri('carrousel', `loin-louvre-${m}`), m).toBe(tri('louvre', `louvre-${m}`)); }
});

describe('une voiture garée sur la place du Carrousel', () => {
  it('se prend, roule sur la place, n\'entre ni au jardin, ni dans la cour, ni sous les guichets, et repart toujours', async () => {
    // ni le jardin (la porte est à x = 1000), ni la cour derrière ses bornes, ni les rues au bout des guichets
    const [o, e, su, n] = await rouler(); expect(o).toBeGreaterThan(996); expect(e).toBeLessThan(1114); expect(su).toBeGreaterThan(-135); expect(n).toBeLessThan(160);
  }, 60000);
  it('témoin : les bornes ôtées du paquet, une voiture entre dans la cour Napoléon', async () => { sans = 'zone-borne'; expect((await rouler())[1]).toBeGreaterThan(1130); }, 60000);
});
