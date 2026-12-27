// T606 : la porte de la cour de Rome, entre `pepiniere` et `havre`, sur les paquets livrés. Les deux aires se recouvrent en coin et les deux
// feuilles de sol couvrent tout le carrefour : chaque point n'a qu'un sol, que le voisin soit montré ou remplacé par sa vue lointaine, et
// les barrières de ville de chaque lieu ne restent pas plantées dans l'aire de l'autre.
import { expect, it } from 'vitest';
import fs from 'node:fs';
import { boiteAire, nomPaquet } from '@shared/zones';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';
import { charger } from './lieu/index.mjs';
import { defautsChaine } from './lieu/chaine.mjs';

// `charger` rend le lieu tel qu'il est dessiné à portée de sa porte (bouts fermés ôtés, annexe jointe) ; `entier` : le paquet principal avec ses bouts
const H = await charger('havre'), P = await charger('pepiniere');
const entier = async cat => { const t = fs.readFileSync(new URL(`../public/zones/${nomPaquet(cat)}`, import.meta.url), 'utf8'); return lirePaquet(await decompresser(deBase64(t)), cat, t.length); };
const HE = await entier(H.cat), PE = await entier(P.cat);
const dansAire = (cat, x, y, m = 0) => cat.aire.map(boiteAire).some(b => { const dx = x - b.x, dy = y - b.y, c = b.ca ?? 1, s = b.sa ?? 0; return Math.abs(dx * c + dy * s) <= b.hw - m && Math.abs(dy * c - dx * s) <= b.hh - m; });
/** Triangles [[x, y] × 3] d'un maillage, à plat (sous `haut` m, au-dessus du dessous à -15 cm d'une vue lointaine). */
function faces(paquet, nom, haut = 0.5) {
  const m = paquet.mailles.find(q => q.nom === nom), p = m.att.position.a, r = [];
  for (let k = 0; k < m.idx.length; k += 3) {
    const t = [0, 1, 2].map(j => m.idx[k + j]);
    if (t.every(i => p[i * 3 + 1] < haut && p[i * 3 + 1] > -0.05)) r.push(t.map(i => [p[i * 3], -p[i * 3 + 2]]));
  }
  return r;
}
const dedans = ([a, b, c], x, y) => { const s = (p, q) => (q[0] - p[0]) * (y - p[1]) - (q[1] - p[1]) * (x - p[0]), u = s(a, b), v = s(b, c), w = s(c, a); return (u >= 0 && v >= 0 && w >= 0) || (u <= 0 && v <= 0 && w <= 0); };
const couvre = (F, x, y) => F.some(t => dedans(t, x, y));
// le carrefour, au pas de 1,7 m (décalé : aucun point sur une arête de la découpe)
const POINTS = []; for (let x = -300.137; x < -212; x += 1.713) for (let y = 1048.291; y < 1126; y += 1.713) POINTS.push([x, y]);
const PORTE = [P.cat.liens.find(l => l.avec === 'havre').x, P.cat.liens.find(l => l.avec === 'havre').y];
const compter = (A, B) => POINTS.reduce((n, [x, y]) => n + (couvre(A, x, y) && couvre(B, x, y)), 0);

it('les deux lieux montrés : un seul sol en chaque point du carrefour, et aucun trou dans les deux aires', () => {
  const h = faces(H.paquet, 'havre-sol'), p = faces(P.paquet, 'pepiniere-sol');
  expect(compter(h, p)).toBe(0);
  const trous = POINTS.filter(([x, y]) => (dansAire(H.cat, x, y) || dansAire(P.cat, x, y)) && !couvre(h, x, y) && !couvre(p, x, y));
  // les seuls trous sont ceux de la trémie de la bulle (T581, sol percé), à plus de 35 m de la porte
  expect(trous.filter(([x, y]) => Math.hypot(x - PORTE[0], y - PORTE[1]) < 35)).toEqual([]);
  expect(trous.every(([x, y]) => Math.hypot(x + 289.4, y - 1127.5) < 13)).toBe(true);
  // cas témoin : avec les bouts fermés (les paquets d'avant), les deux feuilles se recouvrent sur tout le carrefour
  expect(compter(faces(HE, 'havre-sol'), faces(PE, 'pepiniere-sol'))).toBeGreaterThan(POINTS.length / 2);
});

it('un seul lieu montré : le sol de sa vue lointaine ne couvre que ce que son propre sol laisse', () => {
  for (const [k, nom, loin] of [[P, 'pepiniere-sol', 'loin-havre-sol'], [H, 'havre-sol', 'loin-pepiniere-sol']]) {
    const tete = faces(k.paquet, nom), vue = faces(k.paquet, loin);
    expect(vue.length).toBeGreaterThan(50);
    expect(compter(tete, vue)).toBe(0);
  }
});

it('les barrières de ville de chaque lieu partent avec son bout fermé là où l\'aire de l\'autre commence', () => {
  // repère de la dernière boîte de la rue de la Pépinière (son bout, à 18,5 m du milieu, fait face à la cour) et bord sud-ouest de la rue Saint-Lazare
  const pe = (x, y) => [(x + 267.714) * 0.8377 + (y - 1075.287) * 0.5461, (y - 1075.287) * 0.8377 - (x + 267.714) * 0.5461];
  const ha = (x, y) => [(x + 255.7) * -0.8225 + (y - 1075.07) * -0.5688, (x + 255.7) * -0.5688 + (y - 1075.07) * 0.8225];
  const bas = (paquet, nom) => faces(paquet, nom, 1.3).map(t => [(t[0][0] + t[1][0] + t[2][0]) / 3, (t[0][1] + t[1][1] + t[2][1]) / 3]);
  const bout = ([x, y]) => { const [l, t] = pe(x, y); return l > 18.7 && l < 20.4 && t > -7.9 && t < 10.5; };
  const bord = ([x, y]) => { const [d, l] = ha(x, y); return d > 0.3 && d < 1.0 && l > 0.2 && l < 17.5; };
  expect(bas(P.paquet, 'pepiniere-mobilier3').filter(bout)).toEqual([]);
  expect(bas(PE, 'pepiniere-mobilier3').filter(bout).length).toBeGreaterThan(300);
  expect(bas(H.paquet, 'havre-mobilier2').filter(bord)).toEqual([]);
  expect(bas(HE, 'havre-mobilier2').filter(bord).length).toBeGreaterThan(300);
  // aucun solide d'un lieu planté dans l'aire de l'autre sans être dans la sienne (potelets du coin compris : ceux qui restent sont dans l'aire de havre à 0,6 m près)
  for (const [k, autre] of [[H, P], [P, H]]) expect(k.paquet.sim.solides.filter(s => dansAire(autre.cat, s.x, s.y, 0.7) && !dansAire(k.cat, s.x, s.y, -0.7)).map(s => `${s.tag} ${s.x.toFixed(1)} ${s.y.toFixed(1)}`)).toEqual([]);
  for (const [k, nom] of [[P, 'porte-havre'], [H, 'porte-pepiniere']]) expect(k.paquet.mailles.find(m => m.nom === nom)?.tri).toBeGreaterThan(300);
});

it('catalogue : le lien passe la règle des chaînes, et pas s\'il est reculé de 6 m dans la cour', () => {
  const fiche = n => n.cat, zones = [...new Set([...(P.zones ?? []), H.cat, P.cat])];
  const lien = P.cat.liens.find(l => l.avec === 'havre');
  expect(lien).toBeTruthy();
  const tous = z => defautsChaine(z).filter(t => /havre|pepiniere/.test(t) && /lien|porte|recouvrent/.test(t));
  const chaine = async () => (await Promise.all(['royale', 'madeleine', 'tronchet', 'haussmann', 'havre', 'augustin'].map(n => charger(n)))).map(fiche);
  return chaine().then(c => {
    expect(tous([...c, P.cat])).toEqual([]);
    const recule = { ...P.cat, liens: [{ ...lien, x: lien.x - lien.nx * 6, y: lien.y - lien.ny * 6 }] };
    expect(tous([...c, recule]).join(' | ')).toMatch(/dépasse sa porte/);
  });
});
