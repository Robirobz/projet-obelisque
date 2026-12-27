# Rue d'Amsterdam (lieu `amsterdam`, T616)

## Brouillon (27 déc.)
- `horsJeu` : pas encore raccordée à `havre` (tâche à part : porte, vues lointaines des deux côtés, `remplace`, `repli`). `proto` 11 alors que `ZONES_PROTO` vaut 8 : à remonter avant de l'ouvrir en ligne.
- Constructeur `brouillon`, repère [-127, 1228, 114,3], aire de 11,2 m entre les fronts (à 12 m entiers, `camera-coupe` à 40,4 pour mille) et parvis de la place de Budapest.
- Mesuré (`lieu.mjs amsterdam`, v2) : 1 119 036 octets (53 %), 32 381 triangles au pire (54 %), 22 appels (55 %), 16,9 Mio de textures (70 %), aucun `ATTENTION`. Reste la place de la vue lointaine de la rue suivante (3 000 triangles, 11 appels).
- **Corrigé d'après photos (T618, v2)** : flanc de la gare de 7,5 à 19,9 m (`etages`, le bâtiment OSM d'un niveau l'emportait) et sans boutiques (`sans_boutique`), pavés y 125–214, passages revus, févier à leur teinte (`essences`, silhouette de platane). Écorce reprise du paquet `royale` (repli de `ecorce()`).
- Restent : façade propre de la gare (arcades, menuiseries), pavillon de la cour du Havre, immeuble de verre au fond de Budapest, angle moderne y 130–160, métro Liège, commerces, stationnement (impossible tant que `pietons`), raccords `havre` et `clichy`. Rien sur iPhone.

## Volumes, lumière et sol (T620, v3, 27 déc.)
- **Ouverte aux voitures** : `pietons` retiré (une erreur du brouillon). Rangs garés vus sur photos (`garees_rangs` : gare y 45–128, taxis y 150–196, pair y 255–295, impair y 340–370), le nez vers la gare : 21 voitures, une sortie devant chacune, aucune à moins de 3 m de l'axe.
- **Volumes** (`fronts`) : 39 maisons aux largeurs et aux niveaux de la Ville, corniche de 16,6 m plus 3 m par niveau au-delà de 5, à 0,9 m près (cet écart est à l'estime). Genre `g`, flanc de la gare : arcades vitrées jusqu'à 7,3 m, menuiseries de métal, allège de pierre, trois étages (arcades et étages à l'estime : les vues sont cadrées bas). Genre `v`, moderne à bandeaux vitrés : angle y 122–162, immeuble à grandes baies y 24–44 côté pair, immeuble courbe au fond de Budapest et pavillon de la cour du Havre ramené à 7 m (`genres`).
- **Sol** : les taches brunes étaient les plaques chaudes de l'enrobé (`enrobe_grenu_ici`) : `grain_route` 0,08 et `route_neutre` 0,6. Bande cyclable côté pair de y 26 à 122 (`bandes_velo`), plus de tirets d'axe (`sans_axe`).
- **Mobilier** : potelets de fonte en copies (12 triangles) tous les 4,5 m à la place des bornes de pierre, aucun devant un rang garé.
- Mesuré (`lieu.mjs amsterdam`) : 1 207 824 octets (58 %), 40 137 triangles au pire (67 %), 26 appels (65 %), 16,9 Mio, aucun `ATTENTION`. Test : `t620-amsterdam.test.mjs`. Les autres paquets n'ont pas été rebâtis (leur relevé manque dans ce dossier) : chaque ajout de `commun/` dépend d'un champ que seule cette fiche porte.
- **Pas trouvée** : la cause des éclats en damier bleu et blanc. Le flanc de gare où on les voyait n'a plus ces pièces ; à revoir sur les devantures du côté pair à la passe des façades.
- Restent : bouche de métro Liège (hors de l'aire), figurines vélo, lignes jaunes, amorces des rues de côté, portes et pilastres de la gare, verre sans reflet, pavés peu lisibles, févier à silhouette de platane, raccords `havre` et `clichy`. Rien sur iPhone ; aucune suite de rendu.
