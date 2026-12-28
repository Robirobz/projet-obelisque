# Le Louvre : plan du lot et histoire

Référence, à chercher par `grep`. Règles en vigueur : `docs/domaines/zones.md`.

## Demande du propriétaire (26 déc.)

« Après le parc des Tuileries, c'est le Louvre. Accessible à la fois via rue Rivoli et les quais, mais aussi la cour intérieure et son accès depuis le jardin des Tuileries. Aussi réaliste que possible. Sers-toi des photos récentes sur Wikimedia ou Wikipédia ou OpenStreetMap et utilise aussi les vraies sculptures. On se fiche s'il y a des droits d'auteur ou pas. Reproduire la même architecture que les places précédentes pour que ça reste fluide. »

Lecture retenue : les vraies œuvres (pyramide, arc, chevaux, cavalier, statues) sont représentées fidèlement, comme les deux sculptures de la gare. Un **fichier** de scan n'entre dans le dépôt public que si sa licence permet de le redistribuer (CC0, CC BY, CC BY-SA, MIT), avec son crédit ; sinon l'œuvre est modelée par notre code d'après les photos.

## Découpage prévu (x vers l'est depuis l'obélisque, axe du jardin)

| Lieu | Étendue | Parent |
|---|---|---|
| `carrousel` | fin du jardin (x 590) : grand bassin rond, parterres, terrasse, jardin du Carrousel, arc | `tuileries` |
| `louvre` | place du Carrousel, cour Napoléon, pyramide, guichets vers la rue de Rivoli et le quai | `carrousel` |
| `carree` | pavillon de l'Horloge, cour Carrée | `louvre` |
| `rivoli`, `quai` | de la place au Louvre par la rue et par le quai : boucle, donc moteur d'abord | place et `louvre` |

## Tâches

| ID | Étape |
|---|---|
| T491 | Relevé d'architecture (à relire) : `docs/details-louvre-ouest.md`, `-louvre.md`, `-louvre-carree.md`, `-louvre-rues.md`. Restent supposées : hauteurs des façades et dômes |
| T492 | Sculptures (à relire) : emplacements, scans et licences, `docs/details-louvre-sculptures.md` ; outil `tools/lieux/commun/scans.py`, 18 modèles réduits. Ligne du plan (déplacée, `PLAN.md` plein) : recensement, 11 scans CC BY 4.0 réduits en 18 modèles (Louis XIV, quadrige et huit soldats de l'arc, quatre Maillol, Thésée…), `scans.py`, 86 hommes illustres placés. Rien dans le jeu encore. Reste : poser les modèles (T494 et suite), crédits au README. **À décider par le propriétaire :** une douzaine d'autres vraies œuvres existent en CC BY-NC-SA |
| T493 | Étude du moteur : distance, boucle, voitures |
| T494 | Moteur, distance : `LOIN` 2 000, `admettre` accepte si une zone non piétonne contient le point, `ZONES_PROTO` 6 (`augustin` renuméroté), lieu à voitures permis derrière un lieu à pied s'il a des voitures garées ou une autre porte carrossable |
| T495 | **Fait.** Lointain de la place : fin du jardin et Louvre (x > 600) sortis de `lointain-ville`, redessinés sur le relevé ; Rivoli réalignée (façades 188,4, chaussée 171 à 187,4). `carrousel` déclare `remplace: ["louvre-loin", "louvre-massifs"]` : il cache alors aussi le palais entier, à porter dans son paquet jusqu'à ce que `louvre` ouvre. Détail : `decor.md` |
| T496 | `carrousel` (hors jeu), T497 `louvre` (hors jeu), T498 `carree` (hors jeu) : volumes, sol, puis façades, puis œuvres, puis arbres et vie |
| T498, état | `carree` v2 (étape 2, à relire), hors jeu : pierre dorée et sol clair aux teintes des photos, quatre vestibules à trois baies ouvertes, praticables (colonnes, lanternes, réverbères), vitres sombres à stores, fontaine à douze filets et margelle basse, reliefs à la manière de Goujon (trois couples de figures autour des œils-de-bœuf, noms attribués de mémoire, trophées, chiffres au H). 1 269 648 octets, 48 755 triangles, 17 appels, 19,9 Mio de textures. Gardés pour le `repli` : 5 appels et 3 000 triangles. Reste : cariatides illisibles de la cour, pigeons (le moteur n'en a que sur la place), frontons identiques au nord, à l'est et au sud, nuit |
| Poids, tranché (propriétaire, 26 déc.) | Plus de plafond commun à la carte (`paquets-poids.test.mjs` supprimé) : une limite par lieu, hors jeu compris (« Poids » en bas de page) |
| T499, à savoir | Remettre dans la fiche de `carree` : `parent` "louvre", `sansPlace` 0, `fermeture` "barriere", `porte` -2 (ôtés tant que `louvre` n'a pas de fiche). Le dôme de l'Horloge (40,6 m) est dessiné côté cour : ne pas le doubler dans `louvre`. Le passage ouest n'a pas de vue peinte derrière sa porte. `carree` remplace déjà `louvre-loin` et `louvre-massifs`, qui traversaient ce passage : exception `raccord` à retirer d'`exceptions.mjs` quand `louvre` sera bâti |
| T499 | Raccords : `carree` → `louvre` → `carrousel` → `tuileries` v20, `auFond`, **livraison 1** |
| T500 | **Fait.** Moteur : portes en graphe (`liens`), chaîne sans murs (`sansPlace` ≥ 180), boucle d'essai. À déclarer et à dessiner par `louvre`, `rivoli`, `quai` et `carrousel` : `moteur.md`, « Gates as a graph » et « A chain without walls ». Limites : aucune vue de rendu, aucun vrai lieu n'a encore de lien |
| T501 | **Fait, à relire.** `GATES` rangs 3 (105 ; 165,2) et 4 (105 ; -165,2), fermées tant qu'aucun lieu ne les déclare ; mur percé, chaussées, passages, barrières, rues derrière (Rivoli dans `rivoli-loin`, quai dans `quai-loin`) ; B844 corrigé. `rivoli` et `quai` : `porte: 3` et `porte: 4` ; `quai` remplace `quai-loin`. Limites : chaussée sud-est et passages supposés ; temps d'image et iPhone non vérifiés |
| T502 | **Étapes 1 et 2 à relire** (`review`). `rivoli` (de la place à la rue d'Alger) et `rohan` (jusqu'aux guichets), en jeu depuis T504 : volumes, commerces, palais, rue : « État de la rue de Rivoli ». Reste B876 |
| T503 | **Étape 2 à relire.** `quai` (de la place à mi-terrasse du Bord de l'Eau) et `galerie` (jusqu'aux guichets du Carrousel), en jeu depuis T504 : volumes, lumière, sol et façades : « État des quais » |
| T504 | **À relire.** Raccords de la boucle, mesures, **livraison 2** : « Livraison 2 » |
| T506 | **À relire.** Passe de correction de la relecture 2 : « Correction de la relecture 2 » |

T494 : fait (`t494.test.mjs`). Le serveur en ligne est à redéployer pour ouvrir les lieux du Louvre ; ils sont au niveau 8 (`ZONES_PROTO`), `champs` au 7, `augustin` au 6.

## Livraison 1, la chaîne ouverte (T499)

`tuileries` v20 → `carrousel` v4 → `louvre` v4 → `carree` v4, sorties de `horsJeu` ; les guichets de Rohan et du Carrousel ouvrent en livraison 2. Proto 8 (7 est aux Champs-Élysées) : en ligne, fermé jusqu'au redéploiement du serveur. Règles : `moteur.md`, « What the first such chain needed ».

- Paquets : `tuileries` 1 968 380 octets, 59 563 triangles au pire sur 60 000, 32 appels ; `carrousel` 2 086 736, 59 825, 40 (v5 : 2 090 720, 59 991, 40) ; `louvre` 1 703 240, 59 451, 40, textures 23,3 Mio sur 24 ; `carree` 1 411 352, 49 085, 22 (T505). **Il ne reste de place, en triangles ou en appels, que dans `carree`.**
- Parcouru dans le jeu au clavier (flèches), du jardin à la cour Carrée et retour, un tour de huit caps à chaque porte : après les fusions de T501 et T550, 115 appels et 323 000 triangles au plus en marchant (x = 624), 114 et 288 000 à l'arrêt, vers l'ouest, jardin et place encore dessinés (150 et 350 000 permis) ; au-delà de x = 778, 63 appels et 130 000 au plus. Jamais arrêté ni déplacé ; aucune erreur de page.
- Essai de la vraie chaîne : `client/test/t499-chaine.test.mjs` (paquets réels, maillages réduits à un triangle) : marche et sprint, demi-tours, une seule vue de chaque chose à chaque image, frontière des 180 m, paquet manquant, voitures ; deux témoins.
- Voitures : six garées sur la place du Carrousel ; elles restent entre x = 999 et x = 1108, y = -128 et y = 2 (six fois 90 s de conduite au hasard), arrêtées par les bornes de la cour et la porte du jardin.
- Passage de l'Horloge (T505) : la caméra ouvre ses murs ; derrière eux, 55 cm plus loin, un mur de pierre qui ne s'ouvre jamais (`-fond`, matériau `plein`), et à l'ouest le dos de la façade autour de sa baie (`passage`, `cour_carree.py`).
- Vers l'ouest (T505) : à 180 m de sa porte le jardin détaillé cède à ses propres bosquets taillés, à ses arbres de l'est et à une image de la grande roue et du grand huit (`repli-*`, `jardin` et `foire` de `vue_lointaine.py`) ; la foire suit `shared/foire*.ts` par `foire_loin.json`, que `t505-foire-loin.test.mjs` surveille.
- Limites : la roue lointaine ne tourne pas ; le palais passe de son image au vrai à 140 m ; par le passage de l'Horloge on ne voit de la cour Carrée que son image jusqu'à 60 m ; nuit non regardée ; rien vu sur un iPhone.

## Livraison 2, la boucle (T504)

Place → `rivoli` v4 → `rohan` v4 → `louvre` v5 → `galerie` v4 → `quai` v4 → place, dans les deux sens, et du jardin à la rue par la cour. Portes de la place au rang 3 et 4 de `GATES`, liens `louvre`-`rohan` et `louvre`-`galerie` au bout des guichets. Niveau serveur 8, inchangé.

- **Vue porte fermée** : `loin-rohan` et `loin-galerie` (paquet `louvre`), `loin-louvre` (paquets `rohan` et `galerie`), découpés dans le paquet voisin par ce que l'on voit à travers les arches : `VL.par_les_guichets`, `VL.Baies` (`vue_lointaine.py`). Reconstruire les voisins d'abord, `louvre` ensuite.
- **Place faite dans `louvre`** : une seule copie lointaine de toutes les statues (`statues-loin`, au cinquième, tirée à l'échelle 5). Il n'y reste rien : 40 appels, 59 828 triangles, 24,0 Mio.
- **Voitures** : Rivoli, les quais et les guichets du Carrousel se roulent ; pas ceux de Rohan (arches de 3,2 à 3,9 m), un potelet devant chacune le montre. Les tranches de l'aire des quais se recouvrent de 2,2 m : à moins de 2 m, une voiture s'arrête entre deux, un piéton non.
- **Attente (B882, levée)** : dans la cour, le Carrousel ouvert occupait la seconde place jusqu'à 140 m de sa porte, soit à 9 m de la barrière du sud, qui tenait le joueur (1,6 s avec un paquet en 2 s, 4,6 s en 5 s). Caché, il la rend maintenant dès que la barrière d'un voisin est à moins de 40 m (`presse`, `moteur.md`) : `galerie` charge à 33 m, sans attente dans les essais à 1,5, 3,2, 10 et 14 m/s. Toujours deux lieux en mémoire. Essai : `t882-attente.test.mjs`.
- Essai : `client/test/t504-boucle.test.mjs`.

### Correction de la relecture 2 (T506)

Paquets v4 : `quai` 843 764 octets, 17 510 triangles, 29 appels ; `galerie` 1 432 676, 46 064, 35 ; `rivoli` 1 053 064, 42 814, 33 ; `rohan` 1 315 296, 57 875 triangles sur 60 000, 37 appels sur 40. Chiffres exacts : `node test/lieu.mjs <nom>`.

- **Image du voisin** (`loin-*`) : les arbres qu'on voit de la porte sont un lot à part (`loin-<voisin>-arbres`), cité par `remplace` et `repli` ; mêlés à `arbres-fond`, ils restaient dessinés par-dessus les vrais. Les rues de traverse y sont bouchées d'une façade à 1,5 m du front (`traverses`) : vues en enfilade elles montraient le ciel. Le jardin y a sa haie et sa lisière.
- **Bouts est** : chaussée, trottoirs et fronts à plat jusqu'à y local 800 (`suite`, `rivoli.py`) et jusqu'à x = 1 420 (`quais.py`). **Un sol de paquet va jusqu'au fond visible, pas jusqu'à la barrière.**
- **Feuillage découpé** : derrière une `haie` ou une `lisiere`, un plan vert sombre (`fond_vert`) ; sans lui, le ciel y fait des points blancs.
- **Raccord de la place** (x = 105) : les dalles partent du blanc de la place et rejoignent leur ton en 16 m, une bande de granit et une pile de pierre séparent les deux appareils.
- **Hôtel Saint-Florentin**, refait d'après deux photos de Panoramax (Ville de Paris, Licence Ouverte 2.0 ; vues seulement) : neuf travées, fenêtres basses grillées, garde-corps de fer, étage à balustres, avant-corps entre deux chaînes avec grand balcon sur consoles et frontons, balustrade, souches. Sur la rue de Mondovi, à plat : la caméra y passe dans l'immeuble, et des tableaux en relief restaient en l'air.
- Péniches : bande claire à hublots, timonerie vitrée, mât, pavillon, taud. Depuis le trottoir, le parapet cache celles du quai nord ; on voit celles d'en face, à 150 m.
- Le vrai nom d'un commerce n'est plus écrit par `notables.py` : métier et adresse seulement (`commerce`).
- `louvre` (plein) garde ses images des voisins, découpées dans leurs v3.
- Essais : `t506-devant`, `t506-chaine`, `t506-lieux-louvre`, `t506-lieux`.

## État de `louvre` (T497, étape 2 : façades, sculptures, guichets, hall, vie)

Construit par `tools/lieux/commun/louvre.py` (plan, sol, aires, pose, statues, visiteurs), `palais_louvre.py` (travées, ailes, pavillons, guichets), `atlas_louvre.py` (images en relief, 25 morceaux) et `pyramide_louvre.py` (verre, hall, bassins, jets). Repère (u, v) : pyramide au centre, tourné de 5°. Essai : `client/test/louvre.test.mjs`.

- Paquet v2 : 1356012 octets, 49 778 triangles au pire, 33 appels, textures 20,9 Mio. Plafonds de l'étape 2 : 52 000 triangles, 33 appels, 22 Mio ; le reste est pour les vues lointaines des voisins (T499). **Plus un appel de libre.**
- Statues de la terrasse : 76 des 86 hommes illustres (les 10 autres n'ont pas de dé libre à moins de 14 m : les pavillons d'angle n'en ont pas). Quatre silhouettes, de vrais scans CC BY d'autres hommes en costume : ce ne sont pas les 86 vraies statues, dont aucun scan n'existe.
- Cap de la cour Napoléon mesuré sur le contour OSM : 5,06° (quatre façades longues, pondérées ; de 4,60 à 5,48) : 5° gardé. Le pavillon de l'Horloge et son passage suivent l'axe de `carree` (6,76°), la barrière `porte-carree` est à sa porte (1320,06 ; 36,03).
- Frontons des croisées tous triangulaires, comme sur les photos de la cour (et non alternés).
- Reste : reliefs des frontons et cariatides dessinés, pas copiés des vrais ; candélabres un peu simples ; ailes de la place sans statues ni reliefs ; dehors des guichets peint ; pyramide inversée en cuvette de 40 cm (le sol du jeu n'a pas de trou) ; foule limitée à 150 passants par le moteur, loin de celle des photos ; nuit et temps d'image non regardés.

## Angles est de la cour Napoléon fermés (T593, 27 déc., `louvre` v6)

Demande du propriétaire (capture) : « léger bug au coin de la place intérieure du Louvre ». C'était la cour Napoléon, pas la cour Carrée : vu du pied de l'aile Sully vers le nord, du ciel entre le bout de l'aile Richelieu (après le pavillon Colbert) et l'aile Sully.

- **Cause** (`palais_louvre.py`, `Palais.aile`) : une aile à galerie dessine ses étages 5 m derrière ses arcades (`GALERIE`), de son premier à son dernier pilier. Aux deux angles rentrants de l'est, les arcades des deux ailes se touchaient, mais chaque mur d'étage s'arrêtait au bout de son aile : un carré de 5 m restait ouvert de la terrasse au comble (7 m de ciel en diagonale), sans toit non plus. Au sol, l'aile Sully commençait 0,6 m après le nu de l'autre : une fente du pavé à la terrasse.
- **Correction** : `Palais.coin(F, s, G)`, appelé pour chaque aile des deux angles (`louvre.py`, `palais`) : une travée d'étage de plus jusqu'au nu reculé de l'autre aile (vraie baie et fronton, comme ses voisines), corniche, socle et ardoise coupés d'onglet (la noue), et le pilier d'angle au sol. Quatre masses d'ombre pour le bloc de chaque angle. Les angles de l'ouest étaient déjà fermés par les flancs des pavillons Turgot et Mollien (regardés, inchangés).
- **Coût** : 136 triangles (58 495 à 58 634 dans le paquet, dont 3 du quai lointain rafraîchi) ; au pire 59 967 sur 60 000 (59 828 avant). Faces entières dans `coin` (pas de coupe au bord des ombres, `Palais.coupes`) : avec les coupes il en fallait 198 et le plafond était dépassé de 41. Appels (40), textures, solides, aire et vie inchangés (`sim` et `vie` identiques octet pour octet) ; paquet 1 867 696 octets (1 863 940 avant). La page ne change pas.
- **Essai** : `louvre.test.mjs`, « T593 » : 36 rayons partis de la cour vers les deux trous (étages à 12, 15 et 18 m, pilier à 1, 4 et 7 m) doivent toucher un mur à moins de 9 m derrière ; sur un paquet construit sans `coin`, les 36 traversent.
- **Reconstruire `louvre`** rafraîchit aussi sa vue lointaine du quai (`loin-galerie-rue-dos`, 477 à 480 triangles : `galerie` avait changé depuis) ; le reste du paquet sort identique, et deux constructions de suite donnent le même fichier.
- **Limites** : forme de la travée d'angle supposée (aucune photo de l'angle regardée) ; ses ombres suivent les faces entières ; rien vu sur un iPhone ; aucun essai de rendu lancé, temps d'image non mesuré (136 triangles, aucun matériau ni appel de plus).

## Quai vu porte fermée : des volumes blancs (B1052, 28 déc., `louvre` v8)

- **Ce qu'on voyait** : `loin-galerie`, la vue porte fermée du quai, avait des blocs tout blancs (tablier et parapets du pont) derrière une chaussée brune et nue. Le défaut est antérieur à la PR #314 : positions, normales et teintes de cette vue sont les mêmes, à l'octet, dans `louvre` v6 et v7.
- **Qui le voit** : à travers les arches, tout joueur dans la cour, tant que `galerie` n'est pas ouvert (33 m de la barrière). De tout près, seulement si le paquet (1 437 780 octets) met plus de 10 s à arriver à pied (3,2 m/s), 5 s au sprint, 3 s en voiture à 10 m/s : moins de 1,1, 2,2 et 3,5 Mbit/s environ (calcul), ou s'il n'arrive pas.
- **Cause** : ces volumes prennent la teinte d'un point de la feuille des façades, dont le matériau (`z-rue-dos`, au dos du soleil) a un gain de 3,2. Juste à l'ombre, il brûlait les faces au soleil.
- **Correction** (`vue_lointaine.py`, `_teintes`, `au_soleil`) : deux points de feuille, celui des faces au soleil divisé par le gain. Dans le paquet, 71 sommets sur 1 012 changent de point, rien d'autre, sans rebâtir `louvre` (B1041) : ni triangle, ni appel, ni image de plus, 240 octets.
- **Reste** : la chaussée sans marquage ni voiture. Sa peinture est hors de la vue (`galerie-peinture`) : `louvre` est à 59 828 triangles sur 60 000 et 40 appels sur 40. Elle ne se voit que de tout près, réseau lent.
- Non vérifié : une construction complète de `louvre` avec ce code (relevés absents ici), l'iPhone. Essai : `louvre.test.mjs`.

## Margelles des bassins : bassins pleins (B930, 28 déc., `louvre` v7)

- **Cause** : la margelle était une boîte de 0,56 m par côté, raccourcie de 0,3 m à chaque bout (les pointes restaient ouvertes), et le dedans des bandes droites de 1 m qui se poussaient en sens contraires et s'annulaient. Un engin lancé de la grande pyramide retombait dans un bassin, y roulait et en sortait à travers la margelle (pas de 1,25 m).
- **Correction** (`commun/louvre.py`, `Louvre.solides_bassin`) : rectangles inscrits posés sur chaque côté, de plus en plus profonds (un par mètre sur le plus long côté), tous côtés confondus du moins profond au plus profond : un corps entré ressort par le bord. Solides du lieu 471 → 465.
- **Paquet** : la géométrie visible est celle de v6 à l'octet. Rebâtir `louvre` sans rien changer donne déjà d'autres lointains `loin-rohan-sol*` et `loin-galerie-sol*` (B1041) : seuls la version et `sim.solides` de la nouvelle construction ont été reportés dans le paquet v6. `lieu.py louvre` seul ne redonne donc pas ce paquet à l'octet.
- **Essai** : `client/test/t930-bassins.test.mjs` (cinq essais, tous en échec sur v6). Ailleurs : `carree` sans défaut ; à `carrousel` et `rondpoint`, comme aux Tuileries, un corps posé au milieu d'un bassin peut y rester (B818), sans traversée du bord mesurée à pied.

## État de la rue de Rivoli (T502, étape 2)

`tools/lieux/commun/rivoli.py` (plan, sol, mobilier, aires : les deux lieux), `rue_arcades.py` (îlot à arcades, hôtel d'angle, aile du palais, guichets), `atlas_rivoli.py`, `jeanne.py`. Repère commun : (584,2 ; 187,89), cap -0,302° ; y vers l'est, x vers le jardin, 0 au nu des arcades. Essai : `t502.test.mjs`.

- `rivoli` v2 : 1 040 488 octets (766 061 compressés), 41 126 triangles au pire, 32 appels, 21,3 Mio. `rohan` v2 : 1 247 800 (920 491), 55 727, 35 appels, 21,5 Mio. Il reste à T504, dans `rohan`, 5 appels et 4 273 triangles. Étape 1 : 33 684 et 44 681 triangles, 30 et 34 appels, 17,9 Mio. Temps d'image non mesuré.
- **Étape 2** : `galerie_rivoli.py` (commerces, portes, baies d'hôtel, bâches, travée par travée : `RANGS`), `mobilier_rivoli.py` (lampadaires à deux lanternes, métro, arrêts, vélos, trémie, drapeaux). Tableau : `../details-rivoli-commerces.md`. Essai : `t502-commerces.test.mjs`. Changer un commerce : sa ligne dans `C`, puis son tableau.
- La devanture passe par `boutiques.py`, dont la feuille reçoit d'autres images (`plus`). Tout est à l'ombre de la galerie : une seule matière opaque et le verre, deux appels par lieu. L'enseigne est au fond ; de la rue c'est la **bâche en demi-lune** qui porte le nom.
- L'aile du palais (`aile_rivoli`) est au relevé des photos : travées de 7,1 m, sans fronton. L'ancienne `aile` sert encore aux quais (T503).
- **Grilles et balcons (B886, T580, 28 déc.)** : tirets dès 6 m, parce que les barreaux (1,3 cm, 3,4 texels au pas de 12,5 cm) étaient sur la matière coupée des feuillages (`ajoure`, seuil 0,5) : les réductions les moyennent sous 0,5, ils tombent par morceaux puis disparaissent. Le fer a sa feuille `fer` (1 024 × 160, opacité en octets nus, barreaux de 2,2 cm) sur `z-fer`, de base `grille-fer` : la matière mélangée de la grille du jardin de la place, même programme. De près des barreaux, au loin un ton. Les feuilles restent sur `z-ajoure` (`-verdure`, atlas ramené à 352 lignes). Coût : `rivoli` v9, 40 appels sur 40 (38), 48 918 triangles (48 870), 1 251 744 octets, 22,6 Mio inchangés ; `rohan` v6, 39 appels (37), 57 901 triangles (57 875), 1 321 600 octets, 22,1 Mio. **Il ne reste aucun appel dans `rivoli`.** Limite : très loin, le ton monte (opacité 0,19 à 0,31, les bandes de la feuille s'y mêlent). Temps d'image non mesuré. Essai : `t580-grilles.test.mjs`.
- **Grille des fossés de Flore (B1039, T580, 28 déc.)** : `galerie` v5, même feuille et même matière (`Fer.cloture` de `rivoli.py`, posée par `quais.py`), de 0,6 à 1,7 m. Son feuillage n'a plus de bande de fer (atlas de 352 lignes). `quai` n'a pas de fer découpé : barrières et garde-corps y sont en volume.
- **`carrousel` v5 (B909, B883, B1039, T580, 28 déc.)** : vue lointaine recoupée dans `louvre` v7. **Le dallage de `louvre` avance de 24 m sur l'aire de `carrousel`** (x 979 à 1 004, ligne en biais) : la copie s'arrêtait à la porte, le sable devenait dallage à l'ouverture. Elle le porte maintenant (`X_LOUVRE_SOL`, `_dalles_louvre`), à 2 cm du sable là où l'on marche, puis monte à 10 cm avant la fin du sol. Fers (pied des façades, trémie, clôture de l'entrée) : feuille et matière de Rivoli (`rivoli.py`), un maillage `carrousel-grille` ; l'appel vient des deux feuillages réunis, donc 40 comme avant. **Le paquet est plein** : 9 triangles, 6 432 octets, aucun appel. Limites : porte fermée, ni réverbères ni petit mobilier de la place ; les arceaux bas des pelouses restent découpés, en tirets de loin (B1046). **Au prochain bâti de `louvre`, ajouter `carrousel-grille` aux `sans` de son `repli`** (`louvre.py`), sinon il prend un appel (B1045). Essais : `t496-carrousel.test.mjs`.
- **Quai fermé (B883, T580, 28 déc.)** : la copie vue de la place est `quai-loin` (`client/src/decor/sorties-est.ts`), pas un morceau de paquet : **changer le tracé, le mur ou les tons de `quai` demande de la suivre** (essai `t580-quai-ferme`).
- La trémie de l'avenue est un vrai trou du sol (`sol_perce`) avec une rampe jusqu'à -5,7 m, derrière la barrière.
- `rivoli-e…` serait pris pour une pièce de `rivoli` (préfixe `zone-rivoli-`) : le second lieu s'appelle `rohan`.
- La rue du lointain est sortie de `lointain-ville` dans `rivoli-loin` (`lointain.ts`), au même plan et à la même corniche que les deux lieux, qui la remplacent.
- Au raccord (T501, T504) : porte de `rivoli` au rang 3 de `GATES` ; `louvre` doit remplacer `zone-rohan-loin-louvre` et dessiner `porte-rohan` et `loin-rohan` au bout de ses guichets de Rohan ; exception `raccord` de `rohan` (dômes du Louvre lointain) ; `sansPlace` 0 à régler.
- Supposés : hauteurs des façades, dessins des vitrines, nom de quelques boutiques illisibles. Simplifiés : l'escalier du métro est peint (pas de creux), rues de traverse fermées à 6 m, suite de la rue à plat au-delà de 20 m de la porte.
- **Reste (B876)** : façade de Saint-Roch (dessinée puis retirée : l'îlot du lointain ferme la rue vers 100 m et la cachait), nuit des vitrines à regarder. La colonne Vendôme se voit au bout de Castiglione depuis T692 : `rivoli` v5 monte la rue jusqu'à la porte de `vendome` et replie `vendome-loin` (`vendome.md`). Pas de kiosque : aucun vu sur les photos. Pas d'abri de bus au nord : le trottoir n'a qu'un mètre.

## État des quais (T503, étape 2, à relire)

`tools/lieux/commun/quais.py` (plan, sol, parapet, bouquinistes, aires : les deux lieux), `facade_quais.py` (terrasse, Grande Galerie, Flore, guichets, ponts, péniches), `rive_gauche.py` (Légion d'honneur, Orsay, Caisse des dépôts, quais Voltaire et Malaquais, Institut), `atlas_quais.py`, `figures_quais.py`. Plan écrit dans le repère du jeu. Essai : `t503.test.mjs`. Mesures : `PROGRESS.md`, T503 étape 2.

- **Seine.** Même maillage et même programme que devant la place. À l'est de x = 110 elle passe, en 220 m, du turquoise de la place (demandé le 19 déc.) au vert-brun des photos, et son niveau de -2,6 à -6,5 m (`SEINE_EST` dans `decor/sud.ts` ; `niveau` dans `facade_quais.py` : les changer ensemble). Le shader y reflète la berge (mur, arbres, façades) sous un ciel voilé. La nuit et à Noël, `uEst` à 0 : teinte de la place.
- **Rive gauche.** Dans les paquets, sans appel de plus : ouest (x < 527) à `quai`, Orsay et la suite à `galerie`, chacun dans le lointain de l'autre. `rive-loin` (`decor/rive-loin.ts`), pièce sans triangle citée par `remplace`, replie les îlots de `lointain-ville` compris dans x 236 à 830, y -428 à -350,5 ; la place garde son lointain tel quel, `lointain.ts` n'est pas touché.
- **Orsay, à accorder avec le lointain de la place** (relevé et photos ; hauteurs au-dessus de la rue, en mètres) : façade à y = -343,5, de x = 543 à 717. Pavillons des horloges x 575 à 595 et 697 à 717, 1,7 en avant ; horloges au centre à 23, rayon 4,3 ; arc à 30,9 ; dôme d'ardoise à 35,2 ; figure à 40,6. Entre eux, sept baies de 14,57 : corniche à 17, attique à 23. Nef de verre de 25 à 33,6, faîte à 30 en retrait. Hôtel x 543 à 575, corniche à 25, comble à 30,9. Teintes (avant lumière) : pierre `#e9d8b8`, clair `#f2e7d0`, ardoise `#5c6068`, verre de la nef `#7a8892`, zinc `#929aa0`, baies `#687a76`. Légion d'honneur x 432 à 492, y -353,5, corniche à 11,5, coupole `#709c86` (centre 462,5 ; -354) à 18,7. Institut : coupole (1444,4 ; -315,3), 36,6, croix à 46.
- **Pavillon de Flore** repris d'après photo : deux étages d'ordres, chaînes d'angle à bossages, comble et cinq hautes souches. Le relief de Carpeaux garde nos figures : aucune photo proche obtenue.
- Au raccord (T504) : porte de `quai` au rang 4 de `GATES` ; `louvre` doit remplacer `zone-galerie-loin-louvre` et dessiner `porte-galerie` et `loin-galerie` au bout de ses guichets du sud ; `galerie` a `sansPlace` 180 et garde la ville lointaine (`horizon`).
- Lointain accordé au relevé : mur du quai sur sa vraie ligne, aile sud du Louvre lointain à 6,1° et 17,2 m de corniche ; berge, passerelle et pied du mur d'en face dans `quai-est`.
- Supposés : hauteurs, péniches, maisons des quais Voltaire et Malaquais (emprises et étages vrais, façades de trois modèles). Simplifiés : promeneurs des quais bas immobiles ; ponts, avenue Lemonnier et suite vers l'est fermés par une barrière. Reste : nuit, arrêts de bus, terrasses, B878 (deux sphinx de la terrasse ; façades propres de l'hôtel de Tessé et des Beaux-Arts).

## Étude du moteur (T493, lue dans le code, rien mesuré)

- Rien ne casse au-delà de 1 400 m sauf `LOIN` (1 500) : grille, ciel et panorama suivent la caméra ; plan lointain 1 600 m.
- Sortie est du jardin : (590, 0), normale (1, 0), gorge |y| ≤ 13,5 ; l'aire de `carrousel` commence à 587 au plus. Le paquet du jardin n'a pas de place (56 798 triangles sur 58 500) : sa vue vers l'est reste au lointain de la place (`louvre-loin`), que `carrousel` cache par `remplace`.
- Première chaîne sans murs : le jardin n'est plus dessiné à 180 m de la porte, en pleine vue. `carrousel` porte un `repli` fidèle (arbres, sol, façades, obélisque, avenue), `sansPlace` vers 180 ; `auFond` (`zones.ts`) doit retirer place et jardin dans la même image. `louvre` et `carree` portent leur propre image de l'axe. Recopier `voile` du jardin dans `carrousel`.
- Boucle : garder `parent`, ajouter `liens: [{ avec, x, y, nx, ny }]` et une table `PORTES` (parents et liens) lue par `porteVers`, `rangEn`, `touche`, `situer`, `loinLien`, `cacheeDici`, `joindre`, `accorder`, `dresserBarrieres`, `viesOuvertes` ; retour accepté vers le parent ou la zone d'où l'on vient. Sans `liens`, résultat identique à avant.
- Portes de `louvre` : 210 m entre elles, ou 70 m et cachées : chacune au bout extérieur de son guichet.
- Angles de la place : le mur du jardin (4,3 m) barre aujourd'hui les deux sorties ; aucune voie IA n'y passe, `LANES` et `AI_CARS` ne bougent pas.

T496, étape 1 (`review`) : `carrousel` v1, `tools/lieux/commun/carrousel.py` ; volumes, sol, lumière, arc complet. **Marches de la terrasse (monde plat)** : la terrasse est au niveau du jardin ; l'emmarchement est bâti en volume de part et d'autre de l'axe (douze marches jusqu'à 1,32 m, palier, glacis de gravier vers l'arc), solide ; une rampe pavée de 6 m, au sol, le traverse et l'on passe là. Ailleurs, mur de haie de 1,9 m. **Avenue en tranchée** : trou de 5,2 m et garde-corps ; on longe. **Bout** : lisse verte à x = 1000,4, à ôter à la porte de `louvre`. `remplace` nomme déjà les deux maillages de T495 : le palais à l'est de x = 1000 n'est donc plus dessiné depuis ce lieu, à porter dans `repli` ou un maillage léger. Pour T499 : `tuileries` v20 s'arrête à x = 590 (son sol va aujourd'hui à 600).

T496, étape 2 (`review`) : `carrousel` v2. 39 œuvres à leur place d'OpenStreetMap (`tools/lieux/commun/statues_carrousel.py`) : huit vrais scans CC BY, L'Histoire en miroir de La France victorieuse, 30 figures originales (`figures.py`, corps MakeHuman CC0 posé d'après photos, sans rien prendre aux scans NC) ; noyau cuit et figure fine à moins de 30 m. Massifs fleuris jusqu'au cœur, ifs taillés net et fermés aux passages, rez-de-chaussée du pavillon de Marsan et de l'aile nord en relief, pied des murs de l'arc à 1,6 cm du sol (B838). Mesures (`lieu.mjs`) : 1 765 836 octets (84 %), 1 319 212 téléchargés, 47 853 triangles, 27 appels, 17,6 Mio ; il reste 13 appels et 12 000 triangles, dont 6 et 5 000 gardés pour `repli`. **Supposés** : la place du Faune, les caps, les hauteurs de socle, les essences (OpenStreetMap n'en nomme que quatorze dans le lieu : arbres de la place à la bonne taille). **Reste** : `repli`, Feuillants au printemps, La Mort de Laïs, pavillon de Flore et aile sud à plat (à plus de 20 m du promeneur).

**Poids (propriétaire, 26 déc.)** : « On peut même complètement supprimer cette limite [15 Mo pour toute la carte]. Car elle a été conçue à un stade où on n'était pas capable de charger à l'approche des cartes. Par contre, je pense que c'est bien d'ajouter une limite max par zone géographique. » Le plafond commun est supprimé ; chaque lieu a le sien (`zones.md`, Budgets ; règle `budget-octets`), et le total de la carte est seulement affiché par `node test/lieu.mjs`.
