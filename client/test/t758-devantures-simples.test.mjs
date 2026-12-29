// T758 (docs/lieux/devantures-hd.md, « La devanture simple suit la HD ») : la devanture simple est la photo de la HD livrée, pas une autre.
import crypto from 'node:crypto';
import fs from 'node:fs';
import { describe, expect, it } from 'vitest';
import { nomPaquet, paquetMetier, paquetPres, ZONES } from '@shared/zones';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';

/** Lieux dont les devantures simples sont encore dessinées à la main : `lieu.py <nom> --pres` après une version de plus les en sort. Aucun autre n'y entre. */
const A_REFAIRE = ['amsterdam', 'malesherbes', 'vignon'];
/** Ce que le lieu pesait avant ses photos (paquet v22) : la devanture simple ne s'alourdit pas. */
const AVANT = { havre: { octets: 2017708, triangles: 65119 } };

const lieux = ZONES.filter(z => z.pres?.length), racine = new URL('../public/zones/', import.meta.url);
const sha = (...x) => { const h = crypto.createHash('sha256'); for (const v of x) h.update(v); return h.digest('hex'); };
const etat = nom => { try { return JSON.parse(fs.readFileSync(new URL(`../../tools/lieux/${nom}/simple.json`, import.meta.url), 'utf8')); } catch { return null; } };
const texte = z => fs.readFileSync(new URL(nomPaquet(z), racine), 'utf8');

describe('T758 : la devanture simple suit la HD', () => {
  it('chaque lieu à devanture HD a ses photos, sauf ceux qui attendent leur commande', () => {
    expect(lieux.filter(z => !etat(z.nom)).map(z => z.nom).sort()).toEqual(A_REFAIRE);
  });

  for (const z of lieux.filter(l => !A_REFAIRE.includes(l.nom))) describe(z.nom, () => {
    const e = etat(z.nom);

    it('les photos viennent des paquets HD livrés (sinon : `python3 tools/lieux/lieu.py <nom> --pres`)', () => {
      expect(Object.keys(e.hd).sort()).toEqual(z.pres.map(p => p.cle).sort());
      for (const p of z.pres) {
        const attendus = [nomPaquet(paquetPres(z.nom, p)), ...p.metier ? [nomPaquet(paquetMetier(p.metier))] : []];
        expect(e.hd[p.cle], p.cle).toEqual(Object.fromEntries(attendus.map(f => [f, sha(fs.readFileSync(new URL(f, racine)))])));
      }
    });

    it('le paquet du lieu porte ces photos-là, sur toute la glace, et plus une carte derrière', async () => {
      const t = texte(z), brut = await decompresser(deBase64(t)), paq = lirePaquet(brut, z, t.length);
      expect(Buffer.from(brut.buffer ?? brut).includes(`"simple":"${e.marque}"`) || Buffer.from(brut.buffer ?? brut).includes(`"simple": "${e.marque}"`)).toBe(true);
      const feuilles = new Set(paq.mats.filter(m => m.tex?.map === 'boutiques').map(m => m.nom));
      for (const p of z.pres) {
        const siens = e.baies.filter(b => b.cle === p.cle); expect(siens.length, p.cle).toBeGreaterThan(0); const aire = siens.map(() => 0); let intrus = 0;
        for (const m of paq.mailles) {
          if (!feuilles.has(m.mat)) continue; let o = m.idx.length - 3 * (m.coupes ?? []).reduce((n, c) => n + c[1], 0);
          for (const [cle, n] of m.coupes ?? []) {
            if (cle === `pres/${p.cle}`) for (let i = o; i < o + 3 * n; i += 3) {
              const P = m.att.position.a, q = [0, 1, 2].map(k => { const v = 3 * m.idx[i + k], x = P[v] - p.x, y = -P[v + 2] - p.y; return [y * p.nx - x * p.ny + p.demi, x * p.nx + y * p.ny, P[v + 1]]; });
              const j = siens.findIndex(({ baie: b }) => q.every(r => Math.abs(r[1] - b[4]) < 0.02 && r[0] > b[0] - 0.02 && r[0] < b[1] + 0.02 && r[2] > b[2] - 0.02 && r[2] < b[3] + 0.02));
              if (j >= 0) aire[j] += Math.abs((q[1][0] - q[0][0]) * (q[2][2] - q[0][2]) - (q[2][0] - q[0][0]) * (q[1][2] - q[0][2])) / 2; else if (q.every(r => r[1] < -0.1)) intrus++;
            }
            o += 3 * n;
          }
        }
        siens.forEach(({ baie: b }, j) => expect(aire[j] / ((b[1] - b[0]) * (b[3] - b[2])), `${p.cle} baie ${j}`).toBeCloseTo(1, 1)); expect(intrus, p.cle).toBe(0);
      }
      const a = AVANT[z.nom]; if (a) { expect(t.length).toBeLessThanOrEqual(a.octets); expect(paq.mailles.reduce((n, m) => n + m.tri, 0)).toBeLessThanOrEqual(a.triangles); }
    });
  });
});
