# Place Vendôme (lieu `vendome`)

Demande du propriétaire, 27 décembre 2026 : « Et mettre en place place Vendôme ». Lieu enfant de `rivoli`, par la rue de Castiglione ; cadre d'essai x 340 à 570, y 240 à 570 (repère du jeu), colonne vers (453 ; 464). Marche à suivre : compétence `ajouter-un-lieu`. Branche : celle de la session (pas de `lieu-vendome` : la session ne pousse sur aucune autre), une seule fusion à la fin.

| Tâche | Étape | État |
|---|---|---|
| T657 | Relevé, commerces, premier brouillon (`horsJeu`) | fait, à relire |
| T658 | Volumes, lumière, sol ; B929 : ordonnance vraie (nombre d'étages et corniche mesurée) | fait, à relire |
| T659 | Façades de Hardouin-Mansart, vitrines et enseignes inventées | à faire |
| T660 | Colonne et bas-reliefs, autres notables | à faire |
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
- Vitrage des arcades : un aplat sombre, presque noir violacé à l'ombre et brun au soleil ; les devantures sont de T659.
- Niveaux intermédiaires estimés (voir le relevé) ; demi petits côtés non comptés sur photo.
- Trémies : position prise au bout des deux voies « Accès Parking » du relevé, forme à l'estime, jamais comparée à une photo. Bordures de trottoir du brouillon gardées (pas de sol à niveau).
- Trois cases d'arrêt sans dessin à l'angle nord-ouest (`exceptions.mjs`, B933). Aucun temps d'image mesuré, rien vu sur iPhone.
