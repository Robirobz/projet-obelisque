// T758 (docs/lieux/devantures-hd.md, « La devanture simple suit la HD ») : la devanture simple est la photo de la HD livrée, pas une autre.
import { spawnSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { nomPaquet, paquetMetier, paquetPres, ZONES } from '@shared/zones';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';

/** Ce que chaque lieu pesait avant ses photos (paquets `havre` v22, `amsterdam` v14, `vignon` v15, `malesherbes` v13) : la devanture simple ne s'alourdit pas. */
const AVANT = {
  havre: { octets: 2017708, triangles: 65119 }, amsterdam: { octets: 1618448, triangles: 46712 },
  vignon: { octets: 1640908, triangles: 55968 }, malesherbes: { octets: 1843944, triangles: 43537 },
};

const lieux = ZONES.filter(z => z.pres?.length), racine = new URL('../public/zones/', import.meta.url);
const sha = (...x) => { const h = crypto.createHash('sha256'); for (const v of x) h.update(v); return h.digest('hex'); };
const etat = nom => { try { return JSON.parse(fs.readFileSync(new URL(`../../tools/lieux/${nom}/simple.json`, import.meta.url), 'utf8')); } catch { return null; } };
const entre = (v, a, b) => v > Math.min(a, b) - 0.02 && v < Math.max(a, b) + 0.02;
/** Le triangle (s, d, z par sommet) est-il dans cette photo ? Baie : [s0, s1, z0, z1, plan] ; joue : [s, côté qu'elle regarde, avant, plan, z0, z1]. */
const dans = (b, q) => q.every(r => b.length === 6 ? Math.abs(r[0] - b[0]) < 0.03 && entre(r[1], b[2], b[3]) && entre(r[2], b[4], b[5]) : Math.abs(r[1] - b[4]) < 0.02 && entre(r[0], b[0], b[1]) && entre(r[2], b[2], b[3]));
const texte = z => fs.readFileSync(new URL(nomPaquet(z), racine), 'utf8');

describe('T758 : la devanture simple suit la HD', () => {
  it('chaque lieu à devanture HD a ses photos, sans exception', () => {
    expect(lieux.filter(z => !etat(z.nom)).map(z => z.nom).sort()).toEqual([]);
  });

  // Le 29 déc., `amsterdam` cédait `facade`, que `clichy` prend dans son paquet : l'atlas des deux rues ne concordait plus (t664).
  it('aucun lieu ne cède une feuille qu\'un autre prend dans son paquet, et l\'outil la refuse', () => {
    const fiche = nom => JSON.parse(fs.readFileSync(new URL(`${nom}/fiche.json`, fiches), 'utf8')), fiches = new URL('../../tools/lieux/', import.meta.url);
    const cede = Object.fromEntries(lieux.map(z => [z.nom, [fiche(z.nom).paquet.pres_coupe.cede ?? []].flat()]));
    const q = spawnSync('python3', ['-c', 'import json, sys; sys.path.insert(0, sys.argv[1]); import fiches as F\n'
      + 'c = json.loads(sys.argv[2]); print(json.dumps([{n: F.prises(n, c[n]) for n in c}, F.prises("amsterdam", ["facade", "boutiques"]), F.prises("havre", ["facade"])]))',
    fileURLToPath(new URL('commun', fiches)), JSON.stringify(cede)], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
    expect(q.status, q.stderr).toBe(0); const [prises, amsterdam, havre] = JSON.parse(q.stdout);
    expect(prises).toEqual(Object.fromEntries(lieux.map(z => [z.nom, []])));
    expect(amsterdam.sort()).toEqual([['facade', 'clichy', 'facades'], ['facade', 'havre', 'atlas_ici']]); // la règle voit bien les deux cas, et eux seuls
    expect(havre.sort()).toEqual([['facade', 'amsterdam', 'atlas_ici'], ['facade', 'haussmann', 'facades']]);
  });

  for (const z of lieux) describe(z.nom, () => {
    const e = etat(z.nom);

    it('les photos viennent des paquets HD livrés (sinon : `python3 tools/lieux/lieu.py <nom> --pres`)', () => {
      expect(Object.keys(e.hd).sort()).toEqual(z.pres.map(p => p.cle).sort());
      for (const p of z.pres) {
        const attendus = [nomPaquet(paquetPres(z.nom, p)), ...p.metier ? [nomPaquet(paquetMetier(p.metier))] : []];
        expect(e.hd[p.cle], p.cle).toEqual(Object.fromEntries(attendus.map(f => [f, sha(fs.readFileSync(new URL(f, racine)))])));
      }
    });

    it('le paquet du lieu porte ces photos-là, sur toute la glace et sur ses joues, et plus une carte derrière', async () => {
      const t = texte(z), brut = await decompresser(deBase64(t)), paq = lirePaquet(brut, z, t.length);
      expect(Buffer.from(brut.buffer ?? brut).includes(`"simple":"${e.marque}"`) || Buffer.from(brut.buffer ?? brut).includes(`"simple": "${e.marque}"`)).toBe(true);
      const feuilles = new Set(paq.mats.filter(m => m.tex?.map === 'boutiques').map(m => m.nom));
      for (const p of z.pres) {
        const siens = [...e.baies.filter(b => b.cle === p.cle).map(b => b.baie), ...e.joues.filter(j => j.cle === p.cle).map(j => j.joue)]; expect(siens.length, p.cle).toBeGreaterThan(0); const aire = siens.map(() => 0); let intrus = 0;
        for (const m of paq.mailles) {
          if (!feuilles.has(m.mat)) continue; let o = m.idx.length - 3 * (m.coupes ?? []).reduce((n, c) => n + c[1], 0);
          for (const [cle, n] of m.coupes ?? []) {
            if (cle === `pres/${p.cle}`) for (let i = o; i < o + 3 * n; i += 3) {
              const P = m.att.position.a, q = [0, 1, 2].map(k => { const v = 3 * m.idx[i + k], x = P[v] - p.x, y = -P[v + 2] - p.y; return [y * p.nx - x * p.ny + p.demi, x * p.nx + y * p.ny, P[v + 1]]; });
              const j = siens.findIndex(b => dans(b, q)), l = j >= 0 && siens[j].length === 6 ? 1 : 0; // une joue se mesure en profondeur, une baie en largeur
              if (j >= 0) aire[j] += Math.abs((q[1][l] - q[0][l]) * (q[2][2] - q[0][2]) - (q[2][l] - q[0][l]) * (q[1][2] - q[0][2])) / 2; else if (q.every(r => r[1] < -0.1)) intrus++;
            }
            o += 3 * n;
          }
        }
        siens.forEach((b, j) => expect(aire[j] / (b.length === 6 ? (b[2] - b[3]) * (b[5] - b[4]) : (b[1] - b[0]) * (b[3] - b[2])), `${p.cle} ${b.length === 6 ? 'joue' : 'baie'} ${j}`).toBeCloseTo(1, 1)); expect(intrus, p.cle).toBe(0);
      }
      const a = AVANT[z.nom]; if (a) { expect(t.length).toBeLessThanOrEqual(a.octets); expect(paq.mailles.reduce((n, m) => n + m.tri, 0)).toBeLessThanOrEqual(a.triangles); }
    });
  });
});
