// T381 : ce qu'un lieu doit déclarer pour s'ouvrir derrière un autre (docs/domaines/zones.md, « Chained zones »). Lu par la règle
// `catalogue` du contrôle des lieux et par zones-chaine.test.mjs.
import { boiteAire, deBiais, LOIN_M, sansMurs } from '@shared/zones';

/** Distance entre deux portes d'une même zone au-delà de laquelle l'une part sans qu'on le voie quand l'autre charge (VUE_M +
 *  REGLES.PRES). Plus près, elles doivent se cacher l'une à l'autre, à SEPAREES m au moins (sinon aucune des deux zones ne cède). */
export const ENTRE_PORTES = 210, SEPAREES = 70;
/** Vrai si un joueur à la porte de a voit celle de b (celle-ci sur 8 m de part et d'autre), les bords des aires étant des murs. */
function enVue(zones, a, b) {
  const px = a.x - a.nx * 1.5, py = a.y - a.ny * 1.5; if (deBiais(px, py, b)) return false;
  return [0, 8, -8].some(k => { const dx = b.x - b.ny * k - px, dy = b.y + b.nx * k - py, n = Math.ceil(Math.hypot(dx, dy) / 2);
    for (let i = 1; i < n; i++) if (!zones.some(z => dans(z, px + dx * i / n, py + dy * i / n, 0))) return false; return true; });
}
const dans = (z, x, y, m = 1) => z.aire.map(boiteAire).some(b => { const dx = x - b.x, dy = y - b.y, c = b.ca ?? 1, s = b.sa ?? 0; return Math.abs(dx * c + dy * s) <= b.hw - m && Math.abs(dy * c - dx * s) <= b.hh - m; });
/** Les liens (T500) d'un catalogue : { a, b, x, y, nx, ny }, de la zone `a` vers la zone `b`, qui le déclare. */
export const liens = zones => zones.flatMap(b => (b.liens ?? []).map(l => ({ ...l, a: zones.find(z => z.nom === l.avec), b })));
/** Deux boîtes d'aire ont-elles un point commun (à 2 m près, par points) ? */
const recouvre = (z, q) => q.aire.some(([x, y, hw, hh, a = 0]) => { const c = Math.cos(a * Math.PI / 180), s = Math.sin(a * Math.PI / 180), n = Math.ceil(hw), m = Math.ceil(hh);
  for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const u = hw * (2 * i / n - 1), v = hh * (2 * j / m - 1); if (dans(z, x + u * c - v * s, y + u * s + v * c, 0)) return true; } return false; });
/** `garees(nom)` : vrai si le lieu a des voitures garées prenables. */
export function defautsChaine(zones, garees = () => false) {
  const faux = [], dire = (z, t) => faux.push(`${z.nom} : ${t}`), LIENS = liens(zones);
  const parente = z => zones.find(q => q.nom === z.parent), portesDe = z => [...LIENS.filter(l => l.a && (l.a === z || l.b === z)), ...zones.filter(q => q.parent !== undefined && (q === z || q.parent === z.nom))];
  /** La porte `d`, de la zone p vers la zone z. */
  const porte = (z, p, d) => {
    if (Math.abs(Math.hypot(d.nx, d.ny) - 1) > 1e-4) dire(z, 'direction de porte non normée');
    // une voiture (1 m de rayon) tient des deux côtés de la porte dans l'aire qu'elle quitte et dans celle où elle entre
    if (!dans(p, d.x - d.nx * 1.5, d.y - d.ny * 1.5)) dire(z, `porte hors de l'aire de ${p.nom}`);
    if (dans(p, d.x, d.y)) dire(z, `l'aire de ${p.nom} dépasse sa porte de plus d'un mètre : on y entrerait la barrière dressée`);
    if (!dans(z, d.x - d.nx * 1.5, d.y - d.ny * 1.5) || !dans(z, d.x + d.nx * 2, d.y + d.ny * 2)) dire(z, 'porte hors de son aire (3 m de recouvrement en deçà de la porte)');
  };
  const ecart = (z, d, q, nom) => { const e = Math.hypot(q.x - d.x, q.y - d.y);
    if (e < SEPAREES || (e < ENTRE_PORTES && (enVue(zones, d, q) || enVue(zones, q, d)))) dire(z, `porte à ${Math.round(e)} m de celle de ${nom} : ${ENTRE_PORTES} m, ou ${SEPAREES} m et cachées l'une à l'autre`); };
  zones.forEach((z, k) => {
    if (sansMurs(z) && !z.repli?.length) dire(z, `sansPlace ${z.sansPlace} (${LOIN_M} ou plus : aucun mur) sans repli : la place et ${z.parent} partiraient sans rien à leur place`);
    if (z.parent === undefined) { if (z.fermeture === 'barriere') dire(z, 'fermeture barriere sans parent'); return; }
    const p = parente(z);
    if (!p || zones.indexOf(p) >= k) { dire(z, `parent ${z.parent} absent ou rangé après elle (rang)`); return; }
    if (z.fermeture !== 'barriere' || z.porte !== -2) dire(z, 'fermeture barriere et porte -2 attendues');
    if (z.proto < p.proto) dire(z, `proto ${z.proto} sous celui de ${p.nom} (${p.proto})`);
    // T494 : derrière un lieu à pied, une voiture ne vient pas du parent : il lui faut des voitures garées ou une autre porte carrossable (T500 : un lien aussi)
    if (p.pietons && !z.pietons && !garees(z.nom) && !zones.some(q => q.parent === z.nom && !q.pietons) && !LIENS.some(l => l.a && ((l.a === z && !l.b.pietons) || (l.b === z && !l.a.pietons)))) dire(z, `ouverte aux voitures derrière ${p.nom}, à pied, sans voiture garée ni autre porte carrossable`);
    porte(z, p, z);
    const autres = [...(p.parent === undefined ? [] : [p]), ...zones.filter(q => q !== z && q.parent === z.parent)];
    for (const q of autres) ecart(z, z, q, q.nom);
    let dite = z; while (dite && dite.sansPlace === undefined) dite = zones.find(q => q.nom === dite.parent);
    if (!dite) dire(z, 'sansPlace à déclarer : profondeur d\'où la place ne se voit plus');
  });
  // T500 : les liens. À la porte d'un lien, la place ne se voit d'aucun des deux côtés : elle ne peut pas y apparaître d'un pas à l'autre
  const sansPlaceA = (z, d) => { for (let q = z; q; q = parente(q)) if (q.sansPlace !== undefined && (q !== z || (d.x - q.x) * q.nx + (d.y - q.y) * q.ny > q.sansPlace + 5)) return true; return false; };
  LIENS.forEach((l, i) => {
    const { a, b } = l;
    if (!a) { dire(b, `lien vers ${l.avec}, absent du catalogue`); return; }
    if (a === b) { dire(b, 'lien vers elle-même'); return; }
    if (a.parent === b.nom || b.parent === a.nom || LIENS.some((q, j) => j < i && ((q.a === a && q.b === b) || (q.a === b && q.b === a)))) { dire(b, `plus d'une porte avec ${a.nom}`); return; }
    porte(b, a, l);
    for (const z of [a, b]) {
      for (const q of portesDe(z)) if (q !== l) ecart(b, l, q, q.nom ?? `${q.a.nom} et ${q.b.nom}`);
      if (!sansPlaceA(z, l)) dire(b, `sansPlace de ${z.nom} : la place doit être sortie du dessin à la porte du lien`);
      for (const q of zones) if (q !== z && !portesDe(z).some(d => (d.nom ? [d, parente(d)] : [d.a, d.b]).includes(q)) && recouvre(z, q)) dire(b, `les aires de ${z.nom} et de ${q.nom} se recouvrent sans porte : on y passerait`);
    }
  });
  return faux;
}
