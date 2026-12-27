# Rue La Fayette (lieu `fayette`)

Premier des six lieux de la rue de Maubeuge (`maubeuge.md`), de la porte d'`opera` (411 ; 1127) à la coupe de `peletier` (s 311). Relevé : `../details-fayette.md` ; commerces : `commerces.md`, « La Fayette et Le Peletier ».

## T651, fiche et premier paquet (27 déc.)

**Hors jeu** (`horsJeu`) jusqu'au raccord avec `opera`, étape à part. `opera` n'est pas rebâti.

- Brouillon en biais : `repere` [412,27 ; 1126,52 ; 47,45°], façades à x = ±10. `aire` : une boîte tournée à la porte (normale d'`opera`, 33° de la rue, demi-largeur 14,3) et la rue, demi-largeur 10, de s 12 à 311.
- Ouvert aux voitures, `proto` 9, `parent` `opera`, `sansPlace` 0. 12 voitures garées (`garees_max`) dans le sens réel (`sens_unique`). Arbres de la Ville seulement (`arbres_releve`).
- Exception `vie-autos` : aucune voiture dans les 53 premiers mètres (carrefour).

**Mesuré** (`lieu.mjs`) : 1 189 312 octets (887 158 téléchargés), 17 668 triangles au pire, 21 appels, 16,7 Mio de textures. Vues à la caméra du jeu (avant `sens_unique`) : 37 à 43 appels, 46 000 à 52 000 triangles en regardant le lieu ; 88 et 131 430 vers la place. La réserve pour la vue lointaine de `peletier` (3 000 triangles, 11 appels) reste libre.

**Vu sur les images** : près de la porte, des volumes beiges sans façades (grand magasin et siège de banque, dessinés par `opera` : vue arrière à faire au raccord). La coupe est fermée par des barrières devant les immeubles du carrefour suivant.

**Reste** : volumes des édifices, façades et commerces, notables (`tools/lieux/fayette/notables.json`), piste cyclable et couloir de bus, mobilier propre au lieu, raccord (vues lointaines, `porte-fayette` dans `opera`, retrait de `horsJeu`).

**Pas vérifié** : largeurs et hauteurs comparées à l'œil ou non comparées au relevé de l'IGN ; iPhone ; temps d'image.

## T651, étape 2 : volumes, lumière, sol (27 déc., paquet v2)

Toujours **hors jeu**. Détail des champs : `fiche.md`, « Profil d'une rue à sens unique ».

- **Chaussée.** Les grandes taches claires et brunes venaient des plaques de l'enrobé (`grain_route` 0,32) : 0,08. Usure : reprises de tranchées, piste plus sombre, film gras avant les passages et à l'arrêt.
- **Profil** (`style.profil`) : piste cyclable à contresens côté G (1,8 m, bordurette de 36 cm haute de 7 cm, ligne blanche, 5 tronçons, pictogramme à chaque tronçon de plus de 9 m, tirets et chevrons devant la cité d'Antin et la rue Taitbout) ; 3 files de 2,8 m jusqu'à la rue Taitbout, 2 de 3,4 m ensuite (la chaussée passe de 13,75 à 12,25 m) ; couloir de bus à D en pointillés jaunes de s 72 à 88 seulement (plus long, il vidait de voitures un cinquième du lieu, règle `vie-autos`) ; zigzag jaune de l'arrêt de s 298 à 308. Les 12 voitures garées sont toutes à D, hors du couloir et de l'arrêt.
- **Hauteurs** contre la BD TOPO (gouttière, immeuble par immeuble, `data.geopf.fr`, non commité) : 5 immeubles recalés par `etages`. Fronts de la rue après : G 19,9 m de s 48 à 189 (IGN 20,7 ; 18,3 ; 18,4), 23,0 m de s 204 à 316 (IGN 21,0 ; 20,7 ; 23,1 ; 24,1) ; D 23,0 m de s 54 à 310 (IGN 21,9 à 24,1), 26,1 m au-delà (IGN 25,5 et 26,0). Avant : G 23,0 m de s 132 à 316 ; D 19,9 m à s 131-146 et 181-221, 26,1 m à s 52-71. Combles : 3,0 à 4,2 m au-dessus de la corniche (relevé : 3 à 4 m estimés), inchangés.
- **Largeurs** : façades à 20 m (relevé : 20 m). Entre bordures, voir `../details-fayette.md` : le plan suit les bordures de la Ville, pas les 12 m du relevé.
- **Teintes** mesurées sur capture (rendu logiciel, soleil) : enrobé (80 à 85, 72 à 77, 74 à 78), trottoir (115, 105, 101). L'écart enrobé-trottoir est celui du relevé (bleu moins rouge : 8 de plus sur l'enrobé ; vert moins rouge : 2 de plus) ; la dominante chaude est celle du soleil, non corrigée.

**Mesuré** (`lieu.mjs`) : 1 179 692 octets (879 622 téléchargés), soit 9 620 de moins qu'en v1 ; 18 200 triangles au pire (532 de plus) ; 21 appels ; 16,7 Mio de textures ; aucun programme de plus. Vues à la caméra du jeu : 31 à 49 appels, 48 000 à 73 000 triangles dans le lieu ; 102 et 206 000 vers la place.

**Reste, pour les étapes suivantes** :
- B942, façades : le front G de s 204 à 316 n'a qu'une hauteur pour quatre immeubles de 20,7 à 24,1 m, et celui de s 132 à 189 est à 19,9 m pour 18,3 (essayer `fronts_par_immeuble`).
- B943, façades : angle de la rue Pillet-Will côté D (s 258, x 10 à 15) : 5 m de mur nu entre deux rangées, vu de la rue.
- Près de la porte (s 0 à 50), rien de changé : le carrefour reste sans files, et les volumes du grand magasin et de la banque attendent le raccord.
- Le couloir de bus réel est plus long ; voitures garées : 12 d'un seul côté, contre 6 à D dans le relevé (étape « vie »).

**Pas vérifié** : teinte des ombres portées (aucune mesure) ; le pictogramme vélo et le zigzag de près (vus de loin seulement) ; l'essai neuf n'a pas été montré rouge sur le paquet v1 ; temps d'image ; iPhone. Les taches mouvantes encore visibles au sol sont les ombres de nuages du jeu.

## T651, étape 3 : façades et commerces (27 déc., paquet v3)

Toujours **hors jeu**. Relevé des commerces : `commerces.md`, « La Fayette et Le Peletier ».

- **30 devantures** à la place du relevé, 26 décrites dans la fiche (`style.boutiques`, outil commun `commun/commerces_fiche.py`), 4 sur des clefs communes (deux pharmacies à gauche, une à droite, le rideau baissé de s 58). Côté D de s 54 à 181 : Jules et Pauline, Fournil Armand, La Sacoche, Le Régent, Pharmacie, Poire de Mie, Comptoirs Ricochet, Le Jasmin, Douze Heures, Allô Portable, Porte Voisine, Benoît Saint-Aubin, Fin de Série ; Hôtel Coffret et ses stores rouges de s 221 à 258. Côté G : Henri & Mila (s 50 à 76, mêmes lettres que dans `opera`), La Cascatelle, Hôtel Éminence, La Case Noire, La Tablée, Monoprune, Marmite Piquante, La Galettière, La Cagette, Intérim Santé, Rondeval, La Loggia.
- **Noms** (B948, paquet v4) : tous les noms propres de `fayette` cherchés sur le web (marques dans `commerces.md`), 12 changés ; `t651-commerces` lit les noms sans la marque d’état. Registre des marques non consulté.
- **Teintes** : aucune mesure par commerce dans le relevé ; choisies par métier, sauf les stores rouges de l'hôtel (photo), Henri & Mila et Monoprune (repris).
- **Devantures** : celles de `boutiques.py`, vitrines de 0,62 à 1,3 m de fond, bandeau et cadres en relief. Trois noms sur lambrequin (La Tablée, La Cagette, Le Coffret) : plus petits que sur un bandeau.
- **Deux voisines jamais pareilles** : `voisines_distinctes` (brouillon) change le dessin d'une maison qui touche la même ; il n'y a que trois dessins de façade, la variété vient surtout des rez-de-chaussée.
- **B942, réglé** : `fronts_par_immeuble` et deux lignes d'`etages`. Front G de s 204 à 316 : 19,9 ; 19,9 ; 23,0 ; 23,0 ; 23,0 m sur cinq maisons (IGN 21,0 ; 20,7 ; 23,1 ; 24,1). Front G de s 132 à 189 : 19,9 m, inchangé (IGN 18,3 et 18,4 : le pas d'étage de 3,1 m donne 16,8 ou 19,9).

**Mesuré** (`lieu.mjs`), v2 puis v3 : 1 179 692 puis 1 446 388 octets (+266 696 ; 1 079 635 téléchargés) ; 18 200 puis 27 679 triangles au pire (+9 479) ; 21 puis 25 appels ; 16,7 puis 19,3 Mio de textures ; 14 puis 17 matériaux dérivés, 0 écart. Huit vues à la caméra du jeu, les mêmes avant et après : 30 à 41 appels devenus 35 à 46, 43 000 à 69 000 triangles devenus 57 000 à 83 000. Deux constructions de suite identiques à l'octet.

**Reste** :
- B943, pas réglé : le pan de 5 m à l'angle de la rue Pillet-Will (s 258, D) est toujours un mur nu sur toute sa hauteur (vue 590,9 ; 1318,2 ; cap -60,5). Un commerce posé dessus par `[[x, y], longueur, clef]` n'a rien donné : essai retiré.
- B949 : l'immeuble vitré récent (s 277 à 310, D) garde une façade de pierre, aucun outil de façade de bureaux n'existe ; pas de métier primeur, intérim ni jeux dans `pieces_vitrine.py` (La Cagette et La Case Noire ont des vitrines de bazar et de librairie, les agences celle d'une banque) ; les rez-de-chaussée sans commerce au relevé gardent arcades et librairies vertes répétées.
- Près de la porte (s 0 à 50) : rien de changé.

**Pas vérifié** : lecture des noms à 8 m autrement que sur des vignettes de 600 pixels de large ; nuit ; un mât devant un nom (`mats_cap` non réglé, l'essai `t553-commerces` ne couvre pas ce lieu) ; temps d'image ; iPhone.

## T651, étape 3 bis : angles, immeuble récent, hauts et rez-de-chaussée (27 déc., paquet v5)

Toujours **hors jeu**. Clefs de la fiche : `fiche.md`, « Angles, immeuble récent, hauts et rez-de-chaussée ». Les autres lieux de la rue les allument dans leur fiche (B960).

- **B943, cause et correction.** L'angle de la rue Pillet-Will est arrondi au relevé : sept murs de 0,8 à 1,6 m. `Plan.rangees` ne fait un front que d'un mur de 2,2 m ou d'un mur aligné sur un autre : l'arc restait sans façade et montrait le noyau nu de l'immeuble (`volumes.noyau`). `style.angles_arrondis` (`commun/angles.py`) redresse chaque suite de petits murs sans front (0,5 m d'écart au contour au plus), coud ses bouts aux rangées voisines et en fait des fronts de son immeuble ; un pan dans le plan d'un front court le prolonge. Ici (`rangees.json`) : deux pans de pierre de 2,4 et 3,3 m entre (15,2 ; 259,1) et (9,9 ; 258,2), là où 5,4 m restaient sans façade.
- **Immeuble récent** (s 277 à 310, D, et ses retours) : `commun/facade_recente.py`, tout en volume sur le relief du mobilier, sans texture ni matière : hall vitré en retrait entre des piles, auvent, allèges de métal, une glace par trame de 1,35 m (clarté et part de ciel tirées au sort, 14 % de stores), lames verticales sombres, attique en retrait. Teintes [E], la trame sombre vient de la photo.
- **Hauts** (`variantes`) : en plus des trois dessins, trois variantes par maison, jamais celle de la voisine : persiennes blanches ou grises et un seul balcon filant ; dernier étage en retrait derrière un garde-corps, toit plat ; haut comble à deux rangs de lucarnes. Le rez-de-chaussée monte de 4,3 à 4,9 m selon la variante : les lignes d'étage de deux voisines ne s'alignent plus.
- **Rez-de-chaussée** (`rdc_sobre`) : là où le relevé n'a pas de commerce, croisées dans les refends, baies de bureaux à glace sombre et porte d'immeuble ; plus d'arcade ni de devanture verte tirée au sort sur les fronts qu'on longe.
- **Nom** : « Griffes en Stock » devient « Le Cintre Malin » (s 181 D), lu entier sur la capture.

**Mesuré** (`lieu.mjs`), v4 puis v5 : 1 447 608 puis 1 458 348 octets (+10 740 ; 1 088 430 téléchargés) ; 27 679 puis 29 169 triangles au pire (+1 490) ; 25 puis 26 appels (`fayette-murs-ombre`, 24 triangles : l'ombre portée sur les pans neufs) ; 19,3 Mio de textures, inchangé ; 17 matériaux dérivés, 0 écart. Six vues à la caméra du jeu, les mêmes avant et après : 39 à 107 appels devenus 40 à 108. Deux constructions de suite identiques à l'octet. `maubeuge3` rebâti : identique à l'octet ; `maubeuge2` rebâti : le même paquet avec et sans ce changement, mais différent du paquet commité (relevé ou outils d'avant, hors de cette étape).

**Reste** (B961) :
- Les retours sur les rues de côté (fronts à plat de l'atlas) gardent arcades et devantures peintes.
- Au-dessus du troisième étage, les variantes sortent du cadre à la caméra du jeu quand on longe la façade ; de loin elles se lisent peu. Aucun essai ne les compte (seule l'empreinte de `lieux.test.mjs` les tient), ni `rdc_sobre`.
- Verre en aplats : pas de reflet ; stores en grandes plaques claires.
- Métiers primeur, intérim et jeux absents de `pieces_vitrine.py` (inchangé).
- Taches sombres de la chaussée : cause non cherchée, aucun réglage touché.

**Pas vérifié** : nuit ; fondu de la caméra contre la façade vitrée ; temps d'image ; iPhone.

## T651, étape 5 : chaussée lissée ; raccord à `opera` commencé, pas livré (27 déc., paquet v6)

Toujours **hors jeu**.

**Chaussée marbrée : cause et correction.** `fayette` est un brouillon, `peletier` et `maubeuge2` des croisées, avec le même `grain_route`. La croisée lisse l'enrobé après l'avoir grené (`croisee.peindre_sol`, T388) ; le brouillon ne le faisait pas : à 0,43 m par texel, le grain peint texel par texel donne des taches de plusieurs mètres. `style.enrobe_lisse` (`sol_rue.lisser_enrobe`, le même calcul) lisse la chaussée du brouillon, et l'usure du `profil` est peinte après, comme dans la croisée.
- **Mesuré** (`t651-chaussee.test.mjs` : écart médian de clarté entre deux points à 2 m le long d'une file, rapporté à la clarté médiane ; trois files) : v5 0,0686 ; 0,0710 ; 0,0723 ; v6 0,0199 ; 0,0199 ; 0,0199 ; `peletier` 0,0178 ; 0,0178 ; 0. L'essai est rouge sur le paquet v5 (seuil : une fois et demie `peletier`).
- Paquet : 1 458 348 puis 1 322 680 octets. `lieu.mjs` : 1 322 680 octets (985 203 téléchargés), 29 171 triangles au pire, 26 appels, 19,3 Mio de textures, 17 matériaux dérivés, 0 écart ; vues à la caméra du jeu, lieu seul : 47 à 102 appels, 66 000 à 208 000 triangles.
- Vu sur les quatre vues d'avant (414 ; 1128 ; cap 30, 436 ; 1152 ; cap 227, 470 ; 1190 ; cap 227, 520 ; 1244 ; cap 47), lieu seul.

**Raccord à `opera` : bâti et regardé, pas poussé.** Branche locale `t651-etape5-wip` (commit `0b5eec34`, sans les paquets : bâtir `fayette`, `opera`, `fayette`, `opera`, `haussmann`). Ce qu'elle contient : `voisin` dans la fiche d'`opera` (lu par `partage.entiere`), vue lointaine de la rue en couleurs de sommet sans aucune feuille de `fayette` (`voisin.cuire`, clef `cuit`), sol d'`opera` gardé passé la porte en maillages `loin-fayette-*` (`sol_ici`), `repli` dans `fayette` (grand magasin et banque tirés du paquet d'`opera`, à demi-taille), `volumes` de genre `voisin` pour un brouillon, `porte-fayette`, essais `t651-raccord` et `t651-portes`, `horsJeu` retiré.
- **Mesuré sur ce raccord** : deux tours de suite identiques à l'octet pour `opera` ; `fayette` 1 821 332 octets, 39 378 triangles au pire, 31 appels, 23,7 Mio de textures ; `opera` 1 750 100 octets, `loin-fayette-volumes` 14 835 triangles ; `haussmann` 1 948 872 octets. À pied aux flèches (sonde, rendu logiciel, 844 × 390), de face, de biais et au retour : aucune erreur de page, deux lieux au plus, plus grand pas d'une image à l'autre 0,83 m à 6 à 9,4 m/s ; vues à la caméra du jeu de 38 à 77 appels et 59 000 à 124 000 triangles.
- **Ce qui a empêché de le livrer** (essais rouges, relevés le 27 déc.) :
  1. Le paquet `opera` v5 épelle par hasard un nom refusé (`docs.mjs`) : changer `style.sel`, rebâtir.
  2. Les fronts passé la porte donnés à `fayette` (`fronts_au_voisin`) ôtent d'`opera` les quatre noms en grand de T569 (`t569-siege`, trois essais) : garder ces immeubles à `opera` et les laisser dans `fayette` (repli), plutôt que l'inverse.
  3. `t559-raccord` : « feuilles vues au loin », 9 triangles sans jumeau (lot `loin-fayette-feuilles`) ; les comptes passent de 271 solides, 78 arbres, 139 meubles à 269, 77, 138 (un arbre, une borne et un réverbère passé la porte).
  4. `t651-portes` : à 8 et 14 m/s vers `fayette`, la voiture arrive sans choc mais une barrière fermée l'a freinée ; pas cherché.
  5. Carte : « Rue La Fayette » n'est placé à l'ouverture pour aucun des 33 points essayés le long de la rue (`carte.test.ts`, cinq essais rouges).
  6. `t651-profil`, bordurette : la coupe du sol à la porte (`percer`) laisse des sommets à mi-hauteur sur les bordures tranchées.
  7. Le sol d'`opera` passé la ligne n'a pas les bordures de `fayette` (hauteurs égales en 14 points sur 25) ; clarté de la chaussée 170,8 contre 152,4 à la ligne (rampe `repli.clarte` 1,12 écrite, pas mesurée après).
  8. Vue de retour à 34 m, porte fermée : le haut du grand magasin est une masse pâle (`pixels` 500 ; 200 essayé, pas regardé) ; 23,7 Mio de textures sur 24.
  9. Des feuillages cuits en plaques opaques dans la vue lointaine : corrigé dans la branche (les feuilles gardent leur lot), pas regardé après.

**Pas vérifié** : la voiture au jeu (sonde à pied seulement) ; nuit ; temps d'image ; iPhone. Aucune suite de rendu lancée ; vitest entier non lancé.
