// T1060 — interrupteur d'ESSAI « heure dorée », lu une seule fois au chargement dans l'adresse de la page.
// Sans paramètre : rien n'est allumé et le jeu est celui d'avant, constante pour constante (`t1060.test.ts`).
// `?doree=1` allume les cinq améliorations ; `?doree=lumiere,brume` seulement celles-là. Elles ne touchent que le jour : la nuit
// du festival et Noël gardent leurs valeurs. L'interrupteur sert à juger sur le même build (captures, iPhone) et disparaîtra :
// adoptée, une amélioration garde ses valeurs dorées et perd son `DOREE.x ? … : …` ; refusée, elle perd les deux.
export const PARTS_DOREE = ['lumiere', 'brume', 'ciel', 'gens', 'facades'] as const;
export type PartDoree = typeof PARTS_DOREE[number];
export type Doree = Record<PartDoree, boolean>;

/** Lit `doree` dans la partie « ?… » d'une adresse : absent, vide ou `0` = tout éteint ; `1` ou `tout` = tout allumé ; sinon une
 *  liste de noms séparés par des virgules (un nom inconnu est ignoré). */
export function lireDoree(recherche: string): Doree {
  const v = new URLSearchParams(recherche).get('doree') ?? '', tout = v === '1' || v === 'tout', noms = v.split(',');
  return Object.fromEntries(PARTS_DOREE.map(p => [p, tout || noms.includes(p)])) as Doree;
}
export const DOREE: Doree = lireDoree(typeof location === 'undefined' ? '' : location.search);
