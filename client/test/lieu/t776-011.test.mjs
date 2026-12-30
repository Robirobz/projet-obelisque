// T776 : le 11, rue du Havre (`numeros/havre_011.py`). Ses plaques : noms à l'endroit, lisibles, ni étirées ni floues ; « PARIS » sous le nom ; l'enseigne en
// potence sur deux lignes nettes (ses deux faces : `drapeau`).
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { describe, expect, it } from 'vitest';

const racine = path.resolve(path.dirname(new URL(import.meta.url).pathname), '../../..');
const PY = `
import json, sys
sys.path[:0] = ['tools/lieux', 'tools/lieux/commun', 'tools/map', 'tools/lieux/commun/numeros']
import numpy as np, havre_011 as N
def encre(im):
    im = np.asarray(im, float); m = np.abs(im - im[1, 1]).sum(axis=2) > 200; ys, xs = np.nonzero(m); h = m.shape[0]
    bas = np.nonzero(m[int(h * 0.75):].any(axis=0))[0]
    return dict(x=[int(xs.min()), int(xs.max())], y=[int(ys.min()), int(ys.max())], part=float(m.mean()), bas=[int(bas.min()), int(bas.max())] if len(bas) else None)
I = N.images()
print(json.dumps(dict(plaques={k: dict(t=[I[k][0].shape[1], I[k][0].shape[0]], **encre(I[k][0])) for k in (N.NOM, N.POT)},
    tailles={N.NOM: [N.NOM_L, N.NOM_H], N.POT: [N.COTE, N.COTE]}, facades=sorted(N.FACADES), loin=sorted(N.LOIN))))
`;
const R = JSON.parse(execFileSync('python3', ['-c', PY], { cwd: racine, encoding: 'utf8' }));

describe('T776 : 11 rue du Havre', () => {
  it('chaque plaque porte son encre, sans toucher ses bords, sans étirement, à plus de 60 texels par mètre', () => {
    for (const [nom, p] of Object.entries(R.plaques)) {
      const [w, h] = p.t, [l, ht] = R.tailles[nom];
      expect(p.x[0], nom).toBeGreaterThan(0); expect(p.x[1], nom).toBeLessThan(w - 1);
      expect(p.y[0], nom).toBeGreaterThan(0); expect(p.y[1], nom).toBeLessThan(h - 1);
      expect(p.part, nom).toBeGreaterThan(0.04);
      expect(Math.abs((w / l) / (h / ht) - 1), nom).toBeLessThan(0.05);
      expect(w / l, nom).toBeGreaterThan(60);
    }
  });
  it('le nom tient presque toute sa plaque et « PARIS » reste une petite ligne centrée', () => {
    const p = R.plaques['havre011-nom'], w = p.t[0];
    expect((p.x[1] - p.x[0]) / w).toBeGreaterThan(0.9);
    expect((p.bas[1] - p.bas[0]) / w).toBeLessThan(0.3);
    expect(Math.abs((p.bas[0] + p.bas[1]) / 2 / w - 0.5)).toBeLessThan(0.03);
    expect(R.loin).toEqual(R.facades);
  });
});
