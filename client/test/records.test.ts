// Records absolus partagés (shared/records.ts) : rangement, refus, reprise d'un tableau venu d'un téléphone.
import { describe, expect, it } from 'vitest';
import { IDS, lignes, ranger, rangerTout, RECORDS_N, tableau } from '@shared/records';
import { EPREUVES } from '@shared/stade';
import { VITESSE } from '@shared/vitesse';

describe('records absolus', () => {
  it('trois par épreuve, du meilleur au moins bon, un pseudo une seule fois', () => {
    const t = tableau(); expect(ranger(t, 'tour', 'Paul', 42.123)).toBe(true); expect(ranger(t, 'tour', 'Paul', 45)).toBe(false); expect(ranger(t, 'tour', 'Paul', 40)).toBe(true);
    for (const [n, s] of [['Anna', 41], ['Louis', 39], ['Marie', 50]] as const) ranger(t, 'tour', n, s);
    expect(t.tour).toEqual([['Louis', 39], ['Paul', 40], ['Anna', 41]]); expect(t.tour.length).toBe(RECORDS_N);
  });
  it('à égalité, le premier arrivé garde sa place', () => { const t = tableau(); ranger(t, 'sprint', 'Anna', 150); ranger(t, 'sprint', 'Paul', 150); expect(t.sprint.map(q => q[0])).toEqual(['Anna', 'Paul']); });
  it('refuse une épreuve inconnue, un temps impossible, un pseudo refusé, une forme quelconque', () => {
    const t = tableau(); for (const q of [['course', 'Paul', 50], ['toString', 'Paul', 50], ['tour', 'Paul', 1], ['tour', 'Paul', NaN], ['tour', 'Paul', '42'], ['tour', '<b>', 42], ['tour', null, 42], ['tour', 'Paul', 1e9]]) expect(ranger(t, q[0], q[1], q[2])).toBe(false);
    for (const l of [null, 3, 'x', {}, [null, 4, [], ['tour']]]) expect(rangerTout(t, l)).toBe(false); expect(lignes(t)).toEqual([]);
  });
  it('un serveur redémarré retrouve le tableau rendu par un téléphone', () => {
    const t = tableau(); for (const id of IDS) for (const [n, s] of [['Anna', 200], ['Paul', 210], ['Louis', 220]] as const) ranger(t, id, n, s);
    const neuf = tableau(); expect(rangerTout(neuf, JSON.parse(JSON.stringify(lignes(t))))).toBe(true); expect(neuf).toEqual(t); expect(rangerTout(neuf, lignes(t))).toBe(false);
  });
  it('toutes les courses du jeu y ont leur ligne', () => { for (const e of [...EPREUVES, VITESSE]) expect(IDS).toContain(e.id); });
});
