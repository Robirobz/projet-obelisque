// Carte du joueur (T471) : positions justes, lieux du catalogue tous dessinés et nommés, rien de secret, et rien ne tourne une fois fermée.
import { afterEach, describe, expect, it, vi } from 'vitest';
import { ZONES, type ZoneCat } from '@shared/zones';
import * as Lieux from '@shared/lieux';
import { CABINES } from '@shared/passage';
import { BORDS, cadrer, coins, corps, decoder, ecarter, entre, FLECHE, lieux, ordonner, ouvrirSur, PASTILLE, placer, ROND, serrer, SIGNES, surLieu, versAngle, versNord, type Choix, type Nom, type Pt, type Vue } from '../src/jeu/carte-plan';
import { REPERES } from '../src/jeu/carte-data';

// T455 : le catalogue n'écrit cette liste que si un lieu attend encore ; aucun depuis l'ouverture d'`augustin`
const HORS_JEU = (Lieux as { HORS_JEU?: ZoneCat[] }).HORS_JEU ?? [];
const page = Object.values(import.meta.glob('../index.html', { query: '?raw', import: 'default', eager: true }) as Record<string, string>)[0];
const passage = Object.values(import.meta.glob('../src/jeu/passage.ts', { query: '?raw', import: 'default', eager: true }) as Record<string, string>)[0];
const dedans = (p: Pt[], [e, n]: Pt): boolean => {
  let c = false;
  for (let i = 0, j = p.length - 1; i < p.length; j = i++) if ((p[i][1] > n) !== (p[j][1] > n) && e < p[i][0] + (n - p[i][1]) * (p[j][0] - p[i][0]) / (p[j][1] - p[i][1])) c = !c;
  return c;
};
// largeur d'un texte, un peu large (police système : 0,58 em de moyenne en gras)
const large = (n: Nom) => n.t.length * corps(n) * 0.58;
const tri = ordonner;
const ouverture = (zones: ZoneCat[], w: number, h: number) => { const L = lieux(zones); return { L, v: ouvrirSur(L, [0, 0], w, h, BORDS) }; };
// T652 : passé la rue La Fayette, les lieux sont hors du cadre d'ouverture : on les découvre en glissant, ou de là-bas
const DEHORS = ['peletier', 'maubeuge1', 'maubeuge2', 'maubeuge3', 'maubeuge4'], COEUR_ZONES = ZONES.filter(z => !DEHORS.includes(z.nom));
const boite = (p: { nom: Nom; x: number; y: number; w: number }) => [p.x, p.y - corps(p.nom) * 0.62, p.x + p.w, p.y + corps(p.nom) * 0.62];
const ECRANS = [[568, 320], [667, 311], [667, 375], [844, 390], [932, 430]];

describe('le fond et le jeu se superposent', () => {
  // les îlots viennent de la Ville de Paris, le jeu d'OpenStreetMap : deux relevés indépendants, trois lieux connus
  const ilots = [...decoder('ilots'), ...decoder('loin')], sur = (x: number, y: number) => ilots.some(p => dedans(p, versNord(x, y)));
  it.each([['rue Royale', 0, 275, 45, 0], ['rue Tronchet', 0, 760, 28, 0], ['boulevard Haussmann', 229, 1080, -9, 37]])('%s : le milieu est une voie, les deux côtés sont bâtis', (_n, x, y, dx, dy) => {
    expect([sur(x, y), sur(x + dx, y + dy), sur(x - dx, y - dy)]).toEqual([false, true, true]);
  });
  it('l\'obélisque est dans Paris, au nord de la Seine ; le nord est en haut', () => {
    expect(dedans(decoder('contour')[0], [0, 0])).toBe(true);
    const eau = decoder('eau'); expect(eau.some(p => dedans(p, [0, 0]))).toBe(false);
    expect(eau.some(p => [-250, -300, -350].some(n => dedans(p, [0, n])))).toBe(true);
    // la rue Royale part à 25,8° à l'est du nord : la flèche de qui la remonte aussi
    expect(versAngle(Math.PI / 2)).toBeCloseTo(25.83, 2); const [e, n] = versNord(0, 100); expect(Math.atan2(e, n) * 180 / Math.PI).toBeCloseTo(25.83, 2);
  });
});

describe('les lieux viennent du catalogue', () => {
  const noms1 = (L: ReturnType<typeof lieux>) => tri(L).filter(n => !n.signe), dansEcran = (b: number[], w: number, h: number) => b[0] >= 0 && b[1] >= 0 && b[2] <= w && b[3] <= h;
  const ecrire = (L: ReturnType<typeof lieux>, v: Vue, w: number, h: number) => { const N = noms1(L), P = placer(N, v, large, new Map(), (e, n) => surLieu(L, e, n));
    return { N, P, ecran: P.map(boite).map(([a, b, c, d]) => [a + w / 2 - v.e * v.k, b + h / 2 + v.n * v.k, c + w / 2 - v.e * v.k, d + h / 2 + v.n * v.k]) }; };
  const separes = (b: number[], o: number[]) => b[2] < o[0] || b[0] > o[2] || b[3] < o[1] || b[1] > o[3];
  it.each(ECRANS)('à l\'ouverture (%i × %i) : nommés (un absent au plus sous 340 px de haut), dans l\'écran, sans se toucher ni passer sous un bouton', (w, h) => {
    const { L, v } = ouverture(ZONES, w, h), { N, P, ecran } = ecrire(L, v, w, h), duCoeur = new Set(COEUR_ZONES.flatMap(z => z.carte.noms.map(([t, x, y]) => `${t} ${versNord(x, y)}`)).concat(`Place de la Concorde ${versNord(0, 0)}`));
    // T504 : dix-huit noms ; sur les deux écrans les plus bas, un nom au plus attend qu'on agrandisse la carte. T652 : les noms des lieux au-delà du
    // cadre (la rue de Maubeuge) ne comptent pas ici : ils peuvent manquer ou sortir de l'écran, pas toucher un autre nom
    const estCoeur = (n: Nom) => duCoeur.has(`${n.t} ${n.p}`), tous = N.filter(estCoeur), absents = tous.filter(t => !P.some(p => p.nom === t)).map(n => n.t);
    expect(tous.length).toBe(duCoeur.size); expect(duCoeur.size).toBeGreaterThan(18);
    // T651 : dix-neuvième nom, « Rue La Fayette », sous « Boulevard Haussmann » à cette échelle : lui seul attend en plus qu'on agrandisse la carte (essai suivant)
    expect(absents.filter(t => t !== 'Rue La Fayette').length, absents.join()).toBeLessThanOrEqual(h < 340 ? 1 : 0);
    const boutons = [[56, 4, 104, 52], [w - 54, 6, w - 10, 50], [w - 142, h - 52, w - 10, h - 8]];
    // T499 : la carte va de Saint-Augustin à la cour Carrée ; sur les deux écrans les plus bas (moins de 340 px), un nom au plus passe sous un bouton
    const dessous = P.filter((p, i) => estCoeur(p.nom) && boutons.some(o => !separes(ecran[i], o))); expect(dessous.length, dessous.map(p => p.nom.t).join()).toBeLessThanOrEqual(h < 340 ? 1 : 0);
    ecran.forEach((b, i) => {
      if (estCoeur(P[i].nom)) expect(dansEcran(b, w, h), P[i].nom.t).toBe(true);
      for (const o of ecran.slice(i + 1)) expect(separes(b, o), P[i].nom.t).toBe(true);
    });
  });
  it.each(ECRANS)('T652 (%i × %i) : ouvrir la rue de Maubeuge ne change ni l\'échelle ni un seul nom d\'avant (témoin : tout cadrer rétrécit la carte d\'un quart au moins)', (w, h) => {
    const avant = ouverture(COEUR_ZONES, w, h), apres = ouverture(ZONES, w, h); expect(apres.v).toEqual(avant.v);
    const ecrits = (o: typeof avant) => ecrire(o.L, o.v, w, h).P.map(p => p.nom.t), A = ecrits(avant), B = ecrits(apres);
    expect(A.filter(t => !B.includes(t))).toEqual([]); expect(A.length).toBeGreaterThan(16);
    const tout = cadrer(apres.L.flatMap(l => l.boites.flatMap(coins)), w, h, BORDS); expect(tout.k).toBeLessThan(avant.v.k * 0.75);
  });
  it.each(ECRANS)('T652 (%i × %i) : ouverte de la rue Le Peletier ou de la rue de Maubeuge, la carte garde son échelle, me montre hors des boutons et écrit le nom de la rue', (w, h) => {
    const { L, v } = ouverture(ZONES, w, h), [ht, dr, ba, ga] = BORDS; let suivies = 0;
    for (const z of ZONES.filter(q => DEHORS.includes(q.nom))) for (const [x, y] of z.aire) {
      const moi = versNord(x, y), u = ouvrirSur(L, moi, w, h, BORDS), sx = w / 2 + (moi[0] - u.e) * u.k, sy = h / 2 - (moi[1] - u.n) * u.k, ici = `${z.nom} ${x}, ${y}`;
      expect(u.k, ici).toBe(v.k); expect(sx, ici).toBeGreaterThanOrEqual(ga - 1e-6); expect(sx, ici).toBeLessThanOrEqual(w - dr + 1e-6); expect(sy, ici).toBeGreaterThanOrEqual(ht - 1e-6); expect(sy, ici).toBeLessThanOrEqual(h - ba + 1e-6);
      const { P, ecran } = ecrire(L, u, w, h), vus = P.filter((_p, i) => dansEcran(ecran[i], w, h)).map(p => p.nom.t);
      expect(vus.some(t => z.carte.noms.some(n => n[0] === t)), `${ici} : ${vus.join()}`).toBe(true); suivies++;
    }
    expect(suivies).toBeGreaterThanOrEqual(DEHORS.length);
    // au cœur, où que je sois, le cadre ne bouge pas
    for (const z of COEUR_ZONES) expect(ouvrirSur(L, versNord(z.aire[0][0], z.aire[0][1]), w, h, BORDS)).toEqual(v);
  });
  it.each(ECRANS)('T651 (%i × %i) : « Rue La Fayette » s\'écrit dès que la carte est agrandie deux fois, pas avant (témoin : à l\'ouverture, non)', (w, h) => {
    // T652 : la rue La Fayette continue dans `peletier`, où son second nom a la place sur le plus grand écran
    const { L, v } = ouverture(ZONES, w, h), noms = tri(L).filter(n => !n.signe), gene = (e: number, n: number) => surLieu(L, e, n), ecrit = (k: number) => placer(noms, { ...v, k }, large, new Map(), gene).some(p => p.nom.t === 'Rue La Fayette');
    expect([ecrit(v.k), ecrit(v.k * 2)]).toEqual([w === 932, true]);
  });
  it('chaque nom et chaque repère est sur son lieu, chaque signe existe', () => {
    for (const z of ZONES) {
      const L = lieux([z]).slice(1);
      for (const n of L[0].noms) { expect(surLieu(L, n.p[0], n.p[1]), `${z.nom} : ${n.t}`).toBe(true); if (n.signe) expect(SIGNES[n.signe]).toBeTruthy(); }
    }
  });
  it('un lieu ajouté apparaît seul : dessiné, nommé, et dans le cadre d\'ouverture', () => {
    const neuf = { ...ZONES[0], nom: 'essai', aire: [[-500, 300, 80, 40, 30]], carte: { noms: [['Place d\'essai', -500, 300]] } } as ZoneCat, p = versNord(-500, 300);
    const avant = ouverture(ZONES, 667, 375), apres = ouverture([...ZONES, neuf], 667, 375);
    const ex = (v: Vue) => Math.abs((p[0] - v.e) * v.k) < 667 / 2 - 40 && Math.abs((p[1] - v.n) * v.k) < 375 / 2 - 20;
    expect([surLieu(avant.L, ...p), surLieu(apres.L, ...p)]).toEqual([false, true]);
    const P = placer(tri(apres.L), apres.v, large, new Map(), () => false); expect(P.some(q => q.nom.t === 'Place d\'essai')).toBe(true);
    expect(ex(apres.v)).toBe(true); expect(apres.v.k).toBeLessThanOrEqual(avant.v.k);
  });
  it('les lieux bâtis mais pas encore ouverts entreront sans retouche : tous nommés à l\'ouverture', () => {
    const { L, v } = ouverture([...ZONES, ...HORS_JEU], 667, 375), P = placer(tri(L), v, large, new Map(), (e, n) => surLieu(L, e, n)).map(p => p.nom.t);
    // T651 : `fayette` entré, « Rue La Fayette » (aussi second nom de `peletier`) n'a pas de place à cette échelle : il attend qu'on agrandisse la carte (essai plus haut)
    for (const z of [...HORS_JEU, ...ZONES.filter(q => q.nom === 'augustin')]) for (const n of z.carte.noms) if (n[0] !== 'Rue La Fayette') expect(P).toContain(n[0]);
    expect(surLieu(lieux(ZONES), ...versNord(-588, 930))).toBe(ZONES.some(z => z.nom === 'augustin'));
  });
  it('une zone que le serveur ne connaît pas encore reste fermée', () => {
    expect(lieux(ZONES, z => z.proto <= 2).map(l => l.ouvert)).toEqual([true, ...ZONES.map(z => z.proto <= 2)]);
  });
  it('rien du passage secret ni des autres mondes', () => {
    const L = lieux(ZONES), tout = [...L.flatMap(l => l.noms.map(n => n.t)), ...REPERES.map(r => r[0]), ...Object.keys(SIGNES)].join(' ');
    expect(tout).not.toMatch(/cabine|toilette|passage|secret|nuit|no[ëe]l|festival|mosa[ïi]que|cube|glace/i);
    for (const n of L.flatMap(l => l.noms)) for (const c of CABINES) { const q = versNord(c.x, c.y); expect(Math.hypot(n.p[0] - q[0], n.p[1] - q[1]), n.t).toBeGreaterThan(8); }
  });
});

describe('vues et noms', () => {
  it('le trajet entre les deux échelles part et arrive juste, sans à-coup', () => {
    const a = { e: 300, n: 400, k: 0.2 }, b = { e: 1900, n: -700, k: 0.035 };
    for (const [s, v] of [[0, a], [1, b]] as const) { const q = entre(a, b, s); expect(q.e).toBeCloseTo(v.e, 6); expect(q.n).toBeCloseTo(v.n, 6); expect(q.k).toBeCloseTo(v.k, 9); }
    for (let i = 0; i < 100; i++) { const p = entre(a, b, i / 100), q = entre(a, b, (i + 1) / 100); expect(Math.hypot(q.e - p.e, q.n - p.n) * q.k).toBeLessThan(6); }
  });
  it('un doigt qui tremble (±0,5 %) ne fait changer aucun nom de côté', () => {
    const { L } = ouverture(ZONES, 667, 375), noms = tri(L), cotes: Choix = new Map(), gene = (e: number, n: number) => surLieu(L, e, n);
    // plus loin, ce sont les colonnes
    const bas = Math.min(...ECRANS.map(([w, h]) => Math.sqrt(ouverture(ZONES, w, h).v.k * cadrer(decoder('contour')[0], w, h, [12, 12, 12, 12]).k)));
    for (let k = bas * 0.96; k < 2.4; k *= 1.03) {
      placer(noms, { e: 0, n: 0, k }, large, cotes, gene); const n = new Map<Nom, number>();
      // un nom dont la place disparaît en change une fois, et n'y revient pas
      for (const d of [1.005, 1, 0.995, 1, 1.005, 1, 0.995, 1]) { const avant = new Map(cotes); placer(noms, { e: 0, n: 0, k: k * d }, large, cotes, gene); for (const q of noms) { const [x, y] = [avant.get(q), cotes.get(q)]; if (x?.c !== y?.c || x?.s !== y?.s) n.set(q, (n.get(q) ?? 0) + 1); } }
      for (const [q, c] of n) expect(c, `${q.t} à ${k.toFixed(3)}`).toBeLessThan(2);
    }
  });
  it('un doigt qui tremble au seuil des colonnes n\'y bascule qu\'une fois', () => {
    for (let k = 0.05; k < 0.12; k *= 1.002) { let s = serrer(k, 0.2, 0.035, true), n = 0; for (const d of [1.005, 0.995, 1.01, 0.99, 1]) { const t = serrer(k * d, 0.2, 0.035, s); if (t !== s) n++; s = t; } expect(n, `${k}`).toBeLessThan(2); }
  });
  const place = lieux([])[0].noms.filter(n => n.signe).map(n => n.t).sort();
  it.each(ECRANS)('à l\'ouverture (%i × %i), où que je sois sur la place : chaque repère a son rond, hors de ma flèche et des autres', (w, h) => {
    const { L, v } = ouverture(ZONES, w, h), noms = tri(L), gene = (e: number, n: number) => surLieu(L, e, n), cotes: Choix = new Map();
    expect(place.length).toBeGreaterThanOrEqual(3);
    for (let x = -100; x <= 100; x += 10) for (let y = -165; y <= 165; y += 10) {
      const px = (a: number, b: number): Pt => { const [e, n] = versNord(a, b); return [e * v.k, -n * v.k]; }, moi = px(x, y), [lui] = ecarter(moi, [px(x + 2, y)]);
      const P = placer(noms, v, large, cotes, gene, [[...moi, FLECHE], [...lui, PASTILLE]]), R = P.filter(p => p.r), ici = `${x}, ${y}`;
      expect(R.map(p => p.nom.t).sort(), ici).toEqual(L.flatMap(l => l.noms.filter(n => n.signe).map(n => n.t)).sort());
      R.forEach((p, i) => {
        const [a, b] = p.r!; expect(Math.hypot(a - moi[0], b - moi[1]), ici).toBeGreaterThanOrEqual(ROND + FLECHE); expect(Math.hypot(a - lui[0], b - lui[1]), ici).toBeGreaterThanOrEqual(ROND + PASTILLE);
        for (const q of R.slice(i + 1)) expect(Math.hypot(a - q.r![0], b - q.r![1]), ici).toBeGreaterThanOrEqual(2 * ROND);
      });
    }
  });
  it('ma flèche ne cache aucun autre joueur, même au même endroit ; qui est loin ne bouge pas', () => {
    const R = FLECHE + PASTILLE, Q = ecarter([100, 100], [[100, 100], [100, 100], [103, 98], [160, 100]]);
    expect(Q[3]).toEqual([160, 100]);
    Q.forEach((q, i) => { expect(Math.hypot(q[0] - 100, q[1] - 100)).toBeGreaterThanOrEqual(R); for (const o of Q.slice(i + 1)) expect(Math.hypot(q[0] - o[0], q[1] - o[1])).toBeGreaterThan(2 * PASTILLE); });
  });
  it.each([[667, 311], [932, 430]])('tout Paris (%i × %i) : chaque lieu ouvert garde son nom, sans en toucher un autre', (w, h) => {
    const L = lieux(ZONES), v = cadrer(decoder('contour')[0], w, h, [12, 12, 12, 12]), noms = [...tri(L), ...REPERES.map(([t, x, y]): Nom => ({ t, p: [x, y], demi: 0, gris: true }))];
    const [e, n] = versNord(27.8, -58), P = placer(noms, v, large, new Map(), (a, b) => surLieu(L, a, b), [[e * v.k, -n * v.k, FLECHE]], true).filter(p => p.c >= 0), B = P.map(boite);
    for (const l of L) expect(P.map(p => p.nom.t)).toContain(l.noms[0].t);
    // T652 : la rue de Maubeuge, quatre lieux, n'est écrite qu'une fois
    expect(P.filter(p => p.nom.t === 'Rue de Maubeuge').length).toBe(1);
    B.forEach((b, i) => { for (const o of B.slice(i + 1)) expect(b[2] < o[0] || b[0] > o[2] || b[3] <= o[1] || b[1] >= o[3], P[i].nom.t).toBe(true); });
  });
});

describe('page', () => {
  it('le bouton jouxte celui des émoticônes sans le toucher ; caché pendant le passage et dans les autres mondes ; crédit écrit', () => {
    expect(page).toMatch(/#emote,#plan\{[^}]*left:calc\(6px[^}]*width:48px;height:48px/); expect(page).toContain('#plan{left:calc(56px + var(--sl))}');
    expect(page).toContain('body.passage #plan,body.ailleurs #plan{display:none}'); expect(passage).toContain("classList.toggle('ailleurs', m !== 'jour')");
    expect(page).toMatch(/id="carte"[\s\S]{0,300}© OpenStreetMap contributors ; Ville de Paris \(ODbL\)/);
  });
});

describe('ouverte et fermée (page factice)', () => {
  afterEach(() => { vi.unstubAllGlobals(); vi.resetModules(); });
  const monter = async (reduit = false) => {
    const classe = () => { const s = new Set<string>(); return { add: (c: string) => s.add(c), remove: (c: string) => s.delete(c), contains: (c: string) => s.has(c) }; };
    const elem = (): Record<string, unknown> => { const ec: Record<string, (e: unknown) => void> = {}; return { ec, classList: classe(), style: {}, clientWidth: 667, clientHeight: 375, textContent: '', childElementCount: 0,
      addEventListener: (n: string, f: (e: unknown) => void) => { ec[n] = f; }, append: () => {}, prepend: () => {}, replaceChildren: () => {}, setPointerCapture: () => {}, querySelector: () => toile }; };
    const g = new Proxy({}, { get: (_t, c) => (c === 'measureText' ? (t: string) => ({ width: t.length * 7 }) : () => {}), set: () => true });
    const toile = { width: 1, height: 1, getContext: () => g }, els: Record<string, ReturnType<typeof elem>> = {}, el = (id: string) => (els[id] ??= elem());
    let images: ((t: number) => void)[] = [], rang = 0; const body = elem();
    vi.stubGlobal('document', { body, createElement: elem }); const fen: Record<string, () => void> = {}; vi.stubGlobal('addEventListener', (n: string, f: () => void) => { fen[n] = f; }); vi.stubGlobal('matchMedia', () => ({ matches: reduit })); vi.stubGlobal('devicePixelRatio', 2);
    vi.stubGlobal('getComputedStyle', () => ({ fontFamily: 'x', paddingTop: '0px', paddingRight: '0px', paddingBottom: '0px', paddingLeft: '0px' }));
    vi.stubGlobal('Path2D', class { moveTo() {} lineTo() {} closePath() {} }); vi.stubGlobal('requestAnimationFrame', (f: (t: number) => void) => { images.push(f); return ++rang; }); vi.stubGlobal('cancelAnimationFrame', (n: number) => { if (n === rang) images.pop(); });
    vi.doMock('../src/jeu/monde', () => ({ el, walker: { x: 0, y: 0, h: 0 }, cars: [] })); vi.doMock('../src/jeu/voiture', () => ({ mode: 'foot', driving: -1 }));
    vi.doMock('../src/jeu/reseau', () => ({ remotes: [] })); vi.doMock('../src/net', () => ({ net: { online: false, roster: new Map(), niveauZones: 0 } }));
    const m = await import('../src/jeu/carte');
    const tourner = (t: number) => { const f = images; images = []; f.forEach(q => q(t)); return images.length; };
    const doigt = (type: string, id: number, x: number, y: number) => (el('carte').ec as Record<string, (e: unknown) => void>)[type]({ pointerId: id, clientX: x, clientY: y, preventDefault: () => {}, target: { closest: () => null } });
    const taille = (w: number, h: number) => { for (const e of [el('carte'), toile]) Object.assign(e, { clientWidth: w, clientHeight: h }); fen.resize(); };
    const bouton = (id: string) => (el(id).ec as Record<string, (e: unknown) => void>).pointerdown({ preventDefault: () => {}, stopPropagation: () => {} });
    return { m, taille, bouton, tourner, doigt, toile, body: body.classList as ReturnType<typeof classe>, enAttente: () => images.length };
  };
  it('fermée, elle ne demande aucune image et rend son canevas ; ouverte, une par image', async () => {
    const { m, tourner, toile, enAttente } = await monter();
    expect(enAttente()).toBe(0); m.basculerCarte(); expect(enAttente()).toBe(1); expect(tourner(16)).toBe(1); expect(toile.width).toBe(1334);
    m.basculerCarte(); expect(tourner(32)).toBe(0); expect([toile.width, toile.height]).toEqual([1, 1]);
  });
  it('un doigt déplace, deux pincent ; un doigt encore posé à la fermeture ne reste pas coincé', async () => {
    const { m, doigt } = await monter(); m.basculerCarte(); const v = m.etatCarte().vue;
    doigt('pointerdown', 1, 300, 200); doigt('pointermove', 1, 340, 200); const a = m.etatCarte().vue; expect((v.e - a.e) * v.k).toBeCloseTo(40, 6); expect(a.k).toBe(v.k);
    doigt('pointerdown', 2, 440, 200); doigt('pointermove', 2, 540, 200); expect(m.etatCarte().vue.k / v.k).toBeCloseTo(2, 6);
    m.basculerCarte(); m.basculerCarte(); const n = m.etatCarte().vue; expect(n).toEqual(v);
    doigt('pointermove', 1, 100, 100); expect(m.etatCarte().vue).toEqual(n);
  });
  it('un écran tourné garde le centre et l\'échelle choisis au doigt', async () => {
    const { m, doigt, taille } = await monter(); m.basculerCarte(); const k = m.etatCarte().vue.k;
    doigt('pointerdown', 1, 300, 200); doigt('pointerdown', 2, 340, 200); doigt('pointermove', 2, 420, 200); doigt('pointerup', 1, 300, 200); doigt('pointerup', 2, 420, 200);
    const v = m.etatCarte().vue; expect(v.k / k).toBeGreaterThan(1.5);
    taille(375, 667); taille(667, 375); expect(m.etatCarte().vue).toEqual(v);
  });
  it.each([[true, 0], [false, 1]])('« Réduire les animations » (%s) : tout Paris d\'un coup, sinon en volant', async (reduit, vole) => {
    const { m, bouton, tourner } = await monter(reduit); m.basculerCarte(); tourner(16); const k = m.etatCarte().vue.k;
    bouton('carteVille'); tourner(32); const un = m.etatCarte().vue.k; for (let t = 48; t < 1200; t += 16) tourner(t); const fin = m.etatCarte().vue.k;
    expect(fin).toBeLessThan(k * 0.6); expect(un === fin ? 0 : 1).toBe(vole);
  });
  it('fermée et rouverte dans la même image : une seule boucle', async () => {
    const { m, tourner, enAttente } = await monter(); m.basculerCarte(); m.basculerCarte(); m.basculerCarte();
    expect(enAttente()).toBe(1); expect(tourner(16)).toBe(1); expect(tourner(32)).toBe(1);
  });
  it('un autre monde ou le passage la ferme, et elle ne s\'y ouvre pas', async () => {
    const { m, tourner, body } = await monter();
    for (const c of ['ailleurs', 'passage', 'manege']) { m.basculerCarte(); expect(m.etatCarte().ouverte).toBe(true); body.add(c); expect(tourner(16)).toBe(0); expect(m.etatCarte().ouverte).toBe(false); m.basculerCarte(); expect(m.etatCarte().ouverte).toBe(false); body.remove(c); }
  });
});
