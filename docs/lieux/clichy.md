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

## Limites
- À la caméra du jeu, le groupe sort du cadre à moins de 20 m du monument : sa silhouette se juge de 22 à 30 m.
- Un pan nu bas reste visible au fond de la rue de Saint-Pétersbourg depuis le nord de la place (cause non trouvée).
- Façades encore toutes du même dessin ; immeubles modernes, véranda, édicule, cinéma non dessinés ; ni feux, ni balises sur les îlots.
- Aucune suite de rendu ; rien vu sur iPhone ; teintes à l'œil sur captures logicielles.
