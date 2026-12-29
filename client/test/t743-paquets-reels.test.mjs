// T743 : les vrais paquets, montés par le vrai moteur. Chaque dedans de métier à l'ombre prend la matière sans éclairage du lointain, avec son programme ;
// celui où entre le soleil garde la sienne ; une devanture sans métier n'est pas touchée.
import { readFileSync } from 'node:fs';
import { afterAll, beforeAll, expect, it, vi } from 'vitest';
import * as THREE from 'three';
import { nomPaquet, paquetMetier, paquetPres, ZONES } from '@shared/zones';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';
import { brancherZones, etatZones, imageZones, pasZones, viserZones } from '../src/zones/zones';
import { BASE_DEDANS, voiler } from '../src/zones/pres-lumiere';
import { CIEL_BAS } from '../src/decor/ciel';
import { LUM } from '../src/personnages/materiaux';

const texte = nom => readFileSync(new URL(`../public/zones/${nom}`, import.meta.url), 'utf8'), scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(140), VERS = new THREE.Vector3(-0.793, 0.507, 0.336);
// toutes les devantures de métier, à une adresse près par lieu et par métier
const CAS = ZONES.flatMap((z, k) => (z.pres ?? []).filter(p => p.metier).map(p => ({ k, z, p, soleil: p.nx * VERS.x - p.ny * VERS.z > 0 })));
let t = 0, heure = 0; const compiles = [];
beforeAll(async () => {
  const noms = new Set(), cats = [...new Set(CAS.map(c => c.z))];
  for (const c of [...cats, ...cats.flatMap(z => z.pres.map(p => paquetPres(z.nom, p))), ...[...new Set(cats.flatMap(z => z.pres.flatMap(p => p.metier ?? [])))].map(paquetMetier)]) {
    const s = texte(nomPaquet(c)), q = lirePaquet(await decompresser(deBase64(s)), c, s.length); for (const m of q.mats) noms.add(m.base); for (const m of [...q.mailles, ...q.inst ?? []]) if (m.mat) noms.add(m.mat);
  }
  for (const n of noms) { const m = new THREE.MeshLambertMaterial(); m.name = n; scene.add(new THREE.Mesh(new THREE.BufferGeometry(), m), new THREE.InstancedMesh(new THREE.BufferGeometry(), m, 1)); }
  const loin = new THREE.MeshBasicMaterial({ map: new THREE.Texture(), vertexColors: true }); voiler(loin); scene.add(new THREE.Mesh(new THREE.BufferGeometry(), loin));
  CIEL_BAS.px = new Float32Array(3 * 64 * 32).fill(0.2); LUM.uSunDir.value.copy(VERS); LUM.uSky.value.setRGB(0.27, 0.33, 0.46); LUM.uGround.value.setRGB(0.32, 0.26, 0.18); LUM.uSun.value.setRGB(3.1, 2.5, 1.8);
  vi.stubGlobal('location', { search: '?zonebase=http://essai/', protocol: 'http:' }); vi.stubGlobal('document', { baseURI: 'http://essai/' });
  vi.stubGlobal('fetch', async u => new Response(texte(u.split('/').pop()))); vi.stubGlobal('DecompressionStream', undefined);
  vi.stubGlobal('createImageBitmap', async () => ({ width: 4, height: 4, close() {} }));
  vi.spyOn(performance, 'now').mockImplementation(() => (heure = Math.max(heure + 0.01, t * 1000)));
  brancherZones({ scene, renderer: { initTexture() {}, compileAsync: async g => { compiles.push(g); } }, camera, veille: () => {} });
}, 60000);
afterAll(() => { vi.unstubAllGlobals(); vi.restoreAllMocks(); });

it('des salles à l\'ombre et une au soleil existent', () => { expect(CAS.some(c => c.soleil)).toBe(true); expect(CAS.filter(c => !c.soleil).length).toBeGreaterThan(1); });
it.each(CAS.map(c => [`${c.z.nom} ${c.p.cle}`, c]))('%s', async (_n, { k, z, p }) => {
  const x = p.x + 4 * p.nx, y = p.y + 4 * p.ny, E = () => etatZones()[k];
  viserZones(k, -1); for (let i = 0; i < 6000 && !E().pres.find(q => q.cle === p.cle).montree; i++) { t += 1 / 60; pasZones(t, x, y, 0, 0, true, false, [], Infinity); camera.position.set(x, 2, -y); scene.updateMatrixWorld(); imageZones(false); await new Promise(r => setImmediate(r)); }
  expect(E().pres.find(q => q.cle === p.cle)).toMatchObject({ montree: true, raison: '', appels: 3 });
  const s = texte(nomPaquet(paquetPres(z.nom, p))), q = lirePaquet(await decompresser(deBase64(s)), paquetPres(z.nom, p), s.length), miennes = []; scene.traverse(o => { if (o.isMesh && o.name.startsWith(`zone-${z.nom}-pres-${p.cle}-`)) miennes.push(o); });
  const dedans = miennes.filter(o => o.name.includes('dedans')), autres = miennes.filter(o => !o.name.includes('dedans')); expect(dedans).toHaveLength(1); expect(miennes).toHaveLength(q.mailles.length);
  const { geometry: g, material: m } = dedans[0], n = q.mailles.find(b => dedans[0].name.endsWith(b.nom)).att.normal.a;
  let faces = 0; for (let i = 0; i < n.length; i += 3) if (n[i] * VERS.x + n[i + 1] * VERS.y + n[i + 2] * VERS.z > 0) faces++;
  const soleil = faces * 2 > n.length / 3;
  if (soleil) { expect(m.isMeshBasicMaterial).toBeFalsy(); expect(g.attributes.normal).toBeDefined(); expect(g.attributes.color).toBeUndefined(); } else {
    // sans éclairage, avec le programme du lointain : même clé, mêmes attributs et mêmes formats que ses façades
    expect(m.isMeshBasicMaterial).toBe(true); expect(m.customProgramCacheKey().replace(/\|devant1?/, '')).toBe(BASE_DEDANS); expect(m.vertexColors && !!m.map && !m.alphaMap && !m.transparent && !m.alphaTest && m.fog).toBe(true); expect(m.side).toBe(THREE.FrontSide);
    expect(Object.keys(g.attributes).sort()).toEqual(['color', 'position', 'uv']); expect(g.attributes.color).toMatchObject({ itemSize: 3, normalized: false }); expect(g.attributes.color.array).toBeInstanceOf(Float32Array);
    expect(g.attributes.color.array.every(v => v > 0 && v < 12)).toBe(true); const sh = { uniforms: {}, fragmentShader: '', vertexShader: '' }; m.onBeforeCompile(sh, null); expect(Math.min(...sh.uniforms.uVoile.value)).toBeGreaterThan(0);
  }
  for (const o of autres) expect(o.geometry.attributes.color, o.name).toBeUndefined();
}, 60000);
