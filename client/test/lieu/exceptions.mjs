// T361 : défauts vrais et connus des lieux. `max` : la valeur mesurée le 25 déc ; la règle échoue si elle la dépasse, et l'essai
// échoue aussi sur une ligne devenue inutile (défaut corrigé : la retirer).
export const EXCEPTIONS = [
  { zone: 'tuileries', regle: 'marche-poches', max: 1166.9, raison: 'enclos fermés par des solides, hors des pelouses déclarées (le plus grand en (220, -61), 830 m²) ; non vérifiés un à un' },
  // T499 : sa façade la plus proche est à 450 m du joueur quand il ouvre : 3,5 m d'écart y font trois points d'écran
  { zone: 'carrousel', regle: 'raccord', max: 76.5, des: 580, maxAvant: 0, raison: 'au-delà de 580 m de la porte (cour Napoléon) seulement : le Louvre lointain (T495) n\'a ni terrasse ni pyramides ; la vue du palais tirée du paquet `louvre` le remplace dès que `carrousel` ouvre' },
  { zone: 'louvre', regle: 'vie-autos', max: 4, raison: 'la cour Napoléon est à pied : voitures garées sur la place du Carrousel seulement, les deux premiers cinquièmes' },
  { zone: 'galerie', regle: 'raccord', max: 20, raison: 'le Louvre lointain (T495, recalé par T503 : même ligne à 0,25 m, même corniche) n\'a ni les pavillons en avant-corps du quai ni les socles et corniches en relief, que la règle prend pour le mur le plus proche' },
  { zone: 'rohan', regle: 'raccord', max: 20, raison: 'le pavillon de Rohan du Louvre lointain (T495) a des dômes de 24 m en retrait que l\'aile de ce paquet, au relevé, n\'a pas ; le nord de la rue, lui, est au même plan' },
  // toutes ces poses sont contre l'église (y > 472) ; 19,2 pour mille avec la caméra d'avant T160 (6 m, 2,9 m), mêmes endroits
  { zone: 'madeleine', regle: 'camera-masse', max: 34.9, raison: 'T563 : 34,8 avec les poses de plus entre les arceaux, où l\'on va prendre un vélo ; dos à l\'église, la caméra est dedans ; elle s\'ouvre jusqu\'au plan du joueur, mais au-delà ses murs vus de dos ne se dessinent pas : dessous de corniche et bandeaux flottent en haut à gauche (B778)' },
  // T556 : les mêmes poses qu'avant le découpage (919 en tout contre 932), rapportées aux seules poses de la place
  { zone: 'madeleine', regle: 'camera-coupe', max: 47.1, raison: 'troncs et bord des façades des deux derniers mètres de la rue, au début de la place : 39,2 pour mille quand la rue était dans le même lieu' },
  { zone: 'madeleine', regle: 'raccord', max: 50, raison: 'maison d\'angle de l\'ouest (443 à 455), quatre étages au relevé, sous le faîte moyen du lointain : un seul mur commun ici, 3 % quand la rue était dans le même lieu' },
  { zone: 'pepiniere', regle: 'vie-autos', max: 3, raison: 'T585 : la rue de la Pépinière est à couloirs de bus, sans stationnement ; voitures garées rue de Rome et rue de l\'Arcade seulement' },
  // T609 (`docs/lieux/rues-liaison.md`, « Décision après T601 ») : un lieu à plusieurs portes peut passer 40 appels au pire endroit, 55 au plus, tant que chaque vue
  // mesurée à ses portes reste sous 150 appels et 350 000 triangles. La règle additionne les vues lointaines de tous ses voisins, que le jeu ne dessine pas avec leurs lieux
  { zone: 'madeleine', regle: 'budget-appels', max: 46, raison: '39 maillages et lots du paquet, 7 de l\'annexe du boulevard Malesherbes ; les vues de remplacement de la rue Tronchet (7) et de la rue Royale (8) ne se dessinent pas quand ces rues sont là' },
  // T673 (`rues-liaison.md`, « sansPlace à la porte ») : vu des deux côtés de la porte, en (-60 ; 514,3) et (-70,3 ; 522,8), tourné vers la rue Royale
  { zone: 'malesherbes', regle: 'catalogue', max: 1, raison: 'sansPlace de madeleine à la porte du lien : vers la rue Royale, les façades de la place de la Madeleine ferment la vue des deux côtés de la porte, rien de la Concorde ne s\'y voit paraître ni partir (112 puis 84 appels) ; reste la grue de l\'horizon de la place, au-dessus du boulevard' },
  { zone: 'augustin', regle: 'budget-appels', max: 43, raison: '36 du paquet, 6 de l\'annexe du boulevard Malesherbes, dont ses houppiers et ses troncs (2) : sans eux le boulevard lointain était nu ; T679 : 1 pour la barrière de la rue de la Pépinière, à moins de 43 m de sa porte' },
];
