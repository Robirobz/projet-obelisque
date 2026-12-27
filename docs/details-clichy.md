# Rue d'Amsterdam (rue de Liège → place de Clichy) et place de Clichy (T617)

Relevé du 27 décembre 2026. Repère du lieu : origine à la rue de Liège (-298, 1607 du jeu), y le long de la rue (cap 114,25°), x à droite.

## Sources
- OpenStreetMap (ODbL) : voies, emprises, commerces. Ville de Paris (ODbL), par `releves.py` : trottoirs, mobilier, arbres.
- Photos Panoramax de l'instance OSM France (CC BY-SA, regardées seulement) : a637d124, 40054d86, 599e867b (mars 2025), 36891b89, e591c8b3, 53c2f6ff (juillet 2026), ff19146b (juin 2026). Commons : 429, non réessayé ; Wikipédia refusé.

## Mesuré au plan
- Rue droite, environ 410 m jusqu'à la place, **12 m de mur à mur**, sens unique. Trottoirs : bordures de la Ville, largeurs non cotées une à une.
- Place : environ 110 × 70 m entre façades (x -44 à 68, y 399 à 470), ouverte à l'ouest (boulevard des Batignolles, terre-plein planté), au nord (avenue de Clichy), au nord-est (boulevard de Clichy), au sud-est (rue de Clichy).
- Terre-plein central : voir « Sol et voies ». Monument : emprise au sol 8,2 m (socle à huit pans).
- Métro : bouches à (-495, 2014) et (-432, 2028), édicule Guimard (-437, 2030). Non dessinés.

## Vu sur photo (teintes à l'œil, non mesurées)
Rue en pierre beige, balcons de fer noir, portes vert sombre et lie-de-vin, potelets noirs. Place : façades blanc crème à toits d'ardoise, immeuble moderne blanc à stores bruns à l'ouest du monument, réverbères à l'ancienne, colonne Morris et kiosque verts. Angle sud : banque à bandeau noir sur immeuble blanc à refends, boutique d'angle rose. Brasserie : longs stores rouges à médaillons blancs. **Cinéma non vu.**

## Monument au maréchal Moncey (Doublemard, 1870 ; domaine public)
Pièce `commun/moncey.py` (T619). **Hauteur : 14 m, soit 7,6 m de piédestal et 6,4 m de groupe**, d'après le chiffre des notices (piédestal de 8 m, groupe de 6 m), cité de mémoire : le réseau de la session refusait toute source en ligne, il n'est **pas recoupé**. La photo a637d124 ne tranche pas (10 à 15 m selon qu'on se cale sur l'autobus ou sur l'horizon) ; elle donne le rapport groupe/piédestal, 0,88, et les étages : emmarchement et socle à huit pans jusqu'à 1,6 m, tore, tambour nu de 2,3 à 4 m (diamètre 3,9 m), bas-relief **de pierre** de 4,1 à 5,85 m, frise à médaillons, corniche (4,9 m) à 7,4 m. Groupe de bronze à patine verte sur une calotte : la Ville de Paris drapée sur un rocher, enseigne à l'aigle levée, drapeau roulé sur la hampe (tête à 13 m) ; le maréchal devant elle, bicorne, sabre vers le sol (tête à 11,5 m) ; défenseur blessé à gauche en arrière ; tube et roue de canon à droite en arrière. Orientation : sur a637d124, prise du sud-est, on voit le groupe de dos ; le maréchal fait donc face au nord, vers l'avenue de Clichy (`cap` 100 dans le repère du lieu). Rien dans OSM ne la donne. Simplifiés : visages, plis, bas-relief, inscriptions.

## Sol et voies de la place (T619, relevé et photos 599e867b, a637d124, e591c8b3)
- Sept voies au relevé, pas cinq : rue d'Amsterdam (sud), rue de Saint-Pétersbourg (sud-ouest), boulevard des Batignolles (ouest, terre-plein planté), rue Biot (nord-ouest), avenue de Clichy (nord), boulevard de Clichy (nord-est, terre-plein planté), rue de Clichy (sud-est). La rue Caulaincourt naît plus à l'est, hors du cadre.
- Terre-plein central **rond**, rayon 10,2 m (et non un octogone de 34 m), centre (18,5 ; 430). Anneau à sens unique de 10,2 à 21 m, trois files (tirets à 13,8 et 17,4 m), piste cyclable au bord extérieur (ligne discontinue, doubles chevrons), îlots-refuges aux bordures de la Ville, passages du relevé.
- Enrobé gris moyen, rapiécé, poli sous les roues ; trottoirs et îlots gris clair à bordure de granit ; quatre candélabres de fonte sur le terre-plein (un seul vu sur photo, les trois autres à l'estime).

## Façades
Ordonnance haussmannienne de la bibliothèque, à la hauteur de chaque immeuble du relevé (5 à 8 niveaux, `etages_max` 8). Les fronts bas d'un niveau du relevé (véranda de la brasserie, socles des immeubles modernes du nord-ouest et de l'ouest, boutiques avancées du boulevard de Clichy) sont montés à la hauteur de l'immeuble de derrière : leurs étages sont donc dessinés 6 à 8 m trop en avant, jusqu'à la tâche des commerces. Teintes et devantures génériques : ni l'immeuble moderne, ni l'angle rose, ni la brasserie, ni l'édicule, ni le cinéma ne sont encore dessinés.

## Lieu et limites
- **Un seul paquet suffit** : 955 004 octets sur 2 097 152, au pire 22 589 triangles sur 60 000 et 24 appels sur 40 (`lieu.mjs`, T619).
- Hors du jeu (`horsJeu`). À la fusion avec `amsterdam` : `parent: "amsterdam"`, `fermeture: "barriere"`, `porte: -2` (porte (-298, 1607), direction (-0,4198, 0,9076), pas de `pietons`), retirer `horsJeu`, puis `lieu.py --catalogue` et les vues lointaines (`voisin`/`repli`).
- y jusqu'à 2 075 m : `BORNE_M` (T611). `proto` 11 : `ZONES_PROTO` non changé.
- Voies fermées au bord du cadre par des immeubles de six niveaux (`batis`), sans vue travaillée ; un pan nu reste au fond de la rue de Saint-Pétersbourg, vu du nord de la place.
