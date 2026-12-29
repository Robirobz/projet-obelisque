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
import { GROUPES, MARCHE, PORTEURS, publicGp, spectateurs } from '../src/decor/gp-public';

const textes = import.meta.glob('../public/zones/*.txt', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
const lire = async (n: string) => { const cat = ZONES.find(z => z.nom === n)!; return lirePaquet(await decompresser(deBase64(textes[`../public/zones/${nomPaquet(cat)}`])), cat); };

describe('T737b : le public du Grand Prix', () => {
  const gens = spectateurs();
  it('près de deux cents personnes, serrées à la ligne de départ, des deux côtés, toutes derrière la barrière et tournées vers la piste', () => {
    expect(gens.length).toBeGreaterThanOrEqual(200); expect(gens.length).toBeLessThanOrEqual(GROUPES.reduce((n, g) => n + g.n, 0)); expect(gens.length).toBeLessThanOrEqual(240);
    for (const cote of [-1, 1]) expect(gens.filter(g => projeter(g.x, g.y).ecart * cote > 0).length).toBeGreaterThan(70);
    expect(gens.filter(g => Math.hypot(g.x - pose(DEPART_S).x, g.y - pose(DEPART_S).y) < 45).length).toBeGreaterThanOrEqual(34);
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
    expect(m.count).toBe(1); expect(g.index!.count / 3).toBeLessThan(40000); expect(g.index!.count / 3).toBeGreaterThan(gens.length * 80);
    expect(b.min.y).toBeGreaterThan(0.05); expect(b.min.y).toBeLessThan(0.15); expect(b.max.y).toBeGreaterThan(3.5); expect(b.max.y).toBeLessThan(4.6);
    for (const v of g.getAttribute('position').array) if (!Number.isFinite(v)) throw new Error('sommet perdu');
    // personne ne déborde sur la piste, bras compris (les drapeaux, plus haut, flottent au-dessus)
    const p = g.getAttribute('position'); for (let i = 0; i < p.count; i++) if (p.getY(i) < 2.6) expect(distanceCouloir(p.getX(i), -p.getZ(i))).toBeGreaterThan(-0.6);
    console.log('public', gens.length, 'personnes', g.index!.count / 3, 'triangles', p.count, 'sommets');
  });
  it('T757 : deux porteurs de drapeau à la ligne, un de chaque côté : le vert du départ, le damier de l\'arrivée', async () => {
    expect(PORTEURS.map(p => p.damier)).toEqual([false, true]);
    const [a, b] = PORTEURS.map(p => projeter(p.x, p.y)); expect(a.ecart * b.ecart).toBeLessThan(0);
    // le damier se tient avant le portique : après, son montant le cache à qui arrive
    expect(b.s).toBeLessThan(DEPART_S - 3);
    for (const q of [a, b]) { expect(Math.abs(q.s - DEPART_S)).toBeLessThan(8); expect(Math.abs(q.ecart) - bordure(q.s)).toBeGreaterThan(0.45); }
    // la marche ne touche ni un mur, ni un arbre, ni la porte de la cabine, ni un spectateur
    const solides = STATICS.filter(s => s.tag !== 'gp'), p = await lire(HOTE); deblayer(p, distanceCouloir, 0, 1); solides.push(...p.sim.solides);
    const porte = devantPorte(TOUTES_CABINES[COURSE], ARRET);
    for (const o of PORTEURS) { for (const s of solides) expect(staticGap(s, o.x, o.y), s.tag).toBeGreaterThan(0.6); expect(Math.hypot(o.x - porte.x, o.y - porte.y)).toBeGreaterThan(2); for (const g of gens) expect(Math.hypot(g.x - o.x, g.y - o.y)).toBeGreaterThan(1.1); }
    // le tissu est au-dessus de la tête, au bout du bras : ses sommets blancs, noirs et verts, près de chaque marche
    const g = publicGp().geometry, pos = g.getAttribute('position'), col = g.getAttribute('color');
    for (const o of PORTEURS) {
      let vert = 0, blanc = 0, noir = 0, bas = Infinity;
      for (let i = 0; i < pos.count; i++) if (pos.getY(i) > MARCHE + 1.9 && Math.hypot(pos.getX(i) - o.x, -pos.getZ(i) - o.y) < 2) {
        const [r, v, bl] = [col.getX(i), col.getY(i), col.getZ(i)]; if (v > 4 * r && v > 2 * bl) vert++; else if (r > 0.8 && bl > 0.8) blanc++; else if (r < 0.01 && v < 0.01) noir++; else continue;
        bas = Math.min(bas, pos.getY(i));
      }
      expect(vert, 'vert').toBe(o.damier ? 0 : 384); expect(blanc, 'blanc').toBe(o.damier ? 192 : 0); expect(noir, 'noir').toBe(o.damier ? 192 : 0); expect(bas).toBeGreaterThan(2.6);
    }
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
