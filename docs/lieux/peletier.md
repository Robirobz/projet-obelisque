# Rue Le Peletier (lieu `peletier`)

Deuxième des six lieux de la rue de Maubeuge (`maubeuge.md`) : La Fayette de la porte de `fayette` (622,6 ; 1355,6, s 311) au virage, puis Le Peletier jusqu'à la porte de `maubeuge1` (739,9 ; 1598), 265 m en jeu (mesuré). Relevé : `../details-fayette.md`.

## T652, fiche et premier paquet (27 déc.)

**Hors jeu** (`horsJeu`) jusqu'au raccord avec `fayette`, étape à part. `fayette` n'est pas rebâti.

- Constructeur `croisee` (deux tronçons, le second à 52°) : `repere` [622,574 ; 1355,63 ; 47,45°], deux boîtes, la seconde tournée. Largeurs du relevé : 19 m à La Fayette, 14 m à Le Peletier (façades à 14,6 m).
- Ouvert aux voitures, `proto` 9, `parent` `fayette`, `sansPlace` 0, porte reculée de 3 m. 20 voitures garées sur deux lignes (`garees_lignes`), dans le sens réel.
- Notre-Dame-de-Lorette ferme la rue Laffitte (vue depuis le carrefour) : volume simple `eglise_loin` (nef, portique, fronton), et `ouverts` pour que le cadre ne bouche pas la rue. Détail à faire : budget réservé 3 000 triangles.
- Chaussée : `grain_route` [0,1 ; 0,09] au lieu de [0,32 ; 0,09] : pas de grandes taches sur les vues regardées.
- Des potelets ferment un coin du virage qui arrêtait sans rien de dessiné.

**Mesuré** (`lieu.mjs`, sans ATTENTION) : 1 108 488 octets (53 %), 25 930 triangles au pire (43 %), 20 appels, 15,5 Mio de textures (64 %). Vues regardées : 23 à 45 appels, 44 000 à 77 000 triangles ; 100 et 212 000 en regardant vers la place (avant la dernière retouche). La réserve de `maubeuge1` (3 000 triangles, 11 appels) reste libre.

**Reste** : façades et commerces (Le Peletier sans photo), notables (`tools/lieux/peletier/notables.json`), piste cyclable, métro, raccord (vues lointaines, `porte-peletier` dans `fayette`, retrait de `horsJeu`).

**Pas vérifié** : hauteurs comparées au relevé de l'IGN ; sol entre le bord du cadre et l'église (une bande claire au pied) ; iPhone ; temps d'image.

## T652, étape 2 : volumes, lumière, sol (27 déc., paquet v2)

Toujours **hors jeu**. Champs : `fiche.md`, « Profil d'une rue à sens unique » et « Double sens cyclable ».

- **Rue La Fayette** (y local -32 à 186) : le profil de `fayette` continue (`style.profil`) : piste cyclable de 1,8 m derrière sa bordurette (5 tronçons), deux files, la ligne du couloir prolongée en tirets blancs à 2,8 m de l'axe, aucun trait jaune (le couloir de bus finit avant le lieu) ; tirets et chevrons dans les 5 carrefours. `grain_route` 0,08. L'usure (piste plus sombre, reprises de tranchées) est peinte après le lissage de `croisee`, qui n'en laissait qu'un dixième.
- **Rue Le Peletier** (`style.contresens`, `commun/contresens.py`) : ligne de tirets de 3 m tous les 6,5 m à 0,3 m à droite de l'axe (sens des vélos, vers le nord), bande de 1,5 m, pictogramme et flèche au début de chaque tronçon, voitures garées au-delà (flanc à 0,26 m de la bande, mesuré par l'essai) ; reprises de tranchées sur 4,2 m de part et d'autre. Disposition **estimée** : aucune photo de la rue.
- **Hauteurs** contre la BD TOPO (gouttière, `data.geopf.fr`, non commité), 45 façades du lieu : écart moyen absolu 2,77 m avant, 1,05 m après ; médiane +0,80 puis -0,70 m ; pire -6,0 puis +4,7 m. 12 immeubles recalés par `etages`.
- **Notre-Dame-de-Lorette** : pierre (204, 182, 154) et zinc du relevé au lieu de (216, 204, 180), qui lisait blanc. Le sol s'arrêtait au cadre : deux plans d'enrobé (`volumes[0].rue`, 4 triangles) portent la rue Laffitte du cadre au portail et la rue en travers ; la bande claire a disparu sur la vue du carrefour. Deux fronts essayés le long de la rue puis retirés : la rue n'est pas dans l'axe de la nef (la caméra du carrefour est à 7 m de cet axe), ils cachaient l'église ou ne se voyaient pas.
- **Teintes** mesurées sur capture (rendu logiciel, soleil) : pierre au soleil (228, 217, 196), relevé (231, 216, 196) ; pierre à l'ombre (134, 124, 116), relevé (146, 124, 103) : l'ombre du jeu est plus froide (bleu moins rouge : -18 contre -43), non corrigée, les photos du relevé sont sous ciel couvert. Enrobé au soleil (83, 74, 75), trottoir (108, 102, 105).

**Mesuré** (`lieu.mjs`, après la fusion de la branche) : 1 122 848 octets (838 525 téléchargés), soit 14 360 de plus qu'en v1 ; 26 621 triangles au pire (691 de plus) ; 20 appels ; 15,5 Mio de textures ; aucun programme de plus. Vues à la caméra du jeu : 33 à 45 appels, 59 000 à 82 000 triangles dans le lieu ; 120 et 250 000 vers la place.

**Reste** :
- B950 : deux fronts ne suivent pas l'étiquette de leur immeuble : rangée 20 (x -15, y 72) à 23,0 m pour 25,0 ; rangée 19 (x -93, y 257) à 16,8 m pour 19,0 (essayer `fronts_par_immeuble`).
- B951 : place Kossuth. Elle est hors du cadre (x -114, y 292 pour un cadre à -105 et 290) et le relevé s'arrête à y 1660 : la rue finit sur une façade de fermeture, 35 m après la porte de `maubeuge1`. À faire avec le raccord de `maubeuge1`.
- Toits et angles : aucun mur nu sur les 9 vues regardées ; le lieu n'a pas été parcouru angle par angle.

**Incident** : en retirant les deux fronts, le corps de `v_eglise_loin` a été supprimé par erreur ; les commits 82bda0c4 et 33de36df (poussés, à ne pas reprendre) avaient un paquet sans l'église. Rétabli, avec l'essai « Notre-Dame-de-Lorette est dessinée ». La pierre du relevé ne vaut que pour un volume à `rue` : l'église de `maubeuge1` garde ses tons, les deux lieux ne la teintent donc pas pareil (à trancher au raccord).

**Pas vérifié** : la planche finale `apres.jpg`, refaite après ce rétablissement et la fusion, n'a pas été regardée (les vues de près regardées datent d'avant) ; teinte des ombres portées au sol (zones de mesure mal choisies) ; le pictogramme de la rue Le Peletier de près ; l'essai neuf n'a pas été montré rouge sur le paquet v1 ; l'essai `relais` T194 a échoué une fois sur un délai (1,66 s pour 1,5), vert à la relance ; temps d'image ; iPhone.
