// T824 : le 13, place du Pont-Neuf (Taverne Henry IV, Raphaël Bedos). On teste le fichier du numéro, pas le paquet livré : il n'est refait qu'à l'assemblage.
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';

const ici = c => fileURLToPath(new URL(c, import.meta.url));
const python = code => spawnSync('python3', ['-c', `import sys, json, re\nsys.path[:0] = [sys.argv[1] + '/lieux/commun', sys.argv[1] + '/lieux', sys.argv[1] + '/map']\nimport numeros.pontneuf_013 as N\n${code}`, ici('../../tools')], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const lu = code => { const r = python(code); expect(r.stderr).toBe(''); return JSON.parse(r.stdout); };

describe.skipIf(spawnSync('python3', ['-c', 'import numpy, PIL'], { encoding: 'utf8' }).status !== 0)('T824 : 13, place du Pont-Neuf', () => {
  it('se branche sur une clef qui existe, avec sa vue lointaine', () => {
    const r = lu('print(json.dumps([N.LIEU, list(N.FACADES), list(N.LOIN)]))');
    expect(r).toEqual(['pontneuf', ['dauphine-3'], ['dauphine-3']]);
    expect(fs.readFileSync(ici('../../tools/lieux/pontneuf/fiche.json'), 'utf8')).toMatch(/dauphine-3/);
  });
  it('le côté ouest va du coin sud-ouest au coin nord-ouest du pavillon de la fiche', () => {
    const P = JSON.parse(fs.readFileSync(ici('../../tools/lieux/pontneuf/fiche.json'), 'utf8')), trouve = o => o && typeof o === 'object' ? (Array.isArray(o.masses) ? o.masses : Object.values(o).map(trouve).find(Boolean)) : null;
    const poly = trouve(P)[0].poly, no = lu('print(json.dumps(list(N.NO_SO)))');
    const paires = poly.flatMap(a => poly.map(b => [b[0] - a[0], b[1] - a[1]]));
    expect(paires.some(([x, y]) => Math.abs(x - no[0]) < 0.05 && Math.abs(y - no[1]) < 0.05)).toBe(true);
  });
  it('chaque plaque est préfixée, posée par le dessin, et les enseignes se détachent de leur fond', () => {
    const r = lu(`I = N.images()
src = open(N.__file__).read()
def contraste(a):\n    from PIL import Image\n    im = Image.fromarray(a)
    h = im.convert('L').histogram(); n = sum(h)
    def q(p):
        c = 0
        for i, v in enumerate(h):
            c += v
            if c >= p * n: return i
    return q(0.995) - q(0.005)
print(json.dumps({k: [contraste(v[0] if isinstance(v, tuple) else v), len(re.findall("'%s'" % k, src))] for k, v in I.items()}))`);
    for (const [k, [c, n]] of Object.entries(r)) { expect(k).toMatch(/^pontneuf013-/); expect(n, `${k} déclarée et posée`).toBeGreaterThan(1); }
    for (const k of ['arc', 'porte', 'cafe', 'petite', 'bedos']) expect(r[`pontneuf013-${k}`][0], k).toBeGreaterThan(80);
  });
});
