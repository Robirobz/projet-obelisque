// Le couloir d'une course dégagé dans un lieu (T735) : ce qui se démonte (arbres, bancs, lampadaires, feux, potelets, bornes,
// corbeilles, voitures garées) quitte le paquet fraîchement lu, avant son chantier. Rien n'est ajouté, donc rien de plus à dessiner ;
// le lieu ordinaire, lui, se recharge entier une fois la course finie (zones.ts : `garderZones`). Pur, testé sur les vrais paquets.
import { POSE, type MailleZone, type PaquetZone } from './paquet';

/** Ce qu'une ville démonte pour une course ; façades, kiosques, terrasses, bassins et monuments n'y sont pas. */
export const DEMONTABLES = new Set(['potelet', 'arbre', 'borne', 'reverbere', 'feu', 'corbeille', 'banc'].map(t => `zone-${t}`));
/** Autour d'un objet retiré : son feuillage, ou ses pièces fondues dans un maillage commun (m). */
const HOUPPIER = 3.6, PIECE = 1.1, GRANDE = 8;

/** `distance` : à l'axe du couloir ; `bande` : ce que couvrent la piste et ses barrières ; `large` : jusqu'où un objet gêne (demi-largeurs, m). */
export function deblayer(p: PaquetZone, distance: (x: number, y: number) => number, bande: number, large: number): void {
  const pris = (x: number, y: number) => distance(x, y) < large;
  const otes = p.sim.solides.filter(s => DEMONTABLES.has(s.tag) && pris(s.x, s.y));
  if (otes.length) { const o = new Set(otes); p.sim.solides = p.sim.solides.filter(s => !o.has(s)); }
  for (const i of p.inst) {
    const q: number[] = [];
    for (let k = 0; k < i.poses.length; k += POSE) if (!pris(i.poses[k], -i.poses[k + 2])) for (let j = 0; j < POSE; j++) q.push(i.poses[k + j]);
    if (q.length < i.poses.length) i.poses = new Float32Array(q);
  }
  p.inst = p.inst.filter(i => i.poses.length > 0);
  p.vie.garees = p.vie.garees.filter(g => !pris(g[0], g[1]));
  p.vie.mobilier = p.vie.mobilier.filter(m => !pris(m[1] as number, m[2] as number));
  const arbres = otes.filter(s => s.tag === 'zone-arbre'), pieces = otes.filter(s => s.tag !== 'zone-arbre');
  for (const m of p.mailles) {
    if (m.modele || !m.nom.startsWith(`${p.nom}-`)) continue;
    if (m.mat === 'z-feuilles') tailler(m, distance, bande, arbres, HOUPPIER); else if (m.mat === 'vcFlat') tailler(m, distance, bande, pieces, PIECE);
  }
}
/** Retire d'un maillage ses triangles au-dessus de la bande, ou à moins de `r` m d'un objet retiré. */
function tailler(m: MailleZone, distance: (x: number, y: number) => number, bande: number, otes: readonly { x: number; y: number }[], r: number): void {
  const a = m.att.position.a, idx = m.idx;
  const garde = (k: number): boolean => {
    const i = idx[k] * 3, j = idx[k + 1] * 3, l = idx[k + 2] * 3, x = (a[i] + a[j] + a[l]) / 3, y = -(a[i + 2] + a[j + 2] + a[l + 2]) / 3;
    if (Math.max(a[i], a[j], a[l]) - Math.min(a[i], a[j], a[l]) > GRANDE || Math.max(a[i + 2], a[j + 2], a[l + 2]) - Math.min(a[i + 2], a[j + 2], a[l + 2]) > GRANDE) return true;
    if (distance(x, y) < bande) return false;
    for (const s of otes) if ((x - s.x) ** 2 + (y - s.y) ** 2 < r * r) return false;
    return true;
  };
  const suite = (de: number, a2: number): number[] => { const q: number[] = []; for (let k = de; k < a2; k += 3) if (garde(k)) q.push(idx[k], idx[k + 1], idx[k + 2]); return q; };
  // les bouts qu'une annexe remplace (`coupes`) sont rangés à la fin : chacun garde son compte
  let de = idx.length - (m.coupes ?? []).reduce((n, c) => n + c[1] * 3, 0);
  const tout = suite(0, de);
  if (m.coupes) m.coupes = m.coupes.map(([cle, n]): [string, number] => { const q = suite(de, de += n * 3); tout.push(...q); return [cle, q.length / 3]; });
  if (tout.length === idx.length) return;
  m.idx = idx instanceof Uint32Array ? new Uint32Array(tout) : new Uint16Array(tout); m.tri = tout.length / 3;
}
