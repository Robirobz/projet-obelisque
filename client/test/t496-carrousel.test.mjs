// T496 : on passe sous les quatre baies de l'arc et par la rampe de la terrasse ; les piles et les marches arrêtent. Étape 2 : les œuvres à leur place
// relevée et à leur taille, sur un socle solide, le noyau lointain sous la figure fine
import fs from 'node:fs';
import path from 'node:path';
import { beforeAll, describe, expect, it } from 'vitest';
import { staticGap } from '@shared/world';
import { charger } from './lieu/index.mjs';

const RAYON = 0.35, ARC = [959.85, 0.85];
let paquet, solides;
beforeAll(async () => { ({ paquet } = await charger('carrousel')); solides = paquet.sim.solides; });

/** Place libre la plus étroite le long d'un trajet droit, pas de 10 cm. */
const place = (liste, x0, y0, x1, y1) => {
  let min = Infinity; const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) / 0.1);
  for (let i = 0; i <= n; i++) for (const s of liste) min = Math.min(min, staticGap(s, x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n));
  return min;
};

describe('T496 : carrousel', () => {
  it('trois baies et la transversale se traversent', () => {
    for (const dy of [-5.61, 0, 5.61]) expect(place(solides, ARC[0] - 8, ARC[1] + dy, ARC[0] + 8, ARC[1] + dy), `baie ${dy}`).toBeGreaterThan(RAYON);
    expect(place(solides, ARC[0], ARC[1] - 12, ARC[0], ARC[1] + 12)).toBeGreaterThan(RAYON);
  });
  it('les piles arrêtent, et seulement elles', () => {
    const sans = solides.filter(s => Math.hypot(s.x - ARC[0], s.y - ARC[1]) > 12);
    for (const dy of [-8, -3.3, 3.3, 8]) {
      expect(place(solides, ARC[0] - 8, ARC[1] + dy, ARC[0] + 8, ARC[1] + dy), `pile ${dy}`).toBeLessThanOrEqual(0);
      expect(place(sans, ARC[0] - 8, ARC[1] + dy, ARC[0] + 8, ARC[1] + dy), `témoin ${dy}`).toBeGreaterThan(RAYON);
    }
  });
  it('la terrasse se franchit par la rampe de l\'axe, pas par les marches', () => {
    expect(place(solides, 770, 0, 815, 0)).toBeGreaterThan(RAYON);
    for (const y of [-8, 8]) expect(place(solides, 784, y, 806, y)).toBeLessThanOrEqual(0);
  });
  it('quadrige et soldats : une pose, un niveau lointain au moins quatre fois plus léger', () => {
    const tri = n => paquet.mailles.find(m => m.nom === n).idx.length / 3, i = paquet.inst.find(q => q.modele === 'oeuvres-arc');
    expect(i.poses.length).toBe(5);
    expect(tri(i.niveaux[0][0]) * 4).toBeLessThan(tri('oeuvres-arc'));
  });
  // œuvre (scan libre) : place d'OpenStreetMap, hauteur de la figure (docs/details-louvre-sculptures.md)
  const SCANS = { 'france-victorieuse': [979.7, 28.2, 2.8], 'hommage-cezanne': [809.5, 61.1, 1.4], montagne: [906.2, 75.1, 1.7], 'trois-nymphes': [910.6, 64.7, 1.6], 'action-enchainee': [998.9, 111.8, 2.15], thesee: [675.8, 42.3, 2.8], 'retour-de-chasse': [777, 141.3, 2.5], 'faune-chevreau': [678, 110.2, 1.9] };
  const ici = (liste, x, y) => Math.min(...liste.map(s => staticGap(s, x, y)));
  const figures = () => paquet.inst.filter(q => q.modele.startsWith('fig-'));
  const haut = m => { const a = paquet.mailles.find(q => q.nom === m).att.position.a; let h = 0; for (let i = 1; i < a.length; i += 3) h = Math.max(h, a[i]); return h; };
  it.each(Object.entries(SCANS))('%s : à sa place, à sa taille, sur un socle qui arrête', (nom, [x, y, h]) => {
    const i = figures().find(q => q.modele === `fig-${nom}`), p = i.poses;
    expect(p.length).toBe(5);
    expect(Math.hypot(p[0] - x, -p[2] - y)).toBeLessThan(0.1);
    expect(Math.abs(haut(i.modele) * p[4] / h - 1)).toBeLessThan(0.03);
    expect(ici(solides, x, y)).toBeLessThanOrEqual(0);
    expect(ici(solides.filter(s => s.tag !== 'zone-statue' && s.tag !== 'zone-muret'), x, y), 'témoin').toBeGreaterThan(0);
  });
  it('chaque figure fine a son noyau cuit, moins large et presque aussi haut : aucun vide quand elle s\'efface', () => {
    const cuits = ['carrousel-pierre', 'carrousel-mobilier'].map(n => paquet.mailles.find(m => m.nom === n).att.position.a);
    expect(figures().length).toBeGreaterThan(30);
    for (const i of figures()) {
      expect(i.niveaux, i.nom).toEqual([['', 30]]);
      const [x, z0, z, , e] = i.poses, a = paquet.mailles.find(m => m.nom === i.modele).att.position.a, h = haut(i.modele) * e;
      let large = 0, sommet = 0, noyau = 0, n = 0;
      for (let k = 0; k < a.length; k += 3) large = Math.max(large, Math.hypot(a[k], a[k + 2]) * e);
      for (const c of cuits) for (let k = 0; k < c.length; k += 3) { const d = Math.hypot(c[k] - x, c[k + 2] - z); if (d < 2.5 && c[k + 1] > z0 + 0.05 && c[k + 1] < z0 + h + 1) { n++; sommet = Math.max(sommet, c[k + 1] - z0); noyau = Math.max(noyau, d); } }
      expect(n, i.nom).toBeGreaterThan(30);
      expect(sommet / h, i.nom).toBeGreaterThan(0.85); expect(sommet, i.nom).toBeLessThanOrEqual(h + 0.01);
      expect(noyau, i.nom).toBeLessThanOrEqual(large + 0.01);
    }
  });
  it('B838 : aucun pied de mur de l\'arc dans les 8 mm que le fondu devant la caméra garde', () => {
    const ras = Number(fs.readFileSync(path.resolve(import.meta.dirname, '../src/decor/devant.ts'), 'utf8').match(/\bras: ([\d.]+)/)[1]);
    for (const nom of ['carrousel-arc', 'carrousel-arc-dos']) {
      const a = paquet.mailles.find(m => m.nom === nom).att.position.a; let bas = Infinity;
      for (let k = 1; k < a.length; k += 3) bas = Math.min(bas, a[k]);
      expect(bas, nom).toBeGreaterThan(ras); expect(bas, nom).toBeLessThan(0.02);
    }
  });
  it('les figures modelées sont rangées à part des scans, sans doublon', () => {
    const la = path.resolve(import.meta.dirname, '../../tools/lieux/commun'), lire = d => fs.readdirSync(path.join(la, d)).filter(f => f.endsWith('.json')), modelees = lire('figures'), scans = new Set(lire('scans'));
    expect(modelees.length).toBeGreaterThan(25);
    expect(modelees.filter(f => scans.has(f))).toEqual([]);
  });
});
