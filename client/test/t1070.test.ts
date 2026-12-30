// T1070 — essai « heure dorée » : l'interrupteur, le jeu d'avant sans paramètre, la nuit et Noël jamais touchés.
// Sans navigateur : les vrais modules, chargés deux fois (sans paramètre, puis avec `?doree=1`), et les vraies bascules de monde.
import { describe, expect, it, vi } from 'vitest';
import * as THREE from 'three';
import { lireDoree, PARTS_DOREE } from '../src/decor/doree';

const SOURCES = import.meta.glob('../src/**/*.ts', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
const contexte = (): unknown => { const e: Record<string, unknown> = {}, donnees = (_x: number, _y: number, w: number, h: number) => ({ data: new Uint8ClampedArray(w * h * 4), width: w, height: h }), degrade = () => ({ addColorStop() { /* rien */ } });
  const m: Record<string, unknown> = { getImageData: donnees, createImageData: (w: number, h: number) => donnees(0, 0, w, h), createRadialGradient: degrade, createLinearGradient: degrade, measureText: () => ({ width: 10 }) };
  return new Proxy(e, { get: (t, k: string) => k in t ? t[k] : m[k] ?? (() => undefined), set: (t, k: string, v) => { t[k] = v; return true; } }); };
(globalThis as { document?: unknown }).document ??= { createElement: () => { let c: unknown; return { width: 0, height: 0, getContext: () => c ??= contexte() }; } };

/** Les modules de la lumière, rechargés comme si la page avait cette adresse (`null` : pas d'adresse du tout, comme sous vitest). */
async function charger(recherche: string | null) {
  vi.resetModules();
  if (recherche === null) delete (globalThis as { location?: unknown }).location; else (globalThis as { location?: unknown }).location = { search: recherche, hash: '', href: 'http://x/' + recherche };
  const m = { doree: await import('../src/decor/doree'), soleil: await import('../src/soleil'), air: await import('../src/decor/air'), ciel: await import('../src/decor/ciel'),
    nuit: await import('../src/decor/nuit'), noel: await import('../src/decor/noel'), feuillage: await import('../src/decor/feuillage'), gens: await import('../src/personnages/gens-dores') };
  delete (globalThis as { location?: unknown }).location;
  return m;
}
type Mods = Awaited<ReturnType<typeof charger>>;
const lin = (hex: number): number[] => { const c = new THREE.Color(hex); return [c.r, c.g, c.b]; };
/** La scène d'un jeu de modules, allumée comme `decor/ciel.ts` le fait (une seule par jeu : `eclairer` garde la première). */
const SCENES = new WeakMap<Mods, { scene: THREE.Scene; rendu: THREE.WebGLRenderer; sun: THREE.DirectionalLight; hemi: THREE.HemisphereLight }>();
function scene_(m: Mods) {
  let s = SCENES.get(m); if (s) return s;
  const { AIR } = m.air, { LUMIERES_JOUR: J } = m.soleil, sc = new THREE.Scene(), rendu = { toneMappingExposure: m.soleil.TONS.expo } as THREE.WebGLRenderer;
  sc.fog = new THREE.Fog(m.ciel.HAZE, -AIR.debut, AIR.moitie * AIR.moitie); sc.environmentIntensity = J.env;
  const sun = new THREE.DirectionalLight(J.soleil, J.soleilI), hemi = new THREE.HemisphereLight(J.ciel, J.sol, J.hemiI); sc.add(sun, hemi);
  // la pièce du décor retient les deux lumières, comme en jeu : sans elle `eclairer` ne règle ni l'hémisphère ni le feuillage
  m.nuit.nuit({ scene: sc, renderer: rendu, sun, maj: [] } as unknown as Parameters<typeof m.nuit.nuit>[0]);
  SCENES.set(m, s = { scene: sc, rendu, sun, hemi }); return s;
}
/** Tout ce que la bascule d'un monde pose et que les matériaux lisent : lumières, brouillard, exposition, uniformes partagés. */
function monde(m: Mods, L: 'nuit' | 'noel' | 'jour'): string {
  const { scene, rendu, sun, hemi } = scene_(m), r9 = (v: number) => +v.toFixed(9);
  m.nuit.eclairer(scene, rendu, L === 'nuit' ? m.nuit.NUIT : L === 'noel' ? m.noel.NOEL : null);
  const S = m.soleil, fog = scene.fog as THREE.Fog, F = m.feuillage.LUM as unknown as Record<string, { value: unknown }>;
  return JSON.stringify({ expo: rendu.toneMappingExposure, fog: [fog.color.getHex(), fog.near, fog.far], sun: [sun.color.getHex(), sun.intensity], hemi: [hemi.color.getHex(), hemi.groundColor.getHex(), hemi.intensity], env: scene.environmentIntensity,
    ombre: S.OMBRE_SOL.value, sol: S.SOL_SOLEIL.value, reflet: S.SOL_REFLET.value, pierre: S.PIERRE_SOLEIL.value, fonce: [S.SOL_FONCE.value, S.SOL_FONCE2.value], vecu: S.SOL_VECU.value,
    feuillage: Object.keys(F).sort().map(k => { const v = F[k].value as THREE.Vector3; return [k, { x: r9(v.x), y: r9(v.y), z: r9(v.z) }]; }),
    tons: [[0.02, 0.03, 0.05], [0.2, 0.18, 0.15], [0.6, 0.5, 0.4], [1.4, 1.2, 0.9]].map(c => S.tons(c, rendu.toneMappingExposure)) });
}

describe('T1070 : l\'interrupteur', () => {
  it('rien sans paramètre, tout avec 1, sinon les seuls noms donnés', () => {
    const allumes = (r: string) => PARTS_DOREE.filter(p => lireDoree(r)[p]).join(',');
    for (const r of ['', '?hd=1', '?doree=', '?doree=0', '?doree=non', '?doree=LUMIERE', '?hd=1&doreee=1']) expect(allumes(r)).toBe('');
    for (const r of ['?doree=1', '?hd=1&doree=1', '?doree=tout']) expect(allumes(r)).toBe('lumiere,brume,ciel,gens');
    expect(allumes('?doree=lumiere,brume')).toBe('lumiere,brume'); expect(allumes('?doree=brume&hd=1')).toBe('brume'); expect(allumes('?doree=facades')).toBe(''); expect(allumes('?doree=gens,inconnu,ciel')).toBe('ciel,gens');
  });
  it('dans les sources, `DOREE` n\'est jamais lu qu\'en condition : éteint, aucune ligne de l\'essai ne s\'exécute', () => {
    let lus = 0;
    for (const [f, s] of Object.entries(SOURCES)) { if (f.endsWith('/doree.ts')) continue;
      for (const l of s.split('\n')) { if (/^\s*(\/\/|\*|\/\*)/.test(l) || /^import /.test(l)) continue;
        const tous = l.match(/DOREE\.\w+/g) ?? [], gardes = l.match(/DOREE\.(lumiere|brume|ciel|gens) (\?|&&)|if \(DOREE\.(lumiere|brume|ciel|gens)\)/g) ?? [];
        expect(gardes.length, `${f} : ${l.slice(0, 90)}`).toBe(tous.length); lus += tous.length; } }
    expect(lus).toBeGreaterThanOrEqual(10);
  });
});

describe('T1070 : sans paramètre, le jeu d\'avant', () => {
  it('les constantes du jour sont celles d\'avant l\'essai, et le GLSL n\'a pas une ligne de plus', async () => {
    const m = await charger(null), S = m.soleil, { AIR, AIR_PARS, voileAir } = m.air;
    expect(Object.values(m.doree.DOREE)).toEqual([false, false, false, false]);
    expect(S.JOUR).toEqual({ soleil: 0xffe9c8, soleilI: 3.1, ciel: 0xc2d4f6, sol: 0xd0c0a0, hemiI: 0.5, env: 0.6 }); expect(S.LUMIERES_JOUR).toBe(S.JOUR);
    expect(S.TONS).toEqual({ expo: 1.54, expoNuit: 0.4536, contraste: 1, contrasteNuit: 0.1, pied: 0.34, genou: 0.3, froid: [0.94, 0.985, 1.08], chaud: [1, 0.99, 0.97], plein: 0.4, dore: null });
    expect(S.glslTons()).not.toContain('* 4.0'); expect(S.glslTons()).toContain('return c * ( f * mix( vec3( 1.0 ), mix( vec3( 0.9400, 0.9850, 1.0800 ), vec3( 1.0000, 0.9900, 0.9700 ), t ), j ) );');
    expect(S.OMBRE_JOUR).toEqual([0.19, 0.21, 0.26]); expect(S.OMBRE_DU_JOUR).toBe(S.OMBRE_JOUR); expect(S.OMBRE_SOL.value).toEqual([0.19, 0.21, 0.26]);
    expect(S.GRANIT_ROUGE_MOINS_BLEU).toBe(15); expect(S.SOL_SOLEIL_DU_JOUR).toBe(S.SOL_SOLEIL_JOUR); expect(S.SOL_SOLEIL.value).toEqual(S.teinteGranit(15)); expect(S.PIERRE_FROID).toBe(0.11);
    expect(AIR.froid).toEqual([182, 201, 227]); expect(AIR.chaud).toEqual([240, 229, 204]); expect(AIR.soleil).toBe(0); expect(voileAir(250, 1)).toBe(voileAir(250));
    expect(AIR_PARS).toContain('x *= x; return x / ( x + fogFar ); }'); expect(AIR_PARS).not.toContain('fogFar *');
    expect(m.ciel.CIEL.map(l => l[2])).toEqual([[240, 229, 204], [241, 231, 208], [236, 228, 212], [200, 210, 222], [146, 180, 220], [100, 146, 208], [64, 114, 190], [34, 74, 150]]);
  });
});

describe('T1070 : avec ?doree=1', () => {
  it('le jour change dans le sens voulu : soleil plus doré, ombre plus bleue, teinte creusée, voile doré et plus dense vers le soleil seulement', async () => {
    const a = await charger(null), b = await charger('?doree=1'), A = a.soleil, B = b.soleil;
    expect(Object.values(b.doree.DOREE)).toEqual([true, true, true, true]);
    const sa = lin(A.LUMIERES_JOUR.soleil), sb = lin(B.LUMIERES_JOUR.soleil), lum = (c: number[], i: number) => (0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]) * i;
    expect(sb[0] / sb[2]).toBeGreaterThan(sa[0] / sa[2] * 1.4);
    // même luminance du soleil à 3 % près : c'est sa teinte qui change, pas l'exposition de l'image
    expect(lum(sb, B.LUMIERES_JOUR.soleilI) / lum(sa, A.LUMIERES_JOUR.soleilI)).toBeGreaterThan(0.97); expect(lum(sb, B.LUMIERES_JOUR.soleilI) / lum(sa, A.LUMIERES_JOUR.soleilI)).toBeLessThan(1.03);
    expect(B.LUMIERES_JOUR.hemiI).toBe(A.LUMIERES_JOUR.hemiI); expect(B.LUMIERES_JOUR.env).toBe(A.LUMIERES_JOUR.env);
    expect(B.OMBRE_DU_JOUR[2] / B.OMBRE_DU_JOUR[0]).toBeGreaterThan(A.OMBRE_DU_JOUR[2] / A.OMBRE_DU_JOUR[0] * 1.3);
    // ce qui est cuit ou rapporté à `JOUR` ne bouge pas pendant l'essai
    expect(B.JOUR).toEqual(A.JOUR); expect(B.OMBRE_JOUR).toEqual(A.OMBRE_JOUR); expect(B.SOL_SOLEIL_JOUR).toEqual(A.SOL_SOLEIL_JOUR); expect(B.PIERRE_SOLEIL_JOUR).toEqual(A.PIERRE_SOLEIL_JOUR);
    // la teinte : une haute lumière neutre sort plus dorée, une ombre neutre plus bleue, au jour seulement
    const clair = [1.2, 1.2, 1.2], sombre = [0.03, 0.03, 0.03], rb = (c: number[]) => c[0] / c[2];
    expect(rb(B.tons(clair))).toBeGreaterThan(rb(A.tons(clair)) * 1.05); expect(rb(B.tons(sombre))).toBeLessThan(rb(A.tons(sombre)) * 0.97);
    expect(B.glslTons()).toContain('clamp( toneMappingExposure * 4.0 - 4.0, 0.0, 1.0 )');
    const { AIR, voileAir, couleurAir, AIR_PARS } = b.air;
    expect(AIR.chaud[0] - AIR.chaud[2]).toBeGreaterThan(a.air.AIR.chaud[0] - a.air.AIR.chaud[2] + 30); expect(AIR.froid[2] - AIR.froid[0]).toBeGreaterThan(a.air.AIR.froid[2] - a.air.AIR.froid[0]);
    expect(couleurAir(-1)[2]).toBeGreaterThan(couleurAir(-1)[0] + 40);
    for (const d of [60, 150, 250, 400, 900]) { expect(voileAir(d, 0)).toBe(a.air.voileAir(d)); expect(voileAir(d, -1)).toBe(a.air.voileAir(d)); expect(voileAir(d, 1)).toBeGreaterThan(a.air.voileAir(d) * (d <= 400 ? 2 : 1.3)); expect(voileAir(d, 1)).toBeLessThan(1); }
    // ni lointain lavé près de nous, ni mur : moins de 1,5 % à 60 m et moins des deux tiers à 250 m, même face au soleil
    expect(voileAir(60, 1)).toBeLessThan(0.015); expect(voileAir(250, 1)).toBeLessThan(0.67);
    expect(AIR_PARS).toContain('fogFar * ( 1.0 - '); expect(AIR_PARS).not.toMatch(/exp\(|pow\(|texture/);
  });
  it('la nuit du festival et Noël ne bougent pas : mêmes lumières, brouillard, exposition, uniformes et fonction de tons', async () => {
    const a = await charger(null), nuitA = monde(a, 'nuit'), noelA = monde(a, 'noel'), jourA = monde(a, 'jour');
    const b = await charger('?doree=1'), nuitB = monde(b, 'nuit'), noelB = monde(b, 'noel'), jourB = monde(b, 'jour');
    expect(nuitB).toBe(nuitA); expect(noelB).toBe(noelA); expect(jourB).not.toBe(jourA);
    // et le jour doré revient après une nuit
    expect(monde(b, 'jour')).toBe(jourB); expect(JSON.parse(jourB).ombre).toEqual([0.155, 0.2, 0.3]);
    // le feuillage suit le soleil doré de jour : plus de rouge que de bleu gagné, sans jaune citron (le vert ne monte pas)
    const fa = Object.fromEntries(JSON.parse(jourA).feuillage), fb = Object.fromEntries(JSON.parse(jourB).feuillage);
    expect(fb.soleil.x / fa.soleil.x).toBeGreaterThan(1.08); expect(fb.soleil.y / fa.soleil.y).toBeLessThan(1.02); expect(fb.soleil.z / fa.soleil.z).toBeLessThan(0.8); expect(fb.ciel.z / fa.ciel.z).toBeGreaterThan(fb.ciel.x / fa.ciel.x); expect(JSON.parse(jourA).ombre).toEqual([0.19, 0.21, 0.26]);
    // la fonction de tons de nuit et de Noël, sur une grille de couleurs
    for (const expo of [a.soleil.TONS.expoNuit, a.noel.NOEL.expo, 1]) for (let r = 0; r < 5; r++) for (let v = 0; v < 5; v++) { const c = [0.01 + r * 0.3, 0.02 + v * 0.25, 0.05 + ((r + v) % 3) * 0.4];
      expect(b.soleil.tons(c, expo)).toEqual(a.soleil.tons(c, expo)); }
    expect(a.noel.NOEL.expo).toBeLessThan(1); expect(a.soleil.TONS.expoNuit).toBeLessThan(1);
  });
  it('les gens : chaque terme ajouté est multiplié par `uDoree`, que le jour seul met à 1', async () => {
    const b = await charger('?doree=gens');
    const lignes = b.gens.GENS_DORES.split('\n').filter(l => /outgoingLight (\+)?=/.test(l));
    expect(lignes.length).toBe(3); for (const l of lignes) expect(l).toContain('uDoree');
    expect(b.gens.GENS_DORES.startsWith('#if NUM_DIR_LIGHTS > 0')).toBe(true);
    expect(SOURCES['../src/personnages/materiaux.ts']).toContain('LUM.uDoree.value = scene.fog instanceof THREE.Fog && scene.fog.near < 0 ? 1 : 0;');
    // seule la partie demandée s'allume
    expect(b.soleil.LUMIERES_JOUR).toBe(b.soleil.JOUR); expect(b.air.AIR.soleil).toBe(0);
  });
  it('le ciel photo : le bleu prend le dégradé comme avant, un nuage clair sort crème, son dessous mauve, sans bleuir', async () => {
    const { pixelDore, partNuage } = (await charger('?doree=ciel')).ciel, d = [0.6, 0.75, 0.95];
    const bleu = [88, 138, 212]; expect(partNuage(bleu[0], bleu[1], bleu[2])).toBe(0);
    for (const cos of [-1, 0, 1]) pixelDore(bleu, d, cos).forEach((v, i) => expect(v).toBeCloseTo(bleu[i] * d[i], 9));
    const blanc = [244, 244, 246], gris = [176, 178, 184]; expect(partNuage(blanc[0], blanc[1], blanc[2])).toBe(1);
    const c = pixelDore(blanc, d, 1), g = pixelDore(gris, d, 1), avant = blanc.map((v, i) => v * d[i]);
    expect(c[0] - c[2]).toBeGreaterThan(15); expect(c[0]).toBeGreaterThan(avant[0] * 1.2); for (const v of c) expect(v).toBeLessThan(200); expect(g[2]).toBeGreaterThan(g[0] + 8); expect(g[2]).toBeGreaterThan(g[1]);
    // dos au soleil : encore crème, moins
    const dos = pixelDore(blanc, d, -1); expect(dos[0] - dos[2]).toBeGreaterThan(2); expect(dos[0] - dos[2]).toBeLessThan(c[0] - c[2]);
    for (const p of [c, g, dos]) for (const v of p) { expect(v).toBeGreaterThan(0); expect(v).toBeLessThanOrEqual(255); }
  });
});
