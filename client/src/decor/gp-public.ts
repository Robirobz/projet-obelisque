// Le public du Grand Prix (T737b) : soixante personnes derrière les barrières, la moitié à la ligne de départ, les autres par
// petits groupes aux endroits qui se regardent. Ni squelette, ni texture, ni animation : les corps simplifiés de la foule du concert
// (personnages/foule.ts), leurs bras posés une fois au chargement, fondus dans un seul maillage à couleurs de sommets. Un appel de
// dessin, rien à recalculer pendant la course ; aucune autre foule du jeu ne change.
import * as THREE from 'three';
import { bordure, DEPART_S, pose } from '@shared/gp';
import { COURSE, TOUTES_CABINES } from '@shared/passage';
import { SLAB_H } from '@shared/world';
import { FOULE, geometriesFoule } from '../personnages/foule';
import { rng, vcSmooth } from './outils';

/** Un groupe : de l'abscisse `de` à `a` (m), de quel côté (1 : à gauche de la course), combien, et si on le voit à l'arrêt, de près. */
interface Groupe { de: number; a: number; cote: number; n: number; pres?: true }
export const GROUPES: readonly Groupe[] = [
  // la ligne de départ, des deux côtés : ce que la grille regarde en attendant les feux
  { de: DEPART_S - 12, a: DEPART_S + 34, cote: 1, n: 14, pres: true }, { de: DEPART_S + 1, a: DEPART_S + 38, cote: -1, n: 14, pres: true },
  // le Rond-Point, la ligne droite, l'entrée des chicanes, l'Étoile et le pied de l'Arc, le retour, le Grand Palais, l'épingle
  { de: 512, a: 518, cote: -1, n: 4 }, { de: 652, a: 658, cote: -1, n: 4 }, { de: 1246, a: 1252, cote: -1, n: 4 }, { de: 1668, a: 1674, cote: -1, n: 4 },
  { de: 1820, a: 1826, cote: 1, n: 4 }, { de: 3076, a: 3082, cote: -1, n: 4 }, { de: 3712, a: 3718, cote: -1, n: 4 }, { de: 3770, a: 3776, cote: -1, n: 4 },
];
export interface Spectateur { x: number; y: number; /** vers la piste */ h: number; taille: number; corps: number; geste: number; haut: number; pres: boolean }
/** Rouge, blanc, noir et les teintes des monoplaces : ce que portent les supporters ; -1 : le haut du modèle. */
const HAUTS = [0xb51c22, 0x1466c8, 0xe6e6e0, 0x1b1c20, 0xd96a16, 0x1e8a50, 0xd9ae1c, -1, -1, -1];
/** Qui est là, et où : tirage fixe ; deux rangs contre la barrière, personne devant la porte de la cabine. */
export function spectateurs(): Spectateur[] {
  const r = rng(737), out: Spectateur[] = [], cab = TOUTES_CABINES[COURSE];
  for (const g of GROUPES) for (let k = 0; k < g.n; k++) {
    const rang = k % 3 === 2 ? 1 : 0, s = g.de + (g.a - g.de) * (k + 0.25 + 0.5 * r()) / g.n, p = pose(s, g.cote * (bordure(s) + 0.45 + rang * 0.75 + 0.2 * r()));
    const q: Spectateur = { x: p.x, y: p.y, h: p.h - g.cote * (Math.PI / 2 + (r() - 0.5) * 0.7), taille: 0.94 + 0.13 * r(), corps: Math.floor(r() * FOULE.length), geste: Math.floor(r() * GESTES.length), haut: HAUTS[Math.floor(r() * HAUTS.length)], pres: !!g.pres };
    if (Math.hypot(q.x - cab.x, q.y - cab.y) > 2.2) out.push(q);
  }
  return out;
}

type V = readonly [number, number, number];
/** Les bras d'un geste : direction du bras puis de l'avant-bras, à gauche puis à droite (x devant, y en haut, z du côté du bras). */
const PEND: readonly [V, V] = [[0.05, -1, 0.16], [0.2, -0.97, 0.05]];
const GESTES: readonly (readonly [readonly [V, V], readonly [V, V]])[] = [
  // les deux bras levés, un poing levé (chaque main), les mains qui applaudissent, accoudé à la barrière, le téléphone tendu
  [[[0.15, 0.75, 0.55], [0.1, 0.95, 0.15]], [[0.15, 0.75, 0.55], [0.1, 0.95, 0.15]]],
  [[[0.2, 0.8, 0.4], [0.15, 0.97, -0.05]], PEND], [PEND, [[0.2, 0.8, 0.4], [0.15, 0.97, -0.05]]],
  [[[0.4, -0.85, 0.25], [0.8, 0.4, -0.42]], [[0.4, -0.85, 0.25], [0.8, 0.4, -0.42]]],
  [[[0.5, -0.85, 0.15], [0.92, -0.1, -0.15]], [[0.5, -0.85, 0.15], [0.92, -0.1, -0.15]]],
  [PEND, [[0.65, -0.7, 0.1], [0.7, 0.7, -0.15]]],
];
/** Rangs des os d'un bras dans les corps de foule : épaule, coude, poignet, à gauche (z négatif) puis à droite. */
const BRAS = [[7, 8, 9], [11, 12, 13]] as const;

/** Le corps d'un spectateur, posé : positions et normales (la longueur d'une normale porte l'ombre cuite, foule-ombre.ts). */
function poser(g: THREE.BufferGeometry, corps: number, geste: number): { pos: Float32Array; nor: Float32Array } {
  const j = FOULE[corps].joints.map(p => new THREE.Vector3(...(p as [number, number, number]))), os = new Map<number, THREE.Matrix4>();
  BRAS.forEach(([e, c, m], i) => {
    const vers = (v: V) => new THREE.Vector3(v[0], v[1], i ? v[2] : -v[2]).normalize(), [b, a] = GESTES[geste][i];
    const tour = (o: THREE.Vector3, de: number, a2: number, d: THREE.Vector3) => new THREE.Matrix4().makeRotationFromQuaternion(new THREE.Quaternion().setFromUnitVectors(j[a2].clone().sub(j[de]).normalize(), d)).setPosition(o);
    // chaque os tourne autour de son articulation, que l'os d'avant a déplacée
    const bras = tour(j[e], e, c, vers(b)), coude = j[c].clone().sub(j[e]).applyMatrix4(bras), avant = tour(coude, c, m, vers(a));
    const nu = (q: THREE.Vector3) => new THREE.Matrix4().makeTranslation(-q.x, -q.y, -q.z);
    os.set(e, bras.multiply(nu(j[e]))); os.set(c, avant.multiply(nu(j[c]))); os.set(m, os.get(c)!);
  });
  const p = g.getAttribute('position'), n = g.getAttribute('normal'), b = g.getAttribute('aOs'), w = g.getAttribute('aPoids'), pos = new Float32Array(p.count * 3), nor = new Float32Array(p.count * 3), v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) for (let q = 0; q < 2; q++) {
    const k = q ? 1 - w.getX(i) : w.getX(i), m = os.get(b.getComponent(i, q)); if (!k) continue;
    v.fromBufferAttribute(p, i); if (m) v.applyMatrix4(m); pos[i * 3] += v.x * k; pos[i * 3 + 1] += v.y * k; pos[i * 3 + 2] += v.z * k;
    v.fromBufferAttribute(n, i); if (m) { const l = v.length(); v.transformDirection(m).multiplyScalar(l); } nor[i * 3] += v.x * k; nor[i * 3 + 1] += v.y * k; nor[i * 3 + 2] += v.z * k;
  }
  return { pos, nor };
}
/** Classe d'un sommet de vêtement du haut dans les corps de foule. */
const HAUT = 1;

/** Le public, caché : un maillage d'une seule instance (`vcSmooth` n'est préchauffé qu'en instances : aucun programme de plus). */
export function publicGp(): THREE.InstancedMesh {
  const corps = geometriesFoule(), pos: number[] = [], nor: number[] = [], col: number[] = [], idx: number[] = [], c = new THREE.Color(), teinte = new THREE.Color();
  for (const s of spectateurs()) {
    const g = corps[s.corps][s.pres ? 1 : 2], q = poser(g, s.corps, s.geste), k = g.getAttribute('aClasse'), a = g.getAttribute('aCouleur'), ch = Math.cos(s.h), sh = Math.sin(s.h), de = pos.length / 3;
    if (s.haut >= 0) teinte.setHex(s.haut);
    for (let i = 0; i < q.pos.length; i += 3) {
      const x = q.pos[i] * s.taille, y = q.pos[i + 1] * s.taille, z = q.pos[i + 2] * s.taille, nx = q.nor[i], nz = q.nor[i + 2];
      pos.push(s.x + x * ch + z * sh, SLAB_H + y, -s.y - x * sh + z * ch);
      const ombre = Math.min(1, Math.hypot(nx, q.nor[i + 1], nz)), l = ombre || 1; nor.push((nx * ch + nz * sh) / l, q.nor[i + 1] / l, (nz * ch - nx * sh) / l);
      const v = i / 3; if (s.haut >= 0 && k.getX(v) === HAUT) c.copy(teinte); else c.setRGB(a.getX(v), a.getY(v), a.getZ(v), THREE.SRGBColorSpace);
      col.push(c.r * ombre, c.g * ombre, c.b * ombre);
    }
    const ix = g.index!; for (let i = 0; i < ix.count; i++) idx.push(de + ix.getX(i));
  }
  const geo = new THREE.BufferGeometry(); for (const [n, t] of [['position', pos], ['normal', nor], ['color', col]] as const) geo.setAttribute(n, new THREE.Float32BufferAttribute(t, 3)); geo.setIndex(idx);
  for (const l of corps) for (const g of l) g.dispose();
  const m = new THREE.InstancedMesh(geo, vcSmooth, 1); m.setMatrixAt(0, new THREE.Matrix4()); m.name = 'gp-public'; return m;
}
