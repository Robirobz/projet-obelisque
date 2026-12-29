// T787, étape 1 : volumes et sol d'`invalides` (façade sud du Dôme, arcades creuses et marchables, fossé creusé, palier du voile de la place).
// Contre-essai : T787_PAQUET=<invalides-v1.txt sorti de Git> T787_VERSION=1, six des neuf échouent ; celui du ciel derrière l'arcade échoue sans « la joue du fond » de `invalides.py`.
import { beforeAll, expect, it } from 'vitest';
import * as THREE from 'three';
import { WALKER_R } from '@shared/walker';
import { staticGap } from '@shared/world';
import { MARGE_VOILE, reculDe, voilee } from '../src/zones/recul';
import { charger } from './lieu/index.mjs';

/** Repère de la fiche (x vers l'ouest, y vers le Dôme) vers la simulation. */
const jeu = (x, y) => [-200 + 0.36488 * y - 0.93106 * x, -965 - 0.93106 * y - 0.36488 * x];
let p, cat, objets;
/** Ce qu'un rayon tiré dans le repère de la fiche rencontre : [nom, distance], du plus près au plus loin. */
const tirer = ([x, y, z], [dx, dy, dz], loin) => {
  const [X, Y] = jeu(x, y), [X2, Y2] = jeu(x + dx, y + dy);
  const r = new THREE.Raycaster(new THREE.Vector3(X, z, -Y), new THREE.Vector3(X2 - X, dz, -(Y2 - Y)).normalize(), 0, loin);
  return objets.flatMap(o => r.intersectObject(o).map(h => [o.name, h.distance])).sort((a, b) => a[1] - b[1]);
};
/** Profondeur (y de la fiche) du premier nu rencontré en regardant le Dôme depuis le sud. */
const nu = (x, z) => { const h = tirer([x, 440, z], [0, -1, 0], 120)[0]; return h ? 440 - h[1] : null; };
const pris = (x, y) => { const [X, Y] = jeu(x, y); return p.sim.solides.some(s => staticGap(s, X, Y) < WALKER_R); };

beforeAll(async () => {
  ({ paquet: p, cat } = await charger('invalides', true, process.env.T787_PAQUET && { fichier: process.env.T787_PAQUET, version: Number(process.env.T787_VERSION) }));
  objets = p.mailles.filter(m => !m.modele).map(m => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(m.att.position.a, 3)); g.setIndex([...m.idx]);
    const o = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide })); o.name = m.nom; return o; });
});

it('façade sud du Dôme : aux deux étages, colonnes devant, avant-corps, puis ailes en retrait', () => {
  for (const z of [7, 23]) {
    const [portique, second, aile] = [nu(3.6, z), nu(7.9, z), nu(24.5, z)];
    expect(portique - second, `portique, ${z} m`).toBeGreaterThan(1.5); expect(second - aile, `second plan, ${z} m`).toBeGreaterThan(3);
    // entre deux colonnes du portique, on voit le mur loin derrière : elles sont détachées
    expect(portique - nu(4.95, z), `entrecolonnement, ${z} m`).toBeGreaterThan(4);
  }
});

it('chaque ordre porte son entablement, en saillie sur les colonnes, et le fronton finit entre 33,5 et 35 m', () => {
  for (const z of [15.2, 30.6]) expect(nu(3.6, z) - nu(3.6, z - 6), `${z} m`).toBeGreaterThan(0.3);
  expect(nu(0, 33.5)).toBeGreaterThan(412); expect(nu(0, 35)).toBeLessThan(405);
});

it('cour : chaque arcade est creuse de 3 m ou plus aux deux étages, la pile reste au nu', () => {
  const w = 99.6 / 19;
  for (const s of [-1, 1]) for (const z of [2, 10]) for (const i of [2, 5, 13]) {
    const d = y => tirer([0, y, z], [s, 0, 0], 60)[0][1];
    expect(d(170 + (i + 0.5) * w), `travée ${i}, ${z} m`).toBeGreaterThan(34.7); expect(d(170 + i * w), `pile ${i}, ${z} m`).toBeLessThan(32);
  }
});

it('à côté des avant-corps, aucun rayon oblique ne passe entre les deux murs du fond : la galerie ne montre pas le ciel', () => {
  for (const s of [-1, 1]) for (const z of [3, 9.5, 10.5]) for (let y = 206; y < 212; y += 0.25) {
    const l = Math.hypot(35, y - 185), h = tirer([0, 185, 1.7], [s * 35 / l, (y - 185) / l, (z - 1.7) / l], 50);
    expect(h.length, `${s} ; ${y} ; ${z}`).toBeGreaterThan(0);
  }
});

it('sous la corniche des pavillons de la grille, le débord a un dessous : on ne voit pas les arbres au travers', () => {
  for (const x of [-9, 9]) for (const [px, py] of [[x, 24.8], [x - 3, 27], [x + 3, 27]]) {
    const h = tirer([px, py, 1.7], [0, 0, 1], 3.2); expect(h.map(q => q[1]), `${px} ; ${py}`).toHaveLength(1); expect(h[0][1]).toBeCloseTo(3, 1);
  }
});

it('les galeries de la cour se marchent, leurs piles et leurs bouts arrêtent', () => {
  for (const s of [-1, 1]) {
    for (let y = 172; y < 208; y += 0.5) expect(pris(s * 34, y), `galerie ${s} ; ${y}`).toBe(false);
    for (const q of [3, 5, 14]) expect(pris(s * 32.2, 170 + q * 99.6 / 19), `pile ${s} ; ${q}`).toBe(true);
    expect(pris(s * 7, 168)).toBe(true);
  }
});

it('le fossé est creusé de 4 m des deux côtés du pont, et le pont reste plein', () => {
  const dessus = (x, y) => 40 - tirer([x, y, 40], [0, 0, -1], 60)[0][1];
  for (const x of [-46, -20, 20, 46]) expect(dessus(x, 20), `${x}`).toBeLessThan(-3.8);
  for (const y of [80, 120]) expect(dessus(105.5, y), `flanc ${y}`).toBeLessThan(-3.8);
  for (const x of [-4, 0, 4]) expect(Math.abs(dessus(x, 20))).toBeLessThan(0.3);
});

it('la porte reste dégagée sur 6 m', () => {
  expect(p.sim.solides.filter(s => staticGap(s, -196, -975.2) < 6).map(s => s.tag)).toEqual([]);
});

it('dernier palier du voile : jamais avant la cour, toujours au Dôme, et sa marge ne bascule pas à 0,2 m près', () => {
  const { recul, noms } = cat.voile.at(-1); expect(noms).toContain('ornements');
  const r = (x, y) => reculDe(...jeu(x, y));
  for (let x = -100; x <= 100; x += 10) for (let y = 12; y < 149; y += 4) expect(voilee(r(x, y), false, recul), `${x} ; ${y}`).toBe(false);
  for (const x of [-38, 0, 38]) for (const y of [350, 440]) expect(voilee(r(x, y), true, recul)).toBe(true);
  // on franchit le seuil, puis on piétine : l'état tient jusqu'à 1,5 m en arrière
  let etat = false, bascules = 0; const pas = d => { const e = voilee(recul + d, etat, recul); bascules += e !== etat; etat = e; };
  pas(MARGE_VOILE + 0.1); for (let i = 0; i < 20; i++) pas(MARGE_VOILE + 0.1 + (i % 2 ? 0.2 : -0.2));
  expect([etat, bascules]).toEqual([true, 1]);
});
