// T1050 : épiceries, chocolatiers, boulangeries et pharmacies posés tout seuls (`tools/lieux/commun/garnir_*.py`), sur des façades étroites, larges, sans porte.
// L'outil lui-même juge : `recette` refuse une garniture qui traverse, flotte ou barre la porte.
import { beforeAll, describe, expect, it } from 'vitest';
import { execFileSync, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const python = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0, DEPOT = fileURLToPath(new URL('../..', import.meta.url));
const code = `
import sys, json, functools, os
sys.path[:0] = ['tools/lieux/commun', 'tools/map']
import annexe as AN, fiches, garnitures as G, importlib, pres_auto as PA
facade = lambda b, c, L, porte, zs: dict(boutique=b, commerce=c, a=[0.0, 0.0], b=[L, 0.0], porte=porte, baies=[q for q in ([[0.2, porte[0] - 0.1], [porte[1] + 0.1, L - 0.2]] if porte else [[0.2, L - 0.2]]) if q[1] - q[0] > 0.3], zs=zs, zh=2.8, av=0.1, piles=[0.2, L - 0.2], c=[90, 90, 90], cadre=[60, 60, 60], pierre=False, rang='E')
FACADES = {'etroite': (3.6, [2.176, 3.4], 0.55), 'large': (10.8, [1.564, 2.864], 0.3), 'sans-porte': (6.5, None, 0.42)}
class Mat:                                                                          # le soleil sur le laiton n'est pas l'affaire de cet essai
    eteindre = staticmethod(lambda l, *_: l)
r = {}
for boutique, commerce in (('x', 'pain'), ('x', 'chocolat'), ('am-pharma', 'beaute'), ('am-pharma2', 'beaute'), ('x', 'bio'), ('pouilles', 'bio'), ('francpanier', 'bio')):
    m, genre, non = G.ranger({'boutique': boutique, 'commerce': commerce}); l = r[boutique + ' ' + commerce] = {'metier': m, 'genre': genre, 'poses': {}}
    if not m or m == 'beaute': continue
    M = importlib.import_module('metier_' + m); M.palette = M.palette if hasattr(M.palette, 'cache_info') else functools.cache(M.palette)
    tri = {q['nom']: q['tri'] for q in AN.lire(os.path.join(fiches.SORTIE, fiches.nom_metier(m, fiches.metiers()[m]['version'])))[0]['mailles']}
    for nom, (L, porte, zs) in FACADES.items():
        for variante in (0, 1):
            v = facade(boutique, commerce, L, porte, zs); p = dict(cle='essai', metier=m, variante=variante)
            try: A = PA.recette(p, v, (0.0, 0.0), (L, 0.0), tri, genre, Mat)
            except SystemExit as e: l['poses'][nom + str(variante)] = str(e); continue
            l['poses'][nom + str(variante)] = [sum(len(f[0]) - 2 for f, d in zip(A.F, A.de) if d[1] is None) + sum(tri[q[0]] for q in A.poses), [q[0] for q in A.poses]]
print(json.dumps(r))`;


describe.skipIf(!python)('T1050 : quatre garnitures', () => {
  let r; const posees = k => Object.entries(r[k].poses), NOMS = [];
  beforeAll(() => { r = JSON.parse(execFileSync('python3', ['-c', code], { cwd: DEPOT, encoding: 'utf8', timeout: 200000 }).trim().split('\n').pop()); NOMS.push(...Object.keys(r)); }, 240000);

  it('chaque boutique va à son métier ; une pharmacie n\'est plus une parfumerie, un beignet n\'est pas un chocolat', () => {
    expect(Object.fromEntries(NOMS.map(k => [k, [r[k].metier, r[k].genre]]))).toEqual({
      'x pain': ['boulangerie', 'pain'], 'x chocolat': ['chocolatier', 'maison'], 'am-pharma beaute': ['pharmacie', 'moderne'], 'am-pharma2 beaute': ['pharmacie', 'ancien'],
      'x bio': ['epicerie', 'primeur'], 'pouilles bio': ['epicerie', 'fine'], 'francpanier bio': ['epicerie', 'superette'] });
  });
  it('passe la sonde et le compte de triangles : étroite, large, sans porte', () => {
    for (const k of NOMS) { expect(posees(k).length, k).toBe(6); for (const [f, p] of posees(k)) { expect(Array.isArray(p), `${k}, ${f} : ${p}`).toBe(true); expect(p[0], `${k}, ${f}`).toBeLessThanOrEqual(6000); expect(p[1].length, `${k}, ${f}`).toBeGreaterThanOrEqual(5); } }
  });
  it('deux voisines du même métier n\'ont pas la même garniture', () => {
    for (const k of NOMS) for (const f of ['etroite', 'large', 'sans-porte']) expect(r[k].poses[f + 1][1], `${k}, ${f}`).not.toEqual(r[k].poses[f + 0][1]);
  });
  it('se lit comme son métier : du pain, des cageots, une vitrine à la coupe, des gondoles, des lampes', () => {
    const a = (k, motif) => posees(k).filter(([f, p]) => !p[1].some(n => motif.test(n))).map(([f]) => f);
    expect(a('x pain', /^(baguettes|gradin-|tarte|corbeille-|croissants)/)).toEqual([]); expect(a('x pain', /^suspension$/)).toEqual([]); expect(a('x bio', /^cageot-/)).toEqual([]); expect(a('pouilles bio', /^(vitrine-coupe|conserves|huiles|confitures)/)).toEqual([]);
    expect(a('x chocolat', /^(bonbons|tablette|macarons|cabosse|bocaux)/)).toEqual([]); expect(a('am-pharma beaute', /^ecran$/)).toEqual([]); expect(a('am-pharma2 beaute', /^(vase|alambic|meuble)$/)).toEqual([]);
    for (const f of ['large', 'sans-porte']) expect(r['francpanier bio'].poses[f + 0][1]).toContain('gondole');
  });
  it('un seul tableau noir au mur de la boulangerie jusqu\'à 9,8 m ; aucun départ de mur ne fait tourner une salle sans fin (B1487, B1490)', () => {
    const q = spawnSync('python3', ['-c', `
import sys, json, contextlib; sys.path[:0] = ['tools/lieux/commun', 'tools/map']
import garnir_boulangerie as B, metier_cafe as C, metier_epicerie as E
class A:                                                                            # un atelier qui ne garde que les longueurs du mur peint
    cle = 'essai'
    def __init__(self, L): self.L, self.n = L, 0
    def dedans(self, *a): return contextlib.nullcontext()
    def face(self, P, *a, **k): self.n += 1
    def __getattr__(self, k): return lambda *a, **k: None
def tourne(d, a, b, pas):                                                           # sans garde, ce mur n'avance plus
    s = a
    for _ in range(40):
        if s >= b - 1e-6: return False
        s += min(pas - (d + s - a) % pas, b - s)
    return True
n = 0
for peints in ((C.MUR, C.MURS, {'zinc': 'chene', 'coffee': 'chene', 'salon': 'chene'}), (E.MUR, E.MURS, {'primeur': 'chene', 'fine': 'noyer', 'frais': 'chene'})):
    for nom, (m0, m1) in peints[1].items():
        for d, a in [(d, a / 100) for d in (0.0, 0.55, 1.2) for a in range(6, 500) if tourne(d, a / 100, a / 100 + 5.3, m1 - m0)][:20]: C.salle(A(a + 5.36), murs=((a, a + 5.3, nom, d),), peints=peints); n += 1
print(json.dumps({'tableaux': [len(B.mur(L / 10, m * L / 100)[1]) for L in range(25, 99) for m in range(1, 10)], 'cas': n}))`], { cwd: DEPOT, encoding: 'utf8', timeout: 60000 });
    expect(q.status, q.stderr || 'boucle sans fin').toBe(0); const r = JSON.parse(q.stdout.trim().split('\n').pop()); expect([...new Set(r.tableaux)]).toEqual([1]); expect(r.cas).toBeGreaterThan(20);
  }, 70000);
});
