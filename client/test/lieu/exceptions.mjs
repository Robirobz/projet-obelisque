// T361 : défauts vrais et connus des lieux. `max` : la valeur mesurée le 25 déc ; la règle échoue si elle la dépasse, et l'essai
// échoue aussi sur une ligne devenue inutile (défaut corrigé : la retirer).
export const EXCEPTIONS = [
  { zone: 'garnier', regle: 'marche-mur-invisible', max: 21, raison: 'T624 : 5 m d\'arrêt sans dessin à 1,2 m en (449,4 ; 877,1), où le bord de la terrasse du café croise l\'ancien bord de l\'aire, côté chaussée ; cause non trouvée. T625 : 11 cases au dos de la banque, en (400,9 ; 1069,4) et (410,6 ; 1066,6) : ce mur est celui d\'`opera`, ou de la vue `repli-*` quand il est absent, que le contrôle du lieu seul ne compte pas' },
  { zone: 'opera', regle: 'marche-mur-invisible', max: 1, raison: 'T625 : une case au coin du bras de la rue Scribe, en (284,9 ; 1079,9) : le dernier panneau de la barrière du boulevard s\'arrête 0,7 m avant le bord du bras' },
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
];
