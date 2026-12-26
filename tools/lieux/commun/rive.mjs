// Rive gauche du lointain de la place (T503), relevée telle que le jeu la bâtit : une fois la place sortie du dessin (`sansPlace`), le lieu `galerie` la
// redessine avec les mêmes triangles et la même matière (`ville-loin`), sans saut à l'écran. À relancer si la rive change dans `lointain.ts` (`t503.test.mjs`) :
//   cd client && node ../tools/lieux/commun/rive.mjs        # écrit tools/lieux/commun/rive_gauche.json
import fs from 'node:fs';
import path from 'node:path';
import { deflateSync } from 'node:zlib';

export const BORD = { x0: -260, x1: 1090, y: -300, fond: -470 };
/** Triangles [x, y, hauteur, u, v, r, g, b] × 3 de la ville lointaine au sud du fleuve, dans le cadre `BORD`. */
export function rive(maille) {
  const g = maille.geometry, P = g.attributes.position.array, U = g.attributes.uv.array, C = g.attributes.color.array, I = g.index ? g.index.array : Uint32Array.from({ length: P.length / 3 }, (_, i) => i), r = [];
  for (let i = 0; i < I.length; i += 3) { const t = [I[i], I[i + 1], I[i + 2]];
    if (t.every(k => -P[k * 3 + 2] < BORD.y && -P[k * 3 + 2] > BORD.fond && P[k * 3] > BORD.x0 && P[k * 3] < BORD.x1)) for (const k of t) r.push(P[k * 3], -P[k * 3 + 2], P[k * 3 + 1], U[k * 2], U[k * 2 + 1], C[k * 3], C[k * 3 + 1], C[k * 3 + 2]); }
  return r;
}
/** La ville lointaine du jeu, sans navigateur. */
export async function ville(charger) {
  const ctx = () => new Proxy({}, { get: (_t, k) => k === 'getImageData' ? () => ({ data: new Uint8ClampedArray(4) }) : k === 'createLinearGradient' || k === 'createRadialGradient' ? () => ({ addColorStop() {} }) : k === 'measureText' ? () => ({ width: 1 }) : () => {}, set: () => true });
  globalThis.document ??= { createElement: () => ({ width: 0, height: 0, style: {}, getContext: ctx, addEventListener() {} }) }; globalThis.location ??= { search: '' };
  const THREE = await charger('three'), { buildLointain } = await charger('/src/lointain.ts'), { SH } = await charger('/src/soleil.ts'), { OSM_REF } = await charger('@shared/map-data'), scene = new THREE.Scene();
  buildLointain(scene, SH, 0xc4d4e4, OSM_REF.south.bankY, OSM_REF.south.farBankY); return scene.getObjectByName('lointain-ville');
}

if (process.argv[1] && path.resolve(process.argv[1]) === import.meta.filename) {
  const racine = path.resolve(import.meta.dirname, '../../../client'), { createRequire } = await import('node:module'), { createServer } = await import(createRequire(path.join(racine, 'x.js')).resolve('vite').replace('index.cjs', 'dist/node/index.js'));
  const vite = await createServer({ configFile: false, root: racine, logLevel: 'error', appType: 'custom', server: { middlewareMode: true, hmr: false, ws: false, watch: null }, optimizeDeps: { noDiscovery: true }, resolve: { alias: { '@shared': path.resolve(racine, '../shared') } } });
  try {
    const t = rive(await ville(n => vite.ssrLoadModule(n))), f = path.join(import.meta.dirname, 'rive_gauche.json');
    fs.writeFileSync(f, JSON.stringify({ '//': 'Écrit par rive.mjs : flottants 32 bits, huit par sommet, trois sommets par triangle', triangles: t.length / 24, z: deflateSync(Buffer.from(Float32Array.from(t).buffer), { level: 9 }).toString('base64') }) + '\n');
    console.log(`${t.length / 24} triangles, ${fs.statSync(f).size} octets`);
  } finally { await vite.close(); }
}
