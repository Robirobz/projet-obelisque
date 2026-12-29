# `montmartre` : fin du bd des Italiens, carrefour Richelieu-Drouot, bd Montmartre (T801)

Relevé du 29 déc. 2026. Coordonnées en mètres du jeu. Brouillon hors jeu (`horsJeu`), paquet v3 depuis T873.

## Cadre et portes

| Chose | Valeur |
|---|---|
| Porte d'entrée | (783 ; 1126), normale (0,76 ; 0,65) : sur la chaussée, à 0,5 m à droite de son milieu |
| Porte de sortie | (1109 ; 1291), normale (0,977 ; 0,211) : sur la chaussée, à 1,75 m à droite de son milieu |
| Coude | (931 ; 1253) mesuré, et non (954 ; 1257) |
| Longueur | 195 m (cap 40,5°) puis 182 m (cap 12,2°) |

## Dimensions (OSM et bordures de la Ville de Paris)

| | bd des Italiens | bd Montmartre |
|---|---|---|
| Chaussée entre bordures | 17,3 m | 16,6 m |
| Entre façades | 35,3 m | 34,7 m |
| Trottoirs gauche / droit | 8,7 / 9,3 m | 8,6 / 9,1 m |
| Rangs d'arbres depuis l'axe de porte | -10,3 / +9,7 m | -11 / +8,4 m |

- Arbres : 113 au relevé de la Ville dans le cadre : platanes, micocouliers, ptérocaryers, de 5 à 18 m.
- Métro : bouches relevées à (843 ; 1195), (901 ; 1212), (912 ; 1262), (1131 ; 1309).
- Mobilier relevé : 2 bancs, 7 arrêts, 14 feux, 66 traversées ; kiosques : emprises de la Ville (en double), non comptés.
- Hauteurs d'égout : mesurées (IGN BD TOPO), tableau plus bas. Travées et combles : estimés.

## Photos vues (Panoramax, 2024 à 2025 pour la plupart ; regardées, aucune commitée)

- Pierre claire crème, haussmannien de 5 à 7 niveaux, toits de zinc gris foncé, balcons filants en fer noir.
- Platanes en alignement des deux côtés ; bandes cyclables peintes ; voitures en file et garées.
- Colonne à spectacles vert sombre à dôme ; kiosques et entourages de métro vert sombre.
- Musée de cire : porche en arc ocre et or, bandeau rouge, devanture rouge à affiches.
- Théâtre des Variétés : petit fronton, deux niveaux de colonnes, enseigne rouge.
- Passage Jouffroy : arche sous un hôtel clair, nom du passage au-dessus ; café à banne grise à sa gauche.
- Passage des Panoramas : arche au 11, nom lu (T866). Wikimedia Commons : accès refusé, rien vu.

## Droits

- Hôtel des ventes de la rue Drouot (1976-1980) : auteurs morts depuis moins de 70 ans, non dessiné.
- Affiches et publicités vues : à ne pas reproduire.
- Noms des commerces : `docs/lieux/commerces.md`.

## Reste

- Façades notables (`tools/lieux/montmartre/notables.json`) ; devantures propres (`docs/lieux/montmartre-commerces.md`).
- Raccord sur `capucines` ; voisins `peletier` et `fayette` non modifiés.

## Volumes, lumière et sol (T847, paquet v2)

Égouts mesurés, en mètres, dans l'ordre de la marche (y : mètres depuis la porte) :

| Front | Hauteurs |
|---|---|
| Italiens, gauche | 24,5 (y -3 à 47) ; 25,5 (70 à 113) ; angle Drouot 26,5 et 25 |
| Italiens, droite | 28 (y -10 à 8) ; 25 (22 à 53) ; 25,5 (66 à 102) ; 22 (109 à 180) |
| Montmartre, nord | 24 ; 21 ; 25,5 ; 20 ; 22 |
| Montmartre, sud | 19,5 ; 21,5 ; 23, puis 25 ; 29 ; 28 après la rue Vivienne |

- **Petites emprises** : terrasses vitrées et kiosques sans égout au relevé (18 à 53 m²) ne sont plus montés en immeuble (`sans_edicules` 60) ; vraies vérandas à faire.
- **Pignons** : deux pans coupés ajoutés aux angles arrondis Drouot et Haussmann, où les deux fronts s'arrêtaient à 2,3 m l'un de l'autre.
- **Rues latérales** : sept, remontées à pied sur 29 à 36 m depuis le nu des façades, 25 au moins par essai (`t847-montmartre.test.mjs`), fermées au fond par des façades lointaines et des barrières basses ; bornes au fond de la première à droite, car `_barrer` ne pose rien à moins de 4,5 m de la ligne de porte.
- **Murs (B1203)** : les immeubles n'ont pas de solide ; l'aire seule arrête le joueur. Elle suit l'angle exact de chaque mur, on passe d'une boîte à l'autre sans mur invisible, et aucun mur dessiné n'y entre.
- **Sol** : bordures et passages de la Ville ; trottoirs d'enrobé gris, arbres en pied de terre rond, mêmes teintes que `capucines`. Largeur des lignes, tirets, bandes cyclables et teintes : estimés à l'œil sur photos. Voitures garées du bd Montmartre ramenées hors des bandes cyclables.
- **Coût** (contrôle du lieu, avant puis après) : 1 295 820 puis 1 158 492 octets ; 41 259 puis 23 079 triangles au pire ; 21 puis 22 appels ; textures 16,7 puis 17,9 Mio ; aucun programme nouveau.
- **Reste à l'œil** : horizon pâle au bout du bd Montmartre et petit mur invisible sur la ligne de porte, tous deux à fermer au raccord.
- **Rue de Marivaux (T865)** : la première rue à droite. `capucines` y dressait deux façades nues de bord de cadre (19 m et 13 m, en travers de la chaussée) : ôtées de son paquet v4, `t715-murs` ne compte plus aucun point entre les deux lieux. Tracé et aire d'ici inchangés.

## Façades (T873, paquet v3)

- **Où** : `tools/lieux/commun/boutiques_montmartre.py`, constructeur du lieu, sur le modèle de `capucines` (T853). `MAISONS` : une ligne par maison des deux boulevards (découpe et étages lus sur photo : estimés ; corniches mesurées) ; `PATINE` : celles à la seconde pierre.
- **Relief** : croisées du premier et baies du rez-de-chaussée sobre à 0,36 m derrière le mur (`CREUX`) ; vitrines des commerces à environ 0,2 à 0,3 m, leurs portes à 0,6 m ; encadrements, corniches, balcons en saillie. Consoles sous balcons peintes seulement. Tableaux à l'ombre quand le soleil rase le mur.
- **Commerces** : 36 devantures sans nom, dont deux fermées et bouchées (5 It., 14 Mont.). Six places corrigées d'après les photos contre le tableau (Marivaux et son caviste, Zéphyr, Kilo Chop, Mezzencore, Ox).
- **Laissés sobres** : musée de cire, théâtre des Variétés, passages Jouffroy et des Panoramas ; siège blanc du 16-18 It. à pilastres.
- **Rue Vivienne** : les barrières basses longeaient les murs parce que l'aire s'arrêtait 1,2 à 1,8 m avant eux. Deux bandes d'aire la mènent au mur, elles ne se posent plus ; celle qui ferme la rue reste, avec une borne entre elle et le mur. Trois autres bandes devant des portes en creux du boulevard (`marche-mur-invisible` : 0 case).
- **Reste** : rez-de-chaussée répétés et plats dans les rues latérales (sobres, ils coûtaient environ 7 000 triangles) ; terrasses ôtées (`terrasses` 0) ; étages tirés de trois dessins ; ni premier rang de lucarnes ni garde-corps d'attique sur les boulevards (`lucarnes`, `maisons.py`) : `t847-montmartre` mesure l'égout au plus haut du front.
- **Essai** : `t873-facades-montmartre`.
- **Coût** (contrôle du lieu, v2 puis v3) : 1 158 492 puis 1 356 568 octets ; 863 353 puis 1 010 492 téléchargés ; 23 079 puis 35 090 triangles au pire ; 22 puis 23 appels ; textures 17,9 puis 19,1 Mio ; aucun programme nouveau.
