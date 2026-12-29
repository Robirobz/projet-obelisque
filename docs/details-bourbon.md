# `bourbon` : pont de la Concorde, palais Bourbon, quai d'Orsay (T781, 29 déc.)

Premier des trois lieux de la Concorde aux Invalides. Repère du jeu (x est, y vers la rue Royale), mètres. Origine des cotes : **OSM** (relevé, `tools/lieux/bourbon`), **jeu** (déjà dessiné), **web** (page citée), **photo** (vu, à l'œil), **estime** (sans mesure).

## Sources vues

- Photos (Wikimedia Commons, regardées, non commitées) : « Pont de la Concorde Palais Bourbon Paris.jpg » (CC0, 2012) ; « Pont de la Concorde and Palais Bourbon, 17 August 2013.jpg » (CC BY 2.0). Photos au sol et des hôtels : « Dessiné à l'étape 2 ».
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
- Porte ouest vers `esplanade` : vers (−262 ; −450), à garder dégagée ; rien d'ouvert. L'aire du quai va jusqu'à x ≈ −272.
- Réserve pour ce raccord : 4 000 triangles, 6 appels, 62 Ko. Après l'étape 2 : 1 093 708 octets (52 %), 21 859 triangles au pire, 21 appels, textures 17,9 Mio (75 %).
- Commerces : aucun sur les fronts de l'aire. Le bar flottant Rosa Bonheur (−266 ; −395), indépendant, se verra du quai.
- Droits, « Silhouettes génériques » (propriétaire, 29 déc.) : Albert Ier (Armand Martial, † 1960), monument Briand (Landowski † 1961, Bouchard † 1960), « La sphère des droits de l'homme » (Walter De Maria † 2013), « Promesse de Bonheur » (M. Papa Rostkowska † 2008). Un volume simple à leur place, sans copier l'œuvre : ni pose, ni visage, ni détail reconnaissable. À dessiner à l'étape 3 (`notables.json`, champ `droits`).
- Bords du cadre (T783) : aucune façade de bout de rue au-dessus du fleuve, qui compte comme bâti (`p.bati`) ; elles barraient `quai` et `champs` (T715).

## Dessiné à l'étape 1 (T783, 29 déc.)

Tout est dans `tools/lieux/commun/bourbon.py` ; l'aire est écrite à la main dans la fiche (11 boîtes, au ras des parapets et des grilles).

- **Pont** : tablier à 0, demi-largeur 19, chaussée 21 m (web), trottoirs de 7,85 m jusqu'au parapet. Cinq arches de 25, 28, 31, 28, 25 m, quatre piles, un dé par pile. Parapet de 1,1 m (ajouré à l'étape 2).
- **Hauteurs resserrées** : l'eau de la place est à −2,6 m (environ 6 m en vrai). Naissance des arches à −2,35, clef à −0,55, port à −1,9. Les arches sont donc plus plates qu'en vrai.
- **Seine** : celle de la place, plus une nappe de même matière au sud-ouest, où la vraie rive s'écarte. `pont-loin` caché retire aussi le coin de sol lointain qui la couvrait (`decor.md`, « The far south in named pieces »).
- **Palais et hôtels** : volumes, toits, perron de 30 marches, douze fûts lisses, entablement et fronton nus, en pierre lisse (`vcFlatP`) ; pont, quais et grilles en pierre appareillée (`t111-quai`).
- **Socles nus** des quatre statues assises entre les grilles, aux places OSM.
- **Photos** : aucune nouvelle vue. Commons a répondu 429 à chaque essai du 29 déc. ; les cotes « estime » restent donc des estimations.
- **Reste** : étape 3, chapiteaux, frise, fronton, statues, silhouettes génériques ; étape 4, arbres (ceux du brouillon sont restés), mobilier, bateaux du port, drapeaux.

## Dessiné à l'étape 2 : les façades (T783, 29 déc.)

Fichiers : `commun/bourbon_facades.py` (les ordonnances), `commun/bourbon_atlas.py` (feuille peinte 512 × 640, son masque, feuille des fers), `commun/bourbon.py` (où elles se posent). Essai : `client/test/t783-facades.test.mjs`.

Photos regardées, aucune copiée ni commitée (Commons : 429 à chaque essai) :

- **Ministère** : diplomatie.gouv.fr (façade nord), paris-promeneurs.com (deux). Treize travées entre deux pavillons ; colonnes doriques puis ioniques, marbre rouge sombre et médaillons blancs ; porte cintrée, balcon et niches aux pavillons ; corniche à modillons, balustrade ; grille à pointes dorées.
- **Hôtel de Lassay** : plaquette de l'Assemblée nationale (PDF, pages 2, 11, 12). Refends et baies cintrées en bas, fenêtres droites entre pilastres, balustrade à vases, ardoise, lucarnes cintrées, souches de brique.
- **Palais, cour, pont, quais, immeubles** : Flickr, numéros dans `notables.json` ; immeubles de l'est : 7526494078, 52079518008, 52076722987.

Décisions :

- **Creux vrais** : 0,38 m aux hôtels et au palais, 0,36 aux immeubles (`style.creux_baies`, 0,27 sans la clé). À plat, faute de pouvoir s'en approcher : l'étage de Lassay (50 m au moins derrière la grille) et les fronts sur cour.
- **Ombre et soleil** : les fronts au nord et à l'est lisent la feuille peinte (`z-monument-fronts`, dérivée de `t38-vitres`), les murs au soleil restent en couleurs de sommet, baies percées. Aucun programme nouveau.
- **Balustres et barreaux** : deux feuilles découpées par panneau (`z-grille-bourbon`), balustres entre les dés du pont et par endroits sur les quais.
- **Pas de boutique** : `rdc_sobre: "retours"`, `voisines_distinctes: "fronts"`. `allege_hors_plein` garde leur relief aux fronts des boîtes `relief_plein` malgré `allege`.
- **Triangles jamais vus ôtés** (`tools/lieux/bourbon/caches.txt`, 4 284 sur 23 579). Les yeux du relevé sont ceux de la seule aire de `bourbon` : **refaire `python3 tools/lieux/commun/caches.py bourbon` puis `lieu.py bourbon` à toute retouche de forme et à l'ouverture d'`esplanade`**, sinon des trous se verront.

Mesuré : 1 093 708 octets, 21 859 triangles au pire, 21 appels, textures 17,9 Mio.

Limites : ni les marches ni les deux sphinx de Lassay ; sa grille est dessinée sans photo ; niches du ministère peintes, pas sculptées ; bas-reliefs des murs pleins évoqués, pas copiés ; iPhone et temps d'image non vérifiés.

## Backlog

- B1175 : T781 : sur le pont, la file 0 saute à y ≈ −302 (`LANE_END`), au milieu de l'aire de `bourbon` : les voitures y apparaissent et disparaissent ; à traiter avant d'ouvrir le lieu (T783 ou T788).
- B1177 : T782 : halos et flaques de nuit des lampadaires du pont de la Concorde (`lampesPont`) ne se replient pas avec `pont-loin` : à faire si `bourbon` ouvre la nuit.
