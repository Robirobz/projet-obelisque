# Devantures en haute définition (essai, T736 et T737)

Demande du propriétaire, 28 déc. : « autoriser chaque devanture de magasin / rez-de-chaussée à se charger en haute définition indépendamment si le joueur s'en approche », pour contourner le plafond par quartier (19 lieux sur 35 à 95 % ou plus d'au moins un plafond). Essai accepté le 28 déc. sur trois boutiques, avec photos avant et après.

## Décisions de l'essai
- **Où** : lieu `havre`, trottoir s, trois devantures qui se suivent : Théma (`helmia`, 18,2 à 30,9), Edenne (`marceau`, 31,2 à 40), Paulo (`paulino`, 42 à 50,4).
- **Quand** : téléchargée et bâtie à 30 m, à moins de 15 km/h (4,2 m/s) ; montrée à 12 m ; retirée au-delà de 15 m. La vitesse décide seulement de lancer le chargement, jamais de retirer une devanture montrée. Mémoire rendue au-delà de 45 m ou quand le lieu se ferme.
- **Remplacer, pas ajouter** : la part de la devanture simple qu'elle couvre quitte le dessin (`coupes` d'`annexes.ts`). Même contour, mêmes teintes, même lumière : l'échange ne doit pas se voir.
- **Bornes** : trois montrées au plus ; par devanture 6 000 triangles, 2 appels, 4 Mio de textures, 400 000 octets ; aucun programme de rendu nouveau.
- **Sans elle** (absente, réseau lent, échec) : la devanture simple reste, rien ne bloque.

## Contrat entre le moteur (T736) et les paquets (T737)
- Paquet : `client/public/zones/havre-pres-<cle>-v<n>.txt`, même format qu'une annexe (T600) : ni modèle ni copie.
- Fiche du lieu : `paquet.pres` ; catalogue généré : `pres: [{ cle, version, x, y, nx, ny, demi, octetsMax? }]` (milieu du bas de la devanture et normale vers la rue, repère du jeu en mètres ; `demi` : demi-longueur). Distance mesurée au segment, pas au milieu.
- Paquet du lieu : bouts retirés sous la clé `pres/<cle>` dans `coupes`.

Précisions du contrat, posées par le moteur :
- `cle` : lettres minuscules et chiffres seulement. Le champ `nom` écrit dans le paquet est `havre-pres-<cle>`, sa `version` celle de la fiche.
- `octetsMax` peut abaisser le plafond d'une devanture, jamais le relever. D'autres champs (la recette du constructeur) peuvent suivre dans `paquet.pres` : ils ne vont pas au catalogue.
- Un matériau ou une texture que le paquet nomme sans le porter est cherché dans le paquet du lieu, puis (matériau) sur la place : une feuille du lieu se réutilise sans être recopiée.
- `coupes` peut porter `pres/<cle>` sur plusieurs maillages du lieu, à côté des clés d'annexes. Sans aucun, la devanture n'est jamais demandée (les deux se dessineraient l'une sur l'autre).

## Moteur (T736)
- **Fichiers** : `shared/zones.ts` (`PresCat`, `PRES` : toutes les distances et bornes, `coupePres`, `paquetPres`), `client/src/zones/pres.ts` (la règle, sans rendu), `client/src/zones/zones.ts` (téléchargement, chantier, échange, mémoire), `tools/lieux/commun/fiches.py` (catalogue, empreintes), `deploy/publication.mjs` (fichiers publiés).
- **Règle**, à chaque image, pour toutes les devantures des lieux montrés : une seule en route à la fois, la plus proche d'abord. À plus de trois, une nouvelle ne prend la place d'une montrée qu'en étant plus proche de plus de 3 m : deux devantures à égale distance ne battent pas.
- **Chargement** : comme une annexe (cache, basse priorité, taille contrôlée avant de décoder, deux essais), abandonné après 20 s de jeu (`PRES.ATTENTE`) pour que la suivante ait son tour. Un paquet hors des bornes est refusé. Après un échec, pas de nouvel essai avant de s'être éloigné de 45 m.
- **Chantier** : dans la tranche de 4 ms des lieux, seulement quand aucun lieu ne se bâtit ; une texture par image, puis deux images à taille nulle. Les maillages suivent ensuite ceux du lieu (cadrage, caméra).
- **Échange** : les maillages proches et les triangles de la devanture simple changent dans le même appel, donc dans la même image.
- **Mémoire** : géométries, matériaux et textures rendus au-delà de 45 m et quand le lieu se ferme ou n'est plus montré ; les matériaux quittent aussi la règle des objets devant la caméra (`desinscrire`, `decor/devant.ts`).
- **Photos avant et après** : `__game.presZones(false)` retire les devantures proches à la même pose sans rien rendre, `presZones(true)` les remet. État de chacune : `__game.zones().zones[k].pres` (`etat` : `repos`, `charge`, `chantier`, `prete`, `echec` ; `montree`, `d` en mètres, `raison` d'un échec).
- **Contrôle** : règle `budget-pres` de `node test/lieu.mjs havre` ; essais `t736-devantures-hd.test.mjs`. Les budgets du lieu ne comptent pas les devantures proches : jusqu'à 6 maillages (6 appels : vitre d'une face, voir plus bas) et 18 000 triangles de plus que ce qu'ils annoncent.
- **Vitre** : `APPELS` compte les maillages. Un verre tiré de `nappe-eau` (transparent, deux faces) est dessiné en deux fois : une devanture d'un mur et d'une vitre fait alors 3 appels. T737 : `recto: 1` sur le matériau du paquet (`paquet.ts`, `zones.ts`) ne dessine que la face de la rue, sans programme nouveau : 2 appels, 6 pour trois.
- **Limite** : le nombre de devantures gardées en mémoire à moins de 45 m n'est pas borné (4 Mio au plus chacune). Sans effet avec trois ; à borner avant d'en mettre dans toute une rue.

## Devantures (T737)
**Ce qu'on voit de plus** : 128 texels par mètre contre 45, lettres d'enseigne en volume, bandeau, cadres, poignées, plinthe et seuil en relief, boutique de 3 m de fond derrière la vitre (rayonnages, comptoir, pains, paires de chaussures, bazar en volume, mur du fond peint, suspensions), reflet léger sur la vitre, affiches et horaires inventés, usure du bas, ombre de contact cuite. La devanture simple montre derrière ses glaces le mur gris de `havre-volumes2`, posé devant sa toile peinte.

**Fichiers** : `tools/lieux/commun/devanture_pres.py` (atelier : atlas, relief, lettres, lumière cuite), `tools/lieux/commun/etalages_pres.py` (marchandises), `tools/lieux/havre/pres.py` (les trois recettes, `RECETTES`), `tools/lieux/commun/pres_paquets.py` (paquets et coupe du lieu). Essais : `t737-devantures-havre.test.mjs`.

**Refaire** : `python3 tools/lieux/lieu.py havre --pres` (paquets proches, puis coupe du paquet du lieu ; même fichier à chaque fois). `--annexes` et la construction entière refont la coupe à leur suite.

**Une autre boutique** : une recette dans `tools/lieux/<nom>/pres.py` ; une ligne de `paquet.pres` (`cle`, `version`, `x`, `y`, `nx`, `ny`, `demi`, `haut` : plafond de la pièce) ; les maillages qui cèdent dans `paquet.pres_coupe` : `entiers` (triangle par triangle), `tailles` (murs coupés aux côtés et au plafond), `fonds` (toile cachée derrière ces murs, sur toute sa hauteur). Le lieu change de version.

| | Triangles | Octets | Textures | Appels |
|---|---|---|---|---|
| Théma | 5 842 | 223 948 | 3,88 Mio | 2 |
| Edenne | 4 346 | 166 012 | 3,88 Mio | 2 |
| Paulo | 5 968 | 197 624 | 3,88 Mio | 2 |

`havre` v22 : 2 017 708 octets (v21 : 2 015 724). **Éteintes, 80 triangles de plus qu'avant** (59 867 au pire endroit, 59 787 en v21) : les murs et la toile qui passent d'une boutique à l'autre sont partagés au bord de chaque pièce. L'image éteinte est celle de `origin/main` aux cinq poses : seuls passants, voitures, ombres et personnage diffèrent, comme entre deux photos de `main`.

**Fluidité, à trancher avant d'étendre.** Rendu logiciel, 844 × 390 à x1, éteint puis allumé en alternance dans la même page, 12 ou 13 paires, médiane des rapports :

| Vue | Éteint | Allumé | Rapport |
|---|---|---|---|
| Paulo plein cadre (caméra libre) | 133 ms | 235 ms | **×1,77** (quartiles 1,73 à 1,80) |
| Trois boutiques à 10 m | 200 ms | 219 ms | **×1,11** (1,09 à 1,12) |

- Bien au-delà des 5 % de la règle 3b. Cause lue dans les matériaux, pas isolée par une mesure : derrière la glace, un mur gris sans texture (`vcFlat`) laisse la place à la matière des façades (`t38-vitres`), sur plusieurs couches de marchandises.
- Avant le tri des triangles de la rue vers le fond : ×2,08 et ×1,14 (une passe). Une seule passe aussi après le tri : l'écart entre les deux n'est pas confirmé.
- Le rendu logiciel peint tout au processeur ; la part d'un iPhone n'est pas connue, **rien n'y a été mesuré**.
- Piste si l'iPhone le sent : une matière sans éclairage pour l'intérieur, dont la lumière est déjà cuite (un programme et un appel de plus par devanture).

**Limites** : à 12 m, contour, bandeau et enseigne ne bougent pas, mais **l'intérieur de la vitrine change d'un coup** (Edenne : rideau sombre, puis rayonnages éclairés) ; pas de store (ces trois devantures n'en ont pas), pas de version de nuit propre, intérieur sans vendeur ni client. Première arrivée devant les trois : 8 à 9 s avant que tout soit montré, en rendu logiciel.

## Reste à faire (28 déc.)

Rien n'est fusionné ni publié : le propriétaire a reçu les photos, il décide de la suite. Pas de relecture à froid, rien vu sur iPhone.

| ID | Quoi | Quand |
|---|---|---|
| B1073 | Matière sans éclairage pour l'intérieur (lumière déjà cuite), puis refaire la mesure des deux vues | avant de fusionner ou d'étendre |
| B1070 | Borner le nombre de devantures gardées en mémoire à moins de 45 m (jusqu'à 4 Mio chacune) | avant d'équiper une rue entière |
| B1072 | Les murs de `havre-volumes2` passent devant la toile peinte des trois devantures simples : fond gris derrière la marchandise. Autres boutiques de la rue non regardées | gain visible même sans HD |

Défauts vus sur les photos : marchandises lisses, un peu jouet ; ardoise « PAINS » en double chez Paulo, une suspension cache son titre ; lettres en relief d'Edenne dédoublées vues de biais ; drapeau de Théma, sac en simple et panier en HD ; voisins restés simples plus pauvres à côté.
