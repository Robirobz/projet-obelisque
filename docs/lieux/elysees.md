# Champs-Élysées, avenue basse (`elysees`)

Détails et commerces : `docs/details-elysees.md`.

## T613 (27 déc. 2026) : relevé et premier brouillon
- Rang 21, `proto` 10, **`horsJeu`** : le parent `rondpoint` n'était pas poussé. Cadre x -1465 à -1000 ; porte (-1000, -3), normale (-1, 0) ; bout libre à -1465.
- Repère [-1000, -3, 180] : y local vers l'Étoile, x vers le nord. Aire tenue à la main (crans aux édicules, six bouches de rues) ; `_barrer` pose les barrières.
- Mesuré (`test/lieu.mjs`) : paquet 1 201 292 octets (57 %), 37 907 triangles au pire (63 %), 22 appels, textures 15,9 Mio. Il reste plus de 3 000 triangles et 11 appels pour la vue lointaine.
- `relief` 1,5, relief entier sur les 120 premiers mètres : partout, 57 082 triangles.
- **Au raccord** : `catalogue.parent` "rondpoint", `fermeture` "barriere", `porte` -2 (au lieu de "grille" et -1), rang après celui du parent, retirer `horsJeu`, `lieu.py --catalogue`, puis `lieu.mjs` et `voisin` des deux côtés.
- **À faire** : enseignes (`style.commerces`), notables (`tools/lieux/elysees/notables.json`, Païva en premier), vue lointaine de `georgev`, passages piétons et terrasses sur photos, carte.
- **Limites** : teintes et façades à l'estime ; monde plat ; pas de voitures IA ; une case d'arrêt invisible à la bouche du Colisée (exception) ; dos à la porte, vide tant qu'il n'y a pas de parent ; rien vu sur iPhone.
- **Œuvres à ne pas dessiner** (auteurs vivants ou protégés) : aucune identifiée dans le cadre au relevé ; non cherchées sur photos.

## T616 (27 déc. 2026) : hauteurs réelles, rez-de-chaussée hauts, commerces (v2)
- **Volumes** : `style.fronts`, 36 immeubles un par un, corniche 5,75 + 0,95 + 3,2 m par étage (niveaux du relevé moins rez-de-chaussée et comble, 8 au plus) : 9,9 à 32,3 m, huit hauteurs. Genre et ton changent d'une voisine à l'autre ; genres et tons à l'estime.
- **Rez-de-chaussée** : `rdc` 5,6 m partout, glaces de 3,9 m (`glace`). **42 commerces** du tableau (`style.commerces`, `boulevard`), pièces de `commun/boutiques_avenue.py` (36 enseignes neuves, 6 reprises). `sur()` écartait tout front à plus de 32 m de l'axe : `fronts_large` 40 le lève (boutiques, terrasses).
- **Platanes** : à la hauteur de la Ville (`arbres_haut` 15,5 m, celle du modèle : ils étaient 40 % trop hauts), houppiers resserrés à 3 m de part et d'autre du rang (`rideau`, [E]).
- **Mesuré** (`test/lieu.mjs`) : 1 529 256 octets (73 %), **59 692 triangles au pire (99 %)**, 29 appels, textures 19,4 Mio. Vues : 33 à 49 appels, 67 000 à 96 000 triangles.
- **Payé par** : `allege` 2, `rdc_plat`, plus de `relief_plein`, 4 terrasses de mobilier : les étages sont plus plats qu'en v1 à 8 m.
- **Réserve non tenue** : il fallait laisser 12 000 + 3 000 triangles ; il en reste 308. Leviers : rang des vitrines (P vers T), `allege` 3, `relief` 1, moins de mobilier.
- `tronchet` rebâti après les changements de `commun/` : paquet identique.
- **Pas fait** : trottoirs larges (au sud vers -1240, l'asphalte et une voiture garée vont à 4 m des fronts ; l'avenue n'a pas de stationnement), teinte des ombres, sol. Enseignes et vitrines non relevées sur photos ; aucun nom cherché au registre. L'essai `t553-commerces` ne lit pas les enseignes de ce lieu dans le paquet (pas de `rangees.json` sans parent).
- **Non vérifié** : écorce des platanes (la photo n'a pas pu être téléchargée ici, repli du constructeur) ; rien sur iPhone ; aucune suite de rendu.

## T619 (27 déc. 2026) : trottoirs larges, plus de stationnement, triangles jamais vus (v3) — **inachevée**
- **Trottoirs** : le relevé des bordures de la Ville s'interrompt au coin de quatre rues de côté (Marbeuf, Pierre-Charron, Lincoln, La Boétie) et la chaussée, remplie de proche en proche, débordait par là sur tout le trottoir du sud après y local 165 et du nord après 265 (asphalte jusqu'à 2,5 m des fronts). `style.bordures_tenues` [-12,7, 15,1, 1] : hors de cette bande, la chaussée du relevé ne vaut que sur le ruban des rues de côté élargi de 1 m. Mesuré sur le plan, tous les 20 m : chaussée de x local -12,1 à -12,6 jusqu'à 14,4 à 14,9 (27 m), trottoirs de 19 à 21 m des deux côtés, les deux rangs de platanes dessus. Essais écartés : traits de bordure élargis (ferme le nord, pas le sud), bouts libres joints au mur le plus proche, cordes cherchées par parcours (ne converge pas : une bordure entière manque à l'est de Marbeuf).
- **Voitures garées** : `style.garees` "rues" : aucune sur l'avenue, une par bordure de rue de côté au-delà de la ligne des fronts, tournée vers l'avenue : 8 (44 avant). Une liste vide aurait laissé le jeu garer lui-même le long de l'avenue (`vie-zones.ts`). Exception `vie-autos` : premier cinquième vide.
- **Triangles, ce que chaque étape a rendu** (au pire, `test/lieu.mjs`) : 59 692 au départ ; trottoirs et stationnement : 59 328 (-364) ; `caches.py` (`elysees/caches.txt`, 3 106 triangles jamais vus sur 49 432, de 17 176 yeux, 2 min 45) : **56 276** (-3 052). **Objectif de 47 000 non tenu : il reste 9 276 triangles à ôter.** Pas commencé : mobilier répété par niveaux de distance (`mobilier1` à `3` : 11 147 triangles cuits, dont 2 020 de barrières de rues), étages hauts et rues de côté (`pierre-a/b` 14 147), profondeur des vitrines éloignées (`boutiques-ombre` 4 170, `boutiques-relief` 4 293) ; restent aussi `murs-dos` 5 248 (vus au travers des glaces, `caches.py` ne les ôte pas) et le rideau des platanes, 6 510 en un seul maillage.
- **Mesuré** (v3) : 1 395 064 octets (67 %, 33 % libres), 29 appels (11 libres), textures 19,4 Mio. Vues aux poses de T616, avant `caches.txt` : 33 à 45 appels, 67 364 à 85 819 triangles.
- **`caches.txt` est à refaire** (`python3 tools/lieux/commun/caches.py elysees`) dès que le bâti, les commerces ou le mobilier changent : un fichier périmé coûte des triangles, jamais un trou.
- **Pas fait** : teinte des ombres sous les arbres et au pied des fronts (étape 3) ; vitrines selon le métier (étape 4 : Loulou Citron montre encore vélos et ballons à côté des mannequins).
- **Défauts connus** : B937, quatre cases d'arrêt sans dessin au pied du front en retrait du sud (-1376 à -1369, -36,4), apparues avec les trottoirs larges (exception `marche-mur-invisible` portée de 1 à 5) ; B938, à la bouche de la rue Pierre-Charron (pose -1300, -27) le flanc d'immeuble est un mur nu.
- **Autres paquets après le changement de `commun/brouillon.py`** : `tronchet` identique à l'octet. `georgev` et `haussmann` : même paquet avec et sans le changement de T619, mais **différent de celui du dépôt** (cause non établie : relevé retéléchargé ou pris à un autre arbre de travail, ou les changements de T616 à `maisons.py` et `boutiques.py`, vérifiés alors sur `tronchet` seul) ; leurs paquets du dépôt n'ont pas été touchés. `royale` : non rebâti, le relevé n'a pas pu être téléchargé ici.
- **Non vérifié** : rien sur iPhone ; aucune suite de rendu ; coût par image.
