// T753 : la charge d'un saut par le vrai moteur des zones (sans rendu) : finesse au minimum, redemande après un échec, raisons.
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
  // T754 : un réseau lent, à l'horloge simulée (500 ms par image)
  async function lent({ morceaux, finit = true, cachee = () => false, depart = false }) {
    vi.resetModules();
    let horloge = 1000, images = 0, flux;
    // chaque lecture avance un peu : le chantier découpe son travail à l'horloge
    vi.spyOn(performance, 'now').mockImplementation(() => (horloge += 0.05));
    vi.stubGlobal('location', { search: '?zonebase=http://essai/', protocol: 'http:' });
    vi.stubGlobal('document', { baseURI: 'http://essai/', get hidden() { return cachee(images); } });
    const texte = paquet(R, []), pas = Math.ceil(texte.length / morceaux), octets = new TextEncoder().encode(texte);
    let envoye = 0;
    vi.stubGlobal('fetch', async u => (u.endsWith(nomPaquet(R)) ? new Response(new ReadableStream({ start: c => { flux = c; } })) : new Response('', { status: 404 })));
    const jeu = await import('../src/jeu/zones'), shared = await import('@shared/zones'), vus = [];
    const attendre = async () => {
      horloge += 500; images++;
      // page quittée : rien n'arrive
      if (!cachee(images) && flux && envoye < octets.length && (finit || envoye < octets.length / 2)) {
        // sans fin : un octet à la fois
        const n = morceaux === Infinity ? 1 : pas;
        flux.enqueue(octets.slice(envoye, envoye += n)); if (envoye >= octets.length) flux.close();
      }
      await patienter();
    };
    jeu.imageDesZones(true, false, false);
    const t0 = horloge;
    const panne = depart ? await jeu.chargerZonesDe(X, Y, () => true, () => false, attendre) : await jeu.allerZones(X, Y, DE, attendre, o => vus.push(o));
    const res = { panne, s: (horloge - t0) / 1000, ouverte: shared.zoneOuverte(R.nom), vus };
    jeu.lacherCible(); vi.restoreAllMocks(); vi.unstubAllGlobals();
    return res;
  }
  it('réseau lent mais vivant : le saut attend au-delà de 15 s, et dit ce qui arrive', async () => {
    const r = await lent({ morceaux: 60 });
    expect(r.panne).toBeNull(); expect(r.ouverte).toBe(true); expect(r.s).toBeGreaterThan(25);
    expect(new Set(r.vus).size).toBeGreaterThan(20);
  }, 30000);
  it('réseau calé à mi-paquet : 15 s sans un octet, puis la raison', async () => {
    const r = await lent({ morceaux: 10, finit: false });
    expect(r.panne).toMatchObject({ quoi: 'lent' }); expect(r.s).toBeGreaterThan(15); expect(r.s).toBeLessThan(25);
  }, 30000);
  it('au goutte à goutte : plafond de 90 s', async () => {
    const r = await lent({ morceaux: Infinity });
    expect(r.panne).toMatchObject({ quoi: 'lent' }); expect(r.s).toBeGreaterThan(85); expect(r.s).toBeLessThan(100);
  }, 60000);
  it('app quittée en route : ce temps ne compte pas', async () => {
    const r = await lent({ morceaux: 10, cachee: n => n > 2 && n < 100 });
    expect(r.panne).toBeNull(); expect(r.ouverte).toBe(true);
  }, 30000);
  it('à la reprise au lancement, la limite reste 15 s', async () => {
    const r = await lent({ morceaux: 60, depart: true });
    expect(r.ouverte).toBe(false); expect(r.s).toBeLessThan(17);
  }, 30000);
  it('en ligne sans zones côté serveur : dit tout de suite, sans rien demander', async () => {
    const { allerZones } = await import('../src/jeu/zones');
    Object.assign(monde.net, { online: true, zones: false });
    const vu = vi.fn(patienter);
    expect(await allerZones(0, 660, DE, vu)).toMatchObject({ quoi: 'serveur' }); expect(vu).not.toHaveBeenCalled();
    monde.net.online = false;
  });
});
