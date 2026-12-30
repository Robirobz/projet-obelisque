// T995 (docs/lieux/devantures-hd.md, « Pose automatique ») : l'intérieur du métier posé tout seul derrière une devanture simple. Les faites à la main et les intérieurs à part
// ne bougent jamais, le lieu garde sa feuille et ses photos, et le paquet reste léger.
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { nomPaquet, paquetMetier, paquetPres, ZONES } from '@shared/zones';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';
import { aLaMain, autos, fichePres } from './pres-auto.mjs';

const texte = f => fs.readFileSync(new URL(`../public/zones/${nomPaquet(f)}`, import.meta.url), 'utf8');
const lire = async f => { const t = texte(f); return lirePaquet(await decompresser(deBase64(t)), f, t.length); };
const VERS = [-0.793, 0.507, 0.336], versSoleil = p => p.nx * VERS[0] - p.ny * VERS[2] > 0;
const LIEUX = ZONES.filter(z => autos(z.nom).size), CAS = LIEUX.flatMap(z => fichePres(z.nom).filter(p => p.auto).map(p => [`${z.nom} ${p.cle}`, z, p]));
const vers = (p, x, y) => [(y - p.y) * p.nx - (x - p.x) * p.ny, (x - p.x) * p.nx + (y - p.y) * p.ny];

describe('T995 : pose automatique des intérieurs', () => {
  it('au moins trois boutiques posées toutes seules, de deux métiers', () => { expect(CAS.length).toBeGreaterThanOrEqual(3); expect(new Set(CAS.map(c => c[2].metier)).size).toBeGreaterThanOrEqual(2); });
  it('aucune ne prend la place d\'une devanture faite à la main, ni ne se dit à part', () => {
    for (const [nom, z, p] of CAS) {
      expect(p.aPart, nom).toBeUndefined();
      for (const q of aLaMain(z)) { const [s, d] = vers(p, q.x, q.y); if (q.nx * p.nx + q.ny * p.ny > 0.9 && Math.abs(d) < 1.5) expect(Math.abs(s), `${nom} et ${q.cle}`).toBeGreaterThan(p.demi + q.demi - 0.3); }
    }
  });
  it.each(CAS)('%s : une pièce, un châssis, aucune texture ; le trottoir au soleil est retourné', async (_n, z, p) => {
    const q = await lire(paquetPres(z.nom, p)), m = await lire(paquetMetier(p.metier)); expect(q.tex).toHaveLength(0); expect(q.mats).toHaveLength(0); expect(q.mailles).toHaveLength(2);
    const tri = q.mailles.reduce((n, a) => n + a.idx.length / 3, 0) + q.pieces.reduce((n, [nom]) => n + m.mailles.find(a => a.nom === nom).idx.length / 3, 0);
    expect(tri).toBeLessThanOrEqual(6000); expect(tri).toBeGreaterThan(330 * 2 * p.demi); expect(texte(paquetPres(z.nom, p)).length).toBeLessThan(40000); expect(q.pieces.length).toBeGreaterThan(4);
    const au = versSoleil(p); expect(q.pieces.every(e => (e[5] ?? 1) === (au ? -1 : 1))).toBe(true);
    const n = q.mailles.find(a => a.mat !== 'vcFlat').att.normal.a; let faces = 0; for (let i = 0; i < n.length; i += 3) if (n[i] * VERS[0] + n[i + 1] * VERS[1] + n[i + 2] * VERS[2] > 0) faces++;
    expect(faces / (n.length / 3)).toBeLessThan(0.5);
  });
  it('le lieu cède la carte peinte et le châssis, garde l\'enseigne et la glace ; aucune photo n\'est prise ni posée pour elles', async () => {
    for (const z of LIEUX) {
      const paq = await lire(z), etat = JSON.parse(fs.readFileSync(new URL(`../../tools/lieux/${z.nom}/simple.json`, import.meta.url), 'utf8'));
      for (const p of fichePres(z.nom).filter(a => a.auto)) {
        expect(etat.hd[p.cle], p.cle).toBeUndefined(); expect([...etat.baies, ...etat.joues].some(b => b.cle === p.cle), p.cle).toBe(false); let cedes = 0, glace = 0;
        for (const m of paq.mailles) {
          let o = m.idx.length - 3 * (m.coupes ?? []).reduce((n, c) => n + c[1], 0); const place = i => [0, 1, 2].map(k => { const v = 3 * m.idx[i + k], P = m.att.position.a; return [...vers(p, P[v], -P[v + 2]), P[v + 1]]; });
          if (/verre/.test(m.nom)) for (let i = 0; i < o; i += 3) if (place(i).every(([s, d, h]) => Math.abs(s) < p.demi && Math.abs(d) < 0.05 && h < p.haut + 0.05)) glace++;
          for (const [cle, n] of m.coupes ?? []) { if (cle === `pres/${p.cle}`) for (let i = o; i < o + 3 * n; i += 3) if (!/-sol$/.test(m.nom)) { cedes++; for (const [, , h] of place(i)) expect(h, p.cle).toBeLessThan(p.haut + 0.01); } o += 3 * n; }
        }
        expect(cedes, p.cle).toBeGreaterThan(20); expect(glace, p.cle).toBeGreaterThanOrEqual(2);
      }
    }
  });
  it('deux boutiques posées du même métier ne portent pas la même garniture', async () => {
    const vues = new Map(); for (const [nom, z, p] of CAS) { const q = await lire(paquetPres(z.nom, p)), g = `${p.metier} ${q.pieces.map(e => e[0]).sort()}`; expect(vues.get(g), nom).toBeUndefined(); vues.set(g, nom); }
  });
  const python = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0, DEPOT = fileURLToPath(new URL('../..', import.meta.url));
  it.skipIf(!python)('l\'outil refuse une boutique faite à la main, à part ou sans métier prêt, et n\'écrit rien', () => {
    const f = new URL('../../tools/lieux/tronchet/fiche.json', import.meta.url), avant = fs.readFileSync(f, 'utf8');
    const s = execFileSync('python3', ['-c', `
import sys, json; sys.path[:0] = ['tools/lieux/commun', 'tools/map']
import pres_auto as PA, fiches
PA.intrus = lambda *a: {}                      # la recherche des murs voisins lit tous les lieux : trop long ici
ecrits = []; fiches.ecrire = lambda f, t: ecrits.append(t)
def essai(cles):
    try: PA.poser('tronchet', cles); return 'pose'
    except SystemExit as e: return str(e)
r = {c: essai([c]) for c in ('temple', 'colonnade', 'filacier', 'bout-ferme2', 'nulle-part')}; r['ecrits'] = len(ecrits)
vrai = [p for p in fiches.fiches()['tronchet']['paquet']['pres'] if not p.get('auto')]
v = PA.releve('tronchet'); r['mains'] = sum(1 for c in v if PA.prise(v[c], vrai)); r['vraies'] = len(vrai)
PA.poser('tronchet'); apres = json.loads(ecrits[-1])['paquet']['pres']; r['gardees'] = [p for p in apres if not p.get('auto')] == vrai
r['ajoutees'] = [c for c in (p['cle'] for p in apres if p.get('auto')) if PA.prise(v[c], vrai)]
r['part'] = 'ok'
q = json.loads(ecrits[-1]); a = next(p for p in q['paquet']['pres'] if p.get('auto')); a['aPart'] = {'demande': 'essai', 'date': '2026-12-30'}
try: fiches.verifier_pres({'tronchet': q}); r['part'] = 'accepté'
except SystemExit: pass
print('\\n' + json.dumps(r))`], { cwd: DEPOT, encoding: 'utf8' }), r = JSON.parse(s.trim().split('\n').pop());
    expect(r.temple).toMatch(/faite à la main \(village\)/); expect(r.colonnade).toMatch(/faite à la main/); expect(r.filacier).toMatch(/aucun métier prêt/); expect(r['bout-ferme2']).toMatch(/rue voisine/); expect(r['nulle-part']).toMatch(/inconnue/);
    expect(r).toMatchObject({ ecrits: 0, gardees: true, ajoutees: [], part: 'ok' }); expect(r.mains).toBe(r.vraies); expect(fs.readFileSync(f, 'utf8')).toBe(avant);
  }, 60000);
});
