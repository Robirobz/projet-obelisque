# George-V (`georgev`, T614) : premier brouillon

Relevé et commerces : `docs/details-georgev.md`. Fiche : `tools/lieux/georgev/fiche.json` (rang 22, proto 10, `horsJeu`, x -1465 à -1890, `repere` [-1465, -3, 180] : y local vers l'Étoile, x local vers le nord ; style `rue`).

## Mesuré au 27 déc. (`node test/lieu.mjs georgev`, paquet v1)
- 1 490 796 octets sur 2 097 152 (71 %) ; 1 111 266 téléchargés sur 1 600 000.
- 43 890 triangles au pire sur 60 000 (73 %) ; 22 appels sur 40 ; textures 16,8 Mio sur 24. Reste pour la vue lointaine de l'Étoile : 16 110 triangles et 18 appels (demandé : 3 000 et 11).
- `vie` : 150 passants, 44 voitures garées, à pied jusqu'à 424 m de la porte.
- Réglages d'allègement : `allege` 1, `terrasses` 3, `pas_bornes` 12, `sol` 576 × 1408. `relief` 1.5 tombait à 20 840 triangles, façades presque plates : écarté.

## Limites
- `parent` `elysees`, `sansPlace` 0, toujours `horsJeu` : manquent `voisin` et `repli` (la vue de chaque lieu dans l'autre, `fiche.md`) avant de l'ouvrir.
- Aire en boîtes : 3 cases de « mur invisible » aux coins de l'avenue George-V, en exception (B927).
- Façades du brouillon (ordonnance générique) : aucune enseigne, aucun notable dessiné (B928). 
- Aucune suite de rendu, rien vu sur iPhone. Cinq vues logicielles regardées (`--court`).

## T618 (27 déc.), paquet v2 : l'axe ouvert et la chaussée pavée
- **Plus d'immeuble en travers de l'avenue à x -1890** : `sans_bout` "n" (bord du cadre du côté de l'Étoile, y local 425). L'aire y reste fermée par ses bornes ; derrière, l'horizon peint, puis `etoile` une fois chaîné.
- **L'Arc dans l'axe, à sa taille** : la carte de l'horizon peint de la place (`poserArc`, `docs/domaines/decor.md`) est à sa vraie place : 4,3° de haut à la porte (x -1465), 12° à x -1889. `etoile` la replie en nommant `arc-loin` dans son `remplace`.
- **Chaussée pavée** : `paves` [-12, 425] ne pavait rien (dans un lieu à `repere` ses bornes se lisent en mètres du jeu, avec |x| < 15 : jamais vrai ici). Ôté : le pavé suit le relevé, comme dans `elysees`. Le sol taché, sans pavés, était cet enrobé sous l'ombre des arbres.
- **Mesuré** (`node test/lieu.mjs georgev`) : 1 327 604 octets (63 %), 987 955 téléchargés ; 43 856 triangles au pire, 22 appels, textures 16,8 Mio. Vues : 35, 36 et 29 appels vers l'Étoile à x -1490, -1700, -1860 ; 69 vers la place à x -1700.
- Le paquet v1 livré ne se rebâtissait pas à l'octet (1 490 960 octets au lieu de 1 490 796, avant toute modification) : bâti avant une fusion de `tools/lieux/commun/`. `rondpoint` v1, lui, se rebâtissait à l'octet.
