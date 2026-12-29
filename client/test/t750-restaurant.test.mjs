// T750 (docs/lieux/devantures-hd.md) : le métier `restaurant`, deuxième dedans partagé, et sa première adresse rue Vignon. Les paquets publiés, sans rendu.
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import { beforeAll, describe, expect, it } from 'vitest';
import { nomPaquet, paquetMetier, paquetPres, PRES, ZONES } from '@shared/zones';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';
import { refusPres } from '../src/zones/pres';

const texte = f => fs.readFileSync(new URL(`../public/zones/${nomPaquet(f)}`, import.meta.url), 'utf8');
const lire = async f => { const t = texte(f); return { q: lirePaquet(await decompresser(deBase64(t)), f, t.length), octets: t.length }; };
const vignon = ZONES.find(z => z.nom === 'vignon');

describe('T750 : le restaurant, deuxième métier', () => {
  let ici, metier;
  const boite = nom => { const a = metier.q.mailles.find(m => m.nom === nom).att.position.a, r = [0, 1, 2].map(k => { let u = 1e9, v = -1e9; for (let i = k; i < a.length; i += 3) { u = Math.min(u, a[i]); v = Math.max(v, a[i]); } return [u, v]; }); return r; };
  const tri = m => m.idx.length / 3;
  beforeAll(async () => { metier = await lire(paquetMetier('restaurant')); ici = await lire(paquetPres('vignon', vignon.pres.find(p => p.metier === 'restaurant'))); });
  it('tient ses plafonds avec le métier, sans être vidée pour y tenir', () => {
    expect(refusPres(ici.q, metier.q)).toBe('');
    const n = ici.q.mailles.reduce((s, m) => s + tri(m), 0) + ici.q.pieces.reduce((s, [nom]) => s + tri(metier.q.mailles.find(m => m.nom === nom)), 0);
    expect(n).toBeLessThanOrEqual(PRES.TRIANGLES); expect(n).toBeGreaterThan(5500); expect(ici.octets + metier.octets).toBeLessThan(400000);
  });
  it('se lit comme un restaurant : tables mises, chaises, verres, bouteilles, lumières', () => {
    const n = r => ici.q.pieces.filter(([nom]) => r.test(nom)).length;
    expect(n(/^table-/)).toBeGreaterThanOrEqual(4); expect(n(/^couvert-/)).toBeGreaterThanOrEqual(n(/^table-/)); expect(n(/^chaise$/)).toBeGreaterThanOrEqual(3);
    expect(n(/^(suspension|applique)$/)).toBeGreaterThanOrEqual(4); expect(n(/^bouteille/)).toBeGreaterThanOrEqual(2);
  });
  it('chaque couvert est posé sur une table, à sa hauteur et sans en dépasser', () => {
    const tables = ici.q.pieces.filter(([nom]) => /^table-/.test(nom));
    for (const [nom, s, d, z] of ici.q.pieces.filter(([n]) => /^couvert-/.test(n))) {
      const t = tables.find(([n, u, v]) => { const b = boite(n); return Math.abs(s - u) < b[0][1] && Math.abs(d - v) < b[2][1]; });
      expect(t, `${nom} à ${s}, ${d}`).toBeTruthy(); expect(z - t[3] - boite(t[0])[1][1], nom).toBeCloseTo(0, 1);
    }
  });
  it('la devanture simple s\'efface derrière elle et reste dans le paquet du lieu', async () => {
    const { q } = await lire(vignon), n = q.mailles.filter(m => m.coupes?.some(([c, k]) => c === 'pres/marmite' && k > 0)).map(m => m.nom);
    expect(n).toEqual(expect.arrayContaining(['vignon-boutiques-ombre2', 'vignon-boutiques-verre', 'vignon-mobilier2']));
  });
  it('le métier de la boulangerie n\'a pas bougé d\'un octet', () => {
    const t = fs.readdirSync(new URL('../public/zones/', import.meta.url)).includes('metier-boulangerie-v1.txt') && fs.readFileSync(new URL('../public/zones/metier-boulangerie-v1.txt', import.meta.url));
    if (t) expect(createHash('sha256').update(t).digest('hex')).toBe('d5270eb3cfe92b58ba96580e34966d62119b9ee09ce31e6ace59685097561080');
  });
});
