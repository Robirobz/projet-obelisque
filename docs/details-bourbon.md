# `bourbon` : pont de la Concorde, palais Bourbon, quai d'Orsay (T781, 29 déc.)

Premier des trois lieux de la Concorde aux Invalides. Repère du jeu (x est, y vers la rue Royale), mètres. Origine des cotes : **OSM** (relevé, `tools/lieux/bourbon`), **jeu** (déjà dessiné), **web** (page citée), **photo** (vu, à l'œil), **estime** (sans mesure).

## Sources vues

- Photos (Wikimedia Commons, regardées, non commitées) : « Pont de la Concorde Palais Bourbon Paris.jpg » (CC0, 2012) ; « Pont de la Concorde and Palais Bourbon, 17 August 2013.jpg » (CC BY 2.0). Aucune photo prise au sol sur le quai, le trottoir du pont ou les hôtels : **à faire par T783** (Commons limitait le débit).
- Pages : Wikipédia « Pont de la Concorde (Paris) » et « Palais Bourbon » ; résumé de recherche citant Structurae (travées).

## Le pont

- Longueur 153 m, largeur 34 à 35 m, chaussée 21 m, deux trottoirs de 7 m (web). Dans le jeu : 156 m (y −182 à −338), demi-largeur 18,96, trottoirs 3,6 (`decor/sud.ts`) ; les bordures de la Ville donnent une chaussée d'environ 23 à 27 m (x −12/−10 à 11/15).
- Cinq arches de pierre surbaissées : 25, 28, 31, 28, 25 m (web, non recoupé).
- Piles : une demi-colonne ronde à chapiteau, corniche à modillons, et au-dessus un dé de pierre massif au nu du parapet (photo). Dé du jeu : 1,1 × 1,35 × 1,5, tous les 16,5 m (jeu ; en vrai un par pile).
- Parapet : balustrade à balustres ventrus entre les dés, environ 1,1 m (photo ; hauteur estime).
- Lampadaires : fût de fonte brun-rouge, lanterne à chapeau, environ 6,5 à 8 m (photo ; le jeu les peint vert sombre, tous les 33 m en quinconce).

## Palais Bourbon (façade nord, Poyet, 1806-1810)

- Portique : 12 colonnes corinthiennes (web, photo) sur un perron de 30 marches (web). Emprise x −20 à 22 (OSM) ; entraxe environ 3,6 m (estime). Perron y −401 à −390, 4,6 m de haut ; sommet du fronton 27,4 m (OSM) ; comble en retrait à 22,7 m (2 ; −422).
- Fronton (Cortot) : la France debout devant son trône, la Force et la Justice, figures couchées aux angles (web, photo). Frise : « ASSEMBLÉE NATIONALE » en lettres dorées (photo). Drapeau tricolore au faîte.
- De part et d'autre : murs pleins plus sombres à bas-reliefs (Rude, Pradier) (web, photo).
- Statues (positions OSM) : sur le perron Thémis (−20 ; −391, Houdon) et Athéna (20 ; −392, Roland) ; assis devant la grille d'Aguesseau (−20 ; −380, Foucou), Colbert (−30, Dumont), L'Hospital (21, Deseine), Sully (31, Beauvallet). Moulages depuis 1989 (web).
- Grille : 3 m, x −48 à 33 à y ≈ −380, puis en courbe vers (55 ; −416) (OSM). Cinq mâts à (23 à 30 ; −386) (OSM).

## Quai d'Orsay et rive sud

- Chaussée à 3 ou 4 voies, axe de (75 ; −362) à (−379 ; −510) environ, en biais de 26,6° à l'ouest (OSM). Trottoirs : largeur non mesurée. 208 arbres relevés (platanes), 57 dans le paquet. Feux : (63 ; −356 à −378), (−23 ; −365), (−252 ; −444), (−258 ; −476), (−288 ; −462). Abribus (−40 ; −348).
- Mur de quai en pierre claire à balustrade, escaliers et rampe vers le port (photo) : parapet (−19 ; −337) → (−91 ; −336) → (−146 ; −360) → (−179 ; −378), second mur jusqu'à (−316 ; −460) ; côté est (21 ; −337) → (81 ; −336) (OSM). Port en contrebas avec muret, hauteur du quai environ 6 m (estime). Rangée de drapeaux français et européens au port, à l'est du pont vu de l'aval (photo).
- Hôtel de Lassay (−91 ; −456), égout 15 m ; hôtel du ministre des Affaires étrangères (−175 ; −479), 21,5 m ; immeubles à l'est (86 ; −365 à −420), 23 à 25,5 m (OSM, IGN). Corps de garde : non relevés.
- Est : débouché du boulevard Saint-Germain et de la rue Aristide-Briand (axe x 62 à 76).

## Teintes (photo, à l'œil, sRGB)

Pierre du pont et des colonnes `#d8d2c2`, pierre salie en pied `#9a907c`, mur derrière la colonnade `#a89a7e`, Seine `#66704f`, fonte des lampadaires `#6e3b32`, or de la frise `#c8a24a`.

## Pour T783 et la suite

- **Sol et tablier à fournir par le lieu** : `remplace` éteint `pont-loin`, `bourbon-loin`, `bourbon-massifs`, `esplanade-loin` ; derrière, il n'y a que le socle nu. Le tablier doit rester **exactement à la hauteur actuelle** : les voitures du trafic y roulent encore.
- Trafic : la file 0 passe sur le pont en x = ±5 et saute à y ≈ −302 (`LANE_END`), soit au milieu du pont, dans l'aire (B1175). Lu dans `shared/world.ts`, pas vu en jeu.
- Le brouillon ne dessine ni arches, ni eau, ni port, ni parapets du pont, ni colonnade : sol plat (au-dessus de la Seine aussi), volumes, mobilier, arbres.
- Porte ouest vers `esplanade` : vers (−262 ; −450), à garder dégagée ; rien d'ouvert. L'aire du quai va jusqu'à x ≈ −272.
- Réserve pour ce raccord : 4 000 triangles, 6 appels, 62 Ko. Au 29 déc. : 1 117 304 octets (53 %), 21 749 triangles au pire, 20 appels, textures 16,5 Mio (69 % ; feuille de sol réduite à 640 × 1024).
- Commerces : aucun sur les fronts de l'aire. Le bar flottant Rosa Bonheur (−266 ; −395), indépendant, se verra du quai.
- Droits : Albert Ier (Armand Martial, † 1960, protégé jusqu'à fin 2030), monument Briand (Landowski † 1961, Bouchard † 1960), « La sphère des droits de l'homme » (Walter De Maria † 2013), « Promesse de Bonheur » (M. Papa Rostkowska † 2008) : à évoquer par une silhouette générique ou à omettre (au propriétaire).
- Bords du cadre (T783) : façades de bout de rue sur la rive gauche seulement (y < −338, `tools/lieux/commun/bourbon.py`) ; au nord elles barraient les rues de `quai` et de `champs` (T715).
