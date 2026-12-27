# Début de la rue de Maubeuge (lieu `maubeuge1`)

Troisième des six lieux (`maubeuge.md`) : fin de la rue Le Peletier, carrefour de Châteaudun, puis la rue de Maubeuge jusqu'à la porte de `maubeuge2` (882,7 ; 1917). Relevé : `../details-maubeuge-sud.md`.

## T653, fiche et premier paquet (27 déc.)

**Hors jeu** (`horsJeu`) jusqu'au raccord avec `peletier`, étape à part.

- Porte à la fin réelle de l'aire de `peletier` : (741,34 ; 1598,44), normale (-0,172 ; 0,985) ; `maubeuge.md` corrigé (la porte prévue était 1,4 m à côté).
- `croisee`, repère tourné sur Maubeuge (cap 61,6°) : feuille de sol droite ; trois boîtes, celle du Peletier à 38,3°, la rue resserrée après s 215 (les façades avancent à droite).
- Ouvert aux voitures, `proto` 9, `sansPlace` 0, rue plate, 25 voitures garées à droite (est) sur quatre lignes hors carrefours, dans le sens du sud.
- Hauteurs : niveaux du relevé ; les gouttières IGN ne sont pas reportées une à une.
- Chaussée : `grain_route` [0,1 ; 0,09], pas de grandes taches sur les vues regardées.
- Notre-Dame-de-Lorette : `eglise_loin` avec `chevet`. **Non reconnue** sur les vues prises (les immeubles la cachent) ; 3 000 triangles gardés pour son détail.
- Deux rangs de potelets ferment les coins du carrefour. Mosaïque : non reproduite.

**Mesuré** (`lieu.mjs maubeuge1 --neuf`, tout OK, aucun ATTENTION) : 1 199 404 octets (57 %), 895 552 téléchargés, 32 282 triangles au pire (54 %), 23 appels (58 %), 16,5 Mio de textures (69 %). Vues : 25 à 90 appels, 50 000 à 154 000 triangles. Réservé à la vue lointaine de `maubeuge2` : 3 000 triangles, 11 appels (libres).

**Reste** : façades d'après photos et commerces, immeuble inscrit (`notables.json`), arbres comptés, couloir bus et marquages, placette, raccord (`porte-maubeuge1` dans `peletier`, vues lointaines, retrait de `horsJeu`).

**Pas vérifié** : église vue en jeu, hauteurs contre l'IGN, carte, iPhone, temps d'image, suite de rendu.

## T653, étape 2 : volumes, lumière, sol (27 déc., paquet v2)

Toujours **hors jeu**. Essai : `client/test/t653-etape2.test.mjs` (4 cas, tous rouges sur la v1).

- **Hauteurs.** `etages` pour 56 immeubles d'après la gouttière de la BD TOPO (`data.geopf.fr`, `BDTOPO_V3:batiment`, 688 emprises, non commité), par crans de 3,1 m, et `fronts_par_immeuble` (sans lui un front long gardait une seule hauteur : 9 tranches sur 25 restaient à plus de 1,6 m). Sur les 25 tranches du relevé de s 32 à 304 : écart moyen 0,70 m, au plus 1,50 m. En v1 : 3,44 m en moyenne, 8,30 m au plus, 23 tranches au-delà de 1,6 m (niveaux d'OpenStreetMap, 7 presque partout, soit 23 m).
- **Angles.** `portee` 35 → 47 m : 65 rangées au lieu de 56. Le pan brun vu du carrefour de Châteaudun était le mur d'un immeuble d'une rue de côté, à 45 m de l'aire, sans façade : il en a une. Arêtes d'immeubles vues de l'aire sans rangée (calcul sur le relevé, script hors dépôt) : 61 → 48 ; restent celles d'au-delà de la porte de `maubeuge2` et de derrière celle de `peletier` (raccord), celles à l'est du `cadre` (x > 20) et celles à plus de 47 m.
- **Chaussée.** `grain_route` [0,08 ; 0,07]. `style.profil` avec `x` -26,6 (neuf : la rue ne passe pas à l'origine du repère) : couloir bus et vélo sans séparateur côté impair, 2,6 m comme `maubeuge2`, tirets de 3 m, pictogrammes, de y 62 à 346 ; une seule file ; chaussée du plan de 6,0 à 6,5 m (relevé : 6 m). Usure du profil (reprises, film gras). Non faits : « BUS » peint, zigzag de l'arrêt (le profil ne le pose qu'à droite), croix de livraison.
- **Placette** (place José Rizal, y 256 à 294, côté impair) : rendue au trottoir (`trottoirs_aussi`), dalles (`calepins`), trois bancs, un mât ; ses 11 arbres viennent du relevé. Sol surélevé à marches : non fait (lieu plat, pas de terrasse où monter).
- **Notre-Dame-de-Lorette.** Calcul de visibilité (emprises et gouttières BD TOPO plus 3,5 m de comble, yeux à 1,6 m, un point tous les 2 m sur trois files ; sol plat puis pente réelle : même résultat) : la tour se voit de s 108 à 134 et le haut du chevet de s 104 à 132, par la rue Lamartine ; le portique de nulle part dans la rue. Photos Panoramax (Licence ouverte, 17 juil. 2024, non commitées) : à s 122 la tour est à 1,5° de la direction calculée, au-dessus des toits ; mesurée dessus : 8,8 m de large, sommet à 31 m du sol de l'église (à 174 m), une baie cintrée par face, pierre claire au soleil. Le relevé disait « s 70 à 110 » et « brun sombre » (contre-jour) : corrigé. `eglise_loin` `chevet` refait à ces cotes (tour de 9 m, 31,2 m ; v1 : 12 m, 37 m, brune). Dans le jeu (même calcul sur les rangées du paquet) : vue de s 116 à 134 ; la v1 la montrait aussi de s 22 à 28, par un trou. Sur les vues : reconnue à s 120, au bout de la rue Lamartine, et de biais au-dessus des toits.
- **Teintes** (planche réduite, rendu logiciel) : chaussée (78, 70, 71), bleu moins rouge -7 (relevé -12, ciel couvert) ; trottoir au soleil (136, 129, 128), à l'ombre (75, 72, 77), soit 0,55 du soleil et bleu moins rouge +2 : ombre neutre, pas bleu marine. Le relevé (ciel couvert) donne la pierre à l'ombre à 0,74 de la pierre claire et plus chaude : pas comparable à un plein soleil. Rien changé.

**Mesuré** (`lieu.mjs maubeuge1 --neuf`, tout OK, aucun ATTENTION) : 1 234 952 octets (+35 548 ; 922 104 téléchargés), 34 791 triangles au pire (+2 509, soit **509 de plus que les 2 000 accordés à l'étape** : `fronts_par_immeuble` en coûte environ 1 460, la portée environ 800), 23 appels, 16,5 Mio, aucun programme de plus. Vues à la caméra du jeu : 30 à 58 appels, 57 000 à 93 000 triangles ; 110 et 239 000 vers la place. Réserve de `maubeuge2` (3 000 triangles, 11 appels) libre.

**Reste** : façades et commerces, notables, vie, raccord ; sous la tour, un pan clair au bout de la rue Lamartine (rangées trop loin) ; sol surélevé de la placette ; marquages cités plus haut.

**Pas vérifié** : ombres portées sur l'enrobé (non séparées du reste à la mesure), teintes sur image pleine taille, tour vue de près, pictogrammes de près, iPhone, temps d'image, suite de rendu.
