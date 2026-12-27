# Tour de l'Opéra Garnier (lieu `garnier`, hors jeu)

Relevé, cotes, photos et commerces : `docs/details-garnier.md`. Enfant d'`opera`, porte en haut de la rue Scribe.

## T620, premier paquet (27 déc., v1)

- **Palais** (`tools/lieux/commun/garnier.py`, volume de genre `garnier`) : les murs suivent l'emprise du relevé (26 m), chaque `building:part` d'OpenStreetMap donne un volume à sa hauteur (corps 31 m et comble, tambour, calotte de cuivre, lanterne dorée, deux rotondes à dôme). La façade du sud a ses masses : deux avant-corps, sept arcades, loggia sombre à seize colonnes, attique, deux groupes dorés. L'arrière (administration, cour, cage de scène) est celui d'`opera.py`, plus le pignon de la scène côté salle. Couleurs de sommet, aucune texture de plus que celle de l'arrière.
- **Bord de l'aire** (`style.ceinture`) : balustrade de pierre à dés et candélabres au lieu des 1 090 potelets du brouillon ; barrière de ville sur la chaussée.
- **Aire tenue à la main** : deux boîtes qui ne font que se toucher ne se franchissent pas. C'était la cause des 372 cases de mur invisible du brouillon (trois boîtes retirées, une encoche fermée), pas le palais. Au nord la bande passe devant la grille de la cour (place Diaghilev).
- **Hors jeu** (`horsJeu`) : `opera` s'arrête 23,5 m avant la porte. Le bras d'aire, la barrière et les vues lointaines sont le raccord (T625) ; d'ici là `exceptions.mjs` accepte « porte hors de l'aire de opera ».

**Mesuré** (`node test/lieu.mjs garnier`) : 1 316 556 octets sur 2 097 152 (63 %), 982 440 téléchargés (61 %), 39 005 triangles au pire (65 %), 18 appels (45 %), 17,6 Mio de textures (73 %) ; 0 case de mur invisible ; trois exceptions (`catalogue`, `marche-corps` 11, `marche-genou` 10). Brouillon reçu : 372 cases, 30 836 triangles, 16,3 Mio.

**Vues à la caméra du jeu** (six, lieu ouvert seul) : 30 à 36 appels et 66 000 à 71 000 triangles autour du palais ; 83 appels et 211 000 triangles place Diaghilev, la place de la Concorde dans le champ.

**Limites** : aucun détail sculpté, ni statues, ni « La Danse », ni lampadaires à figures (T623) ; cours de côté, double rampe du pavillon de l'Empereur, perron : ni dessinés ni ouverts ; une balustrade passe devant la grille de la cour ; le mur du fond de la cour paraît moucheté de près (vu sur une capture, cause non cherchée) ; les immeubles et commerces du tour sont ceux du brouillon (T624) ; une pièce de 0,7 m² dessinée sans solide sur le trottoir ouest de la rue Scribe, en (296,4 ; 1041,1), près d'un feu (exception, cause non trouvée) ; la photo `dl.polyhaven.org` des murs est refusée par le réseau de la session : le paquet est bâti sans elle, à rebâtir là où elle est en cache avant l'ouverture. Pas de temps d'image, pas d'iPhone, aucune suite de rendu.
