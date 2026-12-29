# Pont-Neuf (`pontneuf`, T824) : relevé et brouillon

Quai du Louvre après le pont des Arts, Pont Neuf, statue d'Henri IV, square du Vert-Galant, place Dauphine. Brouillon `horsJeu`, non relu à l'écran. Coordonnées du jeu (obélisque, x est, y nord, tourné de 25,8°). Sauf mention, mesuré sur OSM (29 déc. 2026) à environ 1 m ; **supposé** = de mémoire ou estimé.

## Portes et aire
- Ouest, vers `arts` : (1500, -63), normale (0,968 ; 0,250), chaussée du quai du Louvre (bordures y -74,6 et -50,4 à x 1500).
- Est, vers `orfevres` : (1850, -271), normale (0,886 ; -0,463), quai des Orfèvres (bordures y -274,8 et -264,9, façades -262,7, parapet -278,7). L'aire s'arrête vers x 1858. Pas encore posée dans la fiche : `catalogue` n'a que la porte d'entrée.
- Cadre x 1490 à 1880, y -330 à -10 (390 × 320 m) ; praticable en bandes étroites.

## Dimensions
| Élément | Mesure |
|---|---|
| Quai | axe (1500,-63) (1580,-46) (1660,-33) (1748,-18) ; chaussée 16 à 18 m ; parapet côté Seine y -52 à -38 ; quai bas en dessous |
| Grand bras | y -30 à -182 (~150 m) ; contour ~23 m demi-lunes comprises, chaussée 11,4 m ; axe penché ~2,5° |
| Petit bras | y -225 à -308 (~83 m) ; chaussée 11 m |
| Demi-lunes | saillie ~3,5 m, pas ~22,5 m ; 6 par côté (grand bras, 7 arches), 4 (petit bras, 5 arches) |
| Pont entier | ~238 m, large ~21 m, ~381 mascarons : **supposé** |
| Candélabres | noirs, lanterne unique, sur les demi-lunes et parapets ; ~5 m **supposé** (154 lampadaires OSM dans le cadre) |
| Statue | (1714,5, -201), emprise 5 × 2 m ; bronze de F.-F. Lemot ; socle blanc ~7 m, ensemble ~14 m **supposés** |
| Terrasse | x 1701 à 1729, y -222 à -182, murée ; deux volées de 33 marches à x 1703 |
| Square | x 1603 à 1691, y -212 à -184 (~88 × 28 m) ; deux pelouses x 1624 à 1684 ; 24 arbres OSM (tilleuls 6, marronniers 4, charmes 2, arbres de Judée 2...) ; ~7 m sous le pont **supposé** |
| Place Dauphine | triangle sablé x 1798 à 1881, base ~50 m à l'est ; 43 marronniers ; entrée ~6 m entre x 1764 et 1778 (102 × 67 m hors tout, Wikipédia fr) |
| Façades Dauphine | sud : égout 19 à 25,5 m, 5 à 7 niveaux ; nord : 16 à 20,5 m |
| Eau | jeu : -6,5 m (comme `decor/sud.ts`, x > 110) |

## Teintes (lues sur photos, **supposées** au rendu)
Pierre du pont et du quai : beige clair grisé. Pavés du pont et de la place : gris foncé ; trottoirs en dalles gris beige. Candélabres et grilles : noir vert. Statue : bronze presque noir, socle blanc crème. Pavillons de l'entrée Dauphine : brique rouge orangé, chaînes de pierre claire, toits d'ardoise. Sol de la place : sable beige. Eau : vert sombre.

## Square en contrebas (sol du jeu plat)
- Décision du propriétaire (29 déc.) : **option B**. Square en contrebas du pont, vu depuis le parapet, sans y descendre (non praticable : un solide).

Choix par défaut de l'orchestrateur, non décisions du propriétaire : ne pas dessiner « Hautes Herbes » (T823) ni le monument à Jean-Paul II (T826), sans doute protégés ; « Souvenirs de la Cité » pour le nom douteux.

## Reste à dessiner à la main
Seine, murs et quais bas (reprendre `tools/lieux/commun/quais.py`), parapets, arches, demi-lunes, mascarons, candélabres, statue et socle (**aucun solide aujourd'hui, on la traverse**), escaliers, sol et bancs de la place Dauphine, deux pavillons brique et pierre, horizon (Institut, rive gauche, Samaritaine). Le brouillon peint du sol à la place de l'eau et n'a ni pont ni quais.

## Sources
- OSM (ODbL) par `lieu.py --releve` ; OpenCities ; BD TOPO (58 bâtiments, 42 rapprochés).
- Panoramax : d8b258f5-3de7-4bf4-8397-6da4eba867fd et bdd2812c-a415-4838-9ea7-ae157810a334 (pont, statue, pavillons, 1er juil. 2025), 3ef9707b-c444-4227-9e72-594560e3a205 (Dauphine, 1er juil. 2025), 8eaf610b-1ba5-41b1-815f-2bc667f6100f (28 juin 2026 : **installation temporaire bâchée sur le pont**, à ne pas dessiner), bb4b59b8-fed7-4793-a741-93075d4df658 (Saint-Germain-l'Auxerrois, 8 mai 2025), 2b68ef4e-ab24-4c58-a22c-5e8ca74d50d0 (quai des Orfèvres, 25 juil. 2025 : chantier avec bâches publicitaires).
- Place du pont : nom OSM officiel « Place du Pont-Neuf - Christo et Jeanne-Claude ».
