// Essais unitaires de la rame banlieue visitable voie 2 (shared/train.ts, PR 2).
import { describe, expect, it } from 'vitest';
import {
  CYCLE_TRAIN,
  PORTES_Y,
  RAME_V2,
  cycleTrain,
  dansRame,
  lazareMonde,
  mondeLazare,
  presRame,
  solidesRame,
} from '@shared/train';
import type { BoxShape } from '@shared/world';

/** Vrai si le point monde `(wx, wy)` heurte une boîte tournée (marge `r`). */
function toucheBoite(b: BoxShape, wx: number, wy: number, r = 0.35): boolean {
  const c = b.ca ?? 1;
  const s = b.sa ?? 0;
  const dx = wx - b.x;
  const dy = wy - b.y;
  const lx = dx * c + dy * s;
  const ly = dy * c - dx * s;
  return Math.abs(lx) < b.hw + r && Math.abs(ly) < b.hh + r;
}

describe('rame voie 2 Saint-Lazare (PR 2)', () => {
  it('convertit proprement entre repère local de lazare et monde', () => {
    for (const [lx, ly] of [[0, 0], [-9.6, 57.5], [-14.0, 80.0], [14.0, 100.0]]) {
      const w = lazareMonde(lx, ly);
      const back = mondeLazare(w.x, w.y);
      expect(back.lx).toBeCloseTo(lx, 4);
      expect(back.ly).toBeCloseTo(ly, 4);
    }
  });

  it('détecte l\'intérieur de la rame, mais pas le quai ni la voie voisine ni le niveau bas', () => {
    const centre = lazareMonde(RAME_V2.xVoie, PORTES_Y[1]);
    expect(dansRame(centre.x, centre.y, 3.74)).toBe(true);
    expect(dansRame(centre.x, centre.y, 0.1)).toBe(false);

    const quai = lazareMonde(-14.0, PORTES_Y[1]);
    expect(dansRame(quai.x, quai.y, 3.74)).toBe(false);
    expect(presRame(quai.x, quai.y)).toBe(true);

    const voie3 = lazareMonde(-4.4, PORTES_Y[1]);
    expect(dansRame(voie3.x, voie3.y, 3.74)).toBe(false);
  });

  it('les 3 doubles portes laissent passer à pied quand elles sont ouvertes et bloquent une fois fermées', () => {
    const { fixes, portes, aire } = solidesRame();
    expect(portes).toHaveLength(3);
    expect(fixes.length).toBeGreaterThanOrEqual(7);

    // L'aire intérieure couvre bien le seuil quai ↔ intérieur
    const seuil = lazareMonde(RAME_V2.xVoie - RAME_V2.hw, PORTES_Y[0]);
    expect(toucheBoite(aire, seuil.x, seuil.y, 0)).toBe(true);

    for (const py of PORTES_Y) {
      const p = lazareMonde(RAME_V2.xVoie - RAME_V2.hw, py);
      // Portes ouvertes : aucun solide fixe ne barre le seuil
      expect(fixes.some(b => toucheBoite(b as BoxShape, p.x, p.y, 0.35))).toBe(false);
      // Portes fermées : un solide de porte barre le seuil
      expect(portes.some(b => toucheBoite(b as BoxShape, p.x, p.y, 0.35))).toBe(true);
    }

    // Paroi pleine entre deux portes et paroi est : toujours bloquées
    const entrePortes = lazareMonde(RAME_V2.xVoie - RAME_V2.hw, (PORTES_Y[0] + PORTES_Y[1]) / 2);
    expect(fixes.some(b => toucheBoite(b as BoxShape, entrePortes.x, entrePortes.y, 0.2))).toBe(true);
    const paroiEst = lazareMonde(RAME_V2.xVoie + RAME_V2.hw, PORTES_Y[1]);
    expect(fixes.some(b => toucheBoite(b as BoxShape, paroiEst.x, paroiEst.y, 0.2))).toBe(true);
  });

  it('enchaîne un cycle horaire déterministe embarquement → alerte → fermé', () => {
    const e0 = cycleTrain(5);
    expect(e0.phase).toBe('embarquement');
    expect(e0.ouverture).toBe(1);
    expect(e0.passable).toBe(true);
    expect(e0.secondes).toBe(CYCLE_TRAIN.embarquement + CYCLE_TRAIN.alerte - 5);

    const eAlerte = cycleTrain(CYCLE_TRAIN.embarquement + 0.5);
    expect(eAlerte.phase).toBe('alerte');
    expect(eAlerte.ouverture).toBe(1);
    expect(eAlerte.passable).toBe(true);

    const eGlisse = cycleTrain(CYCLE_TRAIN.embarquement + CYCLE_TRAIN.alerte - 0.3);
    expect(eGlisse.phase).toBe('alerte');
    expect(eGlisse.ouverture).toBeLessThan(0.5);
    expect(eGlisse.passable).toBe(false);

    const eFerme = cycleTrain(CYCLE_TRAIN.embarquement + CYCLE_TRAIN.alerte + 1);
    expect(eFerme.phase).toBe('ferme');
    expect(eFerme.ouverture).toBe(0);
    expect(eFerme.passable).toBe(false);
    expect(eFerme.secondes).toBe(0);

    // Périodicité exacte
    expect(cycleTrain(12 + CYCLE_TRAIN.total)).toEqual(cycleTrain(12));
  });
});
