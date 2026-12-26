// T361 : défauts vrais et connus des lieux. `max` : la valeur mesurée le 25 déc ; la règle échoue si elle la dépasse, et l'essai
// échoue aussi sur une ligne devenue inutile (défaut corrigé : la retirer).
export const EXCEPTIONS = [
  { zone: 'tuileries', regle: 'marche-poches', max: 1166.9, raison: 'enclos fermés par des solides, hors des pelouses déclarées (le plus grand en (220, -61), 830 m²) ; non vérifiés un à un' },
  // toutes ces poses sont contre l'église (y > 472) ; 19,2 pour mille avec la caméra d'avant T160 (6 m, 2,9 m), mêmes endroits
  { zone: 'madeleine', regle: 'camera-masse', max: 34.9, raison: 'T563 : 34,8 avec les poses de plus entre les arceaux, où l\'on va prendre un vélo ; dos à l\'église, la caméra est dedans ; elle s\'ouvre jusqu\'au plan du joueur, mais au-delà ses murs vus de dos ne se dessinent pas : dessous de corniche et bandeaux flottent en haut à gauche (B778)' },
  // T556 : les mêmes poses qu'avant le découpage (919 en tout contre 932), rapportées aux seules poses de la place
  { zone: 'madeleine', regle: 'camera-coupe', max: 47.1, raison: 'troncs et bord des façades des deux derniers mètres de la rue, au début de la place : 39,2 pour mille quand la rue était dans le même lieu' },
  { zone: 'madeleine', regle: 'raccord', max: 50, raison: 'maison d\'angle de l\'ouest (443 à 455), quatre étages au relevé, sous le faîte moyen du lointain : un seul mur commun ici, 3 % quand la rue était dans le même lieu' },
  // T454 : hors du jeu ; à retirer au raccord, quand l'aire du boulevard ira jusqu'à cette porte
];
