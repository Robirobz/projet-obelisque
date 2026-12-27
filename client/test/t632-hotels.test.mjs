// T632 : les hôtels des Maréchaux de l'Étoile ne montrent que pierre, croisées et vitres sombres ; leur haie est un feuillage.
// Rejoué sur le paquet v4 (27 déc.) : les essais 1, 2 et 4 échouent (396 rayons sur 852 passent le mur sans rien toucher ; 426 triangles
// de la pièce aux carreaux brillants ; aucune haie dans les feuillages). L'essai 3 passe aussi sur la v4 : rien n'y manquait à tort.
import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { charger } from './lieu/index.mjs';

const fiche = JSON.parse(readFileSync(new URL('../../tools/lieux/etoile/fiche.json', import.meta.url), 'utf8')), ST = fiche.paquet.style;
// repère du lieu (origine à la porte, cap 180°) vers le jeu ; atlas des façades : 23 m sur 46 ; centre de l'Arc (docs/details-arc.md)
const [X0, Y0] = ST.repere, jeu = ([x, y]) => ({ x: X0 - y, y: Y0 + x }), AL = 23, AH = 46, CX = -2124.7, CY = -3.5;
const HOTELS = ST.volumes.find(v => v.genre === 'marechal').dans.map(jeu);
// pièces de l'atlas, en mètres (facade_gare.py : Z0 = 28,5, la pièce BAIE a ses carreaux brillants sous 30 ; maisons.py : croisées de 31,5 à 33,5 ; zinc de 43,9 à 45)
const BAIE = [6, 7.8, 28.5, 31.5], CROISEE = [0, 23, 31.5, 33.5], ARDOISE = [-1, 99, 40.2, 43.9];
const triangles = (P, motif, att) => {
  const r = [];
  for (const m of P.mailles.filter(m => motif.test(m.nom))) {
    const p = m.att.position.a, t = m.att[att]?.a;
    for (let i = 0; i + 2 < m.idx.length; i += 3) r.push([0, 1, 2].map(k => { const j = m.idx[i + k]; return { x: p[3 * j], y: -p[3 * j + 2], z: p[3 * j + 1], u: t ? t[2 * j] : 0, v: t ? t[2 * j + 1] : 0 }; }));
  }
  return r;
};
const lu = charger('etoile').then(({ paquet: P }) => ({ murs: triangles(P, /^etoile-murs/, 'uv').map(T => T.map(q => ({ ...q, u: q.u * AL, v: q.v * AH }))), feuilles: triangles(P, /^etoile-platanes$/, 'uv'), volumes: triangles(P, /^etoile-volumes\d$/) }));
const dans = ([u0, u1, v0, v1]) => T => T.every(q => q.u >= u0 && q.u <= u1 && q.v >= v0 && q.v <= v1);
const pres = (h, d) => T => T.some(q => Math.hypot(q.x - h.x, q.y - h.y) < d);
const haut = T => Math.max(...T.map(q => q.z)), bas = T => Math.min(...T.map(q => q.z));
// l'hôtel le plus proche du milieu d'un triangle : deux hôtels voisins sont à 40 m l'un de l'autre
const leSien = T => { const x = (T[0].x + T[1].x + T[2].x) / 3, y = (T[0].y + T[1].y + T[2].y) / 3; return HOTELS.reduce((m, h) => (Math.hypot(h.x - x, h.y - y) < Math.hypot(m.x - x, m.y - y) ? h : m)); };
// normale d'un triangle par son sens (celui que le jeu dessine), dans le repère du jeu (x, y, haut)
const normale = ([a, b, c]) => { const u = [b.x - a.x, b.y - a.y, b.z - a.z], w = [c.x - a.x, c.y - a.y, c.z - a.z]; return [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; };
/** Le rayon parti de `o` vers `d` touche-t-il, à moins de `portee`, un triangle tourné vers lui ? (Möller et Trumbore) */
function touche(T, o, d, portee) {
  for (const [a, b, c] of T) {
    const e1 = [b.x - a.x, b.y - a.y, b.z - a.z], e2 = [c.x - a.x, c.y - a.y, c.z - a.z], h = [d[1] * e2[2] - d[2] * e2[1], d[2] * e2[0] - d[0] * e2[2], d[0] * e2[1] - d[1] * e2[0]];
    const det = e1[0] * h[0] + e1[1] * h[1] + e1[2] * h[2];
    if (det < 1e-9) continue;
    const s = [o[0] - a.x, o[1] - a.y, o[2] - a.z], u = (s[0] * h[0] + s[1] * h[1] + s[2] * h[2]) / det, q = [s[1] * e1[2] - s[2] * e1[1], s[2] * e1[0] - s[0] * e1[2], s[0] * e1[1] - s[1] * e1[0]];
    const v = (d[0] * q[0] + d[1] * q[1] + d[2] * q[2]) / det, t = (e2[0] * q[0] + e2[1] * q[1] + e2[2] * q[2]) / det;
    if (u >= 0 && v >= 0 && u + v <= 1 && t > 0 && t < portee) return true;
  }
  return false;
}

describe("T632 : façades pleines, vitres sombres et haie de feuillage des hôtels des Maréchaux", () => {
  // hauteurs visées au-dessus de chaque porte-fenêtre : sous la croisée de l'étage noble, entre les deux croisées, au-dessus de celle de
  // l'attique, et la face de la corniche. Sur la v4 le mur manquait aux trois premières devant les 76 baies percées, et la corniche partout où
  // la façade passe 17 m (`pignons.degager` la prenait pour un pignon nu).
  it("au-dessus de chaque porte-fenêtre, un rayon venu de la place touche le mur à 5,9, 10,7, 13,8 et 14,65 m, et le brisis d'ardoise à 16,5 m (T683)", async () => {
    const { murs } = await lu, eventails = murs.filter(dans(BAIE)).filter(T => haut(T) < 4.21 && haut(T) > 4.1); let rayons = 0, perdus = 0;
    for (const h of HOTELS) {
      const M = murs.filter(pres(h, 40)), vus = new Set();
      for (const T of eventails.filter(pres(h, 30))) {
        const n = normale(T), l = Math.hypot(n[0], n[1]), c = [(T[0].x + T[1].x + T[2].x) / 3, (T[0].y + T[1].y + T[2].y) / 3], clef = T.map(q => q.x.toFixed(1)).sort().join(' ');
        // une porte, deux triangles : on vise son milieu, celui de son bord haut (commun aux deux)
        const b = T.filter(q => q.z > 4.1), m = b.length === 2 ? [(b[0].x + b[1].x) / 2, (b[0].y + b[1].y) / 2] : c; if (b.length !== 2 || vus.has(clef)) continue; vus.add(clef);
        for (const z of [5.9, 10.7, 13.8, 14.65, 16.5]) { rayons++; if (!touche(M, [m[0] + n[0] / l * 3, m[1] + n[1] / l * 3, z], [-n[0] / l, -n[1] / l, 0], 4)) perdus++; }
      }
    }
    // 14 fronts et 28 flancs : 213 portes au relevé (76 percées, 137 posées), une visée par porte et par hauteur
    expect(rayons).toBeGreaterThanOrEqual(5 * 200); expect(perdus).toBe(0);
  });
  it("la porte-fenêtre est une croisée aux vitres sombres sous l'imposte en éventail : plus de carreaux brillants de la pièce BAIE", async () => {
    const { murs } = await lu, hotel = T => HOTELS.some(h => pres(h, 30)(T)), baie = murs.filter(dans(BAIE)).filter(hotel);
    expect(baie.length).toBeGreaterThanOrEqual(2 * 200); expect(baie.filter(T => T.some(q => q.v < 29.99)).length).toBe(0);
    // sous chaque imposte (2,9 m), une croisée posée au sol
    const portes = murs.filter(dans(CROISEE)).filter(hotel).filter(T => bas(T) < 0.1 && haut(T) < 2.91);
    expect(portes.length).toBe(baie.length);
  });
  // `voisin.elaguer` ôte du paquet les triangles qui tournent le dos à tout endroit où peut être la caméra : le pan de dos de huit hôtels.
  // Aucun pan de front ni de flanc ne doit partir avec.
  // T683 : le comble est un brisis d'ardoise (15 à 18,9 m), par morceaux de six lucarnes : un à trois quadrilatères par côté.
  it("comble : le brisis du front et ceux des deux flancs de chaque hôtel sont là ; seuls des pans de dos manquent", async () => {
    const brisis = (await lu).murs.filter(dans(ARDOISE)).filter(T => haut(T) > 18.89 && bas(T) < 15.01); let dos = 0;
    for (const h of HOTELS) {
      const r = Math.hypot(h.x - CX, h.y - CY), er = [(h.x - CX) / r, (h.y - CY) / r];
      const P = brisis.filter(T => leSien(T) === h).map(T => { const n = normale(T), l = Math.hypot(n[0], n[1]); return [(n[0] * er[0] + n[1] * er[1]) / l, (n[1] * er[0] - n[0] * er[1]) / l]; });
      const front = P.filter(c => c[0] < -0.7).length, flancs = [-1, 1].map(sg => P.filter(c => Math.abs(c[0]) <= 0.7 && c[1] * sg > 0).length);
      expect(front).toBeGreaterThanOrEqual(2); expect(front % 2).toBe(0);
      for (const n of flancs) { expect(n).toBeGreaterThanOrEqual(2); expect(n % 2).toBe(0); }
      dos += P.filter(c => c[0] > 0.7).length;
    }
    expect(dos % 2).toBe(0); expect(dos).toBeLessThanOrEqual(HOTELS.length * 2 * 2);
  });
  it("la haie de chaque jardin est dans les feuillages du lieu (matière des houppiers), plus dans les volumes en aplats", async () => {
    const { feuilles, volumes } = await lu, basse = T => haut(T) < 1.3 && haut(T) > 1.0;
    // face de la haie : debout, du sol à sa crête (1,1 à 1,22 m) ; avant T632, la même face était un aplat vert dans les volumes
    const face = T => basse(T) && bas(T) < 0.01;
    // douze jardins sur quatorze ont une haie : deux fronts sont à moins de 1,6 m de la grille (mesuré, `Etoile.jardin`), sans place pour elle
    const H = feuilles.filter(face); expect(HOTELS.filter(h => H.filter(T => leSien(T) === h).length >= 2 * 2).length).toBe(12);
    const vert = volumes.filter(face).filter(T => HOTELS.some(h => pres(h, 30)(T)) && T.every(q => { const r = Math.hypot(q.x - CX, q.y - CY); return r > 126 && r < 140; }));
    expect(vert.length).toBe(0);
  });
});
