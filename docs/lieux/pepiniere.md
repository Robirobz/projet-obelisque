# Lieu `pepiniere` : historique

## T585 (27 déc. 2026) : relevé et brouillon

Relevé : `docs/details-pepiniere.md`. Fiche : `tools/lieux/pepiniere/` (constructeur `croisee`, `proto` 9, voitures admises, `parent` `augustin`, `horsJeu`).

**Contrôle** (`node test/lieu.mjs pepiniere`) : paquet 1 103 508 octets (53 %), 822 512 téléchargés (51 %), 35 192 triangles au pire (59 %), 22 appels, 16,3 Mio de textures. Une exception (`exceptions.mjs`) : voitures garées absentes des trois premiers cinquièmes, la Pépinière étant à couloirs de bus.

**Porte** : (-508,1 ; 920,3), dans l'aire actuelle d'`augustin`, pour ne pas toucher à sa fiche.

**Restent**
- T586 : commerces du tableau (devantures du hasard aujourd'hui), consoles d'éclairage, couloirs de bus peints, édicule à juger.
- T591 : côté nord de y 0 à 67, la façade du Cercle et de la caserne n'est pas dans ce paquet (ombre seule, `volumes` `voisin`) : doublure à tirer d'`augustin` (`voisin.py`, `style.repli`). Les commerces réels sous cette façade (lignes à y < 67 du tableau) sont à poser dans `augustin` ou dans la doublure : à décider. Gare au bout de la rue, ouvertures et liens vers `havre` et `haussmann`.

**Non vérifié** : aucune photo (hôtes refusés par le réseau), donc teintes, enseignes et hauteurs à l'estime ; longueurs de devanture ; France Loisirs sans doute fermé ; noms neufs non cherchés ; iPhone.

## T586 (27 déc. 2026) : dessin, paquet v2

Constructeur propre `tools/lieux/commun/pepiniere.py` (sous-classe de `croisee`), commerces dans `boutiques_pepiniere.py` (62 clefs `p-…`, 54 enseignes). Détail et sources : `docs/details-pepiniere.md`, « T586 ».

**Contrôle** (`node test/lieu.mjs pepiniere`, v2) : OK. Paquet 1 591 268 octets (76 %), 1 187 751 téléchargés (74 %), 52 585 triangles au pire (88 %), 25 appels, 21,5 Mio de textures (89 %). Brouillon v1 : 53 %, 51 %, 59 %, 22 appels, 16,3 Mio.

**Choix**
- Le front du Cercle est dans ce paquet, maillage `pepiniere-cercle` (un appel, ton des murs dos au soleil), sur l'atlas des monuments réduit aux rangées lues puis aux trois quarts (768 × 501 au lieu de 1024 × 928 : 24,3 Mio de textures sans cela).
- Les commerces du pied du Cercle sont des commerces de ce lieu, dans ses maillages `pepiniere-boutiques-*`, toujours dessinés.
- Le relief des volumes tient en un maillage (`pepiniere-volumes`) : deux appels de moins.

**Pour T591**
- `pepiniere-cercle` double le front que dessine `augustin` : à mettre dans `catalogue.repli`, pour qu'il s'efface quand `augustin` est montré.
- Le Cercle d'`augustin` garde son café peint (`c-cafe`) au nu du mur, devant nos vitrines en retrait : à ôter chez lui le long de la rue (y -24 à 79 du repère d'ici), et lui donner nos commerces en panneaux (`du-voisin-commerces`).
- Réserve : il reste 11 appels sous 90 % et plus de 150 Ko, mais **1 415 triangles seulement sous 90 %, pas 3 000**. À reprendre avant le raccord : triangles jamais vus (`caches.py`, comme `augustin`), ou le relief des 65 devantures (11 500 triangles).
- Gare au bout de la rue, ouvertures et liens vers `havre` et `haussmann` : inchangé depuis T585.

**Non vérifié** : tout ce qui dépend d'une photo (voir le relevé) ; noms neufs non cherchés sur le web ; nuit ; temps d'image ; iPhone. Aucun test de rendu lancé ; six vues regardées (`--vue`).

## T597 (27 déc. 2026) : repris d'après photos, paquet v3

Détail, sources et limites : `docs/details-pepiniere.md`, « T597 ».

**Contrôle** (`npm run check -- --lieu pepiniere`) : tsc, lieu (pepiniere v3 : OK) et zones (233 essais) verts ; `docs` échoue sur `mathurins-v2.txt` seulement (T598). Paquet 1 588 624 octets (76 %), 1 186 025 téléchargés (74 %), 49 310 triangles au pire (82 %), 25 appels, 21,4 Mio de textures (89 %). v2 : 1 591 268, 52 585, 25, 21,5.

**Réserve sous 90 %** : 4 690 triangles, 298 Ko, 11 appels. Payé par `caches.py` (2 042 triangles jamais vus, `tools/lieux/pepiniere/caches.txt`, à refaire si le bâti change) et l'atlas du Cercle à 70 % (717 × 468).

**Fait** : 75 commerces d'après photos (66 lignes vues), bordure du couloir de bus, deux enseignes de la rue de Rome éclaircies pour se lire à 8 m.

**Restent**
- Vue de la cour de Rome sans `havre` chargé (bulle, gare), front du Cercle en `repli`, café peint du Cercle d'`augustin` : T591, inchangé.
- Immeuble plat du côté sud (y 28 à 85) dessiné comme ses voisins ; drapeau du consulat, bannières verticales (hôtels, fleuriste) et enseignes en drapeau des banques non dessinés.
- Métro : candélabres, enseigne et sens de la descente non vus sur photo.
- Noms : INPI et recherche nom par nom, à la main.

**Non vérifié** : nuit, temps d'image, iPhone ; aucun test de rendu ni vitest entier lancé ; six vues regardées à 4 et 8 m.

## T605 (27 déc. 2026) : dernières retouches, paquet v4

Détail et limites : `docs/details-pepiniere.md`, « T605 ». Noms de T604, hachures à la place du mot BUS, enseigne du hall d'automobiles en noir et blanc, enseignes en drapeau des banques, quatre bannières verticales, drapeau uni du consulat, immeuble plat du côté sud.

**Contrôle** (`npm run check -- --lieu vignon pepiniere`) : tsc, docs, lieu (pepiniere v4 : OK) et zones (238 essais) verts. Paquet 1 586 408 octets (76 %), 1 184 658 téléchargés (74 %), 49 018 triangles au pire (82 %), 25 appels, 21,4 Mio de textures (89 %). v3 : 1 588 624, 1 186 025, 49 310, 25, 21,4.

**Réserve sous 90 %** : 4 982 triangles, 301 Ko (255 Ko téléchargés), 11 appels.

**Restent** : T591 inchangé (cour de Rome sans `havre`, front du Cercle en `repli`, café peint du Cercle d'`augustin`) ; métro non vu sur photo ; `caches.txt` non refait (le bâti change peu : l'immeuble plat perd ses balcons).

**Non vérifié** : nuit, temps d'image, iPhone ; aucun test de rendu ni vitest entier lancé ; aucun essai vitest propre à ces retouches.
