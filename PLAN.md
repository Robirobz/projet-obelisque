# Projet Obélisque — shared plan

Open tasks and owners. Why: `CLAUDE.md`, `docs/domaines/`. Finished: `PLAN-archive.md`.

## How to use this file

1. **Read** `CLAUDE.md`, then only your task's row: `grep -n '^| T18 ' PLAN.md`, then the `docs/domaines/` files of the paths you will touch (table in `CLAUDE.md`).
2. **Claim** a task before starting: set `Status` to `doing` and put your name in `Owner`. Commit that first.
3. **One task, one owner.** To change someone else's task, add a note under it.
4. **Finish** by setting `Status` to `review` or `blocked` (`docs.mjs` refuses a `done` row here), with `Result` in at most 600 characters (state, what remains, limits), and add a line to the top of "Log" in `PLAN-archive.md`. The detail goes to the task's section of `PROGRESS.md`.
5. When a task is merged, the orchestrator (or the merger) moves its row to "Tâches terminées" in `PLAN-archive.md` and adds one line at the top of "Done" there. A backlog row that is settled moves to "Backlog clos" there with its reason; if an idea remains, a short row keeps it here under the same ID. `node test/docs.mjs` fails above 50,000 bytes.
6. **New ideas** go in the backlog (one line, at most 200 characters) under an ID reserved for you in your brief; never pick one yourself (`CLAUDE.md` §9). None left: put the line in your report. Do not start them unless the owner or the orchestrator ordered them into "Next".
7. **Never mark `done` on trust.** `done` means the checks in `CLAUDE.md` section 7 ran and passed. If something was only checked in emulation, say so.

Status values: `todo`, `doing`, `blocked`, `done`, `dropped`.

## Waiting on the owner

| ID | What | Since |
|---|---|---|

## Next (ordered)

| ID | Task | Status | Owner | Notes |
|---|---|---|---|---|
| T825 | `orfevres`: quai des Orfèvres, Palais, Sainte-Chapelle | review | builder | v13, niveau 21, corrigée après relecture ; raccords faits ; reste façades en double (T993), iPhone ; fluidité : comme T824 |
| T826 | `notredame` | review | builder | v11, niveau 21, bouts ouverts, raccord (i) fait ; 59 349 triangles, au-dessus des 95 % visés (57 000), sous la règle de 60 000 ; reste commerces, raccord (ii), façades en double (T993), iPhone ; fluidité : comme T824 |
| T993 | `notredame`, points faibles : sol nu derrière les potelets (square, promenade) ; arrière de l'Hôtel-Dieu et son grand mur aveugle ; brume blanche à l'horizon depuis la promenade ; façades en double avec `orfevres` : 67 m² (y -236), 29 m² (x 2273), 19 m² (y -353), les ôter ouvre un trou, pavillon d'angle à 36,7 m contre 25 m pour le toit d'`orfevres` | todo | builder-visual | Après la mesure de fluidité et sa PR éventuelle. Propriétaire, 30 déc. : exception, ce seul lieu peut monter à 80 000 triangles, les autres restent à 60 000 ; limite du contrôle à changer dans cette tâche |
| T821 | Louvre to Notre-Dame (owner, 29 Dec): five chained places, by car along the quay, on foot from the cour Carrée | doing | orchestrator | Rows `rue:` below. `ZONES_PROTO` 21 needed, so closed online until the server is redeployed by hand |
| T822 | `arts`: quai, pont des Arts | review | builder | v13, porte est ouverte (T824) ; `details-arts.md` |
| T824 | `pontneuf`: Pont Neuf, place Dauphine | review | builder | v11, niveau 21, corrigé ; reste B1464, iPhone : `lieux/pontneuf.md` ; fluidité (`arts` et `colonnade` aussi) mesurée après la fusion de la PR 394, un défaut donne une PR dédiée (propriétaire, 30 déc.) |
| T972 | **Devantures de la gare, seconde vague (`pepiniere`, `amsterdam`)** : rues et relevé T770 (`docs/details-havre.md`) | todo | builder-devanture-simple | Reportée par le propriétaire (29 déc.) : seulement une fois B1455 en ligne. Un dessinateur par numéro |
| T970 | Compteur de joueurs `/stats` | review | builder | `STATS_CLE` |
| T823 | `colonnade`: Colonnade, place du Louvre | review | builder | v11, en jeu, relue, corrigée ; reste porte sud ; image et iPhone non mesurés : `docs/lieux/colonnade.md` |
| T800–T806 | **Grands Boulevards, Opéra to République** (owner, 29 Dec): seven chained places, drafts done; state, order and backlog (B1200–B1218): `docs/lieux/grands-boulevards.md` | doing | | |
| T874–T883, T886, T893–T899, T902–T929, T935–T939 | `capucines`, `montmartre` | doing | builders | B1240–B1433 (parts) |
| T846, T847 | `capucines` shops check; `montmartre` drawing 1 | doing | builder | B1222–B1225 |
| B1160 | Grand Prix, review of PR #349 | review | builder | Merged; not seen on iPhone; detail: `PLAN-archive.md`, `PROGRESS.md` |
| T740 | `paix`: the other façades | todo | builder-visual | Textures full (`docs/lieux/paix.md`) |
| B912 | (T594) Basin rims block three faces | todo | | Owner's choice |
| B1005 | Place Vendôme, what is left: `docs/lieux/vendome.md`; on the map its name flips twice at scale 0.09 | todo | | Owner decides |
| T457 | **Heavy bakes off the main thread** (ground, wall, clouds, hair), same pixels | todo | builder | After T444 |
| T700, T704, T705 | **Champs-Élysées jusqu'à l'Étoile**, la suite : `docs/lieux/champs-reste.md` | todo | | T700: rendering run, ask the owner |
| T72 | **Realistic people, then the square** (owner, 22 Dec: "pedestrians look really bad"; he likes cars, fluidity and gameplay) | doing | orchestrator | Stay on WebGL2. Limits: judged on a recent iPhone; same start, at most 25 MB loaded after play starts; crowd size stays, far detail gives way first; no character customisation; MIT files allowed if needed; reference shots never enter the repo. Now: T295 (daylight), independent look |
| T995 | Intérieurs automatiques, rue Tronchet | review | builder-devanture | `tronchet` v35, `vignon` v19, `haussmann` v23 : quatorze boutiques posées, murs cachés ouverts par l'outil (B1477), vitrine de Café Bouton refermée (B1484). Nouvelle rue : 30 à 45 min pour 15 boutiques posables, 45 min à 1 h 15 pour 30 (`devantures-hd.md`). Restent B1478, 14 sans métier ou garniture. Non faits : rendu, temps d'image, iPhone |
| T1028 | Garnitures automatiques : café (40 boutiques) et restaurant (110 : `tables`, `brasserie`, `restaurant`) ; d'abord le registre | doing | builder-devanture | « apprendre à l'outil à poser les intérieurs de cafés, de restaurants, et même des 10 autres types de commerces les plus fréquents » (propriétaire, 30 déc.). Premier commit : `GARNITURES` et `TROC` sortis de `pres_auto.py`, Une garniture = `tools/lieux/commun/garnir_<métier>.py` qui déclare ses commerces et sa fonction, chargé tout seul ; les 14 boutiques de Tronchet sortent identiques. B1486, B1487 |
| T1049 | Garnitures automatiques : bijoux et montres (40), chaussures (26), opticien (21) | review | builder-devanture | `garnir_bijoux.py`, `garnir_chaussures.py`, `garnir_opticien.py` : toutes les façades relevées de 2,4 m et plus passent la sonde du premier coup à blanc, 6 variantes, 5 897 triangles au plus ; douze regardées en jeu dans une copie (face, biais), rien de posé. Ne pas poser `finchley` (angle : la salle sort dans la rue). Avant de poser à Vignon ou Malesherbes : B1489. Limite : `orfevre` en joaillier (B1488). Non faits : essais de rendu, iPhone, relecture |
| T1030 | Garnitures automatiques : épicerie (`bio`, 14), chocolatier (14, avec `beignets`), boulangerie (12), pharmacie | doing | builder-devanture | Métiers prêts. Des pharmacies sont rangées sous `beaute` (`am-pharma`, `pharmacie-s`…) : l'outil en ferait des parfumeries. Après le registre de T1028. B1490, B1491 |
| T1031 | Intérieurs partagés nouveaux : agence (`banque`, 31 : banques, assurances, intérim, poste) et restauration rapide (`grill`, `rotisserie`, 23), avec leur garniture | doing | builder-interieur | Après le registre de T1028. B1492, B1493 |
| T1032 | Intérieurs partagés nouveaux : cantine asiatique (`comptoir-japonais`, 22) et salon de thé (`salonthe`, `the`, 17), avec leur garniture | doing | builder-interieur | Après le registre de T1028. B1494, B1495 |

## Rues en cours

One row per street being built, kept by its own branch (owner, 28 Dec). Read every branch's rows before starting: `git fetch -q origin; git grep -h '^| rue:' $(git branch -r | grep -v '>') -- PLAN.md | sort -u` (the row of the branch it names is the right one). To agree with a neighbour, edit your row and comment on its PR.

| Rue | Branche | Fait | Portes (x ; y) et raccord | Touche aussi |
|---|---|---|---|---|
| rue:orfevres (quai des Orfèvres, Palais, Sainte-Chapelle) | `claude/brave-brown-jrwdkw` | en jeu (v13) | `orfevres` → `notredame` (2270 ; -360,4) n (0,999 ; -0,034) |  |
| rue:notredame (parvis et cathédrale) | `claude/brave-brown-jrwdkw` | en jeu (v11) | à pied |  |
| rue:arts (quai François-Mitterrand, pont des Arts) | `claude/brave-brown-jrwdkw` | en jeu (v13) | `galerie` → `arts` (1110,5 ; -145,7) n (0,994 ; 0,11), voitures ; `arts` → `pontneuf` (1500 ; -63,6) n (0,9672 ; 0,2541) | `galerie`, `louvre` |
| rue:colonnade (Colonnade, place du Louvre) | `claude/brave-brown-jrwdkw` | en jeu (v11) | `carree` → `colonnade` (1464,6 ; 53,19) n (0,99305 ; 0,11771), à pied ; `colonnade`, sud vers `pontneuf` (1549,1 ; -36,4) n (0,118 ; -0,993) | `carree` |
| rue:pontneuf (quai du Louvre, Pont Neuf, Vert-Galant, place Dauphine) | `claude/brave-brown-jrwdkw` | en jeu (v11) | `pontneuf` → `orfevres` (1850 ; -271) n (0,886 ; -0,463) | `arts` |
| rue:capucines | `claude/peaceful-carson-rl6lf8` | raccordé (T924) | `garnier` → `capucines` (507 ; 893), n (0,76 ; 0,65), voitures | `garnier` |
| rue:montmartre | `claude/peaceful-carson-rl6lf8` | façades faites | `capucines` → `montmartre` (783 ; 1126), n (0,76 ; 0,65), voitures |  |
| rue:poissonniere | `claude/peaceful-carson-rl6lf8` | brouillon | `montmartre` → `poissonniere` (1109 ; 1291), n (0,977 ; 0,211) |  |
| rue:bonnenouvelle | `claude/peaceful-carson-rl6lf8` | brouillon | `poissonniere` → `bonnenouvelle` (1466 ; 1366), n (0,979 ; 0,203) |  |
| rue:saintdenis | `claude/peaceful-carson-rl6lf8` | brouillon | `bonnenouvelle` → `saintdenis` (1797 ; 1416,5), n (0,996 ; 0,091) |  |
| rue:saintmartin | `claude/peaceful-carson-rl6lf8` | brouillon | `saintdenis` → `saintmartin` (2128,6 ; 1458), n (0,993 ; 0,121) |  |
| rue:republique | `claude/peaceful-carson-rl6lf8` | brouillon | `saintmartin` → `republique` (2550 ; 1553,5), n (0,977 ; 0,215) |  |

## Backlog (not ordered, not started)

Closed rows, each with its reason: "Backlog clos" in `PLAN-archive.md`.

| ID | Idea |
|---|---|
| B1464 | (T824) `pontneuf`: Monnaie, Mazarine, Institut, Palais and the prow of the Vert-Galant are plain shapes from the bridge | todo |
| B1262 | (T789) `invalides`, galerie est : arrêt contre un angle (`docs/details-invalides.md`) |
| B1272 | `limite.py` jette en silence le sol après la dernière marche de `sol` |
| B1157 | (T703) Rond-Point: background buildings (front near y -118) stand over the real gardens and hide the Grand Palais court and Palais d'Antin; open them, then give Antin its relief |
| B1110 | `#recharge` (index.html) gives the whole page 60 s: a slow but live network can never reload; count time without bytes, as T754 did for jumps |
| B1094 | `t715` (sign contrast) reads `LISTE` only, not the `LIGNES` of `numeros/*.py` (T747) |
| B1037 | Clichy: refuge signs, beacons, lights; small round west refuge (`details-clichy.md`) |
| B1038 | Clichy: planted bed of the west esplanade |
| B531 | Found in T250: the railing of the east garden gate (by the Tuileries terrace wall, another mesh than the west fence of `bords.ts`) still has fat matte-yellow pyramid tips; give it the slender gilded spearheads of T250 (`GRILLE`) |
| B283 | After T111: the loggia glass mask (1024 × 512) could be stored at half width (about −1.4 MB of GPU memory) if soft glass edges on the pavilions hold up close; each pavilion flank repeats one bay variant three times. |
| B362 | After T146: within 0.3 m of a kerb the standing height is a ramp (`groundSmooth`), so soles float or sink by 2.5 to 7 cm there; seen in close-up only. Fix: a step up in time or a height per foot. Detail: `PLAN-archive.md` |
| B2 | Battle-royale style mode, the owner's second gameplay option after free roam |
| B25 | Square, not built: signal cabinets, lane separators, planters, plaques, dropped kerbs, kerb line, event layer (list: `PLAN-archive.md`) |
| B31 | After T21: **same rules for everyone**: pedestrians should also stop an AI car by standing in its way, take it, drive off and leave it. Looked at in T121, not started: needs a driving mind for NPCs and a server that knows them. Detail: `PLAN-archive.md` |
| B68 | (after B307; detail: PLAN-archive.md, « B68 ») Statues, Marly horses and fountain figures have no faces, hands or drapery: sculpt them offline if the owner wants |
| B77 | After T8, cars: metallic flake, far-side window tint, supermini collision length, brake flag online. Detail: `PLAN-archive.md` |
| B72 | (T130 did the fall forward and the prone get-up) Still open: a real pivot clip, start/stop clips. Neither pack has them: write them with `Body` of `tools/anim/prise.py` (PROGRESS, T129). A forward fall must still raise `tilt` (T116 reads it in `guet.ts`). |
| B102 | T40: far blocks from OpenStreetMap footprints; bend the Seine west of the bridge. Detail: `PLAN-archive.md` |
| B100 | T38: soft car reflections (128 px cube faces); a 1024 × 512 source costs about +4.7 MB: iPhone first. Detail: `PLAN-archive.md` |
| B110 | T49: tyre smoke and wheel dust (`effects.ts`) cross walls and cars. Scene light and floor fade done by T396. |
| B533 | T251: crash smoke still cuts on walls, posts and cars: a clip plane per puff. Detail: `PLAN-archive.md` |
| B284 | T112: outline of parked cars at the 75/80 m switch; the hull could also serve AI and shared cars beyond 120 m; needs the frame-time run. Whole text in `PLAN-archive.md` |
| B323 | T129: the river side of the south pavement is no quay spot: a walking zone on the promenade (full text: `PLAN-archive.md`) | todo |
| B424 | T184: 47 players in view give 356,994 triangles (over 350,000); crowd body for far players, fewer name labels | todo |
| B425 | T184: a detail-level change is still a pop per person: give it the screen-door dissolve. Detail: `PLAN-archive.md` |
| B130 | `t5` needs ~20–25 min (renders every frame on purpose; cap 40 min): make it cheaper |
| B172 | Shadows beyond the ground and kerbs (T81): lawns, gardens, far ground, cars, people and barriers do not receive the dynamic shadow; none is nearly free (T115). Whole text in `PLAN-archive.md` |
| B644 | T313: no closed fist on the ten fallback profiles (their simplified fingers turn inside out); needs a hand with more rings baked in `tools/humans/` |
| B775 | Triangles over 350,000 (T160, B543, B615, B713, B790): concert from the stage 460,000, inside the audience 368,000 to 408,000, night obelisk at 30 m 372,000, Tuileries near the limit; ideas: far shapes for `ornements`, fewer crowd details |
| B777 | T426: a façade corner hides half of him at (387.9; 1107.3), heading 246–258; at (−104.8; 15.2), heading 36, T396's opened object swaps in one frame |
| B779 | T425: ground under an opened building is one flat colour; zone generators still write the T284 screens; church gate posts (±5, 492) have no solid |
| B237 | Crowd hair still a helmet beyond the 40 nearest people (T371, T398 done). T97 dropped by the owner; its code: 562efb25 |
| B321 | Driver: sleeves and jacket colour, head top, legs, AI driver out at the first bat hit, SUV wheel, race suit (hair and skin done, T177) |
| B464 | T211: in a crowd where all strike, every gesture is a top priority for the detailed bodies and ties among them go past `NEAR_MAX` and the charge ceiling (`personnages/rendu.ts`, `lim` = -1 with `<=`; read in the code, not measured) |
| B370 | After T155: concert spectators are 110-triangle skinned bodies at any distance (16,500 triangles from across the square); far ones could take the far silhouettes of `personnages/silhouettes.ts` if raised arms and dance can be hinted. Detail: `PLAN-archive.md` |
| B422 | T183: paint wear on asphalt is a soft speckle; real paint cracks in plates of 5 to 20 cm. Detail: `PLAN-archive.md` |
| B445 | T288, T381 done. From a zone, still drawn at any distance: pigeons, scooters, balloons, truck, booths; street throat (y < 200) at 134 to 137 calls (`moteur.md`) |
| B442 | (T191) Opening rue Royale: atlas upload is one step of 182 to 270 ms (software; limit 30): iPhone first. Detail: `PLAN-archive.md` |
| B443 | rue Royale: church steps cannot be climbed; night look (B570) |
| B570 | (T192) At night a zone keeps the day sheets and textures of its own pack (only the square's materials darken): seen nowhere yet, look at both zones at night |
| B572 | (T192) Painted horizon following the camera: look at it from rue Royale, the Madeleine and the balloon. Detail: `PLAN-archive.md` |
| B590 | (T272) Fallback profiles: no painted volume, wash nor sneakers |
| B591 | (T272) Stance: asymmetric feet, a step at each leg change; bake in `retarget.py` |
| B592 | (T272) Women of the crowd stand at 33 cm between 14 and 30 m (`attitudes.ts`) and at 27 cm on the pack bodies inside 14 m: give the crowd the per-body spacing (`ecartDe`) and look at the swap |
| B593 | (T272) After a hug both people take two small steps back to their spread: sample every frame in a browser, and look at standing pedestrians close under several profiles (one seen) |
| B449 | (T195) Forced closing (passage, bench) leaves a pedestrian in the street to the square's clamp (found at the gate, out of view); the walkers' grid does not cover a zone west or south of the square |
| B496 | (T230) Winged groups of the garden gate: rider hidden, wing reads as a blade; remodel both. Detail: `PLAN-archive.md` |
| B497 | (T230) Seen from outside a pair at about 35° off its pedestal's axis, a horse group is head-on and reads as a narrow column; give the head-on view a silhouette (forelegs spread sideways, croup and shoulders at different yaws) |
| B490 | T220: the crowd body's coarse level starts at 16 m and shows on people who stand (full text: `PLAN-archive.md`) |
| B542 | Festival night: lamps light neither reliefs nor kerbs and shine through columns; windows pale at 30 to 60 m; far blocks and west gardens too light (Christmas done, T435) |
| B561 | Left of PR #95 (T64c): no test that a lamp the lamplighters keep dark lights no wall pool nor stone; the lamplighters and their lamps not looked at after the merge; the booth reads as a black block from behind |
| B754 | Found in T397: the horses' far level (`LOIN`) loses the hind legs and floats; T397 only pushed it from 120 to 200 m. Decimate the near mesh instead | todo | builder-visual | |
| B551 | T257: the south bank at night is a dark band: lit windows and quay lamps in `nuit-flaques`. Detail: `PLAN-archive.md` |
| B553 | T258: baked self-shade missing on pack bodies at levels 2 and 3; refit colour bands at the 14 m swap (full text: `PLAN-archive.md`) |
| B557 | After T262: at the 14 m swap a plain top becomes checked in one image (older); the far contrast is 32 % in at the 16 m give-back, not measured (`t83`) |
| B651 | (T302) Behind the Madeleine: the lane crosses the slab's kerb without a dropped kerb; the service way's boom is at its mouth, not at the surveyed lift gate (-31.6, 630.0) |
| B652 | (T302) Flowers and road-side roofs done in pack 17. Left: the City kiosk set is not parsed into real stall and kiosk footprints |
| B656 | (T302) Place de la Madeleine: the slab's north kerb is straight at y = 648 where the survey has it askew (y 642 in the west to 652 in the east); moving it moves the north road, its two crossings, lamps and the cycle track's end |
| B657 | (T302) Flower cards: soft under 2 m, one-sided, no buckets on the ground; plain trough parapets. Detail: `PLAN-archive.md` |
| B611 | (T293) Former lanes on the palace setts read as pale parallel bands; north raised area (58, 128) plain, 11 levels lighter. |
| B606 | T284: `inst[].large` and `teinte` of tree lots are used by no pack: remove them or use them |
| B616 | T288: nothing ties `ZoneCat.ecran` to the pack's real walls (pixel probe not in the suite) |
| B610 | T286: the camera rule reads an overhead-only solid as a column from the ground (`decor/devant.ts`), so a sight line under a canopy also dithers |
| B617 | T294: `vcMetal` ties gloss to metalness: dark paint cannot shine; a glossy non-metal class |
| B618 | T294: truck's baked ground shadow is its old box; awning and sign cast none |
| B613 | T287: tan pack block floats on the south gate pier's back (108.3, -15.6) |
| B626 | (T295 look) After a parked car is taken (T300), two small dark blotches stay at the kerb where its nose stood, seen at (−91.5, −56.1) in tree shade; not compared with `main` without T295. |
| B504 | T233, T250: soft leaves within 11 m: 1024 px atlas or fine leaf grain, measured (full text: `PLAN-archive.md`) |
| B537 | Found in T253: Christmas world, game camera at (36, 14) facing north: a flat dark green triangle fills mid-frame, before and after T253 (`planches/T253/4-nuit-noel-avant-apres.jpg`, last row). | todo | builder-visual | |
| B554 | T263: the plain grey strip behind the Tuileries wall when the camera is in the garden (gravel or planted border, nearly free), and the wall's top floating like a slab seen from a balloon at (118, 45), 12 m up | later |
| B555 | T263: a parked car hides the player behind it (28 % at (−92.9, −49.1, π)); should parked cars follow `decor/devant.ts`? (dark stage and mosaic: done, T290) | later |
| B646 | T341: a rim sitter who cannot get down straight ahead still drifts down; a rim pair seemed to hug while seated (seen once, not reproduced) |
| B692 | T351 : la foule ambiante ne danse pas au concert ; il faut une boucle de danse sur l'horloge musicale dans `concert.ts` (corps de foule et personnes entières, téléphones, attitudes, sortie de foule) |
| B634 | No sitting on the bus shelter benches of the square (`SIEGES_PLACE`); garden armchairs: B653 |
| B635 | Stone benches (marked in the pack) still climbed as if they had a back (`shared/escalade.ts`) |
| B1145 | (T768) `collide` (`shared/car.ts`) tests every solid at each step: nearby cells only, prove an identical path. Detail: `PLAN-archive.md` |
| B662 | T303: h4's sleeves, f3's top hem: one tint too few (`pack.py`) |
| B653 | T320: the garden's low armchairs are in the pack (`fauteuil` rows) but not offered: the upright sitting pose hovers above their tilted seat; they need a reclined pose |
| B654 | T320: garden figures: blank faces, mitten hands, marble grain too faint; the 34 m switch was not sampled frame by frame |
| B655 | T320: far lawn beds east of x = 600 are our own rectangles, not the surveyed outlines; the look changes at x = 612 where the pack's flowers stop |
| B668 | Stairwell at Christmas: nobody walks down; snow to the bottom |
| B648 | (T298) Second visit: the player's model files, read from the Cache API within 0.4 s (`ATTENTE_MS`), fell back to the network in a loaded emulated run (1.2 MB again): patient or earlier read, never holding the start. |
| B673 | T326: selfie camera and emote gestures while riding (the camera can turn round a stopped rider with no phone); pedestrians do not ride | later |
| B676 | No parked scooters nor motorbikes in the rue Royale itself (the Madeleine has three) |
| B712 | Caméra à pied : dos à une façade ordinaire, elle entre dans le mur (terrasses, kiosques, palais faits, T573) | todo |
| B744 | Crowd bodies in the shade by day: dark tops about twice too light (linear) against the full person (T391) | todo |
| B639 | T303: no truly fat body yet | later |
| B746 | Christmas without the people pack: the ten fallback bodies keep bare arms and legs (T393) | todo |
| B798 | T436: at Christmas the chequered lap start line (`casesDepart`) shows through the ice by the fir like a paving fault: frost it over | todo |
| B802 | (T438) Far gables: one shared painting | todo |
| B803 | (T438) Lit palace doors dim at night (`fenetres-nuit.ts`) | todo |
| B740 | T384 : Tronchet, bossages du n° 7 peu lisibles à l'ombre, branches hautes encore claires | todo |
| B785 | T402 : aux portes des rues en chaîne, voitures garées, passants et passages peints de la rue voisine n'apparaissent qu'à l'ouverture (sauf le passage de la porte du Havre) | todo |
| B788 | T442 : troncs à quatre pans dans la vue lointaine de `royale` et les vues de retour (`troncs_proches`) | todo |
| B789 | Points noirs sur la chaussée à (300 ; 1106) cap 284 (rendu logiciel) | todo |
| B748 | `haussmann` : 39 appels sur 40, textures 23,9 Mio sur 24 : réunir des feuilles de peinture avant tout ajout | todo |
| B714 | Église, terrasses à massifs et semis de statues encore hors de la bibliothèque des lieux (T363) | todo |
| B717 | T363 : brouillon `rue` autour d'une place à monument : façades et voitures manquent derrière | todo |
| B722 | T371: re-bake the 300-triangle crowd bodies: their switch shows (h4) | todo |
| B816 | (T444) `hd.mjs` décrit encore l'ancien départ ; finesse au minimum, les photos lient 19 programmes en jeu | todo |
| B824 | (T474) Eight programs differ only by one instance: share them (−5 % of shader code) | todo |
| B839 | (T531) `lieu`: 1.2 s waits for a barrier nobody sees | todo |
| B840 | (T531) Open the sound before JOUER's tap | todo |
| B856 | (T555) Notables to draw first: Assumption (`royale`) | todo |
| B857 | Rank 2 notables still "à faire" in `tools/lieux/*/notables.json`: Invalides, Albert Ier, lions, Tuileries rivers and beasts, `augustin`, `haussmann` | todo |
| B896 | (T568) Ferns round the bronze tree | todo |
| B866 | (T563) Parent and child packs read each other: a new version needs a copy first | todo |
| B867 | (T563) Racks show before bikes behind a barrier | todo |
| B865 | (T561) `champs`, then: four garden pavilions, Jean Moulin (1,000 triangles left) | todo |
| B904 | (T572) `champs`: climb the palace steps (flat world: raised floor or gesture) | todo |
| B906 | (T573) `champs`: Petit Palais porch, (-481 ; -140) heading 225: the raised camera sees sky through missing faces of the pack | todo |
| B1062 | (T581) `havre`: mansards with round windows south of it; free 1,500 triangles first | todo |
| B870 | (T490) notables marked B870 (`notables.json`): Olympic cauldron, Mort de Laïs, caryatids, pediments | todo |
| B1151 | (B961) `rdc_sobre` "retours" in `peletier` and `maubeuge1` to `4`: their side-street returns still paint arcades and shops | todo |
| B1187 | (T821) `brouillon.py` plante avec `style.aire` sans `repere` (AttributeError `porte`) et avec `repere` sans `etages_max` (KeyError) | todo | — | — |
| B1318 | T822 : `raccord` ne juge pas en voiture `galerie`→`arts` (chemin trouvé : 42 m dans `galerie`) |
| B466 | (T212) `test/t80.mjs` still checks the removed T88 fringes (line 221 throws): rewrite for the pictures. Detail: `PLAN-archive.md` |
| B375 | Public-repo guard (T157): file contents of old commits read for `origin/main` only, not other branches. Detail: `PLAN-archive.md` |
| B378 | Carried things in a hug or a hold (T158): they fade out for both people instead of being avoided; make the partner's hands land on the backpack (the hug's trunk template of `calin.ts` grown by the bag) so the bag can stay |
| B379 | Patterns and carried things on the ten fallback profiles (T158: pack bodies only; without the pack nobody has a pattern or an object, nor the player his jersey) |
| B627 | T316: reserve passers-by of a zone and seated people who saw a blow do not step away | later |
| B690 | T350: zone passers-by given loop 4 (`vie-zones.ts`) keep one frozen image beyond 14 m: give them a turn of talk |
| B691 | T350: listeners turn only the head, never step or turn the body to the new speaker |
| B697 | T353 : suiveur collé à son meneur (< 0,3 m) jusqu'à 20 s ; empreintes à refaire |
| B771 | Walkers cross a scuffling pair | later |
| B770 | No strike or hug on a kick scooter rider (`meBody.lock`, T413) | later |
| B772 | T194: hide the rue Royale lane end from the crossing and the last 45 m of the street too (deeper cross street: move the separators, extend the area) | todo |
| B773 | File 1 stays away while a car is left in the corner exit: another way back | todo |
| B780 | T410: passers-by walk through the crêpe queue | later |
| B702 | Leaf bits in the sky; rue Royale planes (blind gables done, T438) | later |
| B784 | T412: zone strollers only use the seats of those seated at load (28, 8), other chairs stay empty; no walker spawns near the Madeleine, so the same sitters return in a long session | later |
| B786 | Rue du Havre is asked for only once the gate of rue Tronchet is out of sight: up to 7 s of wait at its barrier | todo |
| B792 | MONTER shows for half a second when sprinting past a car (T433) | later |
| B380 | After T159: flat pediment tympana: try a relief in a small texture, no new draw call. Detail: `PLAN-archive.md` |
| B541 | `camion-porte.test.ts` takes 40 s, fails under load: shorten or split its runs, do not raise the limit (full text: `PLAN-archive.md`) |
| B574 | T260: rue Royale: frame time on its fullest views and a night look not done: ask the owner. Detail: `PLAN-archive.md` |
| B575 | Rue Royale: windows in relief north of the crossing (trees done, T271) |
| B819 | (T510) Christmas with the people pack not measured (400k triangles); hatched rink snow bank; grey stadium side walls; biathlon knock-down while aiming not handled | todo |
| B900 | (T570) Shops left out: Café Grenat, rue Auber, works at s 110–165 | todo |
| B908 | (T575) Sit on the six `Salon` seats | todo |
| B901 | `caches.py` for the full packs that lack a `caches.txt` (eight have one) | todo |
| B923 | (T715) `fayette` first box must turn 31° from `opera`'s gate; Le Peletier photos missing | todo |
| B898 | (T569) `brouillon.py`: shop on a wall under 7 m opens a hole (`vides` stale), fixed for `commerces_est` only | todo |
| B1021 | T710: between `opera` and `garnier`, seen from (415 ; 1055) towards 40°, a dark façade slab whose foot is cut on the slant stands in front of the corner building (already there before the merge) | todo |
| B1027 | T720b: 10 joins of 30 blocked (`PROGRESS.md`): `pepiniere` (-351 ; 1025) a car sticks; `haussmann`, `augustin`, `havre`, `opera`/`garnier`, `louvre` with `rohan`, `carrousel` | todo |
| B1098 | (B1070) mâts du pont du Carrousel (`pylone`, `quais.py`) : plus sombres que le vert-de-gris des photos ; `galerie` puis `louvre` à rebâtir | todo |
| B1120 | (T580) Night at the Louvre: never looked at (courtyard, shop windows, quays) | todo |
| B1121 | (T580) Cour Carrée: caryatids illegible, three identical pediments | todo |
| B1122 | (T580) Louvre quays: lower walkers stand still; no bus stops or terraces | todo |
| B1057 | Godot south of Sèze: nos. 1–4 out of reach, bare corner (`vignon.md`) | todo |
| B1058 | Godot shops misplaced, Grainette (`vignon.md`) | todo |
| B1059 | Beside Godot no. 8: nos. 6, 10 and its door unlike the photo (`vignon.md`) | todo |
| B1031 | T715: walls of a neighbour inside an open place, 28 pairs named in `t715-murs`; worst: `rohan`→`tuileries`, `royale`→`malesherbes`, `rivoli`→`carrousel`, `augustin`→`havre` | todo |
| B1032 | T726: `havre`: 151 draw calls at (58 ; 659), rebuild, bare horizon, lamp-post (8.1 ; 889) hit in a tight turn. Detail: `PLAN-archive.md` |
| B1078 | (T710) `havre` and `haussmann` v21: unchanged tools give another pack: rebuild with `--tours`, compare. Detail: `PLAN-archive.md` |
| B1112 | (B1101) Loose leaf tufts, small trees: shared model, 19 packs | todo |
| B1113 | (B1101) Façade piece drawn twice, 8 cm apart, `maubeuge3` (-58; 417) | todo |
| B1142 | (T767) Near HD fronts: skip objects out of view or behind the frontage | todo | ×0.89–0.91 at 3 m; needs a proven wall rectangle per street |
| B1085 | (T738) Ouvrir `paix` : raccord avec `vendome` (`docs/lieux/paix.md`), bras Capucines/Casanova et hôtels d'angle | todo |
| B1155 | (T702) `Brouillon` rebuilds the plan with Concorde's two hôtels and drops the kerb-based roadway: check the other rotated boulevard places (augustin, elysees, georgev, haussmann, malesherbes, vignon), not verified | todo |
| B1156 | (T702) `georgev` seen from the Étoile (`repli-*`): add lamps and car silhouettes (`silhouettes`) | todo |
| B1159 | (T702) Étoile: low arcaded building with a flat brown roof panel seen from (-2035; -34) heading 341°, left of the hôtel | todo |
| B1221 | (T822) quais de `galerie`, `quai` sans joints (`aLocal`) | todo |
| B1322 | (T824) `qui_est_la.py`: 13 place du Pont-Neuf → rue du Pont Neuf; « … Christo et Jeanne-Claude »: no Sirene, Ville | todo |
| B1296 | (T824) neighbouring river sheets overlap, banks differ: flicker? | todo |
| B1294 | (T823) `colonnade`: the car-park ramp in the square and its black railing (1.3 m) are not drawn | todo |
| B1227 | (T823) `colonnade`: isolated bright, red or cyan pixels on façades at 2x, cause not found (full text: `PLAN-archive.md`) | todo |
| B1288 | (T826) `caches.py`: relever un modèle ajouré | todo |
| B1332 | T826 shop sheet: 2 calls, 1.7 MiB | todo |
| B1380 | T826 square: lawns, fountain rim | todo |
| B1313 | (T891) `rondpoint`: large bare grey back wall (`rondpoint-murs-dos-b`) at the `elysees` gate, north side, seen from (-962; 30) heading 173° | todo |
| B1314 | (T892) `caches.py` with `vus_de` still culls walls hidden only by the place's own closed ends (`coupes`), undrawn once that gate is open: judge each gate state; recheck the other places with a `caches.txt` | todo |
| B1398 | (review T891) `elysees`/`georgev` gate: passage at x -1464, y 33 and beyond, ends in open sky down to the ground, from (-1470; 20) headings 80° and 100°; older | todo |
| B1473 | (T991) `fayette` open: its closing façades cross rue Halévy, (425;1059)–(456;1093) and (464;1102)–(476;1113), up to 26 m, over `opera`'s own; nothing wrong seen on captures: compare with `opera`'s own street end | todo |
| B1311 | (T890) `lieu.py opera --releve` fails (`releve_de: haussmann` has no `osm_bbox`); `tools/map/releves.py haussmann --dossier tools/map/data --fetch` works | todo |
| B1320 | (T900) HD floors at z 0.10 mix with the street ground; fascia mirrors the sky: fixed in `tronchet` only | todo |
| B1324, B1381, B1382, B1444 | `tronchet` HD, small finds: `docs/lieux/devantures-hd.md`, « Petits restes » | todo |
| B1397 | `passage.mjs` `libre` ignores box and long solids | todo |
| B1382 | (T934) Thin N in EDENNE and LAND&DONKEYS (HD): `francs='N'` | todo |
| B1385 | (T901) `bijoux` interior: plain blue panel (Pierre Cuvex) hides half the room | todo |
| B1383 | (T934) Open cornice ends elsewhere: `style.flancs` at next rebuild | todo |
| B1452 | (T971) HD shops elsewhere: simple blade sign above `haut` or deep awning without `devant` may stay under the HD; count as in `t971` | todo |
| B1323 | (T901) `voiles`: dark squares on light walls at 3 m; `fenetre=REFLET` only in `tronchet` | todo |
| B1261 | (T855) Same trap, not checked: `elysees`, `georgev` and `pepiniere` removed hidden faces with their own eyes only, though their neighbours see them; redo their `caches.txt` with `vus_de` | todo |
| B1260 | (T854) `opera`'s far view of rue La Fayette dates from `fayette` v16: rebuild `opera` to follow v17 (+1,808 triangles, +10 KB) and compare | todo |
| B1460 | (T980) Dame aux pigeons : index tendu peu lisible (gant bas, à la hanche), `caracteres/pigeons.ts` | todo |
| B1471 | (T991) Café terraces, everywhere: simple tables blue-grey (72,77,97), HD cream (190,171,164), tint jumps; `commun/commerces.py` | todo |
| B1472 | (T991) `tronchet`, above Arthus: a house's cornice stops dead at the next one; shared façade code, check elsewhere | todo |
| B1479 | (T995) `pierrot`, simple front: a strip of wall stone shows between the door and the right pile | todo |
| B1481 | (T991) George V: nothing behind the doors of `lansquenet`, `jeandegand`, `louisvoyageur` (`PORTE_NUE` in `t553`) | todo |
| B1488 | (T1049) Trade `bijoux`: no silverware (cutlery, cups, dishes), so `orfevre` shops show jewels; `builder-interieur` | todo |
| B1489 | (T1049) Automatic interiors, before Vignon or Malesherbes: `pres_coupe.entiers` misses `vignon-boutiques-ombre1`, `vignon-mobilier1`, `malesherbes-mobilier1`, `-mobilier2` (old goods stay in the window); a neighbour's hidden wall still crosses `faubourgs` (`tronchet`), `meve`, `mroddys` (`augustin`); corner shop `finchley`: the square room sticks out of the slanted side front by about 0.6 m and shows from the side street (refuse or clip it); `pres_auto.batir` line 296 stops on `KeyError: 'paquet'` instead of leaving a refused new shop aside; `relever` cannot replay `royale` | todo |
| B1442 | (T961) `georgev`: two one-storey bumps drawn 19.5 m high, (-1600; -33) and (-1713; 28), same defect as B1399 | todo |
| B1453 | (T971 gare) `havre-pepiniere`: bare stone where the café of 43 rue Pasquier stands, seen from the forecourt towards (-281.5; 1103) | todo |
| B1454 | (T971 gare) `photo_devanture.py` does not find the 2025 photos that exist around the station: cause to find | todo |

## For later: multiplayer and server deployment

Owner, 23 Dec: everything about multiplayer and the server deployment is for later. Nobody starts a row of this section until he says so. Actions already relayed must not be broken by other work, but nothing new is built or tested for them.

| ID | What | Status |
|---|---|---|
| T10 | Real-phone multiplayer test: hug, hit relay, shared props, tag between two iPhones. Needs T156 | later |
| B205 | Server trusts too much (PR #11): `obst` (a driver at rest can wreck a distant free car), `coup` does not tie the hit point to the player's side, `batte` relays its gesture with no range check. | later |
| B372 | Wake-up time of the Render server seen from an iPhone (asleep after 15 min; about a minute announced). The rest of this row was checked on 24 Dec (`reseau.md`). | later |
| B233 | Before a deployment: the 26 night solids exist on the night player's phone only, others are seen going through them (T64c). | later |
| B116 | Multiplayer: since T54 the online lap board (top 5) and the player count show only with `?debug`; bring back a discreet, player-facing version when a server is deployed (T9). | later |
| B7 | Install as a home-screen app (manifest, icons) once hosted on a real URL | later |
| B13 | After T2: `Pose.phase` (and `phase` in `shared/peds.ts`, `walkPhase` in `client/src/jeu/rendu.ts`) is no longer read by the animation, which measures distance itself; remove it when the protocol is next touched | later |
| B41 | T24: spectators taken out of the concert crowd are local to each phone; relay if the owner wants it (full text: `PLAN-archive.md`) | later |
| B74 | Shared crowd: pedestrians are simulated on each phone, so in multiplayer nobody sees the same pedestrian at the same place (punch, takedown and hug on a … (suite: PLAN-archive.md) | later |
| B81 | After T28: a player taking down a pedestrian online (or a pedestrian taking down a player) is not shown as a ground takedown on the other phones: they see the old standing gesture (`npc` relay). Relay the duo for pedestrians too | later |
| B82 | After T28, online: the two bodies of a takedown can be off by the network delay (no clock sync). Detail: `PLAN-archive.md` |
| B83 | After T28: a friend (T22) defending me against another player kicks instead of taking down (a pedestrian ground takedown on a remote player is not relayed) | later |
| B84 | After T28: an AI car hitting a ground takedown is judged on each phone from the shared anchor; a player's car hitting a remote pair ends it only on the driver's and the hit player's phones | later |
| B86 | On a phone, a pedestrian can stand inside a remote player: remote players don't push local pedestrians (from the T24 builder) | later |
| B90 | Pseudo (T35): no bad-word filter on typed names; decide with the owner before a public server (T9, T10) | later |
| B92 | Multiplayer: a remote player's name label texture (256×64) is created when they join, a first-use upload in play (T34 covers solo only): pool the labels or use one atlas | later |
| B105 | Running hug between two players: they can stop farther apart than planned under load (0.84 m seen). Detail: `PLAN-archive.md` |
| B106 | T39 review: AI traffic is server-owned, so one idle player standing under a lifted gate holds a whole lane for everyone (the gate stays up). Needs a rule: the car goes around, or the gate ignores an idle player. | later |
| B111 | T49: another player's car smoke is deduced from its position only (state carries no speed); add a `multi` check with a sliding remote car seen from the second client. | later |
| B179 | Un serveur qui répond à une demande de voiture après 1,5 s : la réponse est ignorée par le client, la voiture reste au nom du joueur (déjà sur main). | later |
| B202 | `multi.mjs` hung for 20 min on 22 Dec, cause not found (T86 stopped optimising it). Before T9: bound every wait with a message saying what was awaited. | later |
| B248 | Climbing online: the end message cuts the relayed move, speed is not relayed, `multi` never run with climbing | later |
| B382 | Server: joining and leaving in a loop starves it: a cadence on `bonjour`, or props in one message (full text: `PLAN-archive.md`) | T156 review, 24 Dec |
| B383 | Server: the 24 h traffic guard counts HTTP answers too, so a `GET /health` loop can lock players out: count sockets only (full text: `PLAN-archive.md`) | T156 review, 24 Dec |
| B776 | Scuffles differ between phones if started at once | later |
| B1450 | (T970) Compter les lieux |
| B544 | Left of B365/B364 (T246): a relayed player's climb gets no kept speed, no hands along an oblique edge, no reach, no sloped top; needs the message and the server (see B248) |
| B249 | Climbing (T56c), online: relay path length, edge normal, post centre and radius, share of a jump down. Detail: `PLAN-archive.md` |
| B492 | Server (T221, B247): gestures between two people on top. `server/index.ts`: feet within 0.35 m of each other (`memeNiveau`) instead of `low`, height carried in `take`, `npc`, `guard`; then lift the online limits (`niveauDistant`, `findTake`, `npcTarget`) and send the friend message from a top. Detail: `PLAN-archive.md` |
| B28 | Pedestrians' answers to emotes are decided on each phone and not relayed, so two players can see the same pedestrian answer differently (the gestures themselves were done in T119) |
| B576 | T270, narrowed by T300: a zone parked car still in its place cannot be dented or climbed (once taken it can); needs the server to know their ranks |
| B630 | T300: the server should keep which parked place a spare slot holds (snapshot `src`, its own return rule), so late joiners never see a duplicate and abandoned square cars go home online; needs a republished server |
| B631 | T300: only 4 spare slots for taken AI and parked cars; raising it changes `CAR_SLOTS`, so server and page together |
| B672 | T326: the relay should hold the scooters' places (late joiners, two phones disagreeing) and take a rider's hit on another player | later |
