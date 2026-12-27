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
