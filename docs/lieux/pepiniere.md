# Lieu `pepiniere` : historique

## T585 (27 déc. 2026) : relevé et brouillon

Relevé : `docs/details-pepiniere.md`. Fiche : `tools/lieux/pepiniere/` (constructeur `croisee`, `proto` 9, voitures admises, `parent` `augustin`, `horsJeu`).

**Contrôle** (`node test/lieu.mjs pepiniere`) : paquet 1 103 508 octets (53 %), 822 512 téléchargés (51 %), 35 192 triangles au pire (59 %), 22 appels, 16,3 Mio de textures. Une exception (`exceptions.mjs`) : voitures garées absentes des trois premiers cinquièmes, la Pépinière étant à couloirs de bus.

**Porte** : (-508,1 ; 920,3), dans l'aire actuelle d'`augustin`, pour ne pas toucher à sa fiche.

**Restent**
- T586 : commerces du tableau (devantures du hasard aujourd'hui), consoles d'éclairage, couloirs de bus peints, édicule à juger.
- T591 : côté nord de y 0 à 67, la façade du Cercle et de la caserne n'est pas dans ce paquet (ombre seule, `volumes` `voisin`) : doublure à tirer d'`augustin` (`voisin.py`, `style.repli`). Les commerces réels sous cette façade (lignes à y < 67 du tableau) sont à poser dans `augustin` ou dans la doublure : à décider. Gare au bout de la rue, ouvertures et liens vers `havre` et `haussmann`.

**Non vérifié** : aucune photo (hôtes refusés par le réseau), donc teintes, enseignes et hauteurs à l'estime ; longueurs de devanture ; France Loisirs sans doute fermé ; noms neufs non cherchés ; iPhone.
