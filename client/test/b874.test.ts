// B874 — la couronne qui passe entre la caméra et le joueur s'ouvre (decor/ouvre.ts), et elle seule.
import * as THREE from 'three';
import { afterAll, beforeAll, describe, expect, it, vi } from 'vitest';
import { ALLURES, arbres, EFFACE_TRONC, TREES } from '../src/decor/arbres';
import type { Decor } from '../src/decor/contexte';
import { admis } from '../src/decor/devant';
import { partEffacee, sujetVise, viserSujet } from '../src/decor/efface';
import { BAS, HAUT, piedFeuillage } from '../src/decor/feuillage';
import { OUVRE, partCouronne } from '../src/decor/ouvre';
import { cadreAuto, cadrePied } from '../src/tuning';

type P = { x: number; y: number; z: number };
type Corps = readonly [number, number];
type Arbre = P & { large: number; haut: number };
const PIED: Corps = [0.3, 0.3], AUTO: Corps = [0.95, 2.3];
/** Les caméras du jeu : à pied, en trottinette, en voiture (arrêtée, lancée), au ballon à `alt` m. */
const VUES: { nom: string; recul: number; haut: number; alt: number; corps: Corps }[] = [
  { nom: 'pied', ...cadrePied(0, 0, 0, 1), alt: 0, corps: PIED }, { nom: 'trottinette', ...cadrePied(0, 0, 1, 1.3), alt: 0, corps: PIED },
  { nom: 'voiture', ...cadreAuto(0, false), alt: 0, corps: AUTO }, { nom: 'voiture lancée', ...cadreAuto(1, false), alt: 0, corps: AUTO },
  ...[1, 3, 6, 10].map(alt => ({ nom: `ballon à ${alt} m`, ...cadrePied(alt, 1, 0, 1), alt, corps: PIED }))];
const PLACE: Arbre[] = TREES.map((t, i) => ({ x: t.x, y: piedFeuillage(t.sc), z: -t.y, large: (t.sx + t.sz) / 2 * ALLURES[i].large, haut: t.sc }));
/** L'arbre (991 ; -58) du Carrousel, le cas signalé. */
const PETIT: Arbre = { x: 991.4, y: piedFeuillage(0.45), z: 58.5, large: 0.45, haut: 0.45 };
const ADULTE: Arbre = { x: 0, y: piedFeuillage(1), z: 0, large: 1, haut: 1 };

/** Joueur placé à `ax` m devant l'arbre et `cote` m de côté, dans la direction `cap` : lui et sa caméra. */
function pose(v: typeof VUES[number], a: Arbre, ax: number, cote: number, cap = 0): { cam: P; moi: P } {
  const c = Math.cos(cap), s = Math.sin(cap), x = a.x + c * ax - s * cote, z = a.z + s * ax + c * cote;
  return { cam: { x: x - c * v.recul, y: v.haut, z: z - s * v.recul }, moi: { x, y: v.alt, z } };
}
const part = (v: typeof VUES[number], a: Arbre, ax: number, cote: number, cap = 0) => { const { cam, moi } = pose(v, a, ax, cote, cap); return partCouronne(cam, moi, v.corps, a, a.large, a.haut); };
/** Le segment p → q traverse-t-il la couronne, réduite à la part `k` autour de sa cime comme dans le shader ? */
function traverse(p: P, q: P, a: Arbre, k: number): boolean {
  if (k <= 0) return false;
  const cime = a.y + HAUT * a.haut, cy = cime + ((BAS + HAUT) / 2 * a.haut + a.y - cime) * k, r = OUVRE.rayon * a.large * k, h = (HAUT - BAS) / 2 * a.haut * k;
  for (let i = 0; i <= 60; i++) { const t = i / 60, x = (p.x + (q.x - p.x) * t - a.x) / r, y = (p.y + (q.y - p.y) * t - cy) / h, z = (p.z + (q.z - p.z) * t - a.z) / r; if (x * x + y * y + z * z < 1) return true; }
  return false;
}
/** Tête, taille, genoux et épaules du joueur vus de la caméra, arrêtés 0,6 m avant lui (l'arbre qu'il touche est à côté de lui). */
function cache({ cam, moi }: { cam: P; moi: P }, a: Arbre, k: number): boolean {
  const L = Math.hypot(moi.x - cam.x, moi.z - cam.z), nx = -(moi.z - cam.z) / L * 0.25, nz = (moi.x - cam.x) / L * 0.25, t = 1 - 0.6 / L;
  return [[0, 1.7], [0, 1], [0, 0.5], [1, 1.4], [-1, 1.4]].some(([e, h]) => traverse(cam, { x: cam.x + (moi.x + nx * e - cam.x) * t, y: cam.y + (moi.y + h - cam.y) * t, z: cam.z + (moi.z + nz * e - cam.z) * t }, a, k));
}

describe('B874 : ce qui s’ouvre', () => {
  it('aucune couronne ne reste sur le joueur, à pied, en voiture ou au ballon ; sans la règle elles le cachent', () => {
    let sans = 0, avec = 0, poses = 0;
    const essai = (v: typeof VUES[number], a: Arbre) => { for (let ax = -3; ax <= 11; ax += 0.7) for (let cote = -6; cote <= 6; cote += 0.75) {
      const p = pose(v, a, ax, cote, 0.4); poses++; if (cache(p, a, 1)) sans++; if (cache(p, a, partCouronne(p.cam, p.moi, v.corps, a, a.large, a.haut))) avec++; } };
    for (const v of VUES) { essai(v, PETIT); for (let i = 0; i < PLACE.length; i += 12) essai(v, PLACE[i]); }
    expect(poses).toBeGreaterThan(50_000); expect(sans).toBeGreaterThan(poses / 50); expect(avec).toBe(0);
  });
  it('le petit arbre du Carrousel part en entier quand son tronc est entre la caméra et moi, en voiture bien avant', () => {
    expect(part(VUES[0], PETIT, 1, 0)).toBeLessThan(0.5); expect(part(VUES[0], PETIT, 3, 0)).toBe(0); expect(part(VUES[2], PETIT, 3.5, 0)).toBe(0); expect(part(VUES[2], PETIT, 3.5, 1.5)).toBeLessThan(0.05);
  });
});

describe('B874 : ce qui ne s’ouvre pas', () => {
  it('une couronne ne se détache pas de ses branches : à pied, tant que le tronc est là, elle garde les quatre cinquièmes de sa taille', () => {
    let debout = 0, partis = 0;
    for (const haut of [0.42, 0.45, 0.5, 0.6]) for (let ax = -4; ax <= 9; ax += 0.1) for (let cote = -4; cote <= 4; cote += 0.2) { const a = { ...PETIT, y: piedFeuillage(haut), large: haut, haut }, { cam, moi } = pose(VUES[0], a, ax, cote);
      const t = partEffacee(cam, moi, [0.3, 0.3], { x: a.x, z: a.z }, EFFACE_TRONC[0], EFFACE_TRONC[1], haut), k = partCouronne(cam, moi, PIED, a, haut, haut);
      if (t < 0.1) { debout++; expect(k, `${haut} ${ax} ${cote}`).toBeGreaterThan(0.8); } else if (t > 0.99 && k < 0.1) partis++; }
    expect(debout).toBeGreaterThan(5000); expect(partis).toBeGreaterThan(300);
  });
  it('du sol, à pied comme en voiture, un arbre adulte garde toute sa couronne, où qu’il soit', () => {
    for (const v of VUES.slice(0, 4)) for (const haut of [0.8, 1, 1.24]) for (let ax = -12; ax <= 14; ax += 0.5) for (let cote = 0; cote <= 6; cote += 1)
      expect(part(v, { ...ADULTE, y: piedFeuillage(haut), large: haut, haut }, ax, cote), `${v.nom} ${haut} ${ax} ${cote}`).toBe(1);
  });
  it('devant le joueur, derrière la caméra ou à côté du chemin, elle reste entière à toutes les vues', () => {
    for (const v of VUES) for (const a of [PETIT, ADULTE]) { const R = OUVRE.rayon * a.large + OUVRE.jeu[1];
      expect(part(v, a, -R - 0.7, 0), v.nom).toBe(1); expect(part(v, a, v.recul + R + 0.3, 0), v.nom).toBe(1);
      for (const s of [-1, 1]) expect(part(v, a, v.recul / 2, s * (R + OUVRE.corps + v.corps[0] + OUVRE.bord)), v.nom).toBe(1); }
  });
  it('un ballon qui dérive dans l’allée ne touche pas aux arbres de l’autre bord', () => {
    const v = VUES[5], p = pose(v, { ...ADULTE, x: -90 }, 0, 0); let ouverts = 0;
    for (const a of PLACE) if (partCouronne(p.cam, p.moi, v.corps, a, a.large, a.haut) < 1) ouverts++;
    expect(ouverts).toBe(0);
  });
});

describe('B874 : sans saut', () => {
  it('en marchant, en roulant et au ballon, la part change peu d’une image à l’autre', () => {
    // vitesse (m/s), pas maximal par image de 1/60 s : de l'ordre de celui du tronc qui s'efface
    const pire = (v: typeof VUES[number], a: Arbre, vit: number, cap: number) => { let p = 0, avant = -1, bas = 1;
      for (let ax = -8; ax <= 16; ax += vit / 60) { const k = part(v, a, ax, 0.3, cap); if (avant >= 0) p = Math.max(p, Math.abs(k - avant)); avant = k; bas = Math.min(bas, k); } return { p, bas }; };
    for (const [v, a, vit, max] of [[VUES[0], PETIT, 5.5, 0.17], [VUES[2], PETIT, 8, 0.3], [VUES[5], ADULTE, 1.5, 0.15], [VUES[6], ADULTE, 1.5, 0.15]] as const) { const { p, bas } = pire(v, a, vit, 0.4);
      expect(bas, v.nom).toBeLessThan(0.05); expect(p, v.nom).toBeLessThan(max); }
  });
  it('rien ne tremble : 1 cm autour de n’importe quelle place change la part de 3 % au plus', () => {
    for (const v of VUES) for (let ax = -8; ax <= 14; ax += 0.05) expect(Math.abs(part(v, PETIT, ax + 0.01, 0.2) - part(v, PETIT, ax, 0.2)), `${v.nom} ${ax}`).toBeLessThan(0.03);
  });
});

describe('B874 : dans les shaders', () => {
  let scene: THREE.Scene;
  const image = (w: number, h: number) => ({ width: w, height: h, data: new Uint8ClampedArray(w * h * 4) });
  const ctx = () => new Proxy({ createImageData: image, getImageData: (_x: number, _y: number, w: number, h: number) => image(w, h) } as Record<string, unknown>, { get: (o, k: string) => o[k] ?? (() => undefined), set: () => true });
  beforeAll(() => { vi.stubGlobal('location', { search: '' }); vi.stubGlobal('document', { createElement: () => ({ width: 0, height: 0, getContext: ctx }) });
    scene = new THREE.Scene(); arbres({ scene, lods: [], maj: [], differe: [] } as unknown as Decor); });
  afterAll(() => { vi.unstubAllGlobals(); });
  it('les cinq matières de couronne s’ouvrent après tout le reste, sans pixel rejeté de plus, et ne suivent plus la trame du décor', () => {
    for (const n of ['t141-cartes', 't212-ecrans', 't250-voute', 't36-couronnes', 't80-cartes']) {
      const m = (scene.getObjectByName(n) as THREE.InstancedMesh).material as THREE.Material, sh = { uniforms: {} as Record<string, { value: unknown }>, vertexShader: '#include <common>\n#include <project_vertex>', fragmentShader: '#include <common>\n#include <map_fragment>\n#include <fog_fragment>' };
      m.onBeforeCompile(sh as never, null as never);
      const l = sh.vertexShader.split('\n').map(x => x.trim()).filter(x => x && !x.startsWith('//') && !x.startsWith('#')), i = l.indexOf('hw = hOuvre( hw, hm, vec2( hx, hs ) );');
      expect(i, n).toBeGreaterThan(0); expect(l[i + 1], n).toMatch(/^vec4 mvPosition = viewMatrix \* vec4\( hw, 1\.0 \)/);
      viserSujet(3, 1, 4, 0.95, 2.3); expect(sh.uniforms.uEffaceS.value, n).toBe(sujetVise().sujet); expect(sh.uniforms.uEffaceC.value, n).toBe(sujetVise().corps);
      expect(sh.vertexShader.split('vec3 hOuvre(').length, n).toBe(2);
      expect(admis(m), n).toBe(false); expect(m.customProgramCacheKey(), n).not.toContain('efface');
      expect(sh.fragmentShader.replace(/#ifdef NEIGE[\s\S]*?#endif/g, ''), n).not.toContain('discard');
    }
    // témoin : une matière du décor sans l'exemption suit bien la trame
    expect(admis(new THREE.MeshLambertMaterial())).toBe(true);
  });
  it('les cotes de la couronne et les réglages du shader sont ceux du jumeau', () => {
    expect([OUVRE.bas, OUVRE.haut, OUVRE.tronc]).toEqual([BAS, HAUT, EFFACE_TRONC[0]]);
    const m = (scene.getObjectByName('t250-voute') as THREE.InstancedMesh).material as THREE.Material, sh = { uniforms: {}, vertexShader: '#include <common>', fragmentShader: '' }; m.onBeforeCompile(sh as never, null as never);
    for (const v of [OUVRE.rayon, OUVRE.haut, OUVRE.vise, OUVRE.bord, OUVRE.corps, OUVRE.pres, ...OUVRE.jeu, ...OUVRE.jeu.map(j => j - OUVRE.tient), (HAUT - BAS) / 2, (HAUT + BAS) / 2]) expect(sh.vertexShader).toContain(v.toFixed(3));
  });
});
