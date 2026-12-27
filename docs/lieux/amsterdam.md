# Rue d'Amsterdam (lieu `amsterdam`, T616)

## Brouillon (27 déc.)
- `horsJeu` : pas encore raccordée à `havre` (tâche à part : porte, vues lointaines des deux côtés, `remplace`, `repli`). `proto` 11 alors que `ZONES_PROTO` vaut 8 : à remonter avant de l'ouvrir en ligne.
- Constructeur `brouillon`, repère [-127, 1228, 114,3], aire de 11,2 m entre les fronts (à 12 m entiers, `camera-coupe` à 40,4 pour mille) et parvis de la place de Budapest.
- Mesuré (`lieu.mjs amsterdam`, v2) : 1 119 036 octets (53 %), 32 381 triangles au pire (54 %), 22 appels (55 %), 16,9 Mio de textures (70 %), aucun `ATTENTION`. Reste la place de la vue lointaine de la rue suivante (3 000 triangles, 11 appels).
- **Corrigé d'après photos (T618, v2)** : flanc de la gare de 7,5 à 19,9 m (`etages`, le bâtiment OSM d'un niveau l'emportait) et sans boutiques (`sans_boutique`), pavés y 125–214, passages revus, févier à leur teinte (`essences`, silhouette de platane). Écorce reprise du paquet `royale` (repli de `ecorce()`).
- Restent : façade propre de la gare (arcades, menuiseries), pavillon de la cour du Havre, immeuble de verre au fond de Budapest, angle moderne y 130–160, métro Liège, commerces, stationnement (impossible tant que `pietons`), raccords `havre` et `clichy`. Rien sur iPhone.
