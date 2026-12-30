// T1048 : le registre des garnitures automatiques, un fichier `garnir_<métier>.py` par métier (docs/lieux/devantures-hd.md, « Ajouter une garniture »).
import { describe, expect, it } from 'vitest';
import { execFileSync, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const python = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0, DEPOT = fileURLToPath(new URL('../..', import.meta.url));
const lancer = code => JSON.parse(execFileSync('python3', ['-c', `import sys, json, os, tempfile; sys.path[:0] = ['tools/lieux/commun', 'tools/map']\nimport garnitures as G\n${code}`], { cwd: DEPOT, encoding: 'utf8' }).trim().split('\n').pop());

describe.skipIf(!python)('T1048 : le registre des garnitures', () => {
  it('range une boutique par son commerce, ou par sa clé quand un métier la réclame ; le reste dit pourquoi', () => {
    const r = lancer(`
v = lambda b, c: {'boutique': b, 'commerce': c}
with tempfile.TemporaryDirectory() as d:
    w = lambda n, t: open(os.path.join(d, 'garnir_%s.py' % n), 'w').write(t + '\\ndef garnir(P): pass\\n')
    w('beaute', "COMMERCES = {'beaute': 'parfum'}\\nSAUF = {'ongles': 'onglerie', 'mains': 'onglerie'}"); w('pharmacie', "COMMERCES = {}\\nBOUTIQUES = {'croix': 'verte', 'ongles': 'mains'}"); R = G.lire(d)
    r = {'range': [G.ranger(v(*q), R) for q in (('x', 'beaute'), ('croix', 'beaute'), ('ongles', 'beaute'), ('mains', 'beaute'), ('x', 'timbres'))], 'fautes': []}
    for t in ("COMMERCES = {'beaute': 1}", "COMMERCES = {}\\nBOUTIQUES = {'croix': 1}", "PRESQUE = 1"):
        w('zinc', t)
        try: G.lire(d); r['fautes'].append('accepté')
        except SystemExit as e: r['fautes'].append(str(e))
print(json.dumps(r))`);
    expect(r.range).toEqual([['beaute', 'parfum', null], ['pharmacie', 'verte', null], ['pharmacie', 'mains', null], [null, null, 'aucune garniture pour « onglerie »'], [null, null, 'aucune garniture pour « timbres »']]);
    expect(r.fautes[0]).toMatch(/« beaute » est réclamé deux fois : garnir_beaute\.py et garnir_zinc\.py/); expect(r.fautes[1]).toMatch(/« croix » est réclamé deux fois : garnir_pharmacie\.py et garnir_zinc\.py/); expect(r.fautes[2]).toMatch(/garnir_zinc\.py : il lui faut COMMERCES/);
  });
  it('les garnitures du dépôt se lisent, sans place réclamée deux fois', () => {
    const r = lancer(`print(json.dumps({n: [m.COMMERCES, getattr(m, 'BOUTIQUES', {})] for n, m in G.lire().items()}))`);
    expect(Object.keys(r)).toEqual(expect.arrayContaining(['vetements', 'beaute', 'hotel'])); expect(r.vetements[0].mode).toBe('femme');
  });
  it('cafés et restaurants : la sonde ne trouve rien, le compte tient, les genres et les voisins se distinguent', () => {
    const r = lancer(`
import math, collections, pres_auto as PA, pres_paquets as PP, annexe as AN, fiches
V = PA.releve('tronchet'); vrai = PA.Plan; sortie = {}
def tri(n): d, _ = AN.lire(os.path.join(fiches.SORTIE, fiches.nom_metier(n, fiches.metiers()[n]['version']))); return {m['nom']: m['idx'][1] // 3 for m in d['mailles']}
class Muet:
    def eteindre(s, l, m=()): return l
def poser(cle, metier, genre, k):
    v = V[cle]; p = PA.entree(cle, metier, v, k); a, b = PP.coins(p); plans = []
    PA.Plan = lambda *q: plans.append(vrai(*q)) or plans[-1]
    A = PA.recette(p, v, a, b, T[metier], genre, Muet()); return {'essais': len(plans) // 2, 'tri': sum(len(f[0]) - 2 for f in A.F), 'L': A.L, 'poses': dict(collections.Counter(q[0] for q in A.poses))}
T = {n: tri(n) for n in ('cafe', 'restaurant')}
print(json.dumps({'range': {**{c: G.ranger(V[c])[:2] for c in ('temple', 'bout-marmite')}, 'cantine': G.ranger({'boutique': 'rizroule', 'commerce': 'cafe'})[0]}, 'cafe': [poser('temple', 'cafe', 'cafe', k) for k in range(2)], 'genres': {g: poser('bout-marmite', 'restaurant', g, 0) for g in ('bistrot', 'brasserie', 'soignee')}}))`);
    expect(r.range).toMatchObject({ temple: ['cafe', 'cafe'], 'bout-marmite': ['restaurant', 'brasserie'] }); expect(r.range.cantine).not.toBe('cafe');      // une cantine asiatique n'est pas un café
    for (const q of [...r.cafe, ...Object.values(r.genres)]) { expect(q.tri).toBeLessThanOrEqual(5900); expect(q.essais).toBe(1); }
    expect(Object.keys(r.cafe[0].poses).sort()).not.toEqual(Object.keys(r.cafe[1].poses).sort());
    const { bistrot, brasserie, soignee } = r.genres;
    expect(bistrot.poses['table-vichy']).toBeGreaterThan(0); expect(brasserie.poses.tireuse).toBe(1); expect(brasserie.poses['table-vichy']).toBeUndefined();
    expect(soignee.poses['table-nappe']).toBeGreaterThan(2); expect(soignee.poses.bougie).toBeGreaterThan(2); expect(soignee.poses.suspension).toBeUndefined();
  }, 60000);
  it('`doser` sert chaque place au plus simple avant d\'en garnir une', () => {
    const r = lancer(`
P = G.Plan.__new__(G.Plan); P.tri = {'table': 10, 'vase': 10}; P.mis = []; P.reste = 45
t, v = (lambda s: ('table', s, 0, 0, 0)), (lambda s: ('vase', s, 0, 1, 0)); P.doser([[[t(k), v(k)], [t(k)]] for k in range(3)]); print(json.dumps([[q[0], q[1]] for q in P.mis]))`);
    expect(r.filter(q => q[0] === 'table').map(q => q[1])).toEqual([0, 1, 2]); expect(r.filter(q => q[0] === 'vase')).toHaveLength(1);
  });
  it('une pièce accrochée ne quitte pas son mur pour éteindre un éclat', () => {
    const r = lancer(`
import pres_auto as PA
E = PA.Eclats.__new__(PA.Eclats); E.piece = lambda n, s, d, z, a: 9 if abs(s) < 0.1 and abs(d) < 0.1 else 0
print(json.dumps([E.eteindre([('cadre', 0, 0, 1, a)], ('cadre',))[0][1:3] for a in (90, 0)] + [E.eteindre([('pied', 0, 0, 1, 90)], ('cadre',))[0][1:3]]))`);
    expect(r[0][0]).toBeCloseTo(0); expect(r[0][1]).toBeLessThan(0); expect(r[1][1]).toBeCloseTo(0); expect(r[1][0]).not.toBe(0); expect(r[2]).not.toEqual([0, 0]);
  });
});
