# Rue de Maubeuge, de s 678 au carrefour Magenta / Dunkerque et au-delà (lieu `maubeuge3`)

Cinquième des six lieux (`maubeuge.md`), de la porte de `maubeuge2` (1095,8 ; 2220,4) au bout de son aire (1355,4 ; 2558,6), porte de `maubeuge4`. Environ 435 m. Relevé : `../details-maubeuge-nord.md`.

## T655, fiche et premier paquet (27 déc.)

**Hors jeu** (`horsJeu`) jusqu'au raccord avec `maubeuge2`, étape à part.

- `croisee`, repère au cap de la fin de `maubeuge2` (50°) ; recouvrement de 3 m.
- Trois boîtes : la rue droite (362 m), le carrefour (élargi à l'ouest), puis le tronçon vers le nord tourné de 18° à gauche (le relevé, au lieu des 15° d'une ligne droite entre les portes).
- Hauteurs : `etages` sur 79 immeubles du relevé d'après la hauteur à la gouttière BD TOPO (`data.geopf.fr`, 27 déc., non commité), moyenne pondérée par recouvrement, `n = arrondi((h - 4,3) / 3,1) + 1`. Non comparé après construction.
- Sens : le relevé OpenStreetMap donne la rue en sens unique vers le sud jusqu'au carrefour (couloir de bus à droite, soit à l'ouest), ce qui contredit « nord [V] » de `details-maubeuge-nord.md`. Profil de `maubeuge2` : couloir bus et vélo sans séparateur à l'ouest, voitures garées à l'est. Au nord du carrefour, garées des deux côtés.
- Saint-Vincent-de-Paul et la gare du Nord : non vus aux poses essayées (`notables.json`), donc pas de volume.
- Vérifié par `lieu.mjs maubeuge3 --neuf` : tout OK, aucun ATTENTION. 1 257 964 octets (60 %), 938 854 téléchargés, 32 077 triangles au pire (53 %), 22 appels (55 %), 16,7 Mio de textures (70 %). Vues : 30 à 46 appels, 48 000 à 84 000 triangles. Restent libres les 3 000 triangles et 11 appels de la vue lointaine de `maubeuge4`.

**Vu** : rez-de-chaussée répétés (mêmes vitrines et arcades) ; carrefour très nu (ni îlot central visible, ni terre-plein, ni mobilier propre) ; barrières de chantier en travers des rues de côté.

**Reste** : façades d'après photos et commerces (dont le théâtre du carrefour), îlot et marquages du carrefour, kiosque, grille, jardinières, comparaison des largeurs avec le relevé, raccord (`porte-maubeuge3` dans `maubeuge2`, vues lointaines, retrait de `horsJeu`).

**Pas vérifié** : hauteurs en jeu contre l'IGN, carte, iPhone, temps d'image, suite de rendu.

## T655, étape 2 : volumes, lumière, sol (27 déc., paquet v2)

Toujours **hors jeu**. Constructeur `magenta` (`commun/magenta.py`, sous-classe de la croisée ; aucun outil commun modifié). Champs : `fiche.md`, « Carrefour ».

- **Carrefour.** Les trois refuges du plan de la Ville (îlot central, terre-pleins de Magenta à l'ouest et à l'est) en granit clair à joints, un poteau blanc à disque bleu à chaque bout (6). Colonne d'affichage nue à l'angle sud-est (concession du plan de voirie, vue sur deux photos Panoramax de juillet 2024). Peinture : files de Magenta sur ses deux approches (tirets à 3,1 m de l'axe, ligne continue des couloirs à 6,2 m), deux lignes d'arrêt sur Magenta, celle du couloir à contresens de la rue, traversée cyclable verte bordée de tirets le long du passage sud (photo). Usure : traces de roues le long de Magenta, 16 reprises d'enrobé, film gras aux deux arrêts.
- **Déjà là en v1**, vu sur le plan : les passages du relevé autour du carrefour, et les arbres de la Ville (`arbres_releve`) : platanes de 21 à 24 m et ormes de Magenta, dessinés avec le modèle du platane.
- **Jardinières** : 4 fosses basses à bordure de granit côté est (s 266, 294, 310, 342), là où le trottoir garde 2,9 m entre bordure et mur ; le relevé en voit de s 208 à 365 sans les compter.
- **Kiosque** : aucun. Celui du relevé (vers y 2285, soit s 84) n'a pas de concession au plan de voirie à cet endroit, et son côté n'est pas noté.
- **Hauteurs** contre la BD TOPO après construction (gouttière, `data.geopf.fr`, 27 déc., non commité ; IGN lu 3 à 8 m derrière chaque front) : en v1, 49 fronts, écart absolu moyen 2,46 m, 13 au-delà de 1,6 m, 9 au-delà de 3,1 m. Six immeubles recalés par `etages` (s 95 O, 255 O, 284 E, 340 O, 350 E, 395 E), là où l'IGN dit la même hauteur à 3 et à 8 m. En v2 : 49 fronts, écart absolu moyen 2,06 m, 6 au-delà de 1,6 m, 3 au-delà de 3,1 m, pire 19,00 m. Non recalés : trois fronts à 4,3 m au nord-est (s 382 à 393, x 34 à 39), où l'IGN lu derrière donne 23,3 m (immeuble bas du relevé ou erreur d'étiquette : à voir sur photo) ; s 427 O (16,7 m bâtis, IGN 19,7) ; s 208 et 257 O (22,9 m bâtis, IGN 21,0 et 20,9).
- **Saint-Vincent-de-Paul** : pas de volume. Calcul à plat sur les toits de la BD TOPO : depuis l'axe, de s 360 à s 374 seulement, rien ne coupe la ligne vers les tours (47,9 et 47,2 m, à 200 à 216 m). Deux photos Panoramax du 17 juillet 2024, prises à 7 et 8 m de ce point et tournées vers elle (azimuts 163 et 190 degrés, cap calculé 185,5) : un immeuble d'angle à café, une colonne et les arbres ; l'église n'y est pas. Le calcul et la photo se contredisent : non tranché, et la v1 ne la voyait pas non plus en jeu.
- **Sens de circulation** corrigé dans `../details-maubeuge-nord.md` : sud jusqu'à Magenta.
- **Teintes** lues sur la planche des captures (rendu logiciel, soleil ; zones choisies à l'œil, vignettes JPEG) : pierre à l'ombre (167, 160, 148) contre (154, 139, 119) au relevé ; pierre au soleil (175, 164, 146) contre (232, 221, 200) ; enrobé au soleil (75, 66, 68) contre (110, 98, 92) ; zone la plus sombre de la chaussée (71, 62, 66), sans valeur au relevé. Rien de corrigé.
- **Toits, angles** : rien de changé. Vu : un volume beige sans façade au nord-est du carrefour (vue 1328,2 ; 2509,7 ; cap -40).

**Mesuré** (`lieu.mjs`), v1 puis v2 : 1 257 964 puis 1 277 420 octets (+19 456 ; 953 260 téléchargés) ; 32 077 puis 32 766 triangles au pire (+689) ; 22 appels, 16,7 Mio de textures, inchangés ; 15 matériaux dérivés, 0 écart. Six vues à la caméra du jeu, les mêmes avant et après : 35, 35, 35, 33, 52, 49 appels devenus 35, 35, 34, 34, 52, 46 ; 50 307 à 92 677 triangles devenus 49 571 à 94 462.

**Reste** :
- B966, façades : le volume beige nu au nord-est du carrefour et les trois fronts à 4,3 m.
- B967, carrefour : flèches et pictogrammes au sol, arceaux à vélos et panneau du refuge sud-est, lampadaires à crosse de Magenta, kiosque de s 84 (côté à relever), jardinières à compter sur photo.
- Le milieu du carrefour reste un grand enrobé nu à la caméra du jeu : la peinture ajoutée est sur les approches.

**Vu après** (deux vues de plus, 1328,5 ; 2497,7 ; cap 230 et 1320,8 ; 2504,1 ; cap 147) : le passage sud et sa bande verte, la colonne, les poteaux ; les files de Magenta ne se distinguent pas derrière la barrière qui ferme le boulevard ; le disque des poteaux est trop grand ; l'enrobé reste plus sombre et plus violet que le relevé.

**Pas vérifié** : les lignes d'arrêt et l'usure de près ; l'essai `t655-carrefour` rouge sur le paquet v1 ; nuit ; temps d'image ; iPhone ; suite de rendu. La construction a tenté un téléchargement refusé (`dl.polyhaven.org`), sans effet lu sur le paquet.

## T655, étape 3 : façades, commerces, fin du carrefour (27 déc., paquet v3)

Toujours **hors jeu**. Relevé et état des noms : `commerces.md`, « Maubeuge nord ». Aucun outil commun touché hors `commun/magenta.py`, le constructeur de ce lieu.

- **Noms** : les 33 noms sans marque du lieu cherchés sur le web (41 recherches en quatre envois, nom et métier seuls), sept remplacés dont trois par un nom de métier (`commerces.md`). Registre des marques non consulté.
- **41 devantures** depuis la fiche (`style.boutiques`, 39 clefs ; `banque` et `pharmacie`, clefs communes, une fois chacune). Côté pair, du sud au nord : Aux Grelots, Café du Lamantin, La Myrtille Toquée, Bistrot du Tamanoir, Banque ; La Table aux Dominos, Le Héron de Kyoto, Le Fournil du Hanneton ; Pizzeria, Hôtel, Le Fenugrec Rieur, Télé-Colombe, La Fleur de Tamarin, La Cocotte Siffleuse ; Mademoiselle Fairouline ; Pressing du Wombat, Les Boucles de Kandake, Pharmacie, Le Balthazin. Côté impair : Les Soixante Énigmes, Le Siphon Couronné, La Cave aux Lucioles, Bel Écho ; La Libellule de Jade, Pharmacie ; Agence des Faubourgs Neufs, Pressing Cadence, Le Teint d'Aurore, La Pistache Rieuse ; Salon Mistigri, La Nacre Mutine, Le Zaatar Funambule, Sylvestria ; La Fourchette Ravie, Hôtel des Girouettes, Spa du Galet Tiède, La Gerbe Fière, Le Chevreau Noir. Au nord du carrefour : Croisette Ville et Dépannage Ménager (est), Aux Deux Quais (ouest).
- **Place** : `[côté, début, fin, clef]` le long de la rue droite, `[[x, y], longueur, clef]` au nord. Le point du relevé est le milieu de l'immeuble : l'essai demande 8 m le long du mur en plus de la demi-devanture, 18 m en profondeur.
- **Teintes** : deux viennent du relevé (Aux Deux Quais : store rouge, lettres cursives blanches ; Croisette Ville : bandeau blanc, lettres vertes) ; les autres choisies par métier, aucune mesurée.
- **Devantures** : celles de `boutiques.py` ; 5 vitrines à 1,3 m, 11 à 0,9 m, 25 à 0,62 m ; quatre stores ; `terrasses` 0. Le Balthazin et la pharmacie du côté pair (clef `pharma-m3`, enseigne commune) n'ont pas de porte : au milieu de leur baie de porte, le bord de l'aire arrêtait à plus de 1,2 m de tout dessin (règle `marche-mur-invisible`, 2 cases, 0 ensuite).
- **Façades** : `voisines_distinctes`, `fronts_par_immeuble`, `angles_arrondis`, `variantes`, `rdc_sobre` allumées. Coût de chacune, mesuré en rebâtissant sans elle (total du paquet, instances comprises, sur un état à 43 commerces) : `variantes` 1 573 triangles, `fronts_par_immeuble` 1 463, `angles_arrondis` 142 ; `rdc_sobre` en retire 436.
- **B966** : trois points d'`etages` (7 niveaux) dans l'immeuble bas du nord-est ; ses trois fronts passent de 7,5 m à moins d'un demi-étage des 23,3 m de l'IGN (essai). Sur la vue (1328,2 ; 2509,7 ; cap -40), le volume beige nu a une façade. Non vu sur photo : immeuble bas du relevé ou erreur d'étiquette reste ouvert, l'IGN a tranché.
- **Carrefour** (`fiche.md`, « Carrefour ») : disque des poteaux de refuge de 0,26 à 0,15 m de rayon ; 6 flèches peintes (couloir à contresens avant le carrefour, tronçon nord, quatre sur les approches de Magenta ; deux refusées sur les files de rive, hors chaussée) ; 2 vélos peints à chevrons (tronçon nord, traversée verte ; ceux de la rue étaient déjà peints par le profil) ; 4 lampadaires à crosse de 7,8 m sur 6 demandés (deux refusés rive nord) ; 5 arceaux à l'angle sud-est.
- **Enrobé** (planches de captures, rendu logiciel, mêmes zones avant et après) : au soleil il était déjà à (109, 98, 96), soit le relevé (110, 98, 92) ; les (75, 66, 68) de l'étape 2 étaient une zone à l'ombre, (77, 69, 71) ici. Un gain de 1,42 ; 1,44 ; 1,32 donnait (199, 187, 160) et effaçait passages et vélos peints : la texture du sol module, elle ne se lit pas telle quelle. Gardé : 1,05 ; 1,05 ; 1,0, soit (119, 110, 100) au soleil et (81, 75, 72) à l'ombre, le bleu repassé sous le vert. Le gain monte de 0 à plein entre y 20 et 110 et redescend entre y 402 et 428, sans marche aux portes.
- **Théâtre du carrefour** : non dessiné. Il est à 54 m à l'est de l'axe, hors du cadre bâti (48 m), à 44 m du point jouable le plus proche. Une devanture à son nom du jeu, essayée sur le mur qui ferme la rue de Dunkerque, ne se distinguait pas à la caméra du jeu : retirée. `notables.json` : « pas visible ».
- **Saint-Vincent-de-Paul** : non dessinée, décidé d'après les deux photos de 2024 (`notables.json`).

**Mesuré** (`lieu.mjs`), v2 puis v3 : 1 277 420 puis 1 607 848 octets (+330 428 ; 1 200 421 téléchargés) ; 32 766 puis 46 567 triangles au pire (+13 801, soit **801 au-dessus des 13 000 de l'étape**) ; 22 puis 26 appels ; 16,7 puis 19,8 Mio de textures ; 15 puis 18 matériaux dérivés, 0 écart. Restent libres 13 433 triangles et 14 appels (réserve de `maubeuge4` tenue). Neuf vues à la caméra du jeu, les mêmes avant et après : (1134.4 ; 2266.4 ; cap 140) 27 puis 32 appels, 49384 puis 63074 triangles ; (1131.3 ; 2268.9 ; cap 140) 27 puis 32 appels, 49384 puis 63074 triangles ; (1224.4 ; 2373.6 ; cap -40) 33 puis 38 appels, 61353 puis 74553 triangles ; (1227.4 ; 2371 ; cap -40) 43 puis 48 appels, 85479 puis 98679 triangles ; (1288.6 ; 2450.2 ; cap 50) 55 puis 59 appels, 98560 puis 106629 triangles ; (1317.6 ; 2484.7 ; cap 50) 34 puis 39 appels, 55845 puis 68923 triangles ; (1328.2 ; 2509.7 ; cap -40) 29 puis 34 appels, 48738 puis 61816 triangles ; (1320.8 ; 2504.1 ; cap 147) 32 puis 37 appels, 54746 puis 68337 triangles ; (1345 ; 2535 ; cap 70) 48 puis 53 appels, 97050 puis 110036 triangles. Une vue de plus : (1348.3 ; 2515 ; cap 9) 34 appels, 62897 triangles.

**Vu** (planches de 600 pixels par vue) : rez-de-chaussée sobres à la place des arcades répétées ; Hôtel, Spa du Galet Tiède, Dépannage Ménager et Deux Quais se lisent ; Croisette Ville est petit sur son bandeau ; à 4 m le nom d'Aux Deux Quais sort du cadre. Le milieu du carrefour reste un grand enrobé nu. Les mâts à crosse sont minces et se remarquent peu ; les flèches de Magenta, à 35 m et plus de l'aire, ne se voient sur aucune capture.

**Reste** (`maubeuge.md`, « Restes ») : B978, B979.

**Pas vérifié** : la lecture en jeu de chacun des 41 noms (six vus) ; un mât devant un nom (`t553-commerces` ne couvre pas ce lieu) ; les hauteurs contre l'IGN après `fronts_par_immeuble`, hors les trois fronts de B966 (pas de BD TOPO dans cet arbre) ; les lampadaires à crosse la nuit (pas de lueur déclarée) ; nuit ; temps d'image ; iPhone ; suites de rendu ; vitest entier. La construction a tenté un téléchargement refusé (`dl.polyhaven.org`), comme à l'étape 2.

## T656, étape 5 : raccord à `maubeuge4`, métiers de quartier (27 déc., paquet v4)

Toujours **hors jeu**. Détail du raccord : `maubeuge4.md`, même titre.

- `voisin` : `loin-maubeuge4-*` (sol, volumes, mur, mur-dos) tirés du paquet de `maubeuge4` v3, `porte-maubeuge4` à 0,45 m au-delà de l'aire (à 0,95 m, quatre cases d'arrêt restaient sans dessin à 1,2 m). `fronts_net` : les fronts s'arrêtent 7 m avant la porte à l'ouest, 1 m avant à l'est.
- **B980** : sept clefs passées aux métiers de quartier, relues contre `commerces.md` : `croisette` et `sylvestria` (supérette, épicerie) `epicerie` ; `lucioles` (caviste) `cave` ; `wombat` et `cadence` (pressings) `laverie` ; `siphon` (plombier) `outils` ; `faubourgs` (immobilier) `agence`.
- **B978** : posés, L'Atelier Renoncule (fleuriste, `fleurs`, s 110 côté pair), Orvia Emploi (s 185 côté impair), Intérim trois fois (s 203 impair, s 270 et 304 pair) et Intérim Technique (s 281 pair), métier `emploi`. Non posés : le second front d'Orvia Emploi, les cycles (aucune pièce), les agences des n° 55 et 76 (places prises ou hors du lieu).
- Milieu du carrefour et pans nus au loin : non repris (plafond d'appels de l'étape) ; vu sur une capture (1332 ; 2506 ; cap 50) : refuge de granit, poteaux, passants, pas de pan nu.
- **Mesuré** (`lieu.mjs`), v3 puis v4 : 1 607 848 puis 1 654 172 octets (1 234 706 téléchargés) ; 46 567 puis 46 222 triangles au pire ; 26 puis 31 appels ; 19,8 puis 20,1 Mio de textures ; 18 puis 19 matériaux dérivés, 0 écart. Toutes les règles passent.
