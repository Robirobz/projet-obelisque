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
