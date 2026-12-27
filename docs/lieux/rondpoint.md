# Le Rond-Point des Champs-Élysées (lieu `rondpoint`)

## T612, premier jet (27 déc.)

Cotes, commerces, œuvres : `docs/details-rondpoint.md`. Enfant de `champs` (porte x -600, vers l'ouest), rang 20, `proto` 10, **`horsJeu`** : le jeu ne l'ouvre pas encore.

- **Constructeur** `rondpoint` (`tools/lieux/commun/rondpoint.py`) : le brouillon `boulevard`, plus huit bassins avec jet, la vasque de la fontaine du Cirque, le théâtre du Rond-Point à son emprise (volume, baies, comble). Marigny est dessiné par `champs` : son emprise reste vide ici.
- **Allégé** : un arbre du relevé sur plusieurs (11 m), un banc sur trois, une lampe sur deux, relief 1,5, un seul bac par rue barrée (408 bacs coûtaient environ 9 000 triangles).
- **Mesures v1** (`lieu.mjs`) : 1 458 412 octets (70 %), 1 087 345 téléchargés (68 %), 31 989 triangles au pire (53 %), 20 appels sur 40, textures 17,5 Mio (73 %). Reste pour la vue lointaine de `elysees` : 28 000 triangles et 20 appels.
- **Vues** (rendu logiciel) : dans la chaîne (`horsJeu` ôté le temps de la sonde) l'avenue est nette ; seul (`--court`, `--vue`), le sol montant du lointain de la place recouvre tout à l'ouest de x -706.
- **Exceptions** du contrôle (`marche-corps`, `marche-genou`) : ce même lointain (`lointain-ville`), qu'au-delà de `sansPlace` le jeu ne dessine plus. À ôter au raccord.

## Raccord, ce qui manque

1. **`champs` se ferme** au bord ouest : bacs solides à x -600,7 en travers de l'avenue. Il faut les ôter et poser `porte-rondpoint` ; il est plein (59 983 triangles sur 60 000, 39 appels) : retirer d'abord environ 3 000 triangles.
2. **Vue lointaine** du Rond-Point dans `champs` (`loin-rondpoint`) et de `champs` ici (`repli`, `remplace`) : aucune.
3. **Lointain de la place** : découper dans `lointain.ts` ce qui est à l'ouest de x -696 (sol montant, massifs).
4. **`sansPlace` 90** : au-delà, l'obélisque et la place disparaissent quand on regarde vers l'est. À remplacer par la découpe et une valeur plus grande.
5. **Serveur** : `proto` 10, à redéployer à la main à l'ouverture.

## Limites

Façades du Rond-Point et théâtre : de série ou de premier jet, sans photo ; aucune enseigne ; luminaires des bassins non dessinés. Voiture non conduite dans la sonde. iPhone et temps d'image non mesurés.

## Essais

`npm run check -- --lieu rondpoint` (aucun essai propre au lieu).
