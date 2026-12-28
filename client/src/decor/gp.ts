// Le décor du Grand Prix (T733) : barrières rouges et blanches, ligne à damier, cases de la grille et portique de départ, en UN
// maillage à couleurs de sommets, plus un second pour les cinq feux du portique, dont seules les couleurs changent (matériau du
// mobilier : aucun programme nouveau, deux draw calls), construits au chargement et cachés ; et la lumière de
// fin d'après-midi du monde, faite des seules lumières et de la brume de la scène (le soleil garde sa direction : les ombres du sol sont cuites).
import * as THREE from 'three';
import { BARRIERE, BARRIERES, DEPART_S, FEUX, grille, PILOTES, pose } from '@shared/gp';
import { groundAt } from '@shared/world';
import { box, colored, vcFlat, type Part } from './outils';

const ROUGE = 0xc8282c, BLANC = 0xf2f2ee, NOIR = 0x17181c;
/** Lampe éteinte et allumée (rouge pur, à 1 : au-delà, le rendu la tire au rose). */
const ETEINT = new THREE.Color(0x2a0806), ALLUME = new THREE.Color(1, 0, 0);
const SOIR = { soleil: 0xffc27a, hemi: 0xc9b6d8, brume: 0xe8b98c };

export interface DecorGp { montrer(n: boolean): void; /** Nombre de feux rouges allumés, de gauche à droite. */ allumer(n: number): void }
export function decorGp(scene: THREE.Scene): DecorGp {
  const p: Part[] = [];
  /** Un pavé posé au sol en (x, y), tourné selon le cap h : longueur le long du cap, hauteur, largeur, base à z0. */
  const pave = (x: number, y: number, h: number, l: number, ht: number, ep: number, z0: number, c: number) =>
    p.push([box(l, ht, ep, 0, z0 + ht / 2, 0).rotateY(h).translate(x, groundAt(x, y), -y), c]);
  // les barrières : des tronçons de 3 m au plus, rouges et blancs en alternance, le long de chaque boîte solide
  let raie = 0;
  for (const b of BARRIERES) {
    if (b.kind !== 'box') continue;
    const c = b.ca ?? 1, s = b.sa ?? 0, h = Math.atan2(s, c), n = Math.ceil(b.hw * 2 / 3), l = b.hw * 2 / n;
    for (let k = 0; k < n; k++) { const u = -b.hw + l * (k + 0.5); pave(b.x + c * u, b.y + s * u, h, l, 0.55, b.hh * 2, 0, raie++ % 2 ? BLANC : ROUGE); }
  }
  for (let k = 0; k < 9; k++) for (let j = 0; j < 2; j++) { const q = pose(DEPART_S + j * 0.8, -4 + k); pave(q.x, q.y, q.h, 0.8, 0.012, 1, 0, (k + j) % 2 ? NOIR : BLANC); }
  for (const s of [-1, 1]) { const q = pose(DEPART_S, s * (BARRIERE + 0.4)); pave(q.x, q.y, q.h, 0.3, 5.1, 0.3, 0, NOIR); }
  for (let k = 0; k < 16; k++) for (let j = 0; j < 2; j++) { const q = pose(DEPART_S, -5.4 + k * 0.72); pave(q.x, q.y, q.h, 0.25, 0.4, 0.75, 4.3 + j * 0.4, (k + j) % 2 ? NOIR : BLANC); }
  // Les cases de la grille : un trait devant le nez de chaque voiture et deux retours
  for (let k = 0; k < PILOTES; k++) {
    const g = grille(k), c = Math.cos(g.h), s = Math.sin(g.h);
    const trait = (av: number, lat: number, l: number, ep: number) => pave(g.x + c * av - s * lat, g.y + s * av + c * lat, g.h, l, 0.012, ep, 0, BLANC);
    trait(2.4, 0, 0.18, 2.5); for (const cote of [-1.25, 1.25]) trait(1.8, cote, 1.2, 0.14);
  }
  // Les cinq feux : un boîtier noir sous la traverse, une lampe par boîtier, tournée vers la grille
  const lampes: Part[] = [], depart = pose(DEPART_S);
  for (let k = 0; k < FEUX; k++) {
    const e = (FEUX - 1) / 2 - k, q = pose(DEPART_S, e * 1.1);
    pave(q.x, q.y, q.h, 0.24, 0.9, 0.92, 3.4, NOIR);
    lampes.push([box(0.1, 0.7, 0.7, 0, 0, 0).rotateY(depart.h).translate(q.x - Math.cos(depart.h) * 0.16, groundAt(q.x, q.y) + 3.85, -q.y + Math.sin(depart.h) * 0.16), 0]);
  }
  const m = new THREE.Mesh(colored(p), vcFlat); m.name = 'gp-circuit'; m.visible = false; scene.add(m);
  const feux = new THREE.Mesh(colored(lampes), vcFlat); feux.name = 'gp-feux'; feux.visible = false; scene.add(feux);
  const teintes = feux.geometry.attributes.color as THREE.BufferAttribute, parLampe = teintes.count / FEUX;
  let allumes = -1;
  const allumer = (n: number): void => {
    if (n === allumes) return; allumes = n;
    for (let i = 0; i < teintes.count; i++) { const c = Math.floor(i / parLampe) < n ? ALLUME : ETEINT; teintes.setXYZ(i, c.r, c.g, c.b); }
    teintes.needsUpdate = true;
  };
  // T734 : la course est loin de la place : `mobile` les tient hors des pièces de la place que les lieux cessent de dessiner
  m.userData.mobile = feux.userData.mobile = true;
  allumer(0);

  let jour: { s: THREE.Color; h: THREE.Color; b: THREE.Color } | null = null;
  return {
    allumer,
    montrer(n) {
      m.visible = feux.visible = n;
      const sun = scene.children.find(o => (o as THREE.DirectionalLight).isDirectionalLight) as THREE.DirectionalLight | undefined;
      const hemi = scene.children.find(o => (o as THREE.HemisphereLight).isHemisphereLight) as THREE.HemisphereLight | undefined;
      const fog = scene.fog as THREE.Fog | null;
      if (!sun || !hemi || !fog) return;
      if (n && !jour) { jour = { s: sun.color.clone(), h: hemi.color.clone(), b: fog.color.clone() }; sun.color.set(SOIR.soleil); hemi.color.set(SOIR.hemi); fog.color.set(SOIR.brume); }
      else if (!n && jour) { sun.color.copy(jour.s); hemi.color.copy(jour.h); fog.color.copy(jour.b); jour = null; }
    },
  };
}
