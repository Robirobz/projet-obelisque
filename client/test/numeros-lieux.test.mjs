// Les numéros de rue dessinés (`tools/lieux/commun/numeros/`) : un `describe` par numéro. Sauté sans python3, numpy ou Pillow.
// T826, 8 rue du Cloître-Notre-Dame : noms dans la largeur, non étirés et nets ; joues du store écrites des deux bouts, à l'endroit.
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const outils = path.resolve(import.meta.dirname, '../../tools/lieux');
const present = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.cloitre_008 as N
images, r = N.images(), {}
N.aplat = MagicMock()
for cle, l in (('rosace', 6.6), ('jongleur', 5.4)):
    F = MagicMock(); F.t, F.n = (1.0, 0.0), (0.0, -1.0); F.q = lambda s, d, z: (s, d, z); F.R.uv.side_effect = lambda nom, *_: (0, 1, 0, 1)
    N.FACADES[cle](F, 0.0, l, 3.6)
    murs = [(*c.args[:4], c.args[5], images[c.args[5]][0].shape[1::-1]) for c in F.mur.call_args_list]
    libres = [dict(nom=n.args[0], p=v.args[1], vers=v.args[2], uv=v.kwargs['uv']) for n, v in zip(F.R.uv.call_args_list, F.E._verser.call_args_list)]
    r[cle] = dict(l=l, murs=murs, joues=[q for q in libres if 'joue' in q['nom']], loin=len(N.LOIN[cle]))
print(json.dumps(r))`;
const lancer = () => {
  const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  expect(r.stderr).toBe('');
  return JSON.parse(r.stdout);
};

describe.skipIf(!present)('les deux devantures du 8, rue du Cloître-Notre-Dame (T826)', () => {
  it('chaque nom est dans la largeur de sa boutique, sans étirement, à 80 texels par mètre au moins', () => {
    const r = lancer();
    expect(Object.keys(r)).toEqual(['rosace', 'jongleur']);
    for (const { l, murs } of Object.values(r)) {
      const noms = murs.filter(m => /rosace$|lambr/.test(m[4]));
      expect(noms.length).toBe(r.rosace.l === l ? 2 : 1);
      for (const [a, b, z0, z1, , [w, h]] of noms) {
        expect(a).toBeGreaterThanOrEqual(0); expect(b).toBeLessThanOrEqual(l); expect(z0).toBeGreaterThan(2);
        expect(w / (b - a)).toBeGreaterThan(80); expect((w / (b - a)) / (h / (z1 - z0))).toBeCloseTo(1, 1);
      }
    }
  });
  it('les deux joues du store se lisent de leur côté : le texte va de gauche à droite pour qui les regarde', () => {
    for (const { l, joues } of Object.values(lancer())) {
      expect(joues.length).toBe(2);
      for (const { p, vers, uv } of joues) {
        const bout = Math.sign(vers[0]);
        expect(p[0][0] < l / 2 ? -1 : 1).toBe(bout);
        // la droite de qui regarde ce bout : le large (d croissant) à l'ouest, le mur à l'est
        expect(Math.sign((p[1][1] - p[0][1]) * -bout)).toBe(1);
        expect(uv[1][0]).toBeGreaterThan(uv[0][0]);
      }
    }
  });
});

// T824, 15 place Dauphine (Restaurant Paul) : les mots dans la largeur, à l’endroit, non étirés et nets.
describe.skipIf(!present)('la devanture du 15, place Dauphine (T824)', () => {
  const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.dauphine_015 as N
tailles = {n: v[0].shape[1::-1] for n, v in N.images().items()}
F = MagicMock(); F.R.uv.return_value = (0, 1, 0, 1); F.t = (1, 0); F.jour = (0, 1, 0)
N.FACADES['dauphine-30'](F, 10.0, 13.1, 3.2)
print(json.dumps(dict(murs=[(*c.args[:4], c.args[5], tailles[c.args[5]]) for c in F.mur.call_args_list], loin=len(N.LOIN['dauphine-30']))))`;

  it('ses mots sont sur des plaques à l’endroit, non étirées, à 60 texels par mètre au moins et dans la largeur', () => {
    const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
    expect(r.stderr).toBe('');
    const { murs, loin } = JSON.parse(r.stdout);
    expect(loin).toBeGreaterThan(0);
    const noms = murs.filter((m) => /bandeau|lambrequin/.test(m[4]));
    expect(noms.length).toBe(2);
    for (const [a, b, z0, z1, , [l, h]] of noms) {
      // le lambrequin déborde de 4 cm de chaque côté, comme le store
      expect(a).toBeGreaterThanOrEqual(9.95); expect(b).toBeLessThanOrEqual(13.15); expect(b).toBeGreaterThan(a); expect(z1).toBeGreaterThan(z0);
      expect(l / (b - a)).toBeGreaterThan(100); expect((l / (b - a)) / (h / (z1 - z0))).toBeCloseTo(1, 0);
    }
  });
});

// T824, 13 place du Pont-Neuf (Taverne Henry IV, Raphaël Bedos). On teste le fichier du numéro, pas le paquet livré.
describe.skipIf(!present)('les devantures du 13, place du Pont-Neuf (T824)', () => {
  const ici = c => path.resolve(import.meta.dirname, c);
  const python = code => spawnSync('python3', ['-c', `import sys, json, re\nsys.path[:0] = [sys.argv[1] + '/lieux/commun', sys.argv[1] + '/lieux', sys.argv[1] + '/map']\nimport numeros.pontneuf_013 as N\n${code}`, ici('../../tools')], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  const lu = code => { const r = python(code); expect(r.stderr).toBe(''); return JSON.parse(r.stdout); };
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
    for (const k of ['arc', 'porte', 'cafe', 'petite']) expect(r[`pontneuf013-${k}`][0], k).toBeGreaterThan(80);
    // lettres gris pâle sur la toile claire, comme sur la photo : le seuil est plus bas, le nom reste peint
    expect(r['pontneuf013-bedos'][0], 'bedos').toBeGreaterThan(40);
  });
});

// T824, 19 place Dauphine (Le Caveau du Palais) : le nom de chaque store à l’endroit, sans étirement, à 80 texels par mètre au moins ; 40 triangles au plus.
describe.skipIf(!present)('les deux devantures du 19, place Dauphine (T824)', () => {
  const code = `
import json, sys
sys.path[:0] = [sys.argv[1] + '/commun', sys.argv[1] + '/../map']
from unittest.mock import MagicMock
import numeros.dauphine_019 as N
images, r = N.images(), {}
for cle, store in (('dauphine-27', 'dauphine019-store2'), ('dauphine-28', 'dauphine019-store1')):
    F = MagicMock(); F.R.uv.return_value = (0, 1, 0, 1); F.jour = (0, 1); F.q.side_effect = lambda s, d, z: (s, d, z)
    N.FACADES[cle](F, 10.0, 13.2, 3.45)
    m = [c for c in F.mur.call_args_list if c.args[5] == store]
    a, b, z0, z1 = m[0].args[:4]
    h, l = images[store][0].shape[:2]
    lunes = [(c.args[1], c.kwargs['uv']) for c in F.E._verser.call_args_list]
    r[cle] = dict(n=len(m), s=(a, b), z=(z0, z1), px=(l / (b - a), h / (z1 - z0)), uv=m[0].args[6:], lunes=lunes,
                  tri=2 * (F.mur.call_count + F.plat.call_count + F.joue.call_count + F.E._verser.call_count), loin=cle in N.LOIN)
print(json.dumps(r))`;
  const lancer = () => {
    const r = spawnSync('python3', ['-c', code, outils], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
    expect(r.stderr).toBe('');
    return JSON.parse(r.stdout);
  };

  it('chaque store porte son nom à l’endroit, sans étirement, à 80 texels par mètre au moins', () => {
    for (const { n, s, z, px, uv, loin } of Object.values(lancer())) {
      expect(loin).toBe(true);
      expect(n).toBe(1);
      expect(uv).toEqual([]);                                   // la plaque entière, non retournée
      expect(s[1]).toBeGreaterThan(s[0]); expect(z[1]).toBeGreaterThan(z[0]);
      expect(px[0]).toBeGreaterThan(80); expect(px[0] / px[1]).toBeCloseTo(1, 1);
    }
  });
  it('les arcades se lisent à l’endroit et la boutique coûte 40 triangles au plus', () => {
    const r = lancer();
    let tri = 0;
    for (const { lunes, tri: t } of Object.values(r)) {
      tri += t;
      expect(lunes.length).toBeGreaterThan(0);
      for (const [points, uv] of lunes) for (let i = 1; i < points.length; i++) for (let j = i + 1; j < points.length; j++)
        expect((points[j][0] - points[i][0]) * (uv[j][0] - uv[i][0])).toBeGreaterThanOrEqual(0);
    }
    expect(tri).toBeLessThanOrEqual(40);
  });
});
