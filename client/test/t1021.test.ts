// T1021 — petites reprises de la place, de la nuit et de Noël : portes des palais allumées (B803), neige perdue dans la trémie du
// métro (B668), fers de lance de la grille est (B531). Sans navigateur : les vrais crochets sur les vrais shaders de Three.js.
import { describe, expect, it } from 'vitest';
import * as THREE from 'three';

const contexte = (): unknown => { const e: Record<string, unknown> = {}, donnees = (_x: number, _y: number, w: number, h: number) => ({ data: new Uint8ClampedArray(w * h * 4), width: w, height: h }), degrade = () => ({ addColorStop: () => {} });
  const m: Record<string, unknown> = { getImageData: donnees, createImageData: (w: number, h: number) => donnees(0, 0, w, h), createRadialGradient: degrade, createLinearGradient: degrade, measureText: () => ({ width: 0 }) };
  return new Proxy(e, { get: (t, k: string) => k in t ? t[k] : m[k] ?? (() => undefined), set: (t, k: string, v) => { t[k] = v; return true; } }); };
(globalThis as { document?: unknown }).document ??= { createElement: () => { let c: unknown; return { width: 0, height: 0, getContext: () => c ??= contexte() }; } };
const { fenetresDeNuit, PORTES_FORCE } = await import('../src/decor/fenetres-nuit');
const { lueurPorte, portesAllumees, PORTES_NUIT } = await import('../src/decor/portes');
const { BOUCHE, materiauImages } = await import('../src/decor/mobilier-pres');
const { ferDeLance } = await import('../src/temporaire');

type Sh = { uniforms: Record<string, { value: unknown }>; vertexShader: string; fragmentShader: string };
const lambert = (): Sh => ({ uniforms: {}, vertexShader: THREE.ShaderLib.lambert.vertexShader, fragmentShader: THREE.ShaderLib.lambert.fragmentShader });
const lin = (hex: number): number[] => new THREE.Color(hex).toArray();

describe('B803 : portes vitrées des palais', () => {
  it('leurs verres rendent leur couleur la nuit et à Noël, rien de jour', () => {
    for (const verre of [0xc98a45, 0xffd58a]) {
      fenetresDeNuit(true); expect(lueurPorte(lin(verre), 0.2)[0]).toBeGreaterThan(0.3);
      fenetresDeNuit(false); expect(lueurPorte(lin(verre), 0.2)).toEqual([0, 0, 0]);
    }
  });
  it('ni les vantaux de bois ou verts, ni la pierre, ni le soubassement au-dessus de la bande des portes', () => {
    fenetresDeNuit(true);
    for (const c of [0x24382e, 0x6b4629, 0xa5764a, 0x7a6a55, 0xf0ede5, 0xb9a88c, 0xcfc6b4]) expect(lueurPorte(lin(c), 0.2)[0], c.toString(16)).toBeLessThan(0.02);
    expect(lueurPorte(lin(0xffd58a), PORTES_NUIT.v + 0.01)).toEqual([0, 0, 0]); fenetresDeNuit(false);
  });
  it('même texte de shader avec ou sans portes (l’obélisque partage le programme), mais une valeur propre à chacun', () => {
    const a = lambert(), b = lambert(); portesAllumees(a); portesAllumees(b, false); fenetresDeNuit(true);
    expect(a.fragmentShader).toBe(b.fragmentShader); expect(a.fragmentShader).toContain('* ( uPortes * step(');
    expect(a.uniforms.uPortes.value).toBe(PORTES_FORCE); expect(b.uniforms.uPortes.value).toBe(0); fenetresDeNuit(false); expect(a.uniforms.uPortes.value).toBe(0);
  });
});

describe('B668 : neige dans la trémie du métro', () => {
  it('le fondu entoure le bloc de neige commun et finit avant le palier', () => {
    const sh = lambert(); materiauImages().onBeforeCompile(sh as never, null as never);
    const f = sh.fragmentShader, i = f.indexOf('trSec = diffuseColor.rgb'), j = f.indexOf('#include <normal_fragment_maps>'), k = f.indexOf('mix( trSec');
    expect(i).toBeGreaterThan(0); expect(j).toBeGreaterThan(i); expect(k).toBeGreaterThan(j);
    const [bas, haut] = /mix\( trSec, diffuseColor\.rgb, smoothstep\( (-[\d.]+), (-[\d.]+), trY/.exec(f)!.slice(1).map(Number);
    expect(bas).toBeGreaterThan(-BOUCHE.n * BOUCHE.contre); expect(bas).toBeLessThan(haut); expect(haut).toBeLessThan(0);
  });
});

describe('B531 : fers de lance de la grille est', () => {
  it('une lame à quatre pans de tons différents, facettes tournées vers l’extérieur, à la taille demandée', () => {
    for (const k of [1, 1.2, 2, 3]) {
      const g = ferDeLance(k), tons = new Set(g.map(q => q.attributes.color.getX(1).toFixed(3))); expect(tons.size).toBe(4);
      const b = new THREE.Box3(); for (const q of g) { q.computeBoundingBox(); b.union(q.boundingBox!);
        const p = q.attributes.position, V = (i: number) => new THREE.Vector3().fromBufferAttribute(p, q.index!.getX(i));
        for (let i = 0; i < q.index!.count; i += 3) { const c = V(i).add(V(i + 1)).add(V(i + 2)).divideScalar(3), n = V(i + 1).sub(V(i)).cross(V(i + 2).sub(V(i))); expect(n.x * c.x + n.z * c.z).toBeGreaterThan(0); } }
      expect(b.max.y).toBeCloseTo(0.26 * k); expect(b.max.z).toBeCloseTo(0.04 * k); expect(b.min.y).toBe(0);
    }
  });
});
