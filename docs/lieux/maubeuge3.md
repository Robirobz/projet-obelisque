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
