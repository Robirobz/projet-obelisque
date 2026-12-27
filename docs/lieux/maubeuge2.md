# Rue de Maubeuge, de s 304 à 678 (lieu `maubeuge2`)

Quatrième des six lieux (`maubeuge.md`), de la porte de `maubeuge1` (884,3 ; 1919,6) à celle de `maubeuge3` (1095,3 ; 2220,7). Relevé : `../details-maubeuge-sud.md`.

## T654, fiche et premier paquet (27 déc.)

**Hors jeu** (`horsJeu`) jusqu'au raccord avec `maubeuge1`, étape à part.

- Porte au bout réel de l'aire de `maubeuge1`, normale (0,476 ; 0,880) ; recouvrement de 3 m.
- `croisee`, repère au cap de la porte (61,6°) : deux boîtes, la seconde tournée de 11,6° à droite à partir de y 151 (axe mesuré sur les façades du relevé, 16 m).
- Hauteurs : `etages` immeuble par immeuble d'après la gouttière BD TOPO (`data.geopf.fr`, 27 déc., non commité), par crans de 3,1 m : écart de 1,6 m au plus visé, non comparé après construction. Deux immeubles impairs absents de la requête, pris au relevé.
- Chaussée : `style.profil` avec `axe` (rue en biais), couloir bus et vélo sans séparateur côté impair (tirets à 2,6 m), pictogrammes ; `grain_route` [0,08 ; 0,07]. Le profil ne couvre que la partie droite (y 8 à 161) : au-delà, les rives découpées par les baies ne tiennent pas 6 m d'un trait.
- Voitures garées à droite (côté pair), dans le sens du sud.
- `profil_rue.py` : ajout de `axe` et de la bordurette nulle ; paquet `fayette` rebâti, identique à l'octet.

**Mesuré** (`lieu.mjs maubeuge2 --neuf`, tout OK, aucun ATTENTION) : 1 041 588 octets (50 %), 777 878 téléchargés, 17 002 triangles au pire (28 %), 22 appels (55 %), 16,7 Mio de textures (70 %). Vues à la caméra du jeu : 27 à 62 appels, 44 000 à 96 000 triangles. Réservé à la vue lointaine de `maubeuge3` : 3 000 triangles, 11 appels (libres).

**Vu sur la planche** : rez-de-chaussée répétés (mêmes vitrines et arcades) ; un pignon beige nu vers le milieu ; vers la porte, le lointain manque (fragments flottants : `maubeuge1` n'est pas chargé ni raccordé) ; aucune ligne de couloir après le coude.

**Reste** : façades d'après photos et commerces, placette, square de Maubeuge, arbres comptés, marquages après le coude, bordures (6,1 m relevés entre elles contre 8 m avec la baie), raccord (`porte-maubeuge2` dans `maubeuge1`, vues lointaines, retrait de `horsJeu`).

**Pas vérifié** : hauteurs en jeu contre l'IGN, notables en jeu, carte, iPhone, temps d'image, suite de rendu.

## T654, étape 2 : volumes, lumière, sol (27 déc., paquet v2)

Toujours **hors jeu**. Champs : `fiche.md`, « Profil d'une rue à sens unique ». Base de comparaison : le paquet v1 rebâti tel quel dans cet arbre de travail (relevé retéléchargé) faisait 1 096 556 octets et 22 514 triangles au pire, et non les 1 041 588 et 17 002 notés plus haut : écart non expliqué, antérieur à cette étape.

- **Marquages après le coude (B953).** Le profil lisait la chaussée dans la colonne x = 0, qui entre dans les immeubles après y 161 : `suit_axe` la lit au droit de l'axe décalé. Rive gauche tenue de y 8 à 161 (-4,00 m), 172 à 204 (-3,74) et 206 à 361 (-3,84) ; 365 traits au lieu de 130. Le couloir de bus (3,0 m, tirets de 3 m) court jusqu'au bout, coupé aux passages (y 123, 174, 224, 311). La ligne de tirets au milieu de la file (`file` 1,8) est retirée : une file et un couloir, comme au relevé.
- **Baies (B953).** La Ville borde la chaussée à 2,4 m de l'axe côté pair sur la partie droite (6,0 m entre bordures) ; ses baies n'existent qu'après le coude, courtes. 11 baies de 1,7 m de fond (`profil.baies`, de 2,4 à 4,1 m de l'axe, 9,4 à 15,2 m de long) sont creusées entre les arbres du relevé (2,8 m de garde) et à 5,5 m des passages ; le trottoir pair garde 2,8 m. Une ligne de voitures par baie, dans le sens du sud : 13 voitures (27 en v1, dont le flanc était à 0,8 m de l'axe), 3 3 3 1 3 par cinquième. Un trait blanc par place, enrobé plus sombre et taché d'huile.
- **Hauteurs** contre la BD (109, 102, 104)(150, 143, 142) (gouttière, `data.geopf.fr`, non commité), façades à moins de 10,5 m de l'axe. En v1 : 32 fronts, écart moyen absolu 2,20 m, 14 au-delà de 1,6 m, pire +7,6 m (les rangées de la partie droite étaient coupées en maisons de 23 m toutes à 23,0 m ; `etages` n'y changeait rien). Avec `fronts_par_immeuble`, une ligne d'`etages` de plus (impair, y 144) et le point de l'immeuble de 8 niveaux du carrefour remis dans son emprise : 45 fronts, écart moyen 0,66 m, médiane +0,30, pire -1,0 et +1,5 m, aucun au-delà de 1,6 m. L'immeuble de 8 niveaux (29,8 m à l'IGN) est à 26,1 m, le plafond de `etages_max`.
- **Lumière.** Sans `fronts_par_immeuble`, seul l'immeuble que nomme une rangée portait son ombre au sol : la partie droite était au soleil par omission (B970). Soleil cuit à 30,5° ; un mur impair de 16,8 m ombre 17,8 m en travers (1,06 m par mètre de haut), plus que les 15,5 m de la rue : elle est maintenant à l'ombre sur toute sa largeur, comme l'était déjà la partie d'après le coude ; le carrefour reste au soleil. Mesuré sur la planche finale (rendu logiciel) : enrobé à l'ombre (70, 68, 67) partie droite, (68, 66, 67) après le coude ; trottoir à l'ombre (109, 102, 104) ; enrobé au soleil (103, 95, 92), mesuré en v1 sur la partie droite (la zone choisie au carrefour n'est pas au soleil) ; pierre au soleil (221, 202, 171), relevé (213, 201, 187) ; pierre à l'ombre (150, 143, 142), relevé (161, 148, 132). L'ombre du jeu est plus neutre que celle du relevé (bleu moins rouge : -8 contre -29 sur la pierre, -5 contre -24 sur le trottoir) : non corrigé, les photos sont sous ciel couvert à balance chaude. La partie droite lit plus grise et plus plate qu'en v1.
- **Toits, pignons.** Combles de zinc à lucarnes sur les rangées vues. Le grand pignon brun du carrefour Rochechouart (côté pair) a reçu ses pans de façade : `angles_arrondis`, la correction commune de B943, prise à la fusion (7 396 octets, 383 triangles). Une arête brune mince reste en haut de l'angle du square de Maubeuge (vue 1030,6 ; 2141,3 ; cap -40).
- **Square de Maubeuge** (y 252 à 268, pair) : déjà pavé par le relevé, fermé par des barrières de ville et un passage piéton ; rien de changé (B971). La placette plantée du relevé (s 200 à 250) est dans `maubeuge1`. Panoramax et opendata.paris.fr non consultés à cette étape.

**Mesuré** (`lieu.mjs`, tout OK, aucun ATTENTION), v1 rebâti puis v2 : 1 096 556 puis 1 110 172 octets (+13 616 ; 828 976 téléchargés) ; 22 514 puis 23 716 triangles au pire (+1 202) ; 22 appels ; 16,7 Mio de textures ; 15 matériaux dérivés, 0 écart. Huit vues à la caméra du jeu, les mêmes avant et après : 38 à 58 appels devenus 31 à 49, 56 000 à 91 000 triangles devenus 50 000 à 74 000 (moins de voitures garées). La réserve de `maubeuge3` (3 000 triangles, 11 appels) reste libre. Après la fusion des outils communs et avant `angles_arrondis`, le paquet rebâti était identique en taille (1 102 776 octets).

**Essai** : `t654-profil.test.mjs` (tirets du couloir après le coude, voitures dans les baies, traits des places, fronts à la hauteur d'`etages`).

**Pas vérifié** : l'essai neuf n'a pas été montré rouge sur le paquet v1 ; l'ombre au pied des façades paires (les murs sont cuits sans les 2,5 m de comble) ; les traits des places de près ; nuit ; temps d'image ; iPhone. Aucun paquet voisin rebâti : les champs neufs sont sans effet sans eux, non vérifié à l'octet.
