# George-V (`georgev`, T614) : premier brouillon

Relevé et commerces : `docs/details-georgev.md`. Fiche : `tools/lieux/georgev/fiche.json` (rang 22, proto 10, `horsJeu`, x -1465 à -1890, `repere` [-1465, -3, 180] : y local vers l'Étoile, x local vers le nord ; style `rue`).

## Mesuré au 27 déc. (`node test/lieu.mjs georgev`, paquet v1)
- 1 490 796 octets sur 2 097 152 (71 %) ; 1 111 266 téléchargés sur 1 600 000.
- 43 890 triangles au pire sur 60 000 (73 %) ; 22 appels sur 40 ; textures 16,8 Mio sur 24. Reste pour la vue lointaine de l'Étoile : 16 110 triangles et 18 appels (demandé : 3 000 et 11).
- `vie` : 150 passants, 44 voitures garées, à pied jusqu'à 424 m de la porte.
- Réglages d'allègement : `allege` 1, `terrasses` 3, `pas_bornes` 12, `sol` 576 × 1408. `relief` 1.5 tombait à 20 840 triangles, façades presque plates : écarté.

## Limites
- `parent` `elysees`, `sansPlace` 0, toujours `horsJeu` : manquent `voisin` et `repli` (la vue de chaque lieu dans l'autre, `fiche.md`) avant de l'ouvrir.
- Le bout x -1890 est fermé par un mur d'immeubles (celui des bouts du brouillon) : `etoile` le remplacera.
- Aire en boîtes : 3 cases de « mur invisible » aux coins de l'avenue George-V, en exception (B927).
- Façades du brouillon (ordonnance générique) : aucune enseigne, aucun notable dessiné (B928). Sol pavé marbré, très contrasté à la caméra : à adoucir.
- Aucune suite de rendu, rien vu sur iPhone. Cinq vues logicielles regardées (`--court`).
