// T1049 : bijoux, chaussures, opticien posés tout seuls, à blanc, sur quatre façades (étroite, porte au bout, large, sans porte).
import { describe, expect, it } from 'vitest';
import { execFileSync, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const python = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0, DEPOT = fileURLToPath(new URL('../..', import.meta.url));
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
