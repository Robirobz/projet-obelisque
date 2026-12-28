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
- **Contrôle** : règle `budget-pres` de `node test/lieu.mjs havre` ; essais `t736-devantures-hd.test.mjs`. Les budgets du lieu ne comptent pas les devantures proches : jusqu'à 6 maillages (9 appels avec leurs vitres) et 18 000 triangles de plus que ce qu'ils annoncent.
- **Vitre** : `APPELS` compte les maillages. Un verre tiré de `nappe-eau` (transparent, deux faces) est dessiné en deux fois : une devanture d'un mur et d'une vitre fait 3 appels, 9 pour trois.
- **Limite** : le nombre de devantures gardées en mémoire à moins de 45 m n'est pas borné (4 Mio au plus chacune). Sans effet avec trois ; à borner avant d'en mettre dans toute une rue.
