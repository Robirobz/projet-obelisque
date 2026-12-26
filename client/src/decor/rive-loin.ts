// T503 : le front de la rive gauche de la ville lointaine (`lointain-ville`), que les lieux `quai` et `galerie` remplacent par le leur. `rive-loin` n'a aucun
// triangle : c'est l'interrupteur que zones.ts cache et montre comme toute pièce remplacée. Quand il change, les triangles de ce front sont
// repliés sur un point, ou rendus, dans la liste d'indices : aucun appel de dessin de plus, et la place garde son lointain tel quel.
import * as THREE from 'three';

/** Ce qui tient en entier dans ce rectangle (repère du jeu : x, y) part : les îlots du quai, pas les arbres ni le parapet devant eux. */
export const RIVE_LOIN = { x: [236, 830], y: [-428, -350.5] } as const;

/** Rangs, dans la liste d'indices, des triangles tout entiers dans `RIVE_LOIN`. */
export function trianglesRive(g: THREE.BufferGeometry): number[] {
  const p = g.attributes.position.array, ix = g.index!.array, out: number[] = [], { x: [x0, x1], y: [y0, y1] } = RIVE_LOIN;
  const dans = (v: number) => p[v * 3] > x0 && p[v * 3] < x1 && -p[v * 3 + 2] > y0 && -p[v * 3 + 2] < y1;
  for (let i = 0; i < ix.length; i += 3) if (dans(ix[i]) && dans(ix[i + 1]) && dans(ix[i + 2])) out.push(i);
  return out;
}

export function riveLoin(scene: THREE.Scene): void {
  const ville = scene.getObjectByName('lointain-ville') as THREE.Mesh | undefined; if (!ville) return;
  // matériau en liste et aucun groupe : three.js n'a rien à dessiner (un maillage vide compterait un appel)
  const vide = new THREE.BufferGeometry(); vide.setAttribute('position', new THREE.BufferAttribute(new Float32Array(0), 3)); vide.setIndex([]); vide.setDrawRange(0, 0);
  const rive = new THREE.Mesh(vide, [ville.material as THREE.Material]); rive.name = 'rive-loin'; rive.matrixAutoUpdate = false; rive.frustumCulled = false; scene.add(rive);
  const index = ville.geometry.index!, a = index.array, T = trianglesRive(ville.geometry), garde = T.flatMap(i => [a[i], a[i + 1], a[i + 2]]); let montre = true;
  const avant = ville.onBeforeRender;
  ville.onBeforeRender = function (...q) {
    const v = rive.visible && !rive.userData.zc;
    if (v !== montre) { montre = v; T.forEach((i, k) => { for (let c = 0; c < 3; c++) a[i + c] = garde[k * 3 + (v ? c : 0)]; }); index.needsUpdate = true; }
    avant.apply(this, q);
  };
}
