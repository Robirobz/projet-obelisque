// T753 : la raison d'un échec de téléportation, et la charge à la finesse minimale (moteur des zones réel, sans rendu).
import { describe, expect, it } from 'vitest';
import { autreVersion, messagePanne, panneZone } from '../src/jeu/teleport-panne';

const z = (etat, raison = '') => ({ nom: 'clichy', etat, raison });
describe('la raison dite', () => {
  it.each([
    ['paquet retiré par une publication', z('echec', 'paquet absent (404)'), false, 'absent', /introuvable.*Recharge/],
    ['serveur du jeu en panne', z('echec', 'paquet absent (503)'), false, 'reseau', /réseau ne répond pas/],
    ['téléphone hors ligne (Chrome)', z('echec', 'Failed to fetch'), true, 'horsligne', /pas de connexion/],
    ['transfert coupé (Safari)', z('echec', 'Load failed'), false, 'reseau', /réseau ne répond pas/],
    ['encore en route au bout de 15 s', z('charge'), false, 'lent', /trop faible/],
    ['plus rien reçu', z('echec', 'rien reçu ni décodé depuis 20 s, essai de 21 s'), false, 'lent', /trop faible/],
    ['reçu mais pas monté à temps', z('chantier'), false, 'appareil', /trop de temps/],
    ['page ouverte en fichier', z('echec', 'pas de paquet ici'), false, 'page', /pas disponibles/],
    ['autre chose : la raison technique', z('echec', 'matériau inconnu : x'), false, 'autre', /erreur \(matériau inconnu : x\)/],
  ])('%s', (_, etat, horsLigne, quoi, texte) => {
    const p = panneZone(etat, horsLigne); expect(p.quoi).toBe(quoi); expect(messagePanne(p)).toMatch(texte);
  });
  it('courte, et le retour au départ se dit', () => {
    const p = { quoi: 'autre', technique: 'x'.repeat(300) };
    expect(messagePanne(p).length).toBeLessThan(90); expect(messagePanne({ ...p, auDepart: true })).toMatch(/Retour au départ\.$/);
  });
  it('« nouvelle version » seulement si on le sait', () => {
    expect(autreVersion('abc1234', 'def5678')).toBe(true);
    for (const [a, b] of [['abc1234', 'abc1234'], ['', 'abc1234'], ['<html>', 'abc1234'], ['abc1234', '?']]) expect(autreVersion(a, b)).toBe(false);
  });
});
