# La Colonnade et la place du Louvre (`colonnade`, T823)

Relevé du 29 décembre 2026. Hors jeu (`horsJeu`), étapes 1 et 2 dessinées (paquet v4 : la façade de la Colonnade). `[O]` mesuré sur OpenStreetMap, `[P]` vu sur photo, `[S]` supposé, non vérifié.

## Repère et ouvertures

- Repère local de la fiche : origine jeu (1541,5 ; 53), axe nord local à 6,76° ; u vers l'est local, v vers le nord. Cadre du relevé : x 1455 à 1680, y -80 à 175.
- Porte vers `carree` : (1464,6 ; 53,19), normale (0,99305 ; 0,11771). Avancée de 1,6 m vers l'est depuis (1463 ; 53) : l'aire de `carree` finit vers x 1464,9.
- **Porte provisoire** dans la fiche : (1477 ; 54,66), sans `parent`, `porte` -1, `grille`. Deux raisons : la vraie porte est à 146 m de la porte ouest de `carree` (1320 ; 36), en vue (règle `catalogue` : 210 m, ou 70 m et cachées) ; et `louvre` dresse `loin-carree-carree` à x 1473 (19 points, `t715-murs`), dans l'aire.
- **Au raccord** : remettre la porte, `parent` `carree`, `porte` -2, `fermeture` `barriere`, `style.aire[0][0]` -79,5 ; `carrefour` de `carree` = [`louvre`, `colonnade`] et de `colonnade` = [`carree`] (les deux portes se chargent alors ensemble ; pas essayé). Le mur `loin-carree-carree` part quand `carree` est montré : le cas devra être traité dans `t715-murs`.
- **Le raccord rouvre aussi le passage** : `commun/colonnade.py` ferme sa voûte à u -76,3 (`BOUT`, vraie porte) par une vue peinte de la cour (morceau `vue`) et par un solide ; ôter les deux, prolonger la boîte d'aire du passage, qui s'arrête à u -67, et vérifier que la voûte (4,6 m de large, 7 m de haut [S]) tombe sur celle de `carree`.
- Ouverture sud proposée, non posée : (1549,1 ; -36,4), normale (0,118 ; -0,993), rue de l'Amiral-de-Coligny sur le quai du Louvre ; x > 1500, elle mène à `pontneuf`.

## Dimensions

| Ouvrage | Mesure |
|---|---|
| Colonnade, façade est | u ≈ -61, v -78 à +96, environ 174 m [O] ; Wikipédia écrit 183 m, l'emprise du plan est gardée ; avant-corps central et pavillons d'angle |
| Hauteurs, depuis la place | bandeau 8,4 à 9,05 m, dés jusqu'à 10,2, chapiteaux 22,5, corniche 25,7, balustrade 27,5, fronton environ 31,4 [P], lues sur photos redressées ; l'échelle recoupe à 3 % près la colonne de 12,3 m et l'avant-corps de 28,2 m |
| Colonnes | 12,3 m sur 1,16 m (Endo 2026) ; 14 par galerie (six couples, une seule à chaque bout), soit les « 28 colonnes jumelées » de Wikipédia ; 8 à l'avant-corps, 2 par pavillon : 40 en tout [P] ; pas des couples 6,8 m, entraxe 1,75 m [P] |
| Fronton | cimaise de deux pierres de 17,5 × 2,6 × 0,48 m (Wikipédia) ; rampant dessiné 16,1 m, calé sur la largeur de l'avant-corps au plan : écart de 1,4 m gardé |
| Baies | soubassement 1,9 m de large, de 1,1 à 6,45 m ; étage 2 × 5 m ; pavillon 4 × 10 m ; grand arc 6 m ; portes latérales 3 m [P] |
| Ordre | soubassement lisse à fenêtres cintrées, étage à colonnes corinthiennes jumelées en deux galeries, pavillon central à fronton triangulaire, balustrade plate sans comble [P] |
| Fossé (creusé en 1964) | de u -61 à -36, environ 25 m [O], sec ; profondeur [S], 6 à 7 m |
| Pont d'entrée | v 5 à 14, évasé à -1 et 20 côté place [O] |
| Esplanade | u -36 à -12, sol stabilisé, bornes et chaînes au bord de la rue, une marche [P] |
| Rue de l'Amiral-de-Coligny | axe u ≈ -4 [O], pavés, autocars en file, passages piétons [P] |
| Place du Louvre | u 4 à 38, v -44 à 59 [O] ; stabilisé, pelouses, arbres taillés (39 dessinés), mâts noirs, bancs [P] |
| Saint-Germain-l'Auxerrois | x 1585 à 1666, y 21 à 72, égout 20 m [O] ; porche à cinq arches, pignon à rose, grille [P] |
| Beffroi (Ballu, 1858-1863) | x 1580 à 1590, y 62 à 74, environ 9 × 11 m, 50 m, égout 46,5 [O] ; gothique, étage octogonal [P] ; carillon de 38 cloches [S] |
| Ancienne mairie du 1er (Hittorff, vers 1859) | x 1580 à 1620, y 77 à 128, égout 17 m [O] ; reprend le pignon à rose de l'église, trois grandes arches, grille ; devenue « QJ » (maison de la jeunesse) [P], date du transfert [S] |
| Îlot nord (Rivoli) et îlot sud | égout 21,5 et 20,5 m [O] ; au sud, rez-de-chaussée à arcades [P] |

## Teintes (à l'œil sur photo, [S])

Colonnade beige ocre clair ; soubassement un peu plus gris ; église gris-beige plus sombre ; mairie crème (OSM `#ffe0a0` [O]) ; beffroi beige clair ; sol stabilisé sable ; pavés gris ; grilles et mâts noirs.

## Notables hors bâtiments

« Hautes Herbes », sculpture d'acier de Béatrice Guichard (2003), vers (1554 ; 64) [O] : œuvre d'une artiste vivante, avis du propriétaire avant de la dessiner. Mosaïque Invader vers (1540 ; 160) et édicule de métro Guimard vers (1537 ; 157), hors de l'aire [O].

## Photos Panoramax regardées

2025-03-15 : `c3e4eff5` (Colonnade), `6d44f2d3` et `34121372` (mairie, beffroi, église), `60d56b17` (place, îlot nord). 2025-05-08 : `0269c637` et `cdc5a994` (façade, esplanade, autocars), `d7e33cad` et `c30da3a5` (beffroi), `8077e9d2` (chevet, arcades), `63e7cde7` (entrée, bornes), `d720aeeb` (façade de la mairie), `380a4293` (vue du quai). 2025-06-21 : `62ef9ce3` (rue Perrault). Wikimedia Commons : accès refusé (trop de requêtes).

Façade redressée pour les mesures : `9a545796`, `4c907fc7`, `cf652015` (2025-05-08) ; regardées, jamais copiées.

## Autres sources

OpenStreetMap (ODbL) ; Wikipédia, « Palais du Louvre » (28 colonnes jumelées) et « Colonnade du Louvre » (longueur, pierres du fronton, 1667-1674, Perrault, Le Vau, Le Brun ; fronton de Lemot, 1808-1810) ; `details-louvre-carree.md` ; Endo 2026, *Japan Architectural Review*, doi 10.1002/2475-8876.70057 (dimensions de la colonne, lues dans un extrait de recherche, l'article lui-même refusé).

## Étape 1 : volumes, lumière et sol

- Fichiers : `tools/lieux/commun/colonnade.py` (classe `Colonnade`, sur `Brouillon`), `commun/atlas_colonnade.py` (feuille 1024 × 1024 depuis l'étape 2, pierre d'`atlas_carree`). Trois matériaux `z-colonnade`, `-dos` (ombre), `-creux` (galeries, voûte, fossé).
- Hauteurs, toutes [S] sauf le palais (tableau plus haut) : galeries creusées de 4,2 m ; fossé 6,5 m ; parapet 0,86 m. Église : porche 7,4 m, bas-côtés 12, faîte 29. Beffroi : carré jusqu'à 31, octogone jusqu'à 45,6. Mairie : faîte 22, pignon 28,5. Fenêtres et arcades peintes.
- Fossé : trou dans le sol (`TROUS`), parapet solide partout. L'aire suit le bord par boîtes en escalier ; `sans_fermeture` ôte les potelets d'office.
- Au sud, l'aire s'arrête à v -88,5 : plus loin, `chez_voisin` ôte tout ce qui est dessiné chez `arts` ou `pontneuf`, le parapet compris.
- `arts` v2 dresse encore une maison sur le bord du fossé (44 points, cas connu de `t715-murs`) : la rebâtir suffit, puis ôter le cas.
- `atlas_vide` [1080, 1568] : rangs de façades que rien ne lit ; à recalculer si des immeubles changent.

## Étape 2 : la façade de la Colonnade

- Fichiers : `commun/colonnade_palais.py` (classe `Palais`, la géométrie) et `commun/colonnade_pierre.py` (17 morceaux peints de la feuille). Aucun appel de plus : mêmes trois matériaux, même feuille, doublée en hauteur.
- En volume : 40 colonnes (tour de 240°, dix pans à normales lisses, base, galbe, corbeille), 12 pilastres, baies percées avec leurs tableaux et le verre au fond, entablement et bandeau à onglets, balustrade à dés, fronton et ses rampants, grand arc, lisses de fer entre les dés. Peints : cannelures, acanthes, médaillons, quadrige, tympan, balustres.
- `Champ` rend la rangée du haut en premier, la feuille du lieu veut celle du bas : `rendu()` retourne l'image. Oublié, tout s'affiche tête en bas sans qu'aucun contrôle le dise.
- Un dessous à l'ombre (soffite, plafond de galerie) prend une normale à demi tournée vers la place : droit vers le sol, il virait à l'or.
- Solides : ils suivent ce qui est dessiné (jambages, dés du bas, portes latérales en creux) ; l'aire entre dans le creux de l'avant-corps jusqu'au grand arc.
- Limites : galeries fermées au marcheur ; profondeurs (galerie 4,2 m, tableaux) [S] ; tympan et quadrige évoquent les sculptures sans les copier ; pas de niveau de détail pour les fûts.
- Budget v4 : 1 128 820 octets (54 %), 27 822 triangles, 19 appels, textures 19,7 Mio (82 %).

## Reste à dessiner

Grille vraie, sculptures de l'église, rose et porche en volume, arbres taillés, bornes et chaînes, autocars, boutiques, quai et Seine au sud (l'horizon y est vide), raccord.
