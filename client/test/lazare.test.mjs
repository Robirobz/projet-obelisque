// Intérieur de la gare Saint-Lazare (`lazare`, enfant de `havre`). Les règles communes sont dans `lieu.test.mjs`.
import { describe, expect, it } from 'vitest';
import { charger, preparer } from './lieu/index.mjs';

const [{ cat, paquet }, havre] = await Promise.all([charger('lazare'), charger('havre')]);
const { G, g } = preparer(cat, paquet);

/** Point dans le repère local de `lazare` (x vers l'est, y vers les voies depuis le nu extérieur de la travée 7). */
const local = (x, y) => {
  const a = (126.54 - 90.0) * Math.PI / 180;
  return [cat.x + x * Math.cos(a) - y * Math.sin(a), cat.y + x * Math.sin(a) + y * Math.cos(a)];
};
const lu = (x, y) => g[G.c(...local(x, y))];

describe('lazare', () => {
  it('est raccordé à havre v14 : barrière porte-lazare, vitrage loin-lazare-verre remplacé à l\'ouverture', () => {
    expect(cat.parent).toBe('havre');
    expect(cat.remplace).toEqual(['zone-havre-loin-lazare-verre']);
    expect(havre.paquet.mailles.some(m => m.nom === 'porte-lazare')).toBe(true);
    expect(havre.paquet.mailles.some(m => m.nom === 'loin-lazare-verre')).toBe(true);
    expect(paquet.mailles.some(m => m.nom === 'porte')).toBe(true);
  });

  it('on entre par les trois travées centrales (6, 7, 8) mais les deux piles intérieures arrêtent', () => {
    const PAS = 75.1 / 15.0;
    for (const bx of [-PAS, 0, PAS]) {
      expect(lu(bx, 0.3), `baie x=${bx.toFixed(2)}`).toBe(2);
      expect(lu(bx, 3.0), `intérieur x=${bx.toFixed(2)}`).toBe(2);
    }
    for (const px of [-PAS / 2, PAS / 2]) {
      expect(lu(px, 0.3), `pile x=${px.toFixed(2)}`).toBe(0);
    }
  });

  it('les deux trémies vers le niveau -1 sont pleines et l\'allée centrale reste ouverte jusqu\'aux portiques', () => {
    // Centre de chaque trémie (non marchable)
    expect(lu(-13.3, 15.1)).toBe(0);
    expect(lu(13.3, 15.1)).toBe(0);
    // Allée centrale entre les deux trémies jusqu'au quai transversal
    for (const y of [4, 10, 15, 22, 28, 37]) {
      expect(lu(0, y), `axe central y=${y}`).toBe(2);
    }
    // Au-delà de la ligne des portiques (y = 40,4) : les voies ne sont pas marchables
    expect(lu(0, 42)).toBe(0);
    expect(lu(0, 50)).toBe(0);
  });

  it('aucun panneau ne barre l\'axe d\'entrée vers l\'horloge monumentale', () => {
    const murs = paquet.mailles.find(m => m.nom === 'lazare-murs');
    const P = murs.att.position.a;
    const a = (126.54 - 90.0) * Math.PI / 180;
    const c = Math.cos(a), s = Math.sin(a);
    let bloquant = 0;
    for (let i = 0; i < P.length; i += 3) {
      const dx = P[i] - cat.x, dy = -P[i + 2] - cat.y, z = P[i + 1];
      const lx = dx * c + dy * s, ly = dy * c - dx * s;
      // Entre y = 10 et y = 26, l'axe central (|x| < 3, z = 3,5..6,5) doit rester dégagé
      if (Math.abs(lx) < 3.0 && ly > 10.0 && ly < 26.0 && z > 3.5 && z < 6.5) bloquant++;
    }
    expect(bloquant).toBe(0);
  });

  it('le nombre d\'appels et de triangles reste largement sous le plafond', () => {
    expect(paquet.mailles.length).toBeLessThanOrEqual(40);
    expect(paquet.mailles.reduce((t, m) => t + m.tri, 0)).toBeLessThan(20000);
  });
});
