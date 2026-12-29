# `esplanade` : esplanade des Invalides (T784, 29 déc.)

Deuxième des trois lieux de la Concorde aux Invalides, derrière `bourbon`. Repère du lieu : origine à la tête sud du pont Alexandre III (jeu −379 ; −510), **u** vers le dôme, **v** vers l'est. Origine des cotes : **OSM** / **Ville** (relevé, `tools/lieux/esplanade`), **web**, **photo** (vue, non mesurée), **estime**.

## Sources vues

- Wikimedia Commons (regardées, non commitées) : « Pelouse @ Les Invalides @ Paris (34892260185).jpg » (G. Vellut, CC BY 2.0, 2017, dôme) ; « Pelouse-Invalides-pont-AlexandreIII(Paris).jpg » (Celette, CC BY-SA 3.0, 2011, pont) ; « Esplanade des Invalides, Succursale of Air France, Paris.jpg » (Britchi Mirela, CC BY-SA 3.0, 2011, aérogare) ; « Paris 75007 Avenue du Maréchal-Gallieni 01.jpg » (Freepenguin, CC BY-SA 3.0, 2012) ; « Paris 20140417 - Esplanade des Invalides 1.jpg » (G. Baviere, CC BY-SA 2.0, mail et pétanque) ; « 18 rue Fabert, Paris 7e.jpg » et « Rue Fabert, Paris 7e 1.jpg » (Polymagou, CC BY-SA 4.0, 2021) ; « P1200248 Paris VII rue Fabert rwk.jpg » (Mbzt, CC BY-SA 3.0, 2013).
- Pages : Wikipédia « Esplanade des Invalides » et « Pont Alexandre-III ». **Aucune photo de la rue de Constantine vue.**

## Dimensions

- Esplanade : 487 m sur 275 m (web) ; façade Fabert v −136, façade Constantine v +135 (OSM).
- Pelouses : six parterres (web), de chaque côté de l'axe, v ±15 à 65 ; bandes u 59–189, 210–317, 327–482 ; la suivante (504–644) est à `invalides` (OSM). Bordure de pierre basse et allée de gravier (photo).
- Avenue du Maréchal-Gallieni : |v| < 11 environ, chaussée et deux trottoirs, lampadaires en bordure (OSM, photo). Rue de l'Université à u ≈ 199, rue Saint-Dominique (en biais) à u ≈ 322, rue de Grenelle à u ≈ 494, quai u −10 à 0, rond-point du Bleuet u ≈ 472 (OSM). Douves des Invalides dès u ≈ 505.
- Mails de tilleuls argentés (web) : quinconces |v| 65–120 sur u 200–480, et v −185 à −135, 150 à 185 (OSM). Sol stabilisé clair, pétanque (photo). 1203 arbres OSM et 1061 Ville dans le relevé ; hauteur des troncs sous la couronne environ 3 m (photo, estime).
- Aérogare des Invalides : u 31–127, v 86–111, égout 12 m, plus une aile v 83–87 (7 m) (OSM, BD TOPO). Corps bas en pierre claire, hautes baies en plein cintre, pavillon à grand arc et horloge, balustrade (photo). Perrons et murets devant ; graffitis et enseigne de compagnie : à ne pas reproduire.
- Ailes ouest : u 48–76 (v −114 à −67) et u 92–107 (v −112 à −71) (OSM). Bloc du ministère : u 52–188, v 136–231, égout 11 m (OSM).
- Fabert : égouts 16 à 26 m ; Constantine : 13,5 à 21,5 m (BD TOPO). Fabert : haussmannien en pierre claire, balcons de fer noir, stores, persiennes gris clair, terrasses à jardinières (photo).
- Mobilier relevé : 208 lampadaires, 18 bancs, 2 bassins, 67 kiosques (ponctuels, non vérifiés). Lampadaires de fonte sombre à lanterne, environ 5 à 6 m (photo, estime).
- « Tranchée » : la tranchée de la gare (1897–1900) est couverte depuis 1937, entièrement depuis les années 1970 (web, Wikipédia « Gare des Invalides ») ; il reste un volume sous dalle entre Fabert et l'aérogare, desservi par deux descentes depuis la rue Fabert, u ≈ 86 et 117, pente 16 %, murets de béton clair, bouche sombre (DRIEAT, dossier F01122P0189, 2022). Largeurs, profondeur et hauteur des murets : estime.
- Bleuet : îlot ovale centré à u ≈ 472, environ 47 × 31 m, pelouse 37 × 21 m (OSM).

## Teintes (médianes de pixels, photo)

Pelouse au soleil `#627d1c` (plus sombre, 2011 : `#3f5e10`) ; pierre de l'aérogare `#c0b997` ; chaussée par temps gris `#676a5e`. Gravier beige clair, toits de zinc gris, ors du pont : estime.

## Dessiné à l'étape 1 (T785, paquet v2)

Dans le code, x = −v (positif vers l'ouest, côté Fabert). Tout est dans `tools/lieux/commun/esplanade.py` et le `style` de la fiche.

- **Sol** : six parterres et l'ovale du Bleuet, bordure de pierre de 27 cm ; allées de gravier, mails en terre stabilisée, parvis dallé, avenue en enrobé, rues traversantes. Sous les bâtiments et derrière les fronts la feuille est à plat : 127 Ko de moins avec un grain plus doux.
- **Volumes** : aérogare (corps 9,9 m, pavillons 11,1 m, garde-corps plein de 0,9 m), ses marches, ailes ouest et petit bâtiment voisin, ministère à comble, les deux descentes creusées, pavillon bas du quai recoupé à u = 2 (le quai de `bourbon` le recouvre jusqu'à u ≈ 1,5). `elaguer` (T442) retire les toits hauts : d'en haut, l'aérogare paraîtrait ouverte.
- **Axe** : plus de façade qui ferme les deux bouts (`sans_bout`). **Au sud**, le dôme doré du lointain est centré et lisible depuis l'avenue, net depuis le Bleuet, entre les deux pavillons d'entrée en volumes de 5 m. **Au nord**, on ne voit qu'une masse basse et pâle : ni l'arche ni les pylônes du pont Alexandre III (B1185).
- **Triangles** (feuille de route des coupes) : au départ, mobilier 48 % et arbres 40 %. Lampadaires et bancs retirés jusqu'à l'étape 4, barrières à travées larges d'une seule face, un arbre par 6,9 m au plus.
- **Limites** : deux rampes de service de parking (Constantine u 351–389, Fabert u 365–408) et les murets de bord de dalle (|v| ≈ 45, u 50–145) ne sont pas dessinés ; à la sortie, sol plat et bande pâle au-delà de la barrière (`invalides`) ; à la porte, les couronnes des arbres de `bourbon` pendent très bas.
- **Attend** : étape 3, édifices notables ; 4, arbres et mobilier de rue (lampadaires, bancs).
- Essai : `client/test/t785-volumes.test.mjs` (6, dont 5 rougissent sur le paquet v1).

## Façades (T785, étape 2, paquet v3)

`tools/lieux/commun/facade_aerogare.py` (aérogare, pavillon, ministère) et `esplanade.py` ; rues : `maisons.py`, clés de style de la fiche.

- **Photos vues de l'aérogare** : page « The hidden history of the Gare des Invalides » (bonjourparis.com) : carte postale des années 1900 (de biais, nord-ouest), vue de biais de Pat Hallam, vue de face de 2013 en basse définition. Onze arcades entre deux portails, une travée de plus à chaque bout, horloge, balustrade, aucune marquise. Hauteurs ramenées au garde-corps de l'étape 1 (10,8 m ; la photo ferait plutôt 9,9 m). La grille et la pelouse devant la façade attendent l'étape 4. Deux images d'un PDF public (DRIEAT) avaient l'air de captures d'un service de vues de rue : écartées, rien n'en vient.
- **Aérogare** : arcades en creux de 0,42 m, archivolte, clé, refends, balustrade à jour, portails à pilastres et arc plein, horloge. Ni enseigne ni graffiti. La face arrière, sur une rue où l'on n'entre pas, est à plat.
- **Pavillon du quai** : travées à pilastres, fenêtres en creux de 0,36 m, corniche, garde-corps à dés. **À l'estime**, aucune photo.
- **Ministère** : pas d'arcade de ce côté. La longue façade à arcades vue en ouvrant `esplanade` seule est le décor de la place, qui disparaît quand `bourbon` est ouvert. Deux rangs de fenêtres, bandeau, corniche ; percées au sud de u = 130, là où l'on longe le mur, à plat plus loin. **À l'estime** : « arcades et colonnes » du relevé ne sont pas recoupées, il reste « à faire » dans `notables.json`.
- **Fabert et Constantine** : rez-de-chaussée à refends, soubassement, fenêtres en creux de 0,36 m et portes cochères de 0,42 m, encadrements en relief de trois dessins ; `voisines_distinctes: "fronts"`. **À l'estime**, aucune photo d'un numéro.
- **Barrières** : l'aire va jusqu'aux façades (côté Fabert, une boîte de plus jusqu'à x = 135,6 entre u 130,6 et 264, là où les fronts reculent) ; les barrières qui les longeaient sont parties. Les autres sont dessinées par `fermer_rue` : travées de 8 m, poteaux et deux lisses, une seule face.
- **Reliefs fins** : six maillages `esplanade-fin-*` (`portee` 80 m) portent encadrements, appuis, soubassements, joints de refend, menuiseries et modillons ; murs, creux, balustrade, horloge et portails restent toujours dessinés. Aérogare coupée à u = 46, rues à u = 265 : d'un seul tenant, la boîte d'une rue, droite dans le repère du jeu, atteindrait l'autre rue. Entre 64 et 80 m le relief s'aplatit vers le sol (`partPortee`) : les éventails blancs de l'aérogare glissent un peu sur les vitres, discret à la caméra de jeu, jamais regardé en mouvement.
- **Budget** (`lieu.mjs`, au pire) : 41 995 triangles, 28 appels, 1 711 280 octets, 17,6 Mio de textures. Étapes 3 et 4 : la place prise se rend d'abord dans les arbres (42 % du pire cas), les pires points sont près de Constantine (u ≈ 175) et de Fabert (u ≈ 260).
- **Payé par** : appuis de fenêtre absents des murs à plus de 28 m de l'aire, volets sur deux étages, souches sans dos (`leger`), étages à plat (`perces: 0`).
- **Limites** : un mur aveugle brun au fond du renfoncement de la rue de Constantine, vu des mails ; les deux postes d'entrée du sud et les ailes ouest sont des boîtes de pierre (étape 3) ; vu de `bourbon`, son mur de bord x = −299,7 barre encore l'esplanade (T788).
- Essai : `client/test/t785-facades.test.mjs` (3, tous rouges sur le paquet v2).

## Raccord (T788)

- Porte vers `bourbon` (bout du quai de `bourbon` v3) : (−264,7 ; −451,3), normale (−0,885 ; −0,466). Sortie vers `invalides` (T786) : (−196 ; −975,2), normale (0,365 ; −0,931), soit u ≈ 500. Depuis l'étape 2 l'aire va jusqu'à u = 499,6 par un passage de 13,6 m de large, rien de fixe en travers sur 6 m : le maillage `porte-invalides`, sans solide, est la barrière que le jeu lève et couche à la porte d'un enfant. T715 et la règle « porte dans l'aire du parent » (`lieu/chaine.mjs`) passent tous les deux.
- Il faudra rebâtir `bourbon` avec la porte de l'enfant. Son pan `murs-dos` à x = −299,7 (y −520 à −338) traverse le passage : `remplace` masque tout `zone-bourbon-bourbon-murs-dos` (effet à l'écran non vérifié) ; n'ôter plutôt que ce pan.
- `ZONES_PROTO` à 16 et serveur à redéployer à la main. Porte à 3049 m pour une borne à 3500 m.
- `--raccord bourbon` (v3) : POSSIBLE ; marges du parent 47 727 tri / 4 000, 21 appels / 6, 1 194 236 octets / 62 000 ; enfant à garder 2 400 tri et 5 appels ; atlas identique.

## Commerces, œuvres

`docs/lieux/commerces.md` et `tools/lieux/esplanade/notables.json`. Peut-être protégés (auteur non établi) : buste du général Gouraud, stèle Taine (tous deux hors de l'aire).

## Backlog

- B1181 : T784 : le brouillon genre `rue` ne rend pas solide un bâtiment compris dans l'aire (contourné dans `tools/lieux/commun/esplanade.py`, `arbres_releve`) : le faire dans `brouillon.py`.
- B1185 : T785 : d'`esplanade`, le pont Alexandre III ne se lit pas : le dessiner au lointain ou au raccord.
