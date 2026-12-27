# Lieu `clichy` : haut de la rue d'Amsterdam et place de Clichy

Relevé et cotes : `docs/details-clichy.md`. Hors du jeu (`horsJeu`) jusqu'au raccord avec `amsterdam`.

## T617 (27 déc. 2026) : premier jet
Fiche `croisee` en repère tourné, paquet v1, monument Moncey, voitures garées, `notables.json`.

## T619 (27 déc. 2026) : volumes, lumière et sol
Défauts vus sur v1 : sol en grande nappe brun gris lue comme un dallage, sans voies ; îlots blancs et nus ; grands pans beiges aveugles ; monument sans silhouette.

- **Constructeur `clichy`** (`tools/lieux/commun/clichy.py`, sous-classe de la croisée, de ce seul lieu ; aucun module commun changé, sauf `moncey.py` que lui seul appelle).
- **Sol** (`peindre_sol`, passé y = 386 m du repère, fondu sur 10 m : la rue garde son sol) : enrobé ramené à un gris presque neutre (teinte 0,875 / 0,862 / 0,835 de sa clarté), 60 % de ses écarts gardés, traces de roues des trois files, 22 rapiéçages ; trottoirs et îlots gris chaud (0,875 / 0,855 / 0,81) ; bordure claire (+9 %) et fil d'eau (-14 %) ; pied du monument assombri sur 2,2 m ; ombres réchauffées (+7 % de rouge, -7 % de bleu, floues de 4 texels). `grain_route` [0,14 ; 0,06]. Feuille inchangée (384 × 1024, 0,46 m par texel) : bordures et ombres restent molles de près.
- **Marquage** (`voirie`) : tirets de 3 m tous les 7,5 m sur deux cercles (13,8 et 17,4 m), ligne discontinue et doubles chevrons le long des pistes `cyclables` du relevé, hors des passages.
- **Pans aveugles**, trois causes : (1) le pignon d'un immeuble haut au-dessus d'un front bas d'un niveau : `etages` monte neuf fronts bas à la hauteur de l'immeuble de derrière (limite : étages 6 à 8 m trop en avant) ; (2) un front sur un îlot de 7 m d'épaisseur au plus restait un mur nu : `epaisseur` portée à 7,2 m pour les fronts de plus de 6 m vus de l'anneau (`vu_de_la_place`, 36 points de vue, 150 m) ; (3) les murs nus de 21 m qui fermaient les voies au bord du cadre : trois immeubles de six niveaux et 8 m de profondeur le long des bords ouest, nord et est (`batis`), qui portent des façades.
- **Hauteurs** : `etages_max` 8, chaque immeuble à ses niveaux du relevé.
- **Monument** : 14 m au lieu de 12 (source non recoupée, voir le relevé), socle à huit pans, corniche saillante, groupe refait (calotte, rocher, Ville de Paris à l'enseigne, maréchal au bicorne, blessé, canon), patine par l'orientation des faces, `cap` 100. Quatre candélabres sur le terre-plein.
- **Coût** (`lieu.mjs`) : paquet 974 956 → 955 004 octets ; triangles au pire 21 123 → 22 589 ; appels 24 → 24 ; textures 15,3 Mio, inchangées.
- **Contrôle** : `client/test/t619-clichy.test.mjs` (hauteur du groupe et place de sa base). Le marquage n'a pas d'essai.

## T621 (27 déc. 2026) : façades, édifices et commerces (paquet v3)
- **Fronts bas** (`fronts_bas` [[x, y, haut, genre, [clefs]]], genres `veranda`, `blanc`, `creme`) : les neuf constructions d'un niveau sortent du plan avant la croisée (`relever_bas`), l'immeuble de derrière retrouve son front ; chacune est un mur, un bandeau, une corniche et un toit plat à sa hauteur, ses commerces sur son plus long côté libre (`Boutiques.poser`). `etages` de T619 est retiré.
- **Façades** (`habiller`) : `Maisons.front` et `rangee` sont enveloppés pour ce lieu seul. Deux maisons voisines n'ont ni le même genre (`h`, `l`, `r`) ni le même ton ; `immeubles` [[x, y, genre, ton]] impose ceux d'un immeuble (modernes `v`, cinéma, brasserie, banque du sud). `relief` reste à 1,5 et `perces` à 0 : le rez-de-chaussée n'est en volume que sur les fronts à commerces ou imposés.
- **Commerces** : table `ENSEIGNES` de `commun/clichy.py` (elle ajoute ses clefs `cy-…` à `BOUTIQUES` et à `RUE` à l'import, sans toucher aux modules communs) ; 13 autour de la place, plus 3 banques et pharmacie aux clefs communes, et 17 dans la rue au-dessus de 185 m (`BAS_DE_RUE`), 5,2 m chacun, dans l'ordre du relevé. Les 30 commerces du bas de la rue ont leur ligne mais ne sont pas posés : les maillages de boutiques ne sont pas coupés en blocs, ils comptent partout.
- **Pièces** : `p_guimard` (entourage du métro, cherche le trottoir libre le plus proche ; une grille basse ferme l'entrée, sans quoi `marche-mur-invisible` y trouvait un arrêt sans dessin), `cinema` [x0, y0, x1, y1] (entrée et nom).
- **Coût** (`lieu.mjs`) : paquet 955 004 → 1 322 340 octets ; triangles au pire 22 589 → 41 272 (**au-dessus des 38 000 visés pour ce sujet**) ; appels 24 → 28 ; textures 15,3 → 17,8 Mio. Essais faits pour descendre : étages percés (56 289), tables dehors de la brasserie et des deux cafés, commerces du bas de la rue.
- **Contrôle** : `client/test/t621-clichy.test.mjs` (rien au-dessus de la corniche des neuf fronts bas), non rejoué sur v2.

## Limites
- À la caméra du jeu, le groupe sort du cadre à moins de 20 m du monument : sa silhouette se juge de 22 à 30 m.
- Le pan nu au fond de la rue de Saint-Pétersbourg est toujours là (T621 : ce n'est pas un bout de rue ; cause non trouvée). Socles blancs de l'ouest sommaires (cubes) ; immeubles modernes lus en verre ; cinéma et entourages du métro non contrôlés à la caméra du jeu dans leur état final ; un entourage à 19 m de sa place ; ni feux, ni balises sur les îlots.
- Aucune suite de rendu ; rien vu sur iPhone ; teintes à l'œil sur captures logicielles.
