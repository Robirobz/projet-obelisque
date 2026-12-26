# Place de la Madeleine (lieu `madeleine`)

## T556, `royale` coupé en deux (26 déc.)

`royale` v22 était plein (il lui manquait 5 200 triangles et 4,5 Mio pour ses boutiques). La rue reste `royale` (v23) ; la place et l'église deviennent `madeleine` (v1), enfant de `royale`, parent de `tronchet`. L'histoire d'avant : `royale.md`.

**La porte est à y = 443, pas à 457.** À 457, il n'y a que 205 m jusqu'à la porte de Tronchet (y 662), sous les 210 m de la règle `catalogue`, et la barrière ferait toute la largeur de la place. À 443 :
- 219 m jusqu'à Tronchet, 273 m jusqu'à la porte de la place de la Concorde : à 14 m/s on passe les deux sans attendre ;
- l'ouverture ne fait que ±21,4 m, et la barrière basse (la même qu'ailleurs) passe entre deux platanes (438 et 444,5), avant les feux et la traversée ;
- à l'ouest c'est la limite de deux maisons ; à l'est la maison d'angle commence à 439 et va entière à la place (`MAISON_E`).

**Une seule construction, deux paquets** (`tools/map/zones_madeleine.py`, `partager`). `zones_royale.py` bâtit la rue et la place d'un tenant, lumière comprise ; `partager` répartit. Rien n'est redessiné : la vue lointaine de l'autre lieu est faite de **ses propres triangles**, ceux qu'on voit d'où l'on peut être (`VERS_PLACE`, `VERS_RUE`), avec les mêmes couleurs. Seul ajout : un prisme pour le tronc des arbres lointains.
- `loin-madeleine-*` dans `royale` (l'église sud, la place, ses arbres), que `madeleine` remplace ; `repli-royale-*` dans `madeleine` (la rue vue des marches).
- L'église garde tout triangle vu ne serait-ce que d'un pixel : avec le seuil commun de 14, on voyait le ciel au fond de ses galeries depuis la Concorde.
- **Le sol est la même feuille entière dans les deux paquets** (elle est lue par la position dans le monde) : rien ne change sous les pieds à la porte. Prix : 12 Mio et environ 405 ko dans chacun.
- Pour gagner des Mio : `facade-m` à 256 × 512 ; dans `madeleine`, les rangs de 24 à 40 m de l'atlas des façades sont serrés quatre fois (`serrer`) ; dans `royale`, l'atlas de l'église est à moitié (on n'en est jamais à moins de 55 m).
- L'église n'est plus coupée en deux blocs (B580) : deux appels de moins.
- `releve_de: "royale"` (fiche) : `madeleine` lit le relevé de la rue. `lieu.py madeleine --notables` aussi.
- **Bâtir les deux** à tout changement de `zones_royale*.py` ou `zones_madeleine.py`.

**Moteur** (`client/src/zones/zones.ts`, `montrer`) : deux lieux remplacent maintenant les mêmes pièces de la place. Elles ne reviennent que quand le dernier des deux part ; avant, libérer la rue depuis le nord de la place y ramenait le vieux lointain.

**Téléchargement** : 17,24 Mo pour tous les paquets, Champs-Élysées et boutiques de Tronchet compris ; la coupe en ajoute 0,79. Plus de plafond pour toute la carte, un par lieu (`louvre.md`, « Poids »).

**La place reste dessinée** : `sansPlace` 225 est au-delà de l'aire (219 m), donc `sansMurs` (`shared/zones.ts`) n'en fait pas une chaîne sans murs malgré LOIN_M (180) ; sinon la place serait partie avec la rue à y 623, en pleine vue.

**En ligne** : `proto` 1, comme `royale` ; `ZONES_PROTO` ne bouge pas pour ce lieu. Le relais en place connaît déjà ces positions (son aire de `royale` va jusqu'à y 662).

**Mesuré** (`lieu.mjs`) :

| | Octets | Triangles au pire | Appels | Textures |
|---|---|---|---|---|
| `royale` v23 | 1 306 756 (62 %) | 25 965 (43 %) | 27 | 19,8 Mio |
| `madeleine` v1 | 1 653 076 (79 %) | 44 435 (74 %) | 36 | 18,8 Mio |
| Reste, `royale` | 790 396 | 34 035 | 13 | 4,2 Mio |
| Reste, `madeleine` | 444 076 | 15 565 | 4 | 5,2 Mio |
| Reste, `royale`, boutiques posées | 582 ko | 29 330 | 10 | 1,7 Mio |
| Reste, `madeleine`, boutiques posées | 296 ko | 12 563 | 1 | 3,0 Mio |

- Le dernier appel libre de `madeleine` est **réservé au dôme de Saint-Augustin** au bout du boulevard Malesherbes, vu de (-65 ; 522) (B856 : 600 à 900 triangles, 0 à 1 appel). Le front à ouvrir est tout entier dans `madeleine` (`madeleine-murs*`) : le découpage n'y ajoute rien. Pour plus de place : fondre `mur-b` dans `mur`, comme le repli.
- Rien de perdu : 267 solides, 86 arbres, 147 meubles, comme v22. Voitures garées 47 et 65 ; 150 passants dans le lieu où l'on est ; 122 sièges, tous sur la place.
- Exceptions du contrôle (`exceptions.mjs`) : `camera-masse` 34,7 ‰ (les 576 poses qu'avait `royale` parmi les baraques, rapportées à une aire plus petite), `camera-coupe` 47 ‰ (même raison), `raccord` (il ne reste que 4 tronçons à comparer).
- `t550-portes` : la porte neuve dans les deux sens, tout droit et en venant des côtés de la place, à 8 et 14 m/s : aucun coup de frein, deux lieux au plus. À 140 images de paquet au lieu de 75, seul Tronchet pris de la rue Royale attend, à 14 m/s.

**Essais** : `client/test/t556-raccord.test.mjs` (triangles, silhouette de l'église par rayons depuis six points, sol, comptes, marges), `zones-moteur.test.mjs` (pièces de la place), `t550-portes`. Les essais d'avant (`t260`, `t271`, `t282`, `t284`, `t302`) lisent les deux paquets réunis (`blocs-zone.mjs`, `rueEtPlace`).

**Limites** : la vue lointaine n'a ni passants ni voitures garées de l'autre côté de la barrière tant que le lieu n'est pas ouvert ; depuis la rue, 1 ou 2 rayons sur 496 passent encore au bord de l'église. Temps d'image non mesuré, rien vu sur iPhone.
