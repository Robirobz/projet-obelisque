# Place Vendôme (lieu `vendome`)

Demande du propriétaire, 27 décembre 2026 : « Et mettre en place place Vendôme ». Lieu enfant de `rivoli`, par la rue de Castiglione ; cadre d'essai x 340 à 570, y 240 à 570 (repère du jeu), colonne vers (453 ; 464). Marche à suivre : compétence `ajouter-un-lieu`. Branche : celle de la session (pas de `lieu-vendome` : la session ne pousse sur aucune autre), une seule fusion à la fin.

| Tâche | Étape | État |
|---|---|---|
| T657 | Relevé, commerces, premier brouillon (`horsJeu`) | fait, à relire |
| T658 | Volumes, lumière, sol ; B929 : ordonnance vraie (nombre d'étages et corniche mesurée) | fait, à relire |
| T659 | Façades de Hardouin-Mansart, vitrines et enseignes inventées | fait, à relire |
| T660 | Colonne et bas-reliefs, autres notables | fait, à relire |
| T661 | Vie : passants, voitures garées, mobilier | à faire |
| T662 | Raccord à `rivoli`, ouverture | à faire |
| T663 | Relecture unique, puis corrections | à faire |

## T657 : brouillon (27 déc.)

Relevé : `docs/details-vendome.md`, commerces : `docs/details-vendome-commerces.md`, notables : `tools/lieux/vendome/notables.json`. `vendome-v1` : 809 360 octets (39 %), 602 399 téléchargés (38 %), 20 522 triangles au pire (34 %), 9 appels (23 %), 16,0 Mio de textures (67 %, feuille de sol réduite à 768 × 1152).

**Reste au raccord (T662)**
- Porte (422 ; 242) : plus au sud, à moins de 210 m et en vue de celle de `rohan`. Il faut que l'aire de `rivoli` monte la rue de Castiglione jusque-là (version de `rivoli` à monter). Essai avec une porte à y 194 : refusée.
- `lointain-ville` (blocs peints de la place) est dessiné dans la place Vendôme et la rue : à découper en une pièce remplaçable dans `client/src/lointain.ts`, comme `rivoli-loin` (B876).
- La rue de Castiglione est aussi fermée vers 100 m de Rivoli par un îlot du lointain (`rivoli-loin`, `louvre.md`, B876) : à mettre dans `catalogue.remplace` de `vendome`, et la colonne à montrer depuis `rivoli` (vue lointaine tirée du paquet enfant).
- D'où quatre lignes `vendome` dans `client/test/lieu/exceptions.mjs`, à retirer au raccord.

## T658 : volumes, lumière, sol (27 déc.)

Constructeur `vendome` (`tools/lieux/commun/vendome.py`, sous-classe de la croisée) ; `style.repere` [422, 242, 82,13] et `style.aire` à la main (huit boîtes, dont quatre tournées de 45° pour les pans coupés, à 0,3 m des murs) : la barrière `porte` est bâtie. Essai : `client/test/t658-vendome.test.mjs`.

- **Une seule ordonnance** sur les dix fronts de l'octogone (`style.ordonnance.fronts`, la place à droite du sens, genre `L` grand côté, `C` pan coupé, `D` demi petit côté ; bouts `o` angle de l'octogone, `r` entrée de rue) : arcades à refends de 2,7 m, vitrage au fond (0,4 m) avec la traverse de l'entresol, deux étages sous pilastres, entablement, corniche à 20,5 m, comble brisé, une lucarne par travée, frontons nus sur les avant-corps à colonnes engagées. 110 travées de 4,0 m ; comptes et niveaux : `docs/details-vendome.md`. Les fronts ordinaires du relevé qui donnent sur la place ou sur l'axe sont retirés du brouillon ; leurs immeubles gardent leur ombre.
- **Rues de l'axe** : fronts à arcades (`front_de_rue`) à l'égout de chaque rangée (18 à 22 m), 22,5 m de façade à façade. La galerie n'est pas ouverte : l'arcade est vitrée au nu du mur.
- **Sol** : pavés partout où le relevé met une chaussée, dalles ailleurs, bornes tous les 6 m ; emprise de la colonne (dalle de 14 × 14 m, 0,45 m, solide, rien dessus : T660) ; deux trémies du parking dans l'axe, fermées (4,6 × 17 m, 0,95 m, solides).
- **Pour T659** : tout front passe par `Ordre` (`suite`, `support`, `fronton`, `comble`) et `vitrage` ; les pièces de l'atlas sont celles de `facade_gare.py`.

| Mesure du paquet | v1 (T657) | v2 (T658) | Plafond de l'étape |
|---|---|---|---|
| Octets | 809 360 | 866 076 | 1 000 000 |
| Téléchargés | 602 399 | 643 637 | |
| Triangles au pire | 20 522 | 25 686 | 26 000 |
| Maillages (appels) | 9 | 10 | 12 |
| Textures | 16,0 Mio | 15,6 Mio | 18 |

**Limites**
- Les blocs peints `lointain-ville` de la place restent dessinés au milieu de la place Vendôme et au bout de la rue (T662, B876) : vues du centre masquées, d'où les exceptions `marche-corps` et `marche-genou`.
- Vitrage des arcades : un aplat sombre en v2 ; devantures peintes en T659.
- Niveaux intermédiaires estimés (voir le relevé) ; demi petits côtés non comptés sur photo.
- Trémies : position prise au bout des deux voies « Accès Parking » du relevé, forme à l'estime, jamais comparée à une photo. Bordures de trottoir du brouillon gardées (pas de sol à niveau).
- Trois cases d'arrêt sans dessin à l'angle nord-ouest (`exceptions.mjs`, B933). Aucun temps d'image mesuré, rien vu sur iPhone.

## T659 : façades, vitrines, enseignes (27 déc.)

`tools/lieux/commun/vendome_decor.py` (pièces peintes, liste des commerces) et `vendome.py`. Essai : `client/test/t659-vendome.test.mjs` (rouge sur `vendome-v2` : 3 essais sur 4). Aucune texture, aucun appel, aucun programme de plus.

- **Pierre blonde** : gain des trois matières des murs (`MIEL` 1 ; 0,95 ; 0,85 au soleil, `MIEL_OMBRE` 1 ; 0,93 ; 0,78 à l'ombre, sur le renvoi), relief en `CLAIR_V`, `PIERRE_V`, renvoi chaud du relief à l'ombre.
- **Atlas** : les pièces sont peintes dans la moitié basse de l'atlas des murs (0 à 24 m). Les bouts de façade isolés des rues voisines la lisaient : leur dessin est réduit de moitié dans un coin (`tasser`), leurs coordonnées suivent (deux fois moins de points de texture sur ces seuls pignons). À savoir pour le raccord à `rivoli` (T662) si un repli lit cet atlas.
- **Arcades** (`arcades`, `vitrage`) : refends fins (six assises de 0,42 m par rang, filant du trumeau à l'écoinçon), fond peint 1,25 fois plus fin que le mur, six modèles par métier (bustes, écrins, montres, mode, malles et flacons, voilages sombres) : menuiserie vernie, vitrine éclairée sur fond soutenu, impostes, châssis de l'entresol à petits bois dans le cintre ; traverse en relief, agrafe peinte sur sa clef. Renfoncement de 0,4 m, comme en v2.
- **Étages** : chapiteau corinthien peint sur un bloc évasé, cadre des croisées du premier, dalle de balcon et garde-corps de fer peint, œil-de-bœuf peint, tympan peint (rinceaux, gloire, cartouche nu : aucune armoirie ni figure).
- **Commerces** : chaque commerce de la liste prend l'arcade la plus proche de sa position au relevé (`attribuer`, à moins de 9 m d'un front) ; rang P : deux arcades, store et plaque sur chacune ; rang M : une arcade et sa plaque. Plaque de 2,4 × 0,29 m sur la traverse, lettres de la police incluse dans Pillow, capitales sans accent. 37 arcades de commerce, 26 noms, 40 plaques. Hôtel : sept arcades à store blanc, « Grand Hôtel Gramont » sur trois (`ordonnance.hotel`) ; Chancellerie : cinq arcades sans commerce, une plaque sans texte (`ordonnance.chancellerie`).

| Mesure du paquet | v2 (T658) | v3 (T659) | Plafond de l'étape |
|---|---|---|---|
| Octets | 866 076 | 836 396 | 1 450 000 |
| Téléchargés | 643 637 | 621 316 | 1 150 000 |
| Triangles au pire | 25 686 | 28 404 | 42 000 |
| Maillages (appels) | 10 | 10 | 20 |
| Textures | 15,6 Mio | 15,6 Mio | 21 |

**Limites**
- **Galerie de la rue de Castiglione non ouverte**, et pas de renfoncement profond : essayé à 1,5, 0,75 et 0,5 m, le marcheur s'arrête devant un vide (`marche-mur-invisible` : 142, 127, 22 cases) ; resté à 0,4 m. L'ouvrir demande l'aire, les piles en solides, la voûte et un mur de fond (B936).
- Enseignes : lisibilité à 8 m non vérifiée (captures de 600 points de large) ; une seule police, les genres (fines, grasses, espacées, penchées, minuscules) ne sont que des variantes. Devantures par métier, pas par commerce : un rang P se distingue par sa plaque, son store et ses deux arcades. Teintes à l'estime.
- Rue Saint-Honoré et rues voisines : fronts ordinaires du brouillon, douze commerces de la liste sans devanture (`details-vendome-commerces.md`).
- Stores blancs à l'ombre : gris bleuté. Arcades sans commerce : voilages sombres répétés. Ombres portées en dents de scie entre les arcades du pan coupé nord-est, déjà en v2 (B935).
- Chapiteaux, balcons, œils-de-bœuf et tympans : vus seulement de loin (vue large) ; aucune capture de près.
- Travées des demi petits côtés et niveaux : non recomptés sur une photo de face (B934 reste ouvert). Trois cases d'arrêt de l'angle nord-ouest : cause non cherchée (B933 reste ouvert).
- Aucun temps d'image mesuré, rien vu sur iPhone, aucune suite de rendu.

## T660 : colonne et entrées (27 déc.)

`tools/lieux/commun/colonne_vendome.py` et `vendome.py` (`_matieres`, `pieces_du_sol`, `p_chancellerie`, `p_entree_hotel`). Essai : `client/test/t660-vendome.test.mjs` (rouge sur `vendome-v3` : 6 essais sur 6). Aucun programme de plus ; une image et une matière dérivée de plus.

- **Proportions** recalées sur deux photos (`docs/details-vendome.md`) : dé de 5,9 m, corniche à 6,9 m, fût de 3,66 m à 3,24 m, 22 tours de 1,22 m, chapiteau à 34,54 m, plate-forme à 36,3 m, lanternon à dôme, statue jusqu'à 44,3 m.
- **Fût et dé** : un maillage cuit `vendome-colonne` sur `z-colonne` (matière des murs, gain 0,72, image `colonne` de 1024 × 768). Le fût est une bande en hélice : chaque tour lit l'une des quatre frises de l'image (soldats en marche, cavaliers, canons, enseignes, remparts, cordon torsadé au pied), peintes en bas-relief à partir de hauteurs dessinées. L'abscisse de l'image est l'angle autour du fût : le gain du côté à l'ombre y est cuit colonne par colonne (rapport des matières `z-mur-dos` et `z-mur`) ; les quatre faces du dé ont chacune leur panneau de trophées, la porte et la table d'inscription au sud.
- **Bronze** : copie `i-colonne` sur `vcMetal` (moulures, tore, aigles et guirlandes, chapiteau, garde-corps, lanternon, statue, grille basse au bord de la dalle), modèle `colonne-loin` au-delà de 45 m (marge de 2 m du moteur) : ni grille ni guirlandes, moitié moins de pans, statue réduite, même silhouette à 12 cm près (essai). La statue est la figure drapée `pericles` de `figures.py`, mise à 3,7 m.
- **Pourquoi le fût n'a pas de modèle de loin** : la place ne copie aucune forme sur la matière des murs (« matériau sans forme instanciée »), une copie à niveaux lierait un programme. Le fût reste un seul maillage de 24 pans par tour.
- **Ombre** : cinq polygones empilés (`ombre_poly` : dé, fût, plate-forme, lanternon, statue), vus sur capture depuis l'est. **Marches** de granit sous le dé. L'emprise pleine de 14 × 14 m de T658 est gardée telle quelle.
- **Chancellerie** (`pieces` de la fiche, `chancellerie`) : deux drapeaux tricolores sur les trumeaux de la porte, neuf potelets noirs à chaîne devant l'avant-corps (chaînes pleines, ouvertes devant la porte). **Hôtel** (`entree_hotel`) : marquise sombre à liseré clair sur deux hampes, tapis rouge, deux buis en bac.

| Mesure du paquet | v3 (T659) | v4 (T660) | Plafond de l'étape |
|---|---|---|---|
| Octets | 836 396 | 1 173 836 | 1 500 000 |
| Téléchargés | 621 316 | 874 810 | 1 200 000 |
| Triangles au pire | 28 404 | 33 720 | 44 000 |
| Maillages (appels) | 10 | 13 | 20 |
| Textures | 15,6 Mio | 19,6 Mio | 21 |

**Limites**
- **Frontons** : ni armes ni mascarons sculptés ; les tympans peints de T659 restent (B937). Plaque de la Chancellerie toujours sans texte, pas de porte cochère propre : les lignes « Hôtel de Bourvallais », « Ministère de la Justice » et « Hôtel de Gramont » de `notables.json` restent « à faire » ; seule la colonne passe à « fait ».
- Reliefs : des figures types répétées (quatre frises pour 22 tours, la même au-dessus d'elle-même tous les quatre tours), raides de près ; lus comme des soldats sur une capture à 21 m en double définition, jamais regardés à 8 m ni en levant la caméra (la caméra du jeu ne monte pas : de 12 m on voit le dé, pas le fût). Lumière des reliefs peinte, la même de tous les côtés.
- Aigles sommaires (cinq volumes lisses), statue sans laurier, globe ni épée ; son sens et le côté de la porte sont estimés. Marquise de l'hôtel mince, potelets peu visibles à 15 m.
- Depuis la rue de Castiglione (150 m) : la silhouette ferme la rue sur capture, blocs `lointain-ville` masqués à la main pour la prise (non commis) ; en jeu ils restent devant jusqu'à T662. La colonne n'est pas vue depuis `rivoli` (T662).
- La nuit, l'image garde son jour (B570). Textures à 19,6 Mio sur 21 : il reste 1,4 Mio pour T661.
- Aucun temps d'image mesuré, rien vu sur iPhone, aucune suite de rendu ; bascule à 45 m non regardée image par image (marge du moteur, `zones-moteur.test.mjs`).
