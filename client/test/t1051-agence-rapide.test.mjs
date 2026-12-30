// T1051 : l'agence et le comptoir rapide, posés tout seuls (docs/lieux/devantures-hd.md, « L'agence », « Le comptoir rapide »).
import { describe, expect, it } from 'vitest';
import { execFileSync, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const python = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0, DEPOT = fileURLToPath(new URL('../..', import.meta.url));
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
