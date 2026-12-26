// T361 : défauts vrais et connus des lieux. `max` : la valeur mesurée le 25 déc ; la règle échoue si elle la dépasse, et l'essai
// échoue aussi sur une ligne devenue inutile (défaut corrigé : la retirer).
export const EXCEPTIONS = [
  { zone: 'tuileries', regle: 'marche-poches', max: 1166.9, raison: 'enclos fermés par des solides, hors des pelouses déclarées (le plus grand en (220, -61), 830 m²) ; non vérifiés un à un' },
  // toutes ces poses sont contre l'église (y > 472) ; 19,2 pour mille avec la caméra d'avant T160 (6 m, 2,9 m), mêmes endroits
  { zone: 'royale', regle: 'camera-masse', max: 24.2, raison: 'dos à l\'église, la caméra est dedans ; elle s\'ouvre jusqu\'au plan du joueur, mais au-delà ses murs vus de dos ne se dessinent pas : dessous de corniche et bandeaux flottent en haut à gauche (B778)' },
  // T454 : hors du jeu ; à retirer au raccord, quand l'aire du boulevard ira jusqu'à cette porte
  { zone: 'augustin', regle: 'catalogue', max: 1, raison: 'sa porte est 67 m à l\'ouest du carrefour de la rue Tronchet, où l\'aire de `haussmann` ne va pas encore' },
  { zone: 'louvre', regle: 'vie-autos', max: 4, raison: 'la cour Napoléon est à pied : voitures garées sur la place du Carrousel seulement, les deux premiers cinquièmes' },
  { zone: 'louvre', regle: 'raccord', max: 100, raison: 'le Louvre lointain (T495) n\'a ni terrasse ni pyramides et suit l\'axe du jeu, pas celui du palais (5°) ; `carrousel`, d\'où l\'on vient, le cache déjà' },
  { zone: 'rohan', regle: 'raccord', max: 20, raison: 'le pavillon de Rohan du Louvre lointain (T495) a des dômes de 24 m en retrait que l\'aile de ce paquet, au relevé, n\'a pas ; le nord de la rue, lui, est au même plan' },
  // T498 : hors du jeu ; à retirer au raccord (T499), quand `louvre` dessinera le pavillon côté Napoléon
  { zone: 'carree', regle: 'raccord', max: 100, raison: 'un seul tronçon comparé : le flanc du pavillon de l\'Horloge du Louvre lointain (T495) n\'a pas de pendant dans ce paquet, qui ne le bâtit que côté cour' },
];
