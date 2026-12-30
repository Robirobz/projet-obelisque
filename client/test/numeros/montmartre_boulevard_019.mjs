// T907 : le 19, boulevard Montmartre (« Dindin' ») : le nom posé deux fois, au milieu de chaque travée, à l'endroit, non étiré, net, sur la teinte du bandeau
// (aucun panneau) ; 120 triangles au plus pour la devanture.
export const python = `
import json
from unittest.mock import MagicMock
import numeros
N = numeros.charger('montmartre'); G = N.facades['mon19-cafe'].__globals__
im = G['images']()
poses, tri = [], [0]
F = MagicMock(); F.t, F.jour = (0, 1), (1, 0); F.q.side_effect = lambda s, d, z: (s, d, z); F.R.uv.side_effect = lambda *a: (0, 1, 0, 1)
def mur(a, b, z0, z1, d, nom, *x): tri[0] += 2; poses.append((nom, a, b, z0, z1, d))
F.mur.side_effect = mur
for m, n in ((F.joue, 2), (F.plat, 2)): m.side_effect = lambda *a, n=n: tri.__setitem__(0, tri[0] + n)
F.bloc.side_effect = lambda *a: tri.__setitem__(0, tri[0] + 2 * len(a[-1]))
F.E._verser.side_effect = lambda *a, **k: tri.__setitem__(0, tri[0] + 2)
N.facades['mon19-cafe'](F, 0.0, 9.4, 4.3)
nom = im['mon019-nom'][0]
print(json.dumps(dict(noms=[[*p[1:], list(nom.shape[:2])] for p in poses if p[0] == 'mon019-nom'], tri=tri[0],
                      fond=[int(x) for x in nom[1, 1]], bandeau=[int(x) for x in im['mon019-bandeau'][0][5, 5]])))
`;

export const essais = ({ it, expect, lancer, tenir }) => {
  it('lettres entières, non étirées, au milieu de leur travée, sans panneau visible', () => {
    const { noms, tri, fond, bandeau } = lancer();
    expect(noms.length).toBe(2);
    for (const [a, b, z0, z1, d, [h, l]] of noms) {
      tenir([a, b, z0, z1], [l, h], { densite: 46, ecart: 0.03, entre: [0, 9.4] });
      expect(d).toBeGreaterThan(0.125);
    }
    const milieux = noms.map(([a, b]) => (a + b) / 2).sort((x, y) => x - y);
    expect(milieux[0]).toBeCloseTo(2.4, 1); expect(milieux[1]).toBeCloseTo(7.1, 1);
    expect(fond).toEqual(bandeau);
    expect(tri).toBeLessThanOrEqual(120);
  });
};
