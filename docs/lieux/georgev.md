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

## T624 (27 déc. 2026) : hauteurs réelles, rez-de-chaussée hauts, commerces, trottoirs larges (v3)
Même méthode et mêmes clefs de fiche que `elysees` (T616, T619, T622).
- **Volumes** : `style.fronts`, 30 fronts un par un (15 par côté), corniche 5,75 + 0,95 + 3,2 m par étage : 16,3 à 32,3 m. Étages = niveaux du relevé moins rez-de-chaussée et comble (moins le seul rez-de-chaussée quand le relevé compte le comble à part), 8 au plus ; 13 fronts sans niveaux au relevé : à l'estime, d'après la hauteur notée quand il y en a une. Genres et tons à l'estime, jamais deux voisins pareils.
- **Rez-de-chaussée** : `rdc` 5,6 m, `glace` 3,9 m, `rdc_plat`. **42 commerces** : les 39 du tableau de `docs/details-georgev.md`, plus 3 qui tournent le coin de l'avenue George-V. Pièces dans `commun/boutiques_georgev.py` (33 enseignes neuves, 6 reprises : Tiphaine & Fils, Affleury, Grand'Optique, Banque, Bambin Baleine, Jadis Sports). Un même vrai commerce porte le même nom partout : trois noms du tableau changés pour ceux déjà pris ailleurs, deux pour passer l'essai (un trop proche à l'oreille, un trop court pour se lire).
- **Les deux repères** : la brasserie d'angle (x -1577 à -1607, sud) a store rouge, lettres d'or, deux rangs de tables, et son store continue sur le pavillon bas de l'angle (deux devantures, côté George-V) ; le malletier (x -1658 à -1676, sud) est le front le plus haut du sud (25,9 m, pierre claire), devanture brune à lettres d'or sur l'avenue et sur le flanc George-V. **Limite** : aucune pièce neuve de façade : l'immeuble du malletier reste un immeuble à refends ordinaire, sans tourelle d'angle ni baies Art déco ; les fenêtres de la brasserie n'ont pas leurs stores rouges aux étages (B928 reste ouvert pour ces deux façades).
- **Trottoirs, stationnement, arbres** : `bordures_tenues` [-12,7, 15,1, 1], `garees` "rues" (13 voitures dans les rues de côté, aucune sur l'avenue ; exception `vie-autos`, dernier cinquième vide), `arbres_haut` 15,5, `rideau` 3.
- **Allègement** : `allege` 2, `mobilier_copies`, `blocs_volumes` 1, `blocs_mobilier` 2, `fondre` (volumes dans le relief des boutiques, les deux `murs-ombre` dans leurs `murs-dos` : 30 appels au pire devenus 28), `caches.txt` (1 284 triangles jamais vus sur 41 170, de 16 232 yeux, 5 min).
- **Mesuré** (`node test/lieu.mjs georgev`) : 1 323 012 octets (63 %), 983 499 téléchargés ; **49 342 triangles au pire (82 %) : l'objectif de 48 000 n'est pas tenu, il en reste 1 342 à ôter** ; 28 appels ; textures 20,1 Mio. Avant (v2, relevé de T618) : 43 856 triangles, 22 appels, 16,8 Mio.
- **Vues, mêmes poses, v2 puis v3** (appels, triangles) : 8 m du nord (-1578 ; 24,5) 30 / 71 955 puis 32 / 58 620 ; 8 m du sud (-1592 ; -29,5) 37 / 80 099 puis 35 / 59 334 ; axe (-1480 ; -3) 36 / 71 741 puis 45 / 79 953 ; angle George-V (-1640 ; -12) 40 / 73 368 puis 47 / 78 358 ; (-1628 ; -20) vers la place 73 / 171 532 puis 81 / 166 648.
- **Sans effet ici** (paquet identique à l'octet) : `terrasses`, `portee`, `perces`. `allege` 3 aplatit les étages (relief ôté de 2) : écarté. Leviers non essayés : rangs de tables de la brasserie, candélabres proches (21 × 92 triangles), rideau des platanes (5 130).
- **B927, pas résolu** : aux coins de l'avenue George-V, 13 cases d'arrêt sans dessin au lieu de 3 : onze en travers de la moitié ouest de la bouche (-1644 ; -36,4), apparues avec les trottoirs larges (exception `marche-mur-invisible` portée de 3 à 13).
- **Essais** : `t553-commerces.test.mjs` lit les 42 commerces dans le paquet (enseigne entière, rien devant le nom à 8 m, glace et fond, deux voisines différentes) et passe le tableau aux essais de noms ; il a fait déplacer deux enseignes cachées et changer deux noms.
- **Non vérifié** : teintes, genres et vitrines à l'estime, aucune photo regardée ; aucun nom cherché au registre ; écorce des platanes (photo non téléchargeable ici, repli du constructeur) ; trous de `caches.txt` cherchés sur cinq vues avec le fichier de l'avant-dernière construction (1 272 triangles), pas revus après la dernière ; coût par image ; rien sur iPhone ; aucune suite de rendu. Les autres paquets à constructeur `brouillon` n'ont pas été rebâtis après la ligne d'import ajoutée à `commun/brouillon.py`.
