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
  { zone: 'rondpoint', regle: 'raccord', max: 100, raison: 'T618 : les îlots de `rondpoint-loin` (x -900 à -782, et -900 à -700 au sud), tirés tels quels de la ville lointaine pour que rien ne change vu de la place, ne suivent pas les fronts du relevé (5,25 m en plan, 9,1 m au faîte, 12 tronçons sur 12) ; ils sont à plus de 330 m quand le lieu les remplace. B936' },
  { zone: 'georgev', regle: 'vie-autos', max: 1, raison: 'T624, comme `elysees` (T619, propriétaire) : l\'avenue n\'a pas de stationnement ; les voitures garées sont dans les rues de côté, la dernière (rues Balzac et Galilée) à 311 m de la porte, aucune au-delà' },
  { zone: 'etoile', regle: 'vie-autos', max: 1, raison: 'T683 (B987) : plus de voitures garées au milieu de l\'anneau, où deux d\'entre elles barraient l\'axe de l\'Arc aux piétons ; il en reste sur l\'avenue et au bord de l\'anneau côté ouest, aucune dans le cinquième de l\'Arc lui-même (150 à 225 m de la porte)' },
  { zone: 'rondpoint', regle: 'budget-appels', max: 41, raison: 'T685, accord du propriétaire, 27 déc. (46 appels au plus par lieu pour cette PR) : la barrière `porte-elysees` et les six maillages `loin-elysees-*` de la porte ouest, cachés dès qu\'`elysees` se montre' },
  { zone: 'elysees', regle: 'vie-autos', max: 1, raison: 'T619 (propriétaire) : l\'avenue n\'a pas de stationnement ; huit voitures garées dans les rues de côté seulement, la première à 158 m de la porte' },
];
