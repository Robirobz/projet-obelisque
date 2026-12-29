# Relevé : quai François-Mitterrand et passerelle des Arts (lieu `arts`, T822)

Repère du jeu (m) : origine l'obélisque, x vers l'est, y vers le nord. Parent `galerie`. Les cotes en plan viennent d'OpenStreetMap et des données de la Ville (bordures, murs), mesurées à 1 ou 2 m près ; hauteurs, teintes et mobilier lus sur photos sont des **estimations (supposé)**.

## Portes
- Ouest (vers `galerie`) : (1110,5 ; -145,7), normale (0,994 ; 0,11). Déplacée de 2,5 m à l'est de la porte provisoire (1108 ; -146), que l'aire de `galerie` dépasse.
- Est (vers `pontneuf`) : **(1500 ; -63,6)**, milieu de la chaussée, normale (0,967 ; 0,254), vers l'est. Pas encore posée dans la fiche : à déclarer par `pontneuf`.

## Profil du quai (du sud au nord)
| x | parapet de Seine y | bordure sud | bordure nord | façade ou grille | axe de la chaussée |
|---|---|---|---|---|---|
| 1150 | -156,7 | -144 à -146 | -129 | -121 | -137 |
| 1200 | -151 | -141 | -126 à -124 | -117 | -131 |
| 1265 | -144 | -132 | -116 | -108,5 | -123 |
| 1340 | -126 | -120 à -122 | -103 à -107 | -86 à -104 (grille) | -110 |
| 1420 | -101 | -93 à -95 | -78 | (fossé) | -84 |
| 1500 | -78 | -72 à -75 | -50 à -54 | -47 (mur) | -64 |

- Trottoir sud 10 à 12 m, chaussée environ 15,4 m, trottoir nord environ 8 m. OSM : voie primaire, 4 files, sens unique, pavés (`sett`).
- Palais (Grande Galerie, puis aile sud de la Cour Carrée) jusque vers x 1320 ; ensuite grille sombre à pointes dorées, fossé de gazon et jardin de l'Infante jusque vers x 1495.
- Une rangée de platanes (tous les 6 à 9 m) et les candélabres sur le trottoir sud, juste derrière la bordure.
- Parapet de pierre bas, environ 1 m (supposé). Boîtes vertes de bouquinistes vues vers x 1490 ; leur étendue exacte : supposée. Bancs de bois. Barrière grise de chantier ou de foule près du pont (juillet 2025).
- Teintes (photos, supposé) : pierre claire striée de bossages au palais, pavés gris en éventail, bordure de piste cyclable en pierre claire, trottoir clair.

## Passerelle des Arts
- Axe OSM : de (1416,8 ; -102,1) à (1436,0 ; -252,5), 151,6 m ; Wikipédia donne 155 m de long et 11 m de large.
- Tablier de bois (bilinga, refait en 2023), teinte vers `#b9a78e` (supposé). Sept arches d'acier sur piles de maçonnerie (reconstruction de 1984) ; portées et flèche non relevées.
- Garde-corps d'environ 1,1 m (supposé) : montants et main courante bronze sombre, croisillons en X par travées de 2,5 à 3 m, verre derrière.
- Lanternes noires à couronne le long des garde-corps (paires vues vers y -107, -99 et -282) ; bancs courts à assise de bois, par paires sur l'axe.
- Emmarchement de pierre à chaque bout : quelques marches côté Conti (38 marches descendent aussi au quai bas, vers y -255) ; au nord, escaliers vers le quai bas vers x 1360 à 1377 (27 et 29 marches).
- Eau : niveau du jeu, -6,5 m (`SEINE_EST`), supposé ; tablier supposé au niveau du quai.

## Ce que le brouillon pose, et ce qui reste à la main
- Posé : aire (quai et tablier, 9 à 10 m praticables sur le pont), potelets en tête de pont, sol, arbres, mobilier, immeubles du relevé. Voitures permises.
- **Pas dessinés** : eau, parapet et mur de quai, quai bas (à reprendre de `tools/lieux/commun/quais.py` : `parapet`, `quai_bas`, `eau`, `bouquiniste`, `candelabre` ; raccorder `facade_quais.niveau`), tablier, arches, piles, garde-corps, lanternes et bancs du pont (`facade_quais.passerelle` dessine l'autre passerelle, Senghor), façades du palais, grille et fossé, rive gauche (Institut, Monnaie), Pont Neuf et Vert-Galant au loin.
- Recouvrement : `galerie` dessine déjà, sans détail, quai et parapet de x 1137 à 1420, sol jusqu'à x 1700, façades du palais jusqu'à (1420 ; -92), Seine jusqu'à x 1640 ; son parapet est à 10 ou 20 m de celui-ci à l'est (y -121 à x 1420) : à couper (`remplace`) au raccordement. `louvre` dessine la copie lointaine `loin-galerie` et son aire descend à y -130 vers x 1050 à 1105.
- Aire du brouillon réduite là où un voisin dresse un mur (`t715-murs`) : elle commence 3 m derrière la porte ouest, et de x 1330 à 1420 elle suit au sud `galerie-mur` (façade simplifiée, droite de (1180 ; -119) à (1420 ; -92), qui barre le vrai quai). Passage restant d'une dizaine de mètres, **à élargir au raccord**, quand `galerie` coupera ce mur.
- `galerie` est à 59 675 triangles sur 60 000 : l'alléger avant de raccorder (T827).
- Aucun commerce dans l'aire (ceux du relevé sont sur la rive gauche ou dans le musée).

## Sources
- OpenStreetMap (© les contributeurs, ODbL) : pont `w176396893`, voie `454298362`, quai, escaliers ; données de la Ville de Paris (ODbL) : bordures, murs, arbres.
- Panoramax : `668bdb2f-0d08-419e-a159-de6938ce8fe0`, `d8a068f5-f676-4389-9265-7fa759c7f962`, `e15ac0cb-104f-4790-a7e0-82b9fa983bdf`, `c97b1e7e-f730-42cc-a10c-45749a3d8bb5` (2025) ; `fdb3ecd2-f5f0-4880-9414-2719b2bd562b`, `71d90214-bf16-4dd0-9245-f274118f2b10` (2025) ; `7f2b2243-44ca-467a-a64e-1047c2e20fd2` (2026).
- Ville de Paris, paris.fr, page 23624 (passerelle des Arts) et ses photos ; Wikipédia, « Passerelle des Arts ». Wikimedia Commons : refusé (trop de requêtes), non consulté.
