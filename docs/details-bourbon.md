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
- Réserve pour ce raccord : 4 000 triangles, 6 appels, 62 Ko. Après l'étape 3 : 1 276 804 octets (61 %), 29 550 triangles au pire, 24 appels, textures 19,3 Mio (80 %). Après l'étape 4 : « Dessiné à l'étape 4 ».
- Commerces : aucun sur les fronts de l'aire. Le bar flottant Rosa Bonheur (−266 ; −395), indépendant, se verra du quai.
- Droits, « Silhouettes génériques » (propriétaire, 29 déc.) : Albert Ier (Armand Martial, † 1960), monument Briand (Landowski † 1961, Bouchard † 1960), « La sphère des droits de l'homme » (Walter De Maria † 2013), « Promesse de Bonheur » (M. Papa Rostkowska † 2008). Un volume simple à leur place, sans copier l'œuvre : ni pose, ni visage, ni détail reconnaissable. Dessinées à l'étape 3 (`notables.json`, champ `droits`).
- Bords du cadre (T783) : aucune façade de bout de rue au-dessus du fleuve, qui compte comme bâti (`p.bati`) ; elles barraient `quai` et `champs` (T715).

## Dessiné à l'étape 1 (T783, 29 déc.)

Tout est dans `tools/lieux/commun/bourbon.py` ; l'aire est écrite à la main dans la fiche (11 boîtes, au ras des parapets et des grilles).

- **Pont** : tablier à 0, demi-largeur 19, chaussée 21 m (web), trottoirs de 7,85 m jusqu'au parapet. Cinq arches de 25, 28, 31, 28, 25 m, quatre piles, un dé par pile. Parapet de 1,1 m (ajouré à l'étape 2).
- **Hauteurs resserrées** : l'eau de la place est à −2,6 m (environ 6 m en vrai). Naissance des arches à −2,35, clef à −0,55, port à −1,9. Les arches sont donc plus plates qu'en vrai.
- **Seine** : celle de la place, plus une nappe de même matière au sud-ouest, où la vraie rive s'écarte. `pont-loin` caché retire aussi le coin de sol lointain qui la couvrait (`decor.md`, « The far south in named pieces »).
- **Palais et hôtels** : volumes, toits, perron de 30 marches, douze fûts lisses, entablement et fronton nus, en pierre lisse (`vcFlatP`) ; pont, quais et grilles en pierre appareillée (`t111-quai`).
- **Socles** des quatre statues assises entre les grilles, aux places OSM.
- **Photos** : aucune nouvelle vue. Commons a répondu 429 à chaque essai du 29 déc. ; les cotes « estime » restent donc des estimations.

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

## Dessiné à l'étape 3 : le portique et ses sculptures (T783, 29 déc.)

Fichiers : `commun/bourbon_portique.py` (géométrie), `commun/bourbon_sculpture.py` (feuille peinte 512 × 512), `commun/figures_bourbon.py` (les six statues, modelées puis rangées dans `commun/figures/bourbon-*.json` ; données MPFB2 dans `MPFB_DATA`). Essai : `client/test/t783-portique.test.mjs`.

Vu : French Moments (cinq photos, dont deux du fronton nord) ; site de l'Assemblée, « Le Palais Bourbon, un palais pour la démocratie » (PDF, colonnade de jour, en contre-plongée et de nuit) et maquette de la façade nord (dessin au trait). **Pas vu de près** : les quatre statues assises, Thémis, Athéna, les deux bas-reliefs. Leur dessin vient des textes et reste à l'estime.

- **Colonnes** : fût de 1,49 à 1,29 m, galbé, douze pans ; cannelures peintes ; chapiteau en deux étages évasé vers les angles du tailloir. L'entraxe suit le relevé.
- **Entablement et fronton** : architrave 18,1 m, frise 19 à 19,9, corniche à 20,6 en saillie de 0,75, faîte à 27,4. Le relief est peint, façade à l'ombre toute la journée ; corniches et modillons sont en volume. Table aux lettres dorées au milieu, large de trois modules (10,35 m).
- **Fond** : mur 4 m derrière les colonnes, cinq portes, grecque, onze caissons au plafond.
- **Bas-reliefs** : 7,4 × 2,9 m ; à l'ouest Prométhée, à l'est l'Instruction publique (côtés déduits du texte).
- **Statues** : un seul modèle pour les six (`z-statue`), léger au-delà de 62 m du point (0,7 ; −384), donc à plus de 25 m de la plus proche. Modèle réduit au quart et agrandi par sa pose : le bois de la place, dont le matériau dérive, plie ce qui dépasse 3 m. Modelé peint dans les sommets ; visages sans traits.
- **Œuvres protégées** : pavés nus à la place d'Albert Ier, de Briand, de « Promesse de Bonheur » et de « La sphère ». Les deux dernières, dans les cours, sont retirées par `caches.py` : invisibles d'où l'on marche.
- **Drapeaux** : faîte, et cinq mâts à l'est, tricolore et bleu uni en alternance (estime ; pas d'étoiles).
- Aucun programme de shader nouveau. Limites : pas de personnages en relief au fronton, angles du fronton peu remplis ; drapeaux immobiles ; iPhone et temps d'image non vérifiés.

## Dessiné à l'étape 4 : arbres, mobilier, bateaux (T783, 29 déc.)

Fichier : `commun/bourbon_decor.py`. Essai : `client/test/t783-decor.test.mjs`.

- **Arbres** : 96 au lieu de 48 (la fonction commune en ôtait un sur deux au-delà de 90), chacun à la hauteur du relevé de la Ville. Couronne en coque de 10 à 14 touffes tournées vers le dehors, autour de trois cartes sombres : pleine vue d'en dessous.
- **Bas des couronnes** : 4,3 m au moins ; 6,98 m au moins à moins de 40 m de la porte ouest (6,36 avant). Les fourches y paraissent nues : c'est le prix du dégagement.
- **Porte ouest** : aucun mobilier ni tronc à moins de 7 m de l'axe, de 1,5 à 28 m avant la porte ; bacs de pierre bas et fleuris des deux côtés. Au-delà, seuls les trois arbres que `esplanade` connaît.
- **Mobilier** : 23 réverbères (`vcFlat-efface` : ils s'effacent devant la caméra), 14 bancs tournés vers le fleuve, 5 corbeilles, 13 bornes devant le perron. Emplacements à l'estime.
- **Seine** : trois péniches sans nom, à quai, avec passerelle et ducs-d'Albe ; vues du quai et du pont.
- **Voitures garées** : aucune ; vie en `pietons`, donc aucune sortie à prévoir.
- **Mesuré** (`lieu.mjs`), avant puis après : 1 276 804 puis 1 354 108 octets ; 29 550 puis 35 638 triangles au pire ; 24 puis 26 appels ; textures 19,3 Mio, inchangées. Aucun programme de shader nouveau.
- **Limites** : statues lourdes de près, visages sans traits, draperies raides ; angles du fronton toujours peu remplis (marge de triangles gardée pour le raccord) ; peu de passants entre le pont et le quai (8 sur 150 dans ce cinquième).

## Raccord 1 avec la place (T788, 29 déc.)

- **Ouvert** : `horsJeu` retiré, `proto` 16 (`ZONES_PROTO` 16) ; porte nord (0 ; −170,3), à pied. `esplanade` et `invalides` restent fermés ; leur `proto` 2 est à relever à leur ouverture.
- **Vieux serveur** (niveau 15) : barrière en place, rien n'est demandé. À redéployer à la main.
- **Circulation** : demi-tour au milieu du pont, porte ouverte (B1175 close, `docs/domaines/voitures.md`).
- **Vues** (sans passants proches ni photos) : au plus 114 appels et 281 570 triangles, au retour vers la porte. Marge restante pour `esplanade` (paquet v7) : 24 360 triangles et 14 appels.
- **Fente du bout ouest bouchée** (B1199, paquet v7, 2 triangles et 60 octets de plus) : un décroché de 1,35 m d'un immeuble, à (−262 ; −505), trop court pour recevoir un front, laissait voir le ciel. Un mur nu de trois étages le ferme (`bourbon.py`). Écarté : `style.fonds`, dont le toit dépassait en pointe.
- **Traversées** (2e brief, `client/test/t788-traversee.test.mjs`) : aller et retour à pied simulé (trottoirs, deux bouts du quai) sans accroc ; promeneurs du lieu hors des solides ; flanc d'une voiture en demi-tour : on bute, 5 cm de recouvrement au plus ; rechargement au milieu du pont : la place attend le lieu.
- **Porte à pied** (paquet v8, +1 136 octets) : une voiture butait sur le bord de la place, sans rien de dessiné. Six bornes (y = −170,8), un corps passe entre deux. Voiture lancée à fond : vrai choc dessus, comme aux Tuileries. Deux-roues de ville : entrent, par règle. Lieu : 35 764 triangles, 27 appels (contrôle `--lieu`) ; les « Vues » ci-dessus sont celles du v7.
- Reste : `esplanade` et `invalides` fermés. Non vérifié : rendu, deux joueurs, iPhone.
- **`--raccord` refuse la place comme parent** (« parent inconnu ») : raccord vérifié à l'image seulement.
- **Limite, bout ouest** (−262 ; −450) : aucune barrière dessinée, une haie basse et un immeuble ferment la vue (B1241).
- **Limite, à l'ouverture** : le palais du lointain (`palaisRive`), 62 m de large et 33 m plus près, paraît 1,5 fois plus grand que le vrai (42 m), et plus pâle ; il change donc d'un coup (B1240).

## Backlog

- B1240 : T788 : mettre `palaisRive` à la place, à la taille et à la teinte du vrai palais ; change la vue porte fermée, donc accord du propriétaire.
- B1241 : T788 : barrière `porte-esplanade` au bout ouest, dans le paquet de `bourbon` (relevé à refaire), au raccord d'`esplanade`.
- B1177 : T782 : halos et flaques de nuit des lampadaires du pont de la Concorde (`lampesPont`) ne se replient pas avec `pont-loin` : à faire si `bourbon` ouvre la nuit.
- B1183 : à l'ouverture d'`esplanade`, relancer `caches.py bourbon` puis `lieu.py bourbon`, sinon des trous se voient.
- B1197 : T783 : statues de `bourbon` à reprendre de près (visages, plis des draperies) ; elles tiennent à la distance de jeu, pas à 4 m.
- B1246 (close, paquet v9) : porte ouverte, les deux clôtures de la place glissent en 4 s hors du pont (|x| de 19 à 31,5, contre le quai) et leur solide avec elles ; on marche d'un parapet à l'autre. Refermée, chacune revient et repousse vers la place, sans saut. 18 bornes au lieu de 6 (|x| jusqu'à 17,6), 2,1 m libres entre celles des files automatiques, qui les traversaient avant. Tas, palettes et mini-pelle du pont retirés.
- B1247 (close, paquet v9) : ces bornes ont une largeur propre aux véhicules (`rv` du solide, 0,75 ou 1,05 m), la moto de course bute dessus et non sur le bord invisible ; un corps à pied passe toujours. Les autres lieux n'ont pas de `rv`.
