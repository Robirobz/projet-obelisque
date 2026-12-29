// T881 : le 24, boulevard des Italiens : le néon et les trois lignes du lambrequin, chacun une fois, dans la boutique, non étirés, assez fins ; les lignes entre quatre rampes, sans recouvrement ; moins de 200 triangles.
export const python = `
import json
from unittest.mock import MagicMock
import numeros
N = numeros.charger('capucines'); G = N.facades['ita24-bar'].__globals__
im = G['images']()
F = MagicMock(); F.t, F.jour = (0, 1), (1, 0); F.R.uv.return_value = (0, 1, 0, 1); poses = []
F.mur.side_effect = lambda a, b, z0, z1, d, nom, *_: poses.append((nom, a, b, z0, z1))
N.facades['ita24-bar'](F, 0.0, 9.6, 3.73)
tri = 2 * (F.mur.call_count + F.plat.call_count + F.verre.call_count + F.E.rel.call_count + F.E._verser.call_count) + 10 * F.bloc.call_count
noms = [(n, a, b, z0, z1, list(im[n][0].shape[:2])) for n, a, b, z0, z1 in poses if n.endswith(('-neon', '-gauche', '-nom', '-droite', '-lampe'))]
print(json.dumps([tri, noms]))
`;

export const essais = ({ it, expect, lancer, tenir }) => {
  it('lettres entières, non étirées, et triangles sous le plafond', () => {
    const [tri, noms] = lancer();
    expect(tri).toBeLessThanOrEqual(200);
    const de = (fin) => noms.filter((n) => n[0].endsWith(fin));
    for (const fin of ['-neon', '-gauche', '-nom', '-droite']) {
      expect(de(fin)).toHaveLength(1);
      const [, a, b, z0, z1, [h, l]] = de(fin)[0];
      tenir([a, b, z0, z1], [l, h], { densite: 45, ecart: 0.1 });
      expect(a).toBeGreaterThanOrEqual(0); expect(b).toBeLessThanOrEqual(9.6);
    }
    expect(de('-lampe')).toHaveLength(4);
    const ligne = noms.filter((n) => !n[0].endsWith('-neon')).sort((x, y) => x[1] - y[1]);
    for (let i = 1; i < ligne.length; i++) expect(ligne[i][1]).toBeGreaterThanOrEqual(ligne[i - 1][2]);
  });
};
