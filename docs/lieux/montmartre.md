# Lieu `montmartre` : histoire courte

Grands Boulevards, deuxième tronçon : fin du boulevard des Italiens, carrefour Richelieu-Drouot, boulevard Montmartre, 195 m puis 182 m. Chiffres et détails : `docs/details-montmartre.md` ; commerces : `montmartre-commerces.md`.

- T801 : lieu ouvert, hors jeu (brouillon).
- T847 : volumes, ombres, sol (v2). T865 : la rue de Marivaux, au coin du cadre, est fermée du côté de `capucines` par une façade provisoire.
- T866 : commerces recoupés. T873 : façades et devantures ordinaires sans nom (v3).
- Devantures au nom, une par une (`tools/lieux/commun/numeros/montmartre_*.py`), puis lieu assemblé (T923, v4).
- T925, T926, T927 : musée de cire, passages Jouffroy et des Panoramas, théâtre des Variétés, quatre édifices du bout ouest (v5).
- T935 à T938 : devantures des 15, 18 et 23 bd Montmartre, mur du 16 fermé (v6).
- T939 : arbres, troncs écartés des noms, mobilier et vie (v7).
- T941 : raccord avec `capucines`, géométrie et budgets (v8, `capucines` v11) ; lieu ouvert.
- T942 : traversées `capucines` ↔ `montmartre` et leurs essais (brief voisin).
- T943 : voisins relus, catalogue, carte du jeu, crédits et documents à jour.

## Dimensions et catalogue

- Chaussée de 16,6 à 17,3 m, trottoirs d'environ 9 m, 35 m de façade à façade ; coude en (931 ; 1253). Détail et sources : `docs/details-montmartre.md`.
- Rang 39, enfant de `capucines` ; porte (783 ; 1126), normale (0,76 ; 0,65), barrière, voitures admises ; `proto` 20, `aCote`, ni `prendA` ni `cedeA`. Bout est, en (1109 ; 1291) : fermé en attendant `poissonniere`. Sur la carte du joueur : « Bd des Italiens » et « Bd Montmartre ».

## Chiffres au raccord (contrôle du lieu, T941)

| | `montmartre` v8 | `capucines` v11 | Plafond |
|---|---|---|---|
| Triangles au pire point | 47 950 | 52 587 | 60 000 |
| Fichier, octets | 1 691 320 | 1 864 056 | 2 097 152 |
| Appels du lieu | 31 | 33 | 40 |
| Textures, Mio | 22,1 | 22,4 | 24 |

Les deux lieux ensemble, au pire : 119 appels et 260 770 triangles (plafonds 150 et 350 000). `camera-coupe` : 27,4 pour mille (`capucines` 39,1, sur 40).

## Limites connues

- `t423-rues` est rouge depuis T941 (vert juste avant) : dos au bord est de la rue de côté de `capucines`, de (780 ; 1062,6) à (771 ; 1086,6), le bas de l'image ne trouve aucun sol en 88 points sur 1 167 poses, là où `voisin.sol_sans` ôte le sol du parent (B1479). Fiche à corriger, paquet à rebâtir.
- Rue de Marivaux, vers (813 ; 1092), caméra vers l'ouest : les murs proches disparaissent aux deux bords de l'image ; déjà là avant T941, cause non trouvée (B1475). Un pan de la rue Favart manque de même vu de (856 ; 1094).
- Porte de `capucines` : ni arbre ni voiture garée à moins de 20 m (quatre arbres du relevé non plantés).
- Rues latérales : rez-de-chaussée répétés, pas de lucarnes sur les boulevards ; 16-18 Italiens en maison ordinaire (B1262). Opéra-Comique : deux flancs seulement (B1420).
- Hôtel des ventes de la rue Drouot non dessiné (droits). Le 14 est bouché exprès, le 16 non lu sur photo.
- Marges minces : textures 22,1 Mio sur 24, appels 31 sur 40.
- Temps d'image non mesuré ; jamais vu sur iPhone. En ligne, fermé tant que le serveur est sous le niveau 20.

## À confirmer

- Angle arrondi du 15 Italiens vers la rue de Gramont, dessiné à plat (B1356).
- Deux caractères chinois du bandeau du 23 bd Montmartre, tracés à la main (B1428).
- Parties hautes de l'Opéra-Comique, devinées (B1420) ; travées et combles des immeubles, estimés.
- Noms lus sur photo et non recoupés : `montmartre-commerces.md`.
