# `malesherbes` : boulevard Malesherbes, de la Madeleine à Saint-Augustin

Relevé, teintes et commerces : `docs/details-malesherbes.md`. Plan des quatre lieux : `rues-liaison.md`.

## T583 (27 déc.) : relevé et brouillon

- Fiche `tools/lieux/malesherbes/` : constructeur `croisee`, `genre` `rue` (le premier jet `--style boulevard` posait bosquets et pelouses qui n'existent pas), repère (-90 ; 535 ; 140,73°), 13 boîtes, barrières en ville. Parent `augustin`, porte à y 460,9 du lieu, `proto` 9, voitures admises, `horsJeu` jusqu'au raccord.
- Mesuré (`node test/lieu.mjs malesherbes --neuf`, sans `ATTENTION`) : 942 672 octets sur 2 097 152 (45 %), 703 469 téléchargés (44 %), 20 815 triangles au pire (35 %), 25 appels (63 %), textures 15,3 Mio (64 %). Vues de jeu en rendu logiciel : 30 à 45 appels, 42 000 à 58 000 triangles.
- Reste (T584) : commerces du relevé, rez-de-chaussée (le brouillon répète des arcades sombres au débouché), rampes de parking, hôtel Sédille, fonds de perspective (Saint-Augustin, la Madeleine), candélabres d'après photo. T591 : porte dans `augustin`, lien `madeleine`, vue lointaine (`repli`, `voisin`), retrait de `horsJeu`.
- Non vérifié : aucune photo (Commons, Wikipédia, Panoramax refusés), noms de jeu neufs (homonymes, INPI), iPhone, temps d'image, `--fast` et vitest entier.
