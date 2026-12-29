// T751 : la charge d'un saut par le vrai moteur des zones (sans rendu) : finesse au minimum, redemande après un échec, raisons.
import { describe, expect, it, vi } from 'vitest';
import * as THREE from 'three';
import { nomPaquet, zoneOuverte, ZONES } from '@shared/zones';
import { paquet, place } from './zones-paquet.mjs';

const monde = vi.hoisted(() => ({ net: { online: false, zones: false, niveauZones: 0 } }));
vi.mock('../src/net', () => ({ net: monde.net }));
vi.mock('../src/decor/portail', () => ({ animerGrille() {} }));
vi.mock('../src/jeu/place-loin', () => ({ inscrirePlaceLoin() {}, imagePlaceLoin() {} }));
vi.mock('../src/jeu/monde', async () => {
  const T = await import('three'), { place } = await import('./zones-paquet.mjs');
  return { scene: place(), camera: new T.PerspectiveCamera(), renderer: { initTexture() {}, compileAsync: async () => {} } };
});

// au milieu de la rue Royale, et dans la Madeleine
const R = ZONES[0], X = 0, Y = 300, DE = { x: 0, y: 0 };
const patienter = () => new Promise(r => setTimeout(r, 1));

describe('saut à la finesse au minimum', () => {
  it('charge quand même, redemande aussitôt après un échec, et la marche garde sa règle', async () => {
    vi.stubGlobal('location', { search: '?zonebase=http://essai/', protocol: 'http:' }); vi.stubGlobal('document', { baseURI: 'http://essai/' });
    const bon = paquet(R, []);
    let rate = () => new Response('', { status: 404 }), demandes = 0;
    vi.stubGlobal('fetch', async u => { if (!u.endsWith(nomPaquet(R))) return new Response('', { status: 404 }); demandes++; return rate(); });
    const { allerZones, attenteZones, imageDesZones, lacherCible, stepZones } = await import('../src/jeu/zones');
    const peiner = () => imageDesZones(true, true, false);
    // la boucle du jeu continue d'annoncer la finesse au minimum pendant le saut
    const attendre = () => { peiner(); return patienter(); };
    peiner(); expect(attenteZones()).toBe('finesse au minimum');

    expect(await allerZones(X, Y, DE, attendre)).toMatchObject({ quoi: 'absent' }); lacherCible(); peiner();
    rate = () => Promise.reject(new TypeError('Failed to fetch'));
    expect(await allerZones(X, Y, DE, attendre)).toMatchObject({ quoi: 'reseau' }); lacherCible(); peiner();
    expect(demandes).toBe(2);
    rate = () => new Response(bon);
    expect(await allerZones(X, Y, DE, attendre)).toBeNull(); lacherCible();
    expect(zoneOuverte(R.nom)).toBe(true); expect(demandes).toBe(3);

    // arrivé, la finesse toujours au minimum : la zone reste ouverte
    peiner(); expect(attenteZones()).toBe('finesse au minimum');
    let t = performance.now() / 1000;
    for (let i = 0; i < 600; i++) { stepZones({ x: X, y: Y, vx: 0, vy: 0 }, t += 1 / 60, () => [1, 1, 1, 1, 1, 1, 1, 1]); peiner(); }
    expect(zoneOuverte(R.nom)).toBe(true);
    vi.unstubAllGlobals();
  }, 30000);
  it('en ligne sans zones côté serveur : dit tout de suite, sans rien demander', async () => {
    const { allerZones } = await import('../src/jeu/zones');
    Object.assign(monde.net, { online: true, zones: false });
    const vu = vi.fn(patienter);
    expect(await allerZones(0, 660, DE, vu)).toMatchObject({ quoi: 'serveur' }); expect(vu).not.toHaveBeenCalled();
    monde.net.online = false;
  });
});
