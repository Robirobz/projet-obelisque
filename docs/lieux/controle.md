# Contrôle d'acceptation d'un lieu (T361)

Depuis `client/` : `node test/lieu.mjs <nom> [--json] [--images]` (sans nom : toutes les zones de `ZONES`). Les mêmes règles passent dans `--fast` (`test/lieu.test.mjs`). **À lancer dès le premier paquet d'un lieu**, avant toute passe de détail. Aucun code par lieu : catalogue et paquet suffisent.

| Règle | Refuse |
|---|---|
| `marche-mur-invisible` | un arrêt sans rien de dessiné à 1,2 m |
| `marche-corps`, `marche-genou` | une face traversable à 1 m (0 case de 25 cm) ou 0,5 m (amas > 4) |
| `marche-poches` | 4 m² ou plus inatteignables, hors pelouses déclarées (`vie.pelouses`) |
| `solide-sans-dessin`, `marche-eau` | un solide touchable sans dessin ; marcher sur l'eau |
| `budget-*` | plus de `octetsMax` ou de 1 600 000 octets téléchargés en gzip, 60 000 triangles au pire endroit, 40 appels, 24 Mio de textures, attributs d'un matériau de la place non respectés (avec la marge et la part de chaque sorte) |
| `porte`, `raccord`, `catalogue` | zone non jointe à la place ; murs remplacés décalés (> 0,75 m en plan ou 4 m au faîte sur plus de 10 % des tronçons de 8 m) ; version, aire ou pièce remplacée fausses |
| `camera-pres`, `-derriere`, `-coupe`, `-masse` | pose tous les 3 m, 8 caps, distance et hauteur lues dans `src/tuning.ts`, `glisseMur` du jeu : à moins de 3 m du joueur ; hors de l'aire malgré la place derrière le joueur ; face à moins de 45 cm (≤ 40 ‰) ; dans un bloc haut (≤ 20 ‰) |
| `vie-*` | passants et voitures absents d'un cinquième de la profondeur ou loin du fond ; sièges tous près de la porte ; quelqu'un dans un solide |

Un défaut vrai et accepté va dans `client/test/lieu/exceptions.mjs` (zone, règle, valeur maximale, raison) : la règle échoue s'il empire, l'essai aussi quand la ligne ne sert plus.

`--images` (sonde, hors `--fast`) : construit `dist/`, ouvre le jeu en rendu logiciel et écrit `qa/lieu/<nom>.jpg`, douze vues à la caméra de jeu avec appels et triangles (mesuré : 92 s depuis T364, 4 cœurs). La 12e est la sortie dans la nuit de fête, forcée (aucune zone n'y ouvre).

T364 : `--court` écrit `<nom>-court.jpg`, cinq de ces vues sans la nuit (52 à 53 s mesurés) ; `--vue x,y,cap` (répétable, mètres et degrés, 0 = est, 90 = vers la Madeleine) écrit `<nom>-vues.jpg`, les vues demandées dans une seule sonde, et prévient si une pose n'est pas atteinte à pied. La sonde attend 20 images après chaque pose (à 6, le personnage était pris couché). `--neuf` (d'office pour un paquet v1) écrit `ATTENTION` au-dessus de 75 % d'un budget, sans échouer.
T626 : `--seul`, avec `--vue` ou `--court`, monte le lieu sans son parent ni ses enfants (le catalogue d'essai des lieux hors jeu) : on voit ses vues `repli-*`, et la porte fermée d'un enfant.

`npm run check -- --lieu <nom> [<nom>…]` (depuis `client/` ; tous les noms donnés sont contrôlés, T506) : le contrôle du lieu, les essais des zones (`vitest`, plus `<nom>.*` et les anciens du lieu), tsc et docs, en parallèle : 14 s (rue Royale), 20 s (Tuileries) sur 4 cœurs. `--fast` en entier une fois à la fin.

Limites : le dessin est échantillonné par cases de 25 cm, les faces transparentes comptent comme dessinées ; la caméra à pied n'a pas de collision (dos au mur elle passe dedans : compté, pas jugé, B712) ; rien ici ne juge l'aspect : regarder la planche.

## Maillages à portée (T624)
`budget-triangles` et `budget-appels` ne comptent un maillage qui a une `portee` que là où le moteur le dessine : à moins de cette distance de sa boîte (`enPortee` de `regles.mjs`, même calcul que `aPortee` de `client/src/zones/zones.ts`). Les lots de copies étaient déjà comptés ainsi.

## Avant de dessiner un raccord (T716)
`node test/lieu.mjs --raccord <parent> [--porte x,y,nx,ny] [<enfant>]`, **avant tout dessin** (5 s, sans navigateur). Il dit ce qui reste au pire point sous chaque plafond (triangles, appels, octets, téléchargés, textures), l'écart d'atlas de façades (python3, numpy, Pillow), les deux voisins à moins de 210 m de la porte, la marge à `BORNE_M` et `ZONES_PROTO`. Dernière ligne et sortie : `POSSIBLE` (0), `À ALLÉGER D'ABORD` (1, combien), `IMPOSSIBLE` (3, pourquoi) ; 2 : erreur. `--paquet <…-vN.txt>` juge une ancienne version du parent sortie de Git (sans ses annexes).

Réserve demandée, médianes des raccords publiés le 28 déc. (`RESERVE`, `test/lieu/raccord-avant.mjs`) :

| | Triangles | Appels | Fichier | Téléchargé | Textures |
|---|---|---|---|---|---|
| Parent (20 raccords : 179 à 8 161 triangles, 2 à 13 appels) | 4 000 | 6 | 62 000 | 47 000 | 0,5 Mio |
| Enfant (sa vue du parent) | 2 400 | 5 | 55 000 | 42 000 | - |

Limites : une médiane, pas un minimum (un raccord serré tient dessous : `havre` vers la rue d'Amsterdam, 2 576 triangles). La part de sol d'où un voisin reste en vue ne change pas le verdict ; rien ne remplace la marche à la porte.
