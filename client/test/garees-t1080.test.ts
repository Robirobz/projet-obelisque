// T1080 — une voiture garée suit les distances de la circulation (proche à 32 m, détaillée à 16 m), dix voitures proches au plus, sans
// navigateur : la flotte réelle (`buildFleet`), voitures devant la caméra, niveau lu par `lod` et exemplaires comptés dans les maillages.
import { describe, it, expect } from 'vitest';
import * as THREE from 'three';

// `buildFleet` dessine deux petites textures sur un canevas : canevas factice, rien n'est dessiné
const ctx2d = () => new Proxy({ createImageData: (w: number, h: number) => ({ width: w, height: h, data: new Uint8ClampedArray(w * h * 4) }), createRadialGradient: () => ({ addColorStop() {} }) } as Record<string, unknown>,
  { get: (o, k: string) => o[k] ?? (() => undefined), set: () => true });
(globalThis as unknown as Record<string, unknown>).document ??= { createElement: () => ({ width: 0, height: 0, style: {}, getContext: ctx2d, addEventListener() {} }) };

import { buildFleet, HD_DIST, HD_HYST, HD_MAX, NEAR_DIST, NEAR_MAX } from '../src/cars';

const LOIN = 200;
/** n voitures, garées à partir de `garees` ; `image(d)` pose chacune à d[i] m de la caméra (écartées d'un éventail étroit) et rend les niveaux. */
function flotte(n: number, garees: number, modeles = Array.from({ length: n }, (_, i) => i % 2)) {
  const scene = new THREE.Scene(), f = buildFleet(scene, modeles, Array(n).fill(0xffffff), garees, garees);
  const cam = new THREE.PerspectiveCamera(55, 844 / 390, 0.3, 900); cam.position.set(0, 0.8, 0); cam.lookAt(1, 0.8, 0); cam.updateMatrixWorld(true);
  const image = (d: number[]) => {
    d.forEach((r, i) => { const a = (i - (n - 1) / 2) * 0.06; f.set(i, r * Math.cos(a), r * Math.sin(a), 0, 0); });
    scene.onBeforeRender(null as never, scene, cam, null as never, null as never, null as never);
    return d.map((_, i) => f.lod(i));
  };
  /** exemplaires de la peinture proche : dessinés à l'écran, et dans la carte d'ombre */
  const peinture = () => { let vus = 0, ombre = 0; scene.traverse(o => { const m = o as THREE.InstancedMesh;
    if (!m.isInstancedMesh || m.userData.muets === undefined || (m.material as THREE.Material).transparent) return;
    vus += m.count; (m.onBeforeShadow as () => void)(); ombre += m.count;
    (m.onAfterShadow as () => void)(); }); return { vus, ombre }; };
  return { f, image, peinture };
}
/** niveau de la voiture 0 aux distances données, à la suite */
const suite = (t: ReturnType<typeof flotte>, ds: number[]) => ds.map(d => t.image([d])[0]);
const autour = (d: number) => [d - 0.2, d + 0.2, d - 0.2, d + 0.2];

describe('T1080 : niveaux de détail des voitures garées', () => {
  it('garée : proche à 32 m, détaillée à 16 m, intermédiaire à 45 m, comme une voiture de la circulation', () => {
    expect([NEAR_DIST, NEAR_MAX, HD_DIST, HD_HYST, HD_MAX]).toEqual([32, 10, 16, 4, 2]);
    const ds = [60, 45.2, 44.8, 32.2, 31.8, 16.2, 15.8, 19.8, 20.2, 36.8, 37.2, 49.8, 50.2];
    const garee = suite(flotte(1, 0), ds);
    expect(garee).toEqual([0, 0, 1, 1, 2, 2, 3, 3, 2, 2, 1, 1, 0]);
    // la même suite pour une voiture de la circulation : aiFrom 0, stillFrom au-delà
    const scene = new THREE.Scene(), f = buildFleet(scene, [0], [0xffffff], 1, 0), cam = new THREE.PerspectiveCamera(55, 844 / 390, 0.3, 900);
    cam.position.set(0, 0.8, 0); cam.lookAt(1, 0.8, 0); cam.updateMatrixWorld(true);
    expect(ds.map(d => { f.set(0, d, 0, 0, 0); scene.onBeforeRender(null as never, scene, cam, null as never, null as never, null as never); return f.lod(0); })).toEqual(garee);
  });
  it('à ±0,2 m de chaque seuil, le niveau change une fois au plus', () => {
    for (const [seuil, avant, apres] of [[32, 1, 2], [16, 2, 3], [45, 0, 1]]) {
      const t = flotte(1, 0); t.image([seuil + 3]);
      expect([t.image([seuil + 0.2])[0], ...suite(t, autour(seuil))], `entrée à ${seuil} m`).toEqual([avant, apres, apres, apres, apres]);
    }
    for (const [seuil, depuis, avant, apres] of [[37, 30, 2, 1], [20, 10, 3, 2], [50, 40, 1, 0]]) {
      const t = flotte(1, 0); t.image([depuis]);
      expect(suite(t, [...autour(seuil), seuil + 0.2]), `sortie à ${seuil} m`).toEqual([avant, apres, apres, apres, apres]);
    }
  });
  it('dix voitures proches et deux détaillées au plus ; celle dont on s’approche prend la place de la plus lointaine', () => {
    const t = flotte(14, 0), d = Array.from({ length: 14 }, (_, i) => 12 + i * 0.5);
    const n = (l: number[]) => [l.filter(v => v >= 2).length, l.filter(v => v === 3).length];
    expect(n(t.image(d))).toEqual([10, 2]); expect(t.peinture().vus).toBe(10);
    // toutes à 25 m et plus : les dix premières gardent leur place, la dernière à 24 m n'en prend pas, à 19 m elle en prend une
    const loin = Array.from({ length: 14 }, (_, i) => 25 + i * 0.1); t.image(Array(14).fill(LOIN));
    const depart = t.image(loin); expect(depart.map(v => v === 2)).toEqual(loin.map((_, i) => i < 10));
    loin[13] = 24; expect(t.image(loin)).toEqual(depart);
    loin[13] = 19; const pris = t.image(loin); expect(pris[13]).toBe(2); expect(n(pris)[0]).toBe(10);
    // et elle la garde quand on s'en éloigne un peu
    for (const r of [19.8, 20.2, 19.8, 23]) { loin[13] = r; expect(t.image(loin)).toEqual(pris); }
  });
  it('la voiture que je conduis reste détaillée au milieu de douze garées plus proches de la caméra', () => {
    const t = flotte(13, 1); t.image([LOIN, ...Array(12).fill(5)]); t.f.suivie(0);
    expect(t.image([8, ...Array(12).fill(5)])[0]).toBe(3);
  });
  it('prises dans la glace de Noël : les seuils d’avant, 9 m et 26 m', () => {
    const t = flotte(1, 0); t.f.figees(true);
    expect(suite(t, [40, 26.2, 25.8, 15, 9.2, 8.8, 13.8, 14.2, 30.8, 31.2])).toEqual([0, 0, 1, 1, 1, 3, 3, 1, 1, 0]);
    // la glace partie, elle revient aux distances communes
    t.f.figees(false); expect(suite(t, [31.8])).toEqual([2]);
  });
  it('sur la place, une garée au-delà de 9 m n’est pas redessinée dans la carte d’ombre ; une voiture qui roule, si', () => {
    const t = flotte(2, 1, [0, 0]);
    // voiture 0 : roule ; voiture 1 : garée, même modèle
    const ombre = (d: number[]) => { t.image(d); const p = t.peinture(); return [p.vus, p.ombre]; };
    expect(ombre([25, LOIN])).toEqual([1, 1]);
    expect(ombre([LOIN, 25])).toEqual([1, 0]);
    // la garée plus près que celle qui roule : c'est bien elle qui est retirée, pas l'autre
    expect(ombre([25, 12])).toEqual([2, 1]);
    expect(ombre([LOIN, 8.8])).toEqual([1, 1]); expect(ombre([LOIN, 13.8])).toEqual([1, 1]); expect(ombre([LOIN, 14.2])).toEqual([1, 0]);
  });
});
