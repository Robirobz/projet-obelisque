// T776 : le 105, rue Saint-Lazare (`numeros/saint_lazare_105.py`). Ses plaques : noms à l'endroit, lisibles, ni étirées ni floues ; l'enseigne en potence
// lisible des deux sens ; les deux boutiques posées sans se recouvrir, ni recouvrir le 107.
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const racine = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../../..');
const PY = `
import json, sys
sys.path[:0] = ['tools/lieux', 'tools/lieux/commun', 'tools/map', 'tools/lieux/commun/numeros']
import numpy as np, saint_lazare_105 as N, saint_lazare_107 as V
def encre(im):
    im = np.asarray(im, float); d = np.abs(im - im[1, 1]).sum(axis=2) > 120; ys, xs = np.nonzero(d)
    return [int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max()), float(d.mean()), float((np.abs(im - im[1, 1]).sum(axis=2) > 400).mean())]
I = N.images()
print(json.dumps(dict(
    plaques={k: dict(t=[v[0].shape[1], v[0].shape[0]], encre=encre(v[0])) for k, v in I.items() if k in ('stl105-sud', 'stl105-drapeau', 'stl105-courrir')},
    tailles={'stl105-sud': [N.LN, N.HN], 'stl105-drapeau': [0.55, 0.55], 'stl105-courrir': [2.2, 0.7]},
    lignes={k: v['place'] for d in (N.LIGNES, V.LIGNES) for k, v in d.items()}, facades=sorted(N.FACADES), loin=sorted(N.LOIN))))
`;
const R = JSON.parse(execFileSync('python3', ['-c', PY], { cwd: racine, encoding: 'utf8' }));

describe('T776 : 105 rue Saint-Lazare', () => {
  it('chaque plaque porte son encre, contrastée, sans toucher ses bords, sans étirement', () => {
    for (const [nom, p] of Object.entries(R.plaques)) {
      const [w, h] = p.t, [x0, x1, y0, y1, part, forte] = p.encre, [l, ht] = R.tailles[nom];
      expect(x0, nom).toBeGreaterThan(0); expect(x1, nom).toBeLessThan(w - 1);
      expect(y0, nom).toBeGreaterThan(0); expect(y1, nom).toBeLessThan(h - 1);
      expect(part, nom).toBeGreaterThan(0.06); expect(forte, nom).toBeGreaterThan(0.04);
      expect(Math.abs((w / l) / (h / ht) - 1), nom).toBeLessThan(0.05);
      expect(w / l, nom).toBeGreaterThan(44);
    }
  });
  it('le nom tient au moins la moitié de la largeur de sa plaque', () => {
    for (const nom of ['stl105-sud', 'stl105-courrir']) { const p = R.plaques[nom]; expect((p.encre[1] - p.encre[0]) / p.t[0], nom).toBeGreaterThan(0.5); }
  });
  it('les boutiques ne se recouvrent pas, ni le 107', () => {
    const b = Object.values(R.lignes).map(([[x], l]) => [x - l / 2, x + l / 2]).sort((a, c) => a[0] - c[0]);
    for (let i = 1; i < b.length; i++) expect(b[i][0]).toBeGreaterThanOrEqual(b[i - 1][1]);
    expect(R.loin).toEqual(R.facades);
  });
});
