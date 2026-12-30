// T995, T1048 à T1052 : les garnitures automatiques, un fichier `garnir_<métier>.py` par métier (docs/lieux/devantures-hd.md, « Ajouter une garniture »).
// Un seul fichier pour tous les métiers : un essai qui lance Python tourne à chaque changement, documents compris (selection.mjs). Un métier de plus s'ajoute ici, dans son bloc.
import { beforeAll, describe, expect, it } from 'vitest';
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';

const python = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0, DEPOT = fileURLToPath(new URL('../..', import.meta.url));

// T1048 : le registre des garnitures automatiques, un fichier `garnir_<métier>.py` par métier (docs/lieux/devantures-hd.md, « Ajouter une garniture »).
{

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
    def eteindre(s, l, m=(), i=()): return l
def poser(cle, metier, genre, k):
    v = V[cle]; p = PA.entree(cle, metier, v, k); a, b = PP.coins(p); plans = []
    PA.Plan = lambda *q: plans.append(vrai(*q)) or plans[-1]
    A = PA.recette(p, v, a, b, T[metier], genre, Muet()); return {'essais': int(len(plans) / 2), 'tri': sum(len(f[0]) - 2 for f in A.F), 'L': A.L, 'poses': dict(collections.Counter(q[0] for q in A.poses))}
T = {n: tri(n) for n in ('cafe', 'restaurant')}
print(json.dumps({'range': {**{c: G.ranger(V[c])[:2] for c in ('temple', 'bout-marmite')}, 'cantine': G.ranger({'boutique': 'rizroule', 'commerce': 'cafe'})[0]}, 'cafe': [poser('temple', 'cafe', 'cafe', k) for k in range(2)], 'genres': {g: poser('bout-marmite', 'restaurant', g, 0) for g in ('bistrot', 'brasserie', 'soignee')}}))`);
    expect(r.range).toMatchObject({ temple: ['cafe', 'cafe'], 'bout-marmite': ['restaurant', 'brasserie'] }); expect(r.range.cantine).not.toBe('cafe');      // une cantine asiatique n'est pas un café
    for (const q of [...r.cafe, ...Object.values(r.genres)]) { expect(q.tri).toBeLessThanOrEqual(5900); expect(q.essais).toBe(1); }
    expect(Object.keys(r.cafe[0].poses).sort()).not.toEqual(Object.keys(r.cafe[1].poses).sort());
    const { bistrot, brasserie, soignee } = r.genres;
    expect(bistrot.poses['table-vichy']).toBeGreaterThan(0); expect(brasserie.poses.tireuse).toBe(1); expect(brasserie.poses['table-vichy']).toBeUndefined();
    expect(soignee.poses['table-nappe']).toBeGreaterThan(2); expect(soignee.poses.bougie).toBeGreaterThan(2); expect(soignee.poses.suspension).toBeUndefined();
  }, 180000);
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
  it('une pièce poussée dans sa voisine change de place, et la vitrine passe', () => {
    const r = lancer(`
import pres_auto as PA
E = PA.Eclats.__new__(PA.Eclats); E.piece = lambda n, s, d, z, a: 9 if n == 'epices' and abs(s) < 0.03 and abs(d) < 0.03 else 0
l = [('couvert', 0.3, 0, 1, 0), ('epices', 0, 0, 1, 0)]; un = E.eteindre(l)[1][1:3]; deux = E.eteindre(l, (), {(1, round(un[0], 3), round(un[1], 3))})[1][1:3]
print(json.dumps([[float(x) for x in un], [float(x) for x in deux]]))`);
    expect(r[0]).not.toEqual([0, 0]); expect(r[1]).not.toEqual([0, 0]); expect(r[1]).not.toEqual(r[0]);
  });
  it('le décor de la devanture simple oublié dans une pièce est nommé, pas celui qu\'on ôte', () => {
    const r = lancer(`
import numpy as np, pres_auto as PA
R = {'zinc': (np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([0.0, 1.0]), 4.0, 2.8)}      # la rue est vers +y : la pièce, vers -y
P = lambda d: np.array([[1.0, 1.0, -d], [1.4, 1.0, -d], [1.2, 1.5, -d]]); I = np.array([[0, 1, 2]]); vide = I[:0]
l = [('x-boutiques-soleil', P(-0.3), I, []), ('x-boutiques-ombre', P(-0.3), I, []), ('x-mobilier1', P(0.6), I, []), ('x-mobilier2', P(-0.3), vide, [['pres/zinc', I]]), ('x-murs', P(-0.3), I, [])]
print(json.dumps(PA.oubliees(l, R, {'x-boutiques-ombre'})))`);
    expect(r).toEqual({ 'x-boutiques-soleil': ['zinc'] });
  });
});
}

// T1049 : bijoux, chaussures, opticien posés tout seuls, à blanc, sur quatre façades (étroite, porte au bout, large, sans porte).
{

// `essais` à 1 : la première garniture doit passer la sonde ; en jeu l'outil en essaie six.
const CODE = `import sys, json, importlib, functools; sys.path[:0] = ['tools/lieux/commun', 'tools/map']
import pres_auto as PA, garnitures as G
from devanture_pres import Atelier
G.lire = functools.cache(G.lire); PA.ESSAIS = 1; ECLATS = type('E', (), {'eteindre': lambda s, l, *_: l})()
FACADES = {'etroite': (3.0, [0.2, 1.3], [[1.4, 2.8]]), 'bout': (5.0, [0.2, 1.5], [[1.6, 4.8]]), 'large': (8.0, [3.3, 4.7], [[0.2, 3.2], [4.8, 7.8]]), 'pleine': (4.5, None, [[0.2, 4.3]])}
def facade(nom, commerce):
    L, porte, baies = FACADES[nom]
    return {'boutique': nom, 'commerce': commerce, 'a': [0, 0], 'b': [L, 0], 'zh': 2.78, 'zs': 0.42, 'av': 0.1, 'piles': [0.2, L - 0.2], 'porte': porte, 'baies': baies, 'c': [23, 60, 48], 'cadre': [31, 28, 24], 'pierre': False, 'rang': 'T', 'lumiere': {k: [1, 1, 1] for k in 'ngdhb'}}
r = []
for commerce, k in json.loads(sys.argv[1]):
    m, genre, _ = G.ranger(facade('large', commerce)); M = importlib.import_module('metier_' + m); M.palette = functools.cache(M.palette); tri = {}
    A = Atelier('x', (0, 0), (8.4, 0), {}, {}, M.LAMPES, M.AMBIANCE, metier=M.palette())
    for n in M.PIECES: i = len(A.F); M.poser(A, [(n, 4, -1.5, 1, 0)]); tri[n] = sum(len(f[0]) - 2 for f in A.F[i:])
    for nom in FACADES:
        v = facade(nom, commerce)
        try: A = PA.recette({'cle': nom, 'metier': m, 'variante': k}, v, v['a'], v['b'], tri, genre, ECLATS)
        except G.Refus as e: r.append([commerce, nom, k, str(e)]); continue
        r.append([commerce, nom, k, '', sum(len(f[0]) - 2 for f in A.F), [q[0] for q in A.poses], [q[0] for q in A.poses if q[2] > -0.95]])
print(json.dumps(r))`;
const poser = l => JSON.parse(execFileSync('python3', ['-c', CODE, JSON.stringify(l)], { cwd: DEPOT, encoding: 'utf8', maxBuffer: 1 << 24 }).trim().split('\n').pop())
  .map(([commerce, facade, k, refus, tri, pieces, vitrine]) => ({ commerce, facade, k, refus, tri, pieces, vitrine }));
const garnies = l => { const r = poser(l); expect(r.filter(x => x.refus)).toEqual([]); for (const x of r) expect(x.tri, `${x.commerce} ${x.facade}`).toBeLessThanOrEqual(6000); return r; };
const voisines = (r, a, b) => { for (const f of ['bout', 'large', 'pleine']) { const de = k => r.find(x => x.facade === f && x.k === k).vitrine.join(' '); expect(de(a), `vitrines ${f}`).not.toBe(de(b)); } };
const dans = (x, motif) => x.pieces.filter(n => motif.test(n)).length;

describe.skipIf(!python)('T1049 : trois garnitures automatiques', () => {
  it('bijoux : un bijoutier montre des parures, un horloger des montres et aucun buste', { timeout: 120000 }, () => {
    const r = garnies([['bijoux', 0], ['bijoux', 1], ['horlogerie', 0]]); voisines(r, 0, 1);
    for (const x of r) { if (x.commerce === 'bijoux') expect(dans(x, /^buste|^plateau-(bagues|joncs|pendentifs)|^ecrin|^boucles/), x.facade).toBeGreaterThan(2); else { expect(dans(x, /^montre|^plateau-montres/), x.facade).toBeGreaterThan(2); expect(dans(x, /^buste/)).toBe(0); } }
  });
  it('chaussures : chacun son rayon, ville, baskets ou bottines', { timeout: 120000 }, () => {
    const r = garnies([['chaussures', 0], ['chaussures', 1], ['baskets', 0], ['bottines', 1]]); voisines(r.filter(x => x.commerce === 'chaussures'), 0, 1);
    for (const x of r) { if (x.commerce === 'baskets') { expect(dans(x, /^(basket|course|montante|toile)/), x.facade).toBeGreaterThan(2); expect(dans(x, /^escarpin/)).toBe(0); } if (x.commerce === 'bottines') expect(dans(x, /bottine|chelsea|botte/), x.facade).toBeGreaterThan(1); }
  });
  it('opticien : des lunettes sur chaque façade', { timeout: 120000 }, () => {
    const r = garnies([['optique', 0], ['optique', 1]]); voisines(r, 0, 1);
    for (const x of r) expect(dans(x, /^(vue|sol)-/), x.facade).toBeGreaterThan(2);
  });
});
}

// T1050 : épiceries, chocolatiers, boulangeries et pharmacies posés tout seuls (`tools/lieux/commun/garnir_*.py`), sur des façades étroites, larges, sans porte.
// L'outil lui-même juge : `recette` refuse une garniture qui traverse, flotte ou barre la porte.
{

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
  beforeAll(() => { r = JSON.parse(execFileSync('python3', ['-c', code], { cwd: DEPOT, encoding: 'utf8' }).trim().split('\n').pop()); NOMS.push(...Object.keys(r)); }, 240000);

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
  it('un seul tableau noir au mur de la boulangerie jusqu\'à 9,8 m, et `franc` écarte les départs où la salle tournait sans fin', () => {
    const q = JSON.parse(execFileSync('python3', ['-c', `
import sys, json; sys.path[:0] = ['tools/lieux/commun', 'tools/map']
import garnir_boulangerie as B, garnir_epicerie as E
def tourne(d, a, b, pas):
    s = a
    for _ in range(40):
        if s >= b - 1e-6: return False
        s += min(pas - (d + s - a) % pas, b - s)
    return True
cas = [(d / 100, a / 100, a / 100 + 5.3, pas) for pas in (4.7 - 2.4, 2.4, 8.28) for d in (0, 55, 120) for a in range(6, 500)]
print(json.dumps({'tableaux': [len(B.mur(L / 10, m * L / 100)[1]) for L in range(25, 99) for m in range(1, 10)], 'avant': sum(tourne(*c) for c in cas), 'apres': sum(tourne(m.franc(*c), *c[1:]) for c in cas for m in (B, E))}))`], { cwd: DEPOT, encoding: 'utf8' }).trim());
    expect([...new Set(q.tableaux)]).toEqual([1]); expect(q.avant).toBeGreaterThan(0); expect(q.apres).toBe(0);
  });
});
}

// T1051 : l'agence et le comptoir rapide, posés tout seuls (docs/lieux/devantures-hd.md, « L'agence », « Le comptoir rapide »).
{

const lancer = (code, timeout = 60000) => JSON.parse(execFileSync('python3', ['-c', `import sys, json, math; sys.path[:0] = ['tools/lieux/commun', 'tools/map']\nimport numpy as np\n${code}`], { cwd: DEPOT, encoding: 'utf8', timeout }).trim().split('\n').pop());

describe.skipIf(!python)('T1051 : agence et comptoir rapide', () => {
  it('range banques, grills et rôtisseries ; écarte ce qui n\'en est pas', () => {
    const r = lancer(`import garnitures as G\nprint(json.dumps([G.ranger({'boutique': b, 'commerce': c}) for b, c in (('x', 'banque'), ('poste', 'banque'), ('x', 'grill'), ('p-grill', 'grill'), ('poule', 'rotisserie'), ('cy-delta', 'grill'), ('peio', 'rotisserie'))]))`);
    expect(r.map(q => q.slice(0, 2))).toEqual([['agence', 'agence'], ['agence', 'guichets'], ['rapide', 'grill'], ['rapide', 'grec'], ['rapide', 'roti'], [null, null], [null, null]]);
  });
  it('le mur peint finit toujours, quel que soit l\'arrondi de la largeur', () => {
    // un pas de 1e-17 m tournait sans fin sur une vraie façade de 8,85 m
    const n = lancer(`
import random
from devanture_pres import Atelier
import metier_rapide as R, metier_agence as G
A = random.Random(1); n = 0
def essai(M, L, **o):
    a = Atelier('x', (0, 0), (L, 0), {}, {}, (), M.AMBIANCE, M.CHAUD, metier=PAL[M.NOM], taille=(512, 32), y0=0, libres=()); M.salle(a, **o); return len(a.F) < 4000
PAL = {M.NOM: M.palette() for M in (R, G)}
for d in (0.0, 0.7, 1.38): L = 8.850040549624568; n += essai(R, L, comptoir=None, depart=d, peint=(L - 0.35 - 4.0 - 1.05, L))      # la façade qui tournait
for k in range(60):
    L = A.uniform(3.4, 12); n += essai(R, L, style=('grec', 'burger', 'roti')[k % 3], comptoir=None, depart=(0.0, 0.7, 1.38)[k % 3 - 1], peint=(A.uniform(0, 1), L)); n += essai(G, L, style=('clair', 'boise')[k % 2], depart=(0.0, 0.7, 1.38)[k % 3])
print(json.dumps(n))`, 100000);
    expect(n).toBe(123);
  }, 120000);
  it('aucune pièce n\'étincelle au soleil : la pose automatique n\'a rien à pousser contre sa voisine', () => {
    const r = lancer(`
import pres_auto as P, fiches
C = next(v for v in vars(P).values() if isinstance(v, type) and hasattr(v, 'eteindre')); vus = []
for m in ('rapide', 'agence'):
    for az in range(0, 360, 45):
        t = np.array([math.cos(math.radians(az)), math.sin(math.radians(az))]); e = C(m, 1, t, np.array([t[1], -t[0]]), 6.0, True)
        vus += [n for n in e.pieces for s in (0.6, 2.0, 3.0, 4.2, 5.4) for d, z in ((-1.6, 1.13), (-2.7, 1.0), (-0.4, 1.1)) if e.piece(n, s, d, z, 0) >= P.ECLAT]
print(json.dumps(sorted(set(vus))))`, 100000);
    expect(r).toEqual([]);
  }, 120000);
});
}

// T1052 : la cantine asiatique et le salon de thé, et leurs garnitures automatiques (docs/lieux/devantures-hd.md).
{

const lancer = code => JSON.parse(execFileSync('python3', ['-c', `import sys, json; sys.path[:0] = ['tools/lieux/commun', 'tools/map']\nimport garnitures as G\n${code}`], { cwd: DEPOT, encoding: 'utf8', timeout: 60000 }).trim().split('\n').pop());

describe.skipIf(!python)('T1052 : cantine asiatique et salon de thé', () => {
  it('chaque commerce va à son métier, et le marchand de thé n\'est pas le salon', () => {
    const r = lancer(`R = G.lire()
print(json.dumps([G.ranger({'boutique': b, 'commerce': c}, R) for b, c in (('x', 'comptoir-japonais'), ('pagode', 'comptoir-japonais'), ('pho', 'comptoir-japonais'), ('braises', 'comptoir-japonais'), ('x', 'salonthe'), ('x', 'the'))]))`);
    expect(r).toEqual([['asiatique', 'japon', null], ['asiatique', 'chine', null], ['asiatique', 'vietnam', null], ['asiatique', 'grillades', null], ['salonthe', 'salon', null], ['salonthe', 'marchand', null]]);
  });
  it('toute marchandise mesurée par une garniture est une pièce de son métier', () => {
    const r = lancer(`import importlib
print(json.dumps({n: [len(P), sorted(k for k in importlib.import_module('garnir_' + n).LARGE if k not in P)] for n in ('asiatique', 'salonthe') for P in [importlib.import_module('metier_' + n).PIECES]}))`);
    expect(r).toEqual({ asiatique: [38, []], salonthe: [34, []] });
  });
});
}

describe.skipIf(!python)('T995 : la pose automatique', () => {
  it('l\'outil refuse une boutique faite à la main, à part ou sans métier prêt, et n\'écrit rien', () => {
    const f = new URL('../../tools/lieux/tronchet/fiche.json', import.meta.url), avant = fs.readFileSync(f, 'utf8');
    const s = execFileSync('python3', ['-c', `
import sys, json; sys.path[:0] = ['tools/lieux/commun', 'tools/map']
import pres_auto as PA, fiches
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
r['croise'] = {c: PA.croisee('mathurins', v[c]) for c in ('marionnette', 'pierrot')}; r['chez'] = [c for c in r['croise'] if PA.croisee('tronchet', v[c])]      # la même boutique d'angle, relevée depuis l'autre rue
PA.retirer('tronchet', 'cafelin'); r['ote'] = [p['cle'] for p in fiches.fiches()['tronchet']['paquet']['pres'] if p not in json.loads(ecrits[-1])['paquet']['pres']]
q = json.loads(ecrits[-1]); a = next(p for p in q['paquet']['pres'] if p.get('auto')); a['aPart'] = {'demande': 'essai', 'date': '2026-12-30'}
try: fiches.verifier_pres({'tronchet': q}); r['part'] = 'accepté'
except SystemExit: pass
print('\\n' + json.dumps(r))`], { cwd: DEPOT, encoding: 'utf8' }), r = JSON.parse(s.trim().split('\n').pop());
    expect(r.temple).toMatch(/faite à la main \(village\)/); expect(r.colonnade).toMatch(/faite à la main/); expect(r.filacier).toMatch(/aucune garniture pour/); expect(r['bout-ferme2']).toMatch(/rue voisine/); expect(r['nulle-part']).toMatch(/inconnue/);
    expect(r).toMatchObject({ ecrits: 0, gardees: true, ajoutees: [], part: 'ok', croise: { marionnette: 'marionnette, tronchet', pierrot: 'pierrot, tronchet' }, chez: [], ote: ['cafelin'] }); expect(r.mains).toBe(r.vraies); expect(fs.readFileSync(f, 'utf8')).toBe(avant);
  }, 180000);
});
