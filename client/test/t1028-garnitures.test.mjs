// T1028 : le registre des garnitures automatiques, un fichier `garnir_<métier>.py` par métier (docs/lieux/devantures-hd.md, « Ajouter une garniture »).
import { describe, expect, it } from 'vitest';
import { execFileSync, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const python = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0, DEPOT = fileURLToPath(new URL('../..', import.meta.url));
const lancer = code => JSON.parse(execFileSync('python3', ['-c', `import sys, json, os, tempfile; sys.path[:0] = ['tools/lieux/commun', 'tools/map']\nimport garnitures as G\n${code}`], { cwd: DEPOT, encoding: 'utf8' }).trim().split('\n').pop());

describe.skipIf(!python)('T1028 : le registre des garnitures', () => {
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
});
