// T962 (docs/lieux/devantures-hd.md) : Petit Gâteau, Kikks Junior, Jacadit, rue Tronchet, et la place que leurs photos ont prise. Les paquets publiés, sans rendu.
// T749 : chacune peut devenir un intérieur à part ; on la cherche par sa clé, et les essais du métier sont alors passés. Appui, corniche et dessous de store : essai t901, qui prend toute la rue.
import fs from 'node:fs';
import { beforeAll, describe, expect, it } from 'vitest';
import { nomPaquet, paquetMetier, paquetPres, PRES, ZONES } from '@shared/zones';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';
import { refusPres } from '../src/zones/pres';
import { aPart } from './apart-essai.mjs';

const lire = async f => { const t = fs.readFileSync(new URL(`../public/zones/${nomPaquet(f)}`, import.meta.url), 'utf8'); return { q: lirePaquet(await decompresser(deBase64(t)), f, t.length), octets: t.length }; };
const zone = ZONES.find(z => z.nom === 'tronchet'), adresse = cle => zone.pres?.find(p => p.cle === cle);
const CLES = ['baleine', 'iksolo', 'jacadabra'], special = cle => aPart('tronchet', cle);
const poses = (q, m) => q.mailles.reduce((n, x) => n + x.idx.length / 3, 0) + q.pieces.reduce((n, [nom]) => n + m.mailles.find(x => x.nom === nom).idx.length / 3, 0);
const vers = (p, a, i) => { const x = a[3 * i] - p.x, y = -a[3 * i + 2] - p.y; return [-x * p.ny + y * p.nx + p.demi, x * p.nx + y * p.ny, a[3 * i + 1]]; };

describe('T962 : Petit Gâteau, Kikks Junior, Jacadit', () => {
  const ici = {}; let lieu, metier;
  beforeAll(async () => { lieu = (await lire(zone)).q; metier = (await lire(paquetMetier('vetements'))).q; for (const cle of [...CLES, 'jamais']) ici[cle] = await lire(paquetPres('tronchet', adresse(cle))); });
  /** Triangles du dehors et de la salle, cuits à l'adresse, dans le repère de la devanture. */
  const faces = cle => ici[cle].q.mailles.flatMap(m => Array.from({ length: m.idx.length / 3 }, (_, t) => [0, 1, 2].map(k => { const i = m.idx[3 * t + k]; return [...vers(adresse(cle), m.att.position.a, i), m.att.uv.a[2 * i], m.att.uv.a[2 * i + 1]]; })));

  it.each(CLES)('%s tient ses plafonds, avec son métier ou à part', cle => {
    expect(adresse(cle).metier).toBe(special(cle) ? undefined : 'vetements');
    expect(refusPres(ici[cle].q, special(cle) ? undefined : metier)).toBe(''); expect(ici[cle].octets).toBeLessThan(250000);
  });
  it.each(CLES.filter(c => !special(c)))('%s est garnie, pas vidée pour tenir le plafond', cle => {
    const n = poses(ici[cle].q, metier); expect(n).toBeLessThanOrEqual(PRES.TRIANGLES); expect(n).toBeGreaterThan(5200);
    expect(ici[cle].q.pieces.length).toBeGreaterThan(6); for (const [nom, , d] of ici[cle].q.pieces) expect(d, nom).toBeLessThan(-0.15);
  });
  it.skipIf(CLES.some(special))('trois boutiques d\'enfants voisines, trois vitrines : moins de la moitié des pièces en commun', () => {
    const l = [...CLES, 'jamais'].map(c => new Set(ici[c].q.pieces.map(x => x[0])));
    for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) expect([...l[a]].filter(x => l[b].has(x)).length / new Set([...l[a], ...l[b]]).size, `${a}/${b}`).toBeLessThan(0.5);
  });
  it.each([['baleine', 5.95, 6.65, 1.5, 'le phare'], ['iksolo', 4.15, 5.8, 1.9, 'les planches au mur'], ['jacadabra', 0.95, 2.15, 1.1, 'le cheval à bascule']].filter(([c]) => !special(c)))('%s montre ce que les deux autres n\'ont pas', (cle, s0, s1, z) => {
    const fond = cle === 'iksolo', l = faces(cle).filter(f => f.every(([s, d, h]) => s > s0 && s < s1 && h > 0.35 && h < z + 0.4 && (fond ? d < -2.8 && d > -2.99 : d < -0.3 && d > -0.85)));
    expect(l.length).toBeGreaterThan(300);
  });
  it.each(['baleine', 'jacadabra'])('%s : l\'ombre de la corniche s\'arrête en haut du bandeau, elle ne grise pas le nom', cle => {
    const V = cle === 'baleine' ? 2.5 : 2.87, haut = cle === 'baleine' ? 3.08 : 3.45, L = 2 * adresse(cle).demi;
    const bande = faces(cle).filter(f => f.every(([, d, z]) => Math.abs(d - 0.14) < 0.004 && z > V - 0.01)), Z = new Set(bande.flat().map(x => Math.round(x[2] * 100)));
    expect(bande.length).toBeGreaterThan(8); expect([...Z].some(z => Math.abs(z - 100 * haut) <= 1), `${[...Z]}`).toBe(true); expect(Math.max(...bande.flat().map(x => x[0]))).toBeGreaterThan(L - 0.02);
  });
  it('Jacadit : la lune du drapeau tourne le dos au même côté des deux faces, comme sur la devanture simple', () => {
    const l = faces('jacadabra').filter(f => f.every(([s, d, z]) => Math.abs(Math.abs(s - 0.32) - 0.03) < 0.004 && d > 0.23 && d < 0.85 && z > 2.94 && z < 3.56));
    const sens = g => { const P = l.filter(f => Math.sign(f[0][0] - 0.32) === g).flat(), u = a => P.filter(x => Math.abs(x[1] - a) < 0.01).map(x => x[3]); return Math.sign(Math.max(...u(0.84)) - Math.max(...u(0.24))); };
    expect(sens(1) * sens(-1)).toBe(-1);
  });
  it('les devantures simples du paquet du lieu s\'effacent derrière elles, photos à 42 texels par mètre', () => {
    for (const cle of CLES) expect(lieu.mailles.filter(m => m.coupes?.some(([c, n]) => c === `pres/${cle}` && n > 0)).length, cle).toBeGreaterThan(1);
    expect(JSON.parse(fs.readFileSync(new URL('../../tools/lieux/tronchet/simple.json', import.meta.url), 'utf8')).densite).toBe(42);
  });
  it('la feuille du sol n\'a plus sa moitié vide, et tout ce qui s\'y lit garde sa marge', () => {
    const l = lieu.tex.find(t => t.nom === 'sol').l, mats = lieu.mats.filter(m => m.tex?.map === 'sol').map(m => m.nom); let max = 0;
    for (const m of lieu.mailles.filter(x => mats.includes(x.mat))) for (const i of m.idx) max = Math.max(max, m.att.uv.a[2 * i] * l);
    expect(l).toBe(320); expect(max).toBeGreaterThan(l / 2); expect(max).toBeLessThanOrEqual(l - 32); for (const n of ['sol-c', 'sol-m']) expect(lieu.tex.find(t => t.nom === n).l).toBe(160);
  });
});
