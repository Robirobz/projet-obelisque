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
