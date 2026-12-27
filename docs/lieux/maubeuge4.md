# Fin de la rue de Maubeuge (lieu `maubeuge4`)

Dernier des six lieux (`maubeuge.md`), de la porte de `maubeuge3` (1355,4 ; 2558,6) au boulevard de la Chapelle, non compris. Aire : 371 m depuis la porte. Relevé : `../details-maubeuge-nord.md`.

## T656, fiche et premier paquet (27 déc.)

**Hors jeu** (`horsJeu`) jusqu'au raccord avec `maubeuge3`, étape à part.

- Constructeur `chapelle` (`commun/chapelle.py`, la croisée plus trois pièces) : `volumes` de genre `sobre` (emprise du relevé, fenêtres en couleurs de sommet), `pieces` `pont` et `viaduc`. `style.axe` : la ligne médiane, qui dit quels murs reçoivent des fenêtres.
- Repère au cap 68,7° ; deux boîtes : la rue droite et le carrefour Ambroise-Paré (139 m), puis le tronçon tourné de 28° à gauche. Recouvrement de 3 m.
- Sens (OpenStreetMap, 27 déc.) : unique vers le nord jusqu'à Ambroise-Paré, vers le sud au-delà ; les deux sortent par cette rue. Profil (piste à contresens) sur le seul tronçon droit.
- Hauteurs : BD TOPO (`data.geopf.fr`, 27 déc., non commité). Immeubles courants : `etages` ; volumes : hauteur à la gouttière, sauf l'aile à hélistation (25 m, relevé nord). Non comparé après construction.
- Vérifié par `lieu.mjs maubeuge4 --neuf` : tout OK, aucun ATTENTION. 1 200 692 octets (57 %), 897 330 téléchargés, 21 850 triangles au pire (36 %), 24 appels (60 %), 17,1 Mio de textures (71 %). Six vues : 37 à 53 appels, 57 000 à 90 000 triangles.

**Vu** : arches de la gare très sombres à l'ombre et posées à plat ; immeubles récents uniformes (bandes et carrés sombres) ; rez-de-chaussée répétés à l'ouest ; barrières de chantier rouges et blanches sur les côtés ; vide au-delà de la gare à l'est ; verrière des halles pas vue aux poses essayées.

**Reste** (B956) : façades d'après photos et commerces, gare (arches en relief, lettres, grille, verrière), Lariboisière, carrefour et marquages, comparaison des largeurs, raccord (`porte-maubeuge4` dans `maubeuge3`, vues lointaines, retrait de `horsJeu`).

**Pas vérifié** : hauteurs en jeu contre l'IGN, carte, iPhone, temps d'image, suite de rendu.

## T656, étape 2 : gare du Nord, immeubles récents, passerelle, viaduc (27 déc., paquet v2)

Toujours **hors jeu**. Photos regardées : Panoramax, juin 2020 (motocultrice, CC BY-SA 4.0), six clichés entre le carrefour Ambroise-Paré et la Chapelle ; aucune copiée. Clefs : `fiche.md`, « Constructeur `chapelle` ».

- **Tout en relief sur `vcFlat`**, sans texture, matière ni appel de plus : `commun/facade_trame.py` (`Front` : mur percé de baies droites ou cintrées, tableaux, voussures, saillies ; `trame` : immeuble à fenêtres en creux ou à ailettes), `commun/gare_nord.py`, `commun/chapelle.py`. Le genre `sobre` de la v1 (aplats 5 cm devant le mur) est retiré.
- **Gare du Nord** : annexe à arcades creusées de 0,5 m (menuiserie claire à deux montants, imposte et éventail, archivolte, clef, refends, deux rangs de croisées, corniche à trois ressauts) ; aile à piliers colossaux sous attique ; pavillon à fronton et grand cintre vitré ; halle à trois nefs sous verrière à chevrons, bouts vitrés ; faisceau des voies (ballast, rails) là où l'on voyait le vide ; grille de fer à lances sur muret devant la cour.
- **Passerelle** : la v1 suivait une description fausse. Photos : un mur-pont à deux arches, pile au milieu de la chaussée, « GARE DU NORD » gravé (capitales en pavés), sommet à 10 m. Les trois piles sont des solides ; les voitures garées s'arrêtent de part et d'autre.
- **Immeubles récents, un style chacun** (`STYLES`) : angle Ambroise-Paré et aile à hélistation par l'outil commun `facade_recente.py` (trame blanche de 1,8 m ; trame grise de 2,4 m, attique, plate-forme) ; Lariboisière neuf `sobre` (décidé : terminé) en corps de 33 m séparés de failles vitrées, fenêtres carrées en creux de 0,35 m, stores ; à l'est `atelier` crème, `grille70` à ailettes de béton, `beige30`, `bandes` vitrées sur pilotis. Un front à plus de 14 m de la médiane est dessiné sans creux ni lames.
- **Viaduc** : colonnes de fonte à huit pans sur socle, treillis en V, garde-corps, deux pylônes de 14,3 m, grande travée à membrure cintrée au-delà.
- **Bords de l'aire** : plus de planches rouges et blanches ; des potelets devant les murs des volumes comme en v1 (sans eux `marche-mur-invisible` comptait 203 à 391 arrêts sans dessin, cause non trouvée : le mur est pourtant à moins de 0,5 m), barrière basse sur les chaussées de côté, grille ailleurs.
- **Mesuré** (`lieu.mjs`), v1 commité puis v2 : 1 200 692 puis 1 403 584 octets (+202 892 ; 1 047 938 téléchargés) ; 21 850 puis 42 435 triangles au pire (+20 585) ; 24 puis 24 appels ; 17,1 Mio de textures, inchangé ; 16 matériaux dérivés, 0 écart ; solides 618 puis 549. Huit vues à la caméra du jeu, les mêmes avant et après : 29 à 53 appels devenus 30 à 50 ; 51 058 à 82 691 triangles devenus 69 915 à 98 338. Contrôle : toutes les règles passent. Budget de l'étape (450 000 octets, 20 000 triangles, 4 Mio, 8 appels) : tenu sauf les triangles, dépassés de 585 par les potelets remis devant les murs.

**Vu, encore faux ou pauvre** : refends de la pierre à peine lisibles à la caméra du jeu ; façades est à l'ombre très sombres ; verre en aplats, sans reflet ; lettres en pavés, pas en capitales gravées ; verrière des halles et grande travée du viaduc jamais vues aux seize poses essayées (cachées par l'aile et les arbres) ; pile centrale de la passerelle au milieu de la chaussée, marquages non revus dessous ; hauteurs de la gare à l'estime au-dessus des gouttières (pavillon 17 m à la corniche, faîte de la halle 30,7 m) ; pentes, toits et lucarnes de l'annexe [E].

**Reste** (B956) : marquages et largeurs contre le relevé, carrefour Ambroise-Paré, devantures à l'ouest entre y 2540 et 2650, hauteurs contre la BD TOPO en jeu, raccord à `maubeuge3` (voitures IA sous les arches).

**Pas vérifié** : nuit ; fondu de la caméra contre les façades en relief ; temps d'image ; suite de rendu ; iPhone.
