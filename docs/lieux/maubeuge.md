# Rue de Maubeuge : étude (T710, 27 déc.)

Aucun code de jeu écrit. Repère du jeu en mètres. Tracés : relevé api.openstreetmap.org du 27 déc., non commité (© contributeurs d'OpenStreetMap, ODbL). Pas vu en jeu ni sur iPhone.

## 1. Jusqu'à 3,3 km : ce qui tient

| Sujet | Verdict | Preuve ; correction |
|---|---|---|
| Contrôles du serveur | corrigé (T650) | `BORNE_M` 3 500 (`shared/zones.ts`) : positions et escalade (bornée à 1 200 m jusque-là). `ZONES_PROTO` 14 : `proto: 14` aux six lieux (`main` a pris 9 à 13). Redéployer le serveur à la main une fois les lieux sur `main` |
| Instantané réseau | tient | `shared/instantane.ts` : centimètres en entiers de longueur variable, borne 1e9 (`VALEUR_MAX`) |
| Grille des marcheurs | tient | `shared/walker.ts:112-130` suit les aires ouvertes. Vers 470 × 830 = 390 000 cases ; créer le tableau : 1,7 à 5,3 ms (Node). Reconstruction entière non chronométrée |
| Flottants, ombres | tient, sauf grain à regarder | maillages en flottants 32 bits : pas de 0,25 mm entre 2 048 et 4 096 m ; ombres et air relatifs à la caméra (`moteur.md`, « Limits looked for »). Grain du sol en `fract(sin(…))` (`client/src/decor/sol.ts:97,120`) : émulé en JS, pas de perte nette à 3 200 m ; iPhone non vérifié |
| Caméra, lointain | tient | plan lointain 1 600 m relatif à la caméra (`client/src/jeu/monde.ts:100`) ; la place et sa ville sortent avec `sansPlace: 0`, hérité d'`opera` |
| Ciel, horizon | tient | ils suivent la caméra (`zones/recul.ts:63`, `lointain.ts:368`). Les monuments peints gardent leur direction de la place : accepté |
| Carte du joueur | tient | `jeu/carte.ts:173` borne la vue à 10 800 m est, 4 200 m nord ; le bout est vers 2 500 est, 2 100 nord. La vue d'ensemble dézoomera (non regardé) |
| Nombre de zones | levé (T710) | une case par lieu (`jeu/zones-mobiles.ts`) au lieu d'un bit : plus de limite (31 avant, atteinte à la fusion de Clichy) ; le masque de `server/index.ts` compte des voitures |
| Chaîne de 11 niveaux | tient | `shared/zones.ts:195-211` sans limite ; 2 lieux chargés, 2 dessinés (`moteur.md`, « Chained zones »). Jamais essayé au-delà de la profondeur actuelle |
| Retour des voitures | tient | `server/index.ts:508` : par zone, sans distance |
| Réserves hors du monde | tient | 3 100 (`shared/comportements/enfants.ts:77`) et 4 000 (`jeu/vie-zones.ts:153`) restent à plus de 1,7 km de la rue |
| Porte de menu | n'existe pas | aucun « aller à » (le seul menu est celui du biathlon). Environ 2,2 km depuis la porte d'`opera` : à demander au propriétaire (B914) |

## 2. La liaison depuis `opera`

Départ : bout de l'aire d'`opera`, (411,2 ; 1127,5). Arrivée : place Kossuth, (736 ; 1648). Largeurs de façade à façade.

| Chemin | Longueur | Largeur médiane | Pour et contre |
|---|---|---|---|
| **La Fayette puis Le Peletier** | 668 m | 20 m (15 m rue Le Peletier à la coupe) | le plus court, 465 m droits, un seul virage franc ; 2 lieux |
| Haussmann, Laffitte, Châteaudun | 841 m | 23 m, mais 11 m rue Laffitte | 340 m de boulevard large en plus, deux virages ; 2 à 3 lieux |
| La Fayette, Faubourg Montmartre | 769 m | 20 m | 100 m de plus, arrivée de biais |
| Chaussée-d'Antin, Châteaudun | 1 008 m | 20 m | trop long |

**Recommandé : La Fayette puis Le Peletier.** Notre-Dame-de-Lorette (644 ; 1630) est à côté du débouché.

Paquet `opera` v4 : il reste 435 700 octets sur 2 097 152, environ 352 000 téléchargés (gzip -9), 20 900 triangles, 15 appels, mais **0,6 Mio de textures** : la vue lointaine de La Fayette doit être en couleurs de sommet, sans feuille. Porte : au sud le grand magasin, et non un immeuble ordinaire ; on la garde, `opera` finit déjà là, à 216 m de sa porte d'entrée.

## 3. Découpage

La rue de Maubeuge fait 1 504 m depuis la place Kossuth, 16 m de large partout. **Trois lieux de 500 m sont trop longs** (`augustin` et `champs` remplissent déjà 2 Mio) : quatre. Les coupes prévues à (1000, 2108) et (1320, 2490) tombaient sur des carrefours.

Six lieux. La porte est celle par où l'on entre ; la normale va du parent vers l'enfant. Chaque coupe (sauf la première) a des mitoyens des deux côtés, à 37 m au moins d'un carrefour. Coupes 3 et 4 recalées sur des mitoyens des deux côtés (BD TOPO, T713 : s -50 et 304, immeubles ordinaires). La porte de `maubeuge2` est au bout réel de l'aire de `maubeuge1` (s 304,4). La coupe 5 (s 678) a un mitoyen côté pair mais entame de 6 m un immeuble impair : aucun mitoyen des deux côtés à moins de 80 m (BD TOPO, T654), gardée.

| Ordre | Lieu (parent) | Porte x ; y | Normale | Longueur | De la porte précédente |
|---|---|---|---|---|---|
| 1 | `fayette` (`opera`) | 411,2 ; 1127,5 | 0,969 ; 0,245 | 320 m | 216 m |
| 2 | `peletier` (`fayette`) | 623,7 ; 1354,4 | 0,705 ; 0,709 | 295 m | 311 m |
| 3 | `maubeuge1` (`peletier`) | 741,3 ; 1598,4 | -0,172 ; 0,985 | 355 m | 270 m |
| 4 | `maubeuge2` (`maubeuge1`) | 884,3 ; 1919,6 | 0,476 ; 0,880 | 371 m | 353 m |
| 5 | `maubeuge3` (`maubeuge2`) | 1095,3 ; 2220,7 | 0,640 ; 0,769 | 435 m | 371 m |
| 6 | `maubeuge4` (`maubeuge3`) | 1354,4 ; 2559,5 | 0,363 ; 0,932 | 420 m, jusqu'à la Chapelle | 427 m |

- Ouverts aux voitures, avec voitures garées (règle `garer`), `sansPlace` hérité.
- Ordre : `fayette` à `maubeuge4`. À chaque lieu : enfant, puis parent (`porte-<enfant>`, vue lointaine). `fayette` fait aussi rebâtir `opera`, partagé avec `haussmann`, puis `augustin`.
- Serveur (T650) à redéployer pour ouvrir ces lieux en ligne (B925).
- Coût : 6 paquets neufs de 2 Mio au plus, chargés à l'approche ; page inchangée ; au plus 150 appels et 350 000 triangles par vue (à mesurer).
- Risques : `maubeuge3` et `maubeuge4` (longs ; gare du Nord et ses annexes le long de la rue) ; si un paquet déborde, couper en deux avant tout détail. Relevés T711 (`maubeuge1`, `maubeuge2`) et T712 à recaler sur ce découpage.

## Restes

- B1012 : `maubeuge2`: façades and shops done (step 3, pack v3); left: notables (plaques) not looked at in game
- B969 : `peletier`: third building of row 19 at the default 23.0 m since `fronts_par_immeuble` (no floors in the survey), rows 16, 26, 27 re-cut too: check against BD TOPO; lower-case « à » missing in `enseignes_rue.py` (two names in capitals)
- B962 : Unsearched Maubeuge shop names (`commerces.md`)
- B956 : (T656) `maubeuge4`: étape 5 faite (raccord à `maubeuge3`, pile, commerces ouest, hauteurs : `maubeuge4.md`) ; les deux lieux restent hors jeu jusqu'au raccord de `maubeuge2`
- B976 : fait (T656, étape 5) : pile gardée sur un îlot bordé, zébras, arches libres ; l'îlot et ses zébras sont supposés (la photo de 2020 ne montre pas le sol)
- B977 : `zones.md` est à 15 999 octets sur 16 000 : `chapelle.py`, `gare_nord.py`, `facade_trame.py` et `t656-edifices.test.mjs` n'y sont pas listés (ils le sont dans `fiche.md`)
- B962 : Maubeuge shop names still unsearched (unmarked in `commerces.md`, mostly sud and `peletier`): search and replace before those packs
- B951 : `peletier` / `maubeuge1`, place Kossuth hors du cadre et du relevé ; à fermer au raccord. La pierre de Notre-Dame-de-Lorette diffère entre les deux lieux : prendre celle du relevé.
- B958 : `maubeuge1`, pan clair sous la tour au bout de la rue Lamartine ; arêtes sans façade au-delà de 47 m. Dépassement de 509 triangles à l'étape 2 accepté (34 791 sur 60 000).
- B959 : `profil_rue.py`, « BUS » peint, croix de livraison, zigzag d'un arrêt à gauche.
- B978 : `maubeuge3` v3, non posés : fleuriste et cycles (aucune pièce de vitrine), agences d'emploi, café du n° 65 (aucun front vers l'axe), six autres (`commerces.md`) ; théâtre hors du cadre ; panneau du refuge sud-est, kiosque de s 84, « BUS » peint ; deux mâts à crosse refusés rive nord, aucun n'a de lueur la nuit ; milieu du carrefour nu.
- B979 : `maubeuge3` v3 à 801 triangles au-dessus du budget de l'étape (46 567 au pire) : accepter, ou éteindre `fronts_par_immeuble` (1 463) ou `variantes` (1 573) ; hauteurs à recomparer à l'IGN ; gain d'enrobé à reprendre dans `maubeuge2` et `maubeuge4` (il s'annule aux portes).
- B974 : `maubeuge1`, `variantes` (1 748 triangles) et `angles_arrondis` (un appel de plus) non allumés, Optique Belle-Mirette et Cuisine de Quartier non posés (1 270 triangles), faute de budget à l'étape 3 ; aucune vitrine à 1,3 m.
- B975 : `enseignes_rue.py`, « à », « ç » et les chiffres 0, 3 à 8 absents ; `pieces_vitrine.py`, pas de fleuriste, laverie, primeur, caviste, animalerie, voyages ; un nom sur le lambrequin d'un store côté soleil ne se lit pas à 8 m. B980 : « à » et ces métiers sont faits ; restent « ç », les chiffres et le lambrequin.
- B970 : without `fronts_par_immeuble` a row names one building only, so its neighbours cast no ground shadow (`maubeuge2` v1: 150 m of street sunlit by omission; a 16.8 m wall shades 17.8 m across). Check `peletier`, `maubeuge1`, `maubeuge3`, `maubeuge4`
- B971 : `maubeuge2`: square de Maubeuge done at step 3 (chain, cars, white gable; its side walls keep painted arcades, cars are plain boxes); left: letters in the bays and the bus lane, two-wheeler bays on the odd side (pavement 5 m for 3)
- B980 : fait pour `maubeuge2` (v4, `maubeuge2.md`) : 13 métiers de quartier dans `pieces_vitrine.py`, « à » en bas de casse, `voisines_distinctes` "fronts". Clefs de `style.boutiques` à changer ailleurs (nom du jeu rapproché du métier de `commerces.md`, à relire par l'agent du lieu) : `fayette` : `cagette` bazar→primeur, fait (v7). `peletier` : `salamandre` et `mutuelle` banque→agence, `tarif` bazar→epicerie ; ses deux noms en capitales peuvent repasser en bas de casse. `maubeuge1` : `croisette` et `panier` →epicerie, `radis` →primeur, `parterre` →fleurs, `tonnelet` →cave, `hublot` et `pressing` →laverie, `valise` →voyages, `moustache` →animaux, `serrurerie` et `talon` →cles, `coude` →outils, `colombage`, `epoque`, `porche` et `girouette` →agence. `maubeuge3` : `croisette` et `sylvestria` →epicerie, `lucioles` →cave, `wombat` et `cadence` →laverie, `siphon` →outils, `faubourgs` →agence. `maubeuge4`, `opera` : pas de `style.boutiques`. Pour le même gain qu'ici d'un front au suivant, passer `voisines_distinctes` à "fronts" (change le paquet).
- B1014 : raccord `fayette` / `opera` : les deux commerces, le mur nu de droite et la teinte du sol sont réglés (T710, `fayette.md`, étape 6). Reste : porte fermée, le sol passé la ligne est celui d'`opera` et change à l'ouverture ; trois points de bordure sur 25 à la ligne.
- B989 (T652 : la rue est ouverte, le cadre d'ouverture de la carte n'a pas bougé ; « Rue La Fayette » reste la seule exception, et s'écrit à l'ouverture sur l'écran le plus grand) : carte : « Rue La Fayette » ne s'écrit qu'agrandie deux fois ; revoir la place des noms au nord-est avant d'ouvrir `peletier` et la rue de Maubeuge (`carte.test.ts` l'excepte, lui seul, et exige qu'il s'écrive à l'échelle double).
- B981 : `maubeuge2` step 3 went over its share (+415,320 bytes for 380,000; +18,401 triangles for 13,000; zone limits held at 73 % and 70 %): decide to keep or trim; 2 of 59 neighbouring houses share a design (`voisines_distinctes` has no effect with `fronts_par_immeuble`); lampposts or trunks in front of three names from the roadway; terraces of s 505 to 550 not drawn B980 : dépassement accepté ; les 2 paires étaient l'immeuble récent, noté 0 dans `rangees.json`, et une vraie paire d'un front au suivant est corrigée.
- B984 : `boutiques.py`, `etaler` réduit une pièce plus large que sa glace au lieu d'en choisir une qui tient (moto, billard, canapé à 0,56 dans une glace de 1,2 m) ; à `maubeuge2`, contourné par `porte` 0 sur deux commerces. Vitrines de fleuriste peu garnies (2 pièces sur 5 m).
- B985 : métiers encore sans pièce de vitrine : dentaire, audioprothèse et soins (un bureau d'accueil à `maubeuge2`), boucherie, cycles, cordonnier, auto-école, jeu d'évasion, timbres.
- B978, suite (T656, étape 5) : fleuriste et agences d'emploi posés dans `maubeuge3` v4 ; restent cycles, second front d'Orvia Emploi, n° 55 et 76, panneau, kiosque, « BUS », mâts, milieu du carrefour.
- B986 : `maubeuge4` v3, non mesurés : largeurs de chaussée et de trottoirs contre le relevé (seules les façades l'ont été), passage entre l'îlot de la pile et les trottoirs ; sommet de l'annexe de la gare lu à 15,9 m pour 17,6 m ; `bandes` à 23 m pour 30,2 m à l'IGN ; mitoyen ouest de la porte estimé, à voir sur photo ; 14 potelets au nord de la passerelle.
- B1013 : `fronts_au_voisin` juge une rangée entière à son milieu (une rangée qui enjambe une porte passe toute à un lieu) : aux autres portes de la rue, couper avec `fronts_net` des deux côtés à la même ligne (`fiche.md`). Porte `maubeuge3` / `maubeuge4` en voiture : un contact et une voiture bloquée 7,7 m après la porte, sonde à 1 m de l'axe ; à refaire au milieu de la file, et élargir la file libre de `maubeuge3` (3,5 m entre ses deux rangs garés) si le contact revient.

- B951, B974 : faits au raccord de `maubeuge1` à `peletier` (T653, étape 5, `maubeuge1.md`) ; B980 appliqué à ces deux lieux. B970 : vu sur vignettes seulement à cette porte.
- B982 : fait à l'essai pour la voiture (T654, étape 5 : `t654-portes.test.mjs`, les deux portes, 8 et 14 m/s, deux sens), barrière fermée et vue de retour vues (`maubeuge2.md`) ; reste l'église détaillée vue de la rue Laffitte, dans `peletier` (685 ; 1424, cap 99,5 : une vue prise, non regardée), et la voiture au jeu. Avant : porte `peletier` / `maubeuge1` en voiture à 8 et 14 m/s non regardée en jeu (sonde en échec) ; barrière fermée de près, vue de retour sans parent, église détaillée vue de `peletier` : à regarder. Les vues lointaines n'ont pas de devantures (`au_loin` écarte `-boutiques-`).
- B983 : fait (T654, étape 5) : la vue lointaine de `maubeuge2` coûte 6 appels, `maubeuge1` est à 38 sur 40, `mur` et `mur-dos` ne se regroupent pas. Avant : `maubeuge1` à 32 appels sur 40 : 8 libres pour la vue lointaine de `maubeuge2` (11 réservés ; celle de `peletier` en a coûté 6) ; textures à 21,6 Mio sur 24.
- B972 : `croisee.peindre_sol` garde sa copie du lissage de l'enrobé : y appeler `sol_rue.lisser_enrobe` (même calcul) une fois `peletier` et `maubeuge1` à `maubeuge4` posés, paquets identiques à l'octet à vérifier.
- B973 : `fayette`, raccord à `opera` : repartir de la branche locale `t651-etape5-wip` ; les neuf points à régler sont dans `fayette.md`, étape 5.
- B1015 : `voisin.py`, `_feuille` : le morceau de feuille de sol pris au voisin couvre presque toute sa longueur (100 × 1 112 texels pour 24 × 52 m dans `maubeuge2`, 332 × 944 dans `maubeuge1`) : la cause est entre 26 et 45 m de la porte (à 26 m dans `maubeuge2` : 56 × 112 texels), à trouver ; environ 0,3 Mo par paquet ; change les paquets de tous les lieux raccordés ainsi.
- B1016 : porte `maubeuge1` / `maubeuge2` : aires décalées de 0,9 m (redan de chaque côté) ; au virage de Châteaudun la voiture du banc sort trop large à 14 m/s vers le nord (choc à 3,4 m/s contre le mobilier, 80 m après la porte de `maubeuge1`) : à regarder avec un joueur ; erreurs de page et saut de caméra de la sonde à pied non relevés ; `peletier` est en v6 (le raccord à `fayette` repart de là) ; la porte vers `maubeuge3` reste à faire.
- B1013 : fait (T655, étape 5, `maubeuge3.md`) : portes `maubeuge2` / `maubeuge3` et `maubeuge3` / `maubeuge4` passées au banc à 8 et 14 m/s, deux sens, au milieu de la file, sans choc ni frein (`t655-portes.test.mjs`) ; rang garé de droite de `maubeuge3` remis contre sa bordure (4,9 m libres au lieu de 3,5). Reste : la voiture au jeu.
- B1017 (clos, 27 déc) : la façade lointaine notée à 3 à 10 m de la voiture n'est pas dessinée : le banc lisait les maillages du chantier, visibles deux images à l'échelle 1e-5 à l'origine. Moteur inchangé ; banc corrigé (`docs/lieux/moteur.md`, « Chantier et bancs (B1017) »). Au banc, les vraies façades lointaines descendent à 37 m (`maubeuge1`) : seuil des essais à 35 m, pas 40.
- B1018, clos (T710, suites, 28 déc.) : mesuré sur les paquets (`t710-suites.test.mjs`) : aucune voiture au milieu de la rue dans `maubeuge4` (T711 l'avait réglé), aucune entièrement sur le trottoir dans `maubeuge3`, mais des flancs qui passaient la bordure de 0,08 à 0,90 m dans `peletier` et `maubeuge1` à `maubeuge4`. Rangées poussées dans la chaussée, quatre voitures ôtées (une dans `peletier`, trois dans `maubeuge3`) ; plus rien au-delà de 5 cm. Le sol des vues lointaines d'une seule teinte reste à B1015.
- B1020 : au carrefour de Châteaudun (`maubeuge1`), la sonde à pied en ligne droite bute au retour en 755 ; 1687 ; à regarder avec un joueur.

- B1020, fait (T711, correction) : poche du carrefour de Châteaudun fermée ; la même, au carrefour Ambroise-Paré de `maubeuge4`, aussi (`t711-poches.test.mjs`).
- B1023, fait (T710, 28 déc.) : plus aucune exception dans `t711-poches.test.mjs`, qui longe aussi chaque mur aux portes (`peletier.md`, `fayette.md`, `maubeuge2.md`, `maubeuge3.md`, « Dernière passe »).
- B1024, fait pour les vues lointaines (T710, 28 déc.) : `maubeuge3` montre `maubeuge4` v5, `peletier` et `maubeuge2` montrent `maubeuge1` v7. Reste : vitres des étages du flanc est de `maubeuge4` bleu nuit à l'ombre ; église Notre-Dame-de-Lorette à rendre reconnaissable (`notables.json`).
- B1025, clos (T710, suites, 28 déc.) : huit redans de la rue corrigés par un pan coupé à 18 ou 20° (ou une boîte ajustée) : quatre dans `opera`, deux dans `maubeuge1`, un dans `maubeuge2`, un dans `peletier`. L'essai longe chaque mur dans les deux sens. Le parent d'un lieu partagé garde son aire : `style.aire_pans` (`fiche.md`).
- B1026, clos pour la rue (T710, suites, 28 déc.) : `brouillon.py` (`degage`, `au_large`) laisse 0,95 m au moins entre deux petits poteaux (réverbère, corbeille, borne, feu, potelet de passage, arbre) ; le poteau glisse le long du trottoir, jusqu'à 2 m (6,4 m pour un réverbère ou une corbeille), sinon il n'est pas posé. Les chaînes de bornes écrites à la main, barrières et kiosques n'y passent pas (les arceaux, si : B1049). `opera` et les six lieux sont rebâtis ; les autres prennent la règle à leur prochaine reconstruction.
- B1047, clos (28 déc.) : la vue lointaine de `maubeuge4` commençait à une façade 7 m avant la porte ; les deux `fronts_net` coupent maintenant au mitoyen du relevé, 0,5 m après la porte à l'ouest (l'immeuble qui va de 14,6 m avant à 0,5 m après est tout à `maubeuge3`). Au banc, façade lointaine au plus près à l'aller : 47 m à 4 et 8 m/s, 54 m à 14 m/s ; `npm run raccord` : 48 m en voiture, 40 m à pied. Même avec un compte d'étapes trop bas de 30 % (1 100 au lieu de 1 541), 41 m à 14 m/s. La borne est de 35 m partout.
- B1049, clos (28 déc.) : les poteaux posés au pas se tiennent à 0,95 m des arceaux du relevé, à venir compris (`hors_rang`, `brouillon.py`) ; avant, une borne glissée prenait la place d'un arceau, et cinq passages entre un arceau et un poteau coinçaient un corps.
- B1050, clos (28 déc.) : revenus, un feu, cinq réverbères et neuf corbeilles. Deux causes : les chaînes de potelets posées 0,55 m au-delà de l'aire comptaient, alors que personne n'y marche (`dehors`) ; un réverbère ou une corbeille ne glissait que de 2 m (`GLISSE_LOIN` : 6,4 m). Restent ôtés à raison : des bornes, qui laissaient moins de 0,95 m à côté d'un autre poteau (une dans `peletier`, deux dans `maubeuge1`, trois dans `maubeuge2`, deux dans `maubeuge3`, deux dans `maubeuge4`), et les quatre voitures garées de B1018.
- B1019 : clos (T711, B1018) ; le rang garé de la seconde boîte de `maubeuge4` est au bord.
