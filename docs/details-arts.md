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

## État après l'étape 1 (29 déc. 2026) : volumes, lumière, sol
- **Dessinés** (`style.fleuve` de la fiche, `commun/fleuve.py`) : Seine, parapets et murs de quai des deux rives, quais bas, escaliers du nord, passerelle (tablier de lames, sept arches, piles, garde-corps, lanternes, bancs), volumes du palais, de l'Institut et sa coupole, de la rive gauche, grille et fossé, Pont Neuf et maisons au loin. Le parapet et le garde-corps sont des solides : on ne va pas sur l'eau (`test/t822.test.mjs`).
- **Supposé** : toutes les hauteurs et teintes ; l'eau et les rives prolongées à l'ouest jusqu'à x 900 (à couper au raccord avec `galerie`) ; les masses lointaines ; la hauteur de la coupole (43 m) ; les lames posées en long ; les sept travées égales. Le tablier est au niveau du quai, alors que le vrai pont monte par quelques marches ; la rampe de x 1229 à 1274 est simplifiée ; les escaliers du quai bas sont fermés.
- **À rouvrir au raccord** : de x 1330 à 1420 l'aire suit `galerie-mur` (droite de (1180 ; -119) à (1420 ; -92)), alors que le vrai quai est dessiné derrière ; élargir quand `galerie` coupera ce mur. Couper aussi (`remplace`) le quai de `galerie` de x 1137 à 1420, son sol et sa Seine jusqu'à x 1700 : son parapet est à 10 ou 20 m de celui-ci. `louvre` descend à y -130 vers x 1050 à 1105.
- **Appels** : 21 pour le paquet, 5 matières. Par vue, personnages et ville compris (avant, après) : quai est (1200 ; -143 ; 6°) 55, 53 ; quai ouest (1320 ; -120 ; 190°) 66, 67 ; pont (1427 ; -178 ; 97°) 43, 36 ; Institut (1428 ; -190 ; 277°) 32, 26 ; parapet à 4 m 32, 29 ; à 8 m 53, 52. `galerie` n'a que 6 appels libres : il faudra fondre ou masquer des blocs au raccord.
- **Faible à l'image** : l'eau, vert olive (matière commune T503), se lit comme un pré vue à plat depuis 4 à 8 m du parapet ; baies en rectangles sombres et plats ; une rangée de potelets devant le palais ; pas d'arbres sur les quais bas.
- Reste : façades, édifices notables, arbres, raccord. Aucun commerce dans l'aire.

## Sources
- OpenStreetMap (© les contributeurs, ODbL) : pont `w176396893`, voie `454298362`, quai, escaliers ; données de la Ville de Paris (ODbL) : bordures, murs, arbres.
- Panoramax : `668bdb2f-0d08-419e-a159-de6938ce8fe0`, `d8a068f5-f676-4389-9265-7fa759c7f962`, `e15ac0cb-104f-4790-a7e0-82b9fa983bdf`, `c97b1e7e-f730-42cc-a10c-45749a3d8bb5` (2025) ; `fdb3ecd2-f5f0-4880-9414-2719b2bd562b`, `71d90214-bf16-4dd0-9245-f274118f2b10` (2025) ; `7f2b2243-44ca-467a-a64e-1047c2e20fd2` (2026).
- Ville de Paris, paris.fr, page 23624 (passerelle des Arts) et ses photos ; Wikipédia, « Passerelle des Arts ». Wikimedia Commons : refusé (trop de requêtes), non consulté.
