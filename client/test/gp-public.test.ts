import * as THREE from 'three';
import { describe, expect, it } from 'vitest';
import { bordure, DEPART_S, distanceCouloir, LIEUX, pose, projeter } from '@shared/gp';
import { ARRET, COURSE, devantPorte, HOTE, TOUTES_CABINES } from '@shared/passage';
import { staticGap, STATICS } from '@shared/world';
import { nomPaquet, ZONES } from '@shared/zones';
import { deblayer } from '../src/zones/deblai';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';
import { avancer, cycleNeuf, type Entree } from '../src/zones/cycle';
import { decorGp } from '../src/decor/gp';
import { GROUPES, publicGp, spectateurs } from '../src/decor/gp-public';

const textes = import.meta.glob('../public/zones/*.txt', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
const lire = async (n: string) => { const cat = ZONES.find(z => z.nom === n)!; return lirePaquet(await decompresser(deBase64(textes[`../public/zones/${nomPaquet(cat)}`])), cat); };

describe('T737b : le public du Grand Prix', () => {
  const gens = spectateurs();
  it('quelques dizaines de personnes, la moitié à la ligne de départ, toutes derrière la barrière et tournées vers la piste', () => {
    expect(gens.length).toBeGreaterThanOrEqual(45); expect(gens.length).toBeLessThanOrEqual(GROUPES.reduce((n, g) => n + g.n, 0)); expect(gens.length).toBeLessThanOrEqual(64);
    expect(gens.filter(g => Math.hypot(g.x - pose(DEPART_S).x, g.y - pose(DEPART_S).y) < 45).length).toBeGreaterThanOrEqual(20);
    for (const g of gens) {
      const d = distanceCouloir(g.x, g.y), q = projeter(g.x, g.y), p = pose(q.s), vers = Math.atan2(p.y - g.y, p.x - g.x);
      expect(d).toBeGreaterThan(0.25); expect(d).toBeLessThan(1.8); expect(Math.abs(q.ecart)).toBeGreaterThan(bordure(q.s)); expect(Math.cos(g.h - vers)).toBeGreaterThan(0.85);
    }
  });
  it('personne dans un mur, un arbre gardé, un autre spectateur ni devant la porte de la cabine', async () => {
    const solides = [...STATICS]; for (const n of LIEUX) { const p = await lire(n); deblayer(p, distanceCouloir, 0, 1); solides.push(...p.sim.solides); }
    for (const g of gens) for (const s of solides) expect(staticGap(s, g.x, g.y), `${s.tag} ${g.x.toFixed(1)} ${g.y.toFixed(1)}`).toBeGreaterThan(0.25);
    gens.forEach((a, i) => gens.slice(i + 1).forEach(b => expect(Math.hypot(a.x - b.x, a.y - b.y), `${a.x} ${a.y}`).toBeGreaterThan(0.45)));
    const porte = devantPorte(TOUTES_CABINES[COURSE], ARRET); for (const g of gens) expect(Math.hypot(g.x - porte.x, g.y - porte.y)).toBeGreaterThan(1);
  });
  it('un seul maillage immobile, léger, les pieds au sol, les têtes à hauteur d\'homme et des bras levés', () => {
    const m = publicGp(), g = m.geometry; g.computeBoundingBox(); const b = g.boundingBox!;
    expect(m.count).toBe(1); expect(g.index!.count / 3).toBeLessThan(16000); expect(g.index!.count / 3).toBeGreaterThan(gens.length * 80);
    expect(b.min.y).toBeGreaterThan(0.05); expect(b.min.y).toBeLessThan(0.15); expect(b.max.y).toBeGreaterThan(2); expect(b.max.y).toBeLessThan(2.6);
    for (const v of g.getAttribute('position').array) if (!Number.isFinite(v)) throw new Error('sommet perdu');
    // personne ne déborde sur la piste, bras compris
    const p = g.getAttribute('position'); for (let i = 0; i < p.count; i += 3) expect(distanceCouloir(p.getX(i), -p.getZ(i))).toBeGreaterThan(-0.6);
    console.log('public', gens.length, 'personnes', g.index!.count / 3, 'triangles', p.count, 'sommets');
  });
  it('caché hors de la course, montré avec le circuit', () => {
    const scene = new THREE.Scene(), sol = new THREE.MeshStandardMaterial(); sol.name = 'sol'; scene.add(new THREE.Mesh(new THREE.PlaneGeometry(1, 1), sol));
    const d = decorGp(scene), m = scene.getObjectByName('gp-public')!;
    expect(m.visible).toBe(false); d.montrer(true); expect(m.visible).toBe(true); d.montrer(false); expect(m.visible).toBe(false);
  });
});

describe('T737b : le lieu de la cabine se remonte autour du joueur', () => {
  const z = ZONES.find(q => q.nom === HOTE)!, cab = TOUTES_CABINES[COURSE];
  const e = (o: Partial<Entree>) => ({ t: 10, x: cab.x, y: cab.y, vx: 0, vy: 0, peutCharger: true, doitFermer: false, paquet: 'attente', chantierFini: false, occupee: false, ceder: false, ici: true, vise: true, retour: true, ...o }) as Entree;
  for (const etat of ['ouverte', 'dedans', 'chantier'] as const) it(`${etat} : refermé puis rechargé quand son déblai n'est plus le bon`, () => {
    const c = cycleNeuf(); c.etat = etat;
    expect(avancer(c, z, e({ refaire: true }))).toBe('liberer'); expect(c.etat).toBe('repos');
    expect(avancer(c, z, e({}))).toBe('charger');
  });
  it('sans cela, un lieu ouvert ne se ferme jamais sur le joueur', () => { const c = cycleNeuf(); c.etat = 'ouverte'; expect(avancer(c, z, e({ doitFermer: true }))).not.toBe('liberer'); });
});
