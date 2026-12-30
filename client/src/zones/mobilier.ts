// T1070 : mobilier commun des lieux (docs/lieux/moteur.md, « Mobilier commun »). Les pièces simples d'une rue sont cuites dans ses grands maillages
// `vcFlat` ; on les y retrouve par leur place, sans refaire le paquet. Près du joueur, les triangles de la pièce cuite sont rendus dégénérés dans
// l'index et le modèle détaillé (mobilier-modeles.ts), déjà posé au montage, entre dans le dessin ; au-delà, l'inverse. Une pièce dont on ne
// retrouve pas exactement les triangles reste simple. Deux maillages par lieu au plus (triés par le champ d'un bloc : leurs pièces entourent le joueur), donc deux appels de dessin, seulement à portée.
import * as THREE from 'three';
import type { SolidShape } from '@shared/world';
import type { PaquetZone } from './paquet';
import { bruit, MODELES, ouvertureRue, type Genre, type Modele } from './mobilier-modeles';

/** Lieux de l'essai : l'étendre, c'est allonger cette liste (et les nombres de `t1070-mobilier.test.ts`). */
export const LIEUX_MOBILIER: readonly string[] = ['haussmann', 'garnier'];
/** Seuil (m) de l'échange, et sa marge de part et d'autre. */
export const SEUIL = 20, MARGE = 1.5;
export const estPres = (d: number, avant: boolean): boolean => d < SEUIL + (avant ? MARGE : -MARGE);

/** La pièce simple d'un genre : où sont ses sommets ([hauteur, rayon autour du pied jusqu'à cette hauteur], du bas vers le haut) ; ses nombres de
 *  triangles (le second : coupée en deux par le découpage du paquet) ; la teinte (linéaire, rouge) de ses faces au soleil. */
interface Simple { profil: [number, number][]; tri: number[]; ton?: number }
export const SIMPLES: Record<Exclude<Genre, 'grille'>, Simple> = {
  borne: { profil: [[9, 0.3]], tri: [22, 30], ton: 0.4 }, potelet: { profil: [[9, 0.2]], tri: [12], ton: 0.042 },
  mat: { profil: [[6.8, 0.3], [9, 0.85]], tri: [34], ton: 0.063 }, candelabre: { profil: [[3.9, 0.3], [9, 0.95]], tri: [92], ton: 0.021 },
  kiosque: { profil: [[9, 2]], tri: [216] }, metro: { profil: [], tri: [145, 165] },
};
export interface Piece { genre: Genre; x: number; y: number; /** cap du modèle (sim) */ cap: number; /** part du soleil, 0 à 1 */ jour: number; /** [rang du maillage, premier indice du triangle] */ tris: [number, number][]; pres: boolean }
export interface Cuite { pos: ArrayLike<number>; nor: ArrayLike<number>; coul: ArrayLike<number>; idx: ArrayLike<number>; /** indices fixes : au-delà, une annexe les déplace */ fixe: number }

const angle = (s?: SolidShape) => (s?.kind === 'box' ? Math.atan2(s.sa ?? 0, s.ca ?? 1) : 0);
type Lue = Piece & { ca: number; sa: number };
/** Les pièces d'un lieu, d'après sa vie et ses solides ; `tris` encore vides, `ca` et `sa` : le repère de la pièce cuite. */
function recenser(p: PaquetZone): Lue[] {
  const l: Lue[] = [], S = p.sim.solides, P = (genre: Genre, x: number, y: number, a = 0, cap = a) => { l.push({ genre, x, y, cap, jour: 1, tris: [], pres: false, ca: Math.cos(a), sa: Math.sin(a) }); };
  for (const m of p.vie.mobilier) {
    const [g, x, y] = m as [string, number, number];
    if (g === 'reverbere') {
      // les bras d'un candélabre sont en travers de son solide ; la crosse d'un mât, le long (`isoler` dit de quel côté)
      const s = S.find(s => s.tag === 'zone-reverbere' && Math.hypot(s.x - x, s.y - y) < 0.05), a = angle(s), haut = s && s.z! > 6; P(haut ? 'mat' : 'candelabre', x, y, a, haut ? a : a + Math.PI / 2);
    }
    else if (g in SIMPLES) P(g as Genre, x, y);
  }
  for (const s of S) {
    if (s.tag === 'zone-arbre') P('grille', s.x, s.y, angle(s));
    // solide de 1,1 m de haut et son mât, à (-1 ; 2,25) de lui dans le repère de la pièce : une bouche de métro (voirie.py), qui descend vers son -y
    const m = s.tag === 'zone-borne' && s.z === 1.1 && S.find(q => q.z === 3 && Math.abs(Math.hypot(q.x - s.x, q.y - s.y) - 2.462) < 0.02);
    if (m) { const a = Math.atan2(m.y - s.y, m.x - s.x) - 1.989; P('metro', s.x - 0.05 * Math.sin(a), s.y + 0.05 * Math.cos(a), a, a - Math.PI / 2); }
  }
  return l;
}
function dans(q: Lue, dx: number, dy: number, h: number): boolean {
  if (q.genre === 'grille') return false;
  if (q.genre === 'metro') { const u = dx * q.ca + dy * q.sa, v = dy * q.ca - dx * q.sa; return (Math.abs(u) < 0.92 && Math.abs(v) < 2.07) || Math.hypot(u + 1, v - 2.2) < 0.25; }
  return Math.hypot(dx, dy) < (SIMPLES[q.genre].profil.find(([z]) => h < z)?.[1] ?? 0);
}
/** Attribue à chaque pièce les triangles cuits dont les trois sommets sont chez elle ; ne garde que celles qui ont exactement ceux de leur modèle. */
export function* isoler(p: PaquetZone, cuites: readonly Cuite[]): Generator<void, Piece[], void> {
  // `T` : de quel côté penche la tête d'un mât ; clarté cuite des faces du pied au soleil
  const l = recenser(p), tete = l.map(() => [0, 0]);
  for (let m = 0; m < cuites.length; m++) {
    const { pos, nor, coul, idx, fixe } = cuites[m];
    for (let i = 0; i < fixe; i += 3) {
      const a = idx[i] * 3;
      for (let k = 0; k < l.length; k++) {
        const q = l[k]; if (Math.abs(pos[a] - q.x) > 3 || Math.abs(pos[a + 2] + q.y) > 3) continue;
        const S = [0, 1, 2].map(c => { const v = idx[i + c] * 3; return [pos[v] - q.x, -pos[v + 2] - q.y, pos[v + 1]]; }); if (!S.every(v => dans(q, v[0], v[1], v[2]))) continue;
        q.tris.push([m, i]); const s = SIMPLES[q.genre as Exclude<Genre, 'grille'>], T = tete[k];
        for (const [x, y, h] of S) if (h > 6.8) T[0] += x * q.ca + y * q.sa;
        // la face d'un pied tournée vers le soleil : sa teinte cuite dit si un immeuble la couvre
        if (s.ton && pos[a + 1] < 1 && nor[a + 1] < 0.5 && nor[a] * SOLEIL[0] + nor[a + 1] * SOLEIL[1] + nor[a + 2] * SOLEIL[2] > 0.3) T[1] = Math.max(T[1], coul[a] / s.ton);
      }
    }
    yield;
  }
  l.forEach((q, k) => { const [d, t] = tete[k]; if (d < 0) q.cap += Math.PI; if (t) q.jour = Math.min(1, Math.max(0.27, t)); });
  return l.filter(q => q.genre === 'grille' || SIMPLES[q.genre].tri.includes(q.tris.length));
}
/** Vers le soleil, repère du rendu (`VERS_SOLEIL` de tools/map/zones_outils.py). */
const SOLEIL = [-0.794, 0.507, 0.336];

const attr = (g: THREE.BufferGeometry, nom: string, a: Float32Array, n: number) => g.setAttribute(nom, new THREE.BufferAttribute(a, n));
/** Une géométrie simple percée d'un rectangle (centre, axe, étendues) dans ses faces à plat du trottoir : trémie du métro. */
export function percer(g: THREE.BufferGeometry, x: number, y: number, cap: number, [x0, x1, w]: readonly [number, number, number]): void {
  // un sommet : [le long, en travers, puis tous ses attributs à la suite]
  const A = Object.entries(g.attributes) as [string, THREE.BufferAttribute][], ix = g.index!.array, c = Math.cos(cap), s = Math.sin(cap), garde: number[] = [], neufs: number[][] = [];
  const P = g.attributes.position.array, lire = (v: number) => { const dx = P[v * 3] - x, dy = -P[v * 3 + 2] - y; return [dx * c + dy * s, dy * c - dx * s, ...A.flatMap(([, a]) => Array.from(a.array.slice(v * a.itemSize, (v + 1) * a.itemSize)))]; };
  const demi = [(p: number[]) => p[0] - x0, (p: number[]) => x1 - p[0], (p: number[]) => p[1] + w, (p: number[]) => w - p[1]];
  for (let i = 0; i < ix.length; i += 3) {
    const t = [ix[i], ix[i + 1], ix[i + 2]]; let reste = t.map(lire);
    if (t.some(v => P[v * 3 + 1] > 0.3) || demi.some(f => reste.every(p => f(p) <= 0))) { garde.push(...t); continue; }
    for (const f of demi) {
      const dedans: number[][] = [], dehors: number[][] = [];
      reste.forEach((a, k) => { const b = reste[(k + 1) % reste.length], u = f(a), v = f(b); (u >= 0 ? dedans : dehors).push(a); if (u * v < 0) { const m = a.map((q, j) => q + (b[j] - q) * u / (u - v)); dedans.push(m); dehors.push(m); } });
      for (let k = 2; k < dehors.length; k++) neufs.push(dehors[0], dehors[k - 1], dehors[k]);
      reste = dedans;
    }
  }
  if (!neufs.length) return;
  const n0 = P.length / 3; let o = 2;
  for (const [nom, a] of A) { const n = a.itemSize; attr(g, nom, new Float32Array([...a.array, ...neufs.flatMap(q => q.slice(o, o + n))]), n); o += n; }
  neufs.forEach((_, j) => garde.push(n0 + j)); g.setIndex(garde);
}

/** Pose un modèle dans des tampons communs : place, puis lumière cuite comme celle des pièces simples (dos au soleil : renvoi chaud de la rue ;
 *  face au soleil : ombre de l'immeuble), écart de ton de la copie. */
interface Tas { a: number[][]; idx: number[][] }
function poser(t: Tas, q: Piece, g?: THREE.BufferGeometry): void {
  if (!g) return void t.idx.push([]);
  const { position: p, normal: m, color: k, uv: u } = g.attributes, [P, N, C, U] = t.a, c = Math.cos(q.cap), s = Math.sin(q.cap), o = P.length / 3, ton = u ? 1 : 0.86 + 0.28 * bruit(q.x, q.y);
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i), nx = m.getX(i), nz = m.getZ(i), X = nx * c + nz * s, Y = m.getY(i), Z = nz * c - nx * s, w = k.getW(i);
    const dos = Math.min(1, Math.max(0, 0.4 - (X * SOLEIL[0] + Y * SOLEIL[1] + Z * SOLEIL[2]) * 3.3)), f = (r: number) => ((u ? y < 0.1 : w > 0.9) ? 1 : q.jour + (r - q.jour) * dos);
    P.push(q.x + x * c + z * s, y, z * c - x * s - q.y); N.push(X, Y, Z); C.push(k.getX(i) * f(1.7) * ton, k.getY(i) * f(1.5) * ton, k.getZ(i) * f(1.32) * ton, w); if (u) U.push(u.getX(i), u.getY(i));
  }
  t.idx.push(Array.from(g.index!.array, i => i + o));
}
export interface Mobilier { pieces: Piece[]; mailles: THREE.Mesh[]; maj: (x: number, y: number) => void; /** L'index d'un maillage cuit vient d'être réécrit en entier (annexes). */ refaire: () => void }

/** Monte le mobilier proche d'un lieu, une copie par étape. `cuits` : maillages `vcFlat` du lieu ; `sols` : ses feuilles de sol, percées sous les
 *  bouches de métro ; `metal`, `images` : les matériaux de la place. Null si rien n'est à remplacer. */
export function* monterMobilier(p: PaquetZone, cuits: { g: THREE.BufferGeometry; fixe: number }[], sols: THREE.BufferGeometry[], metal: THREE.Material, images: THREE.Material): Generator<void, Mobilier | null, void> {
  const pieces = yield* isoler(p, cuits.map(({ g, fixe }) => ({ pos: g.attributes.position.array, nor: g.attributes.normal.array, coul: g.attributes.color.array, idx: g.index!.array, fixe })));
  if (!pieces.length) return null;
  const mod = new Map<Genre, Modele>(); for (const q of pieces) if (!mod.has(q.genre)) { mod.set(q.genre, MODELES[q.genre]()); yield; }
  const T: Tas[] = [0, 1].map(() => ({ a: [[], [], [], []], idx: [] }));
  for (const q of pieces) { const m = mod.get(q.genre)!; poser(T[0], q, m.metal); poser(T[1], q, m.images); yield; }
  for (const q of pieces) if (q.genre === 'metro') for (const g of sols) { percer(g, q.x, q.y, q.cap, ouvertureRue()); yield; }
  const mailles = T.filter(t => t.a[0].length).map((t, k) => {
    const g = new THREE.BufferGeometry(), n = t.idx.flat().length, grand = t.a[0].length > 196605;
    ['position', 'normal', 'color', 'uv'].forEach((nom, i) => { if (t.a[i].length) attr(g, nom, new Float32Array(t.a[i]), [3, 3, 4, 2][i]); });
    g.setIndex(new THREE.BufferAttribute(grand ? new Uint32Array(n) : new Uint16Array(n), 1)); g.setDrawRange(0, 0);
    const o = new THREE.Mesh(g, k ? images : metal); o.name = `zone-${p.nom}-mobilier-${k}`; o.matrixAutoUpdate = o.visible = false; o.receiveShadow = o.userData.loin = true; o.renderOrder = -k; return o;
  });
  const simples = cuits.map(({ g }) => g.index!), garde = pieces.map(q => q.tris.map(([m, i]) => [0, 1, 2].map(c => simples[m].array[i + c])));
  const cuire = (k: number, tout: boolean) => pieces[k].tris.forEach(([m, i], j) => {
    const a = simples[m]; for (let c = 0; c < 3; c++) a.array[i + c] = pieces[k].pres ? garde[k][j][0] : garde[k][j][c];
    if (!tout) a.addUpdateRange(i, 3); a.needsUpdate = true;
  });
  const dessiner = () => mailles.forEach((o, m) => {
    const a = o.geometry.index!; let n = 0;
    pieces.forEach((q, k) => { if (q.pres) { const i = T[m].idx[k]; a.array.set(i, n); n += i.length; } });
    o.geometry.setDrawRange(0, n); o.userData.loin = !n; a.clearUpdateRanges(); a.addUpdateRange(0, n); a.needsUpdate = true;
  });
  return { pieces, mailles,
    maj: (x, y) => { let change = false; for (let k = 0; k < pieces.length; k++) { const q = pieces[k], v = estPres(Math.hypot(q.x - x, q.y - y), q.pres); if (v !== q.pres) { q.pres = v; cuire(k, false); change = true; } } if (change) dessiner(); },
    refaire: () => { for (const a of simples) a.clearUpdateRanges(); for (let k = 0; k < pieces.length; k++) if (pieces[k].pres) cuire(k, true); } };
}
