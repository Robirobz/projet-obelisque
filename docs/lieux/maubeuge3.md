# Rue de Maubeuge, de s 678 au carrefour Magenta / Dunkerque et au-delà (lieu `maubeuge3`)

Cinquième des six lieux (`maubeuge.md`), de la porte de `maubeuge2` (1095,8 ; 2220,4) au bout de son aire (1355,4 ; 2558,6), porte de `maubeuge4`. Environ 435 m. Relevé : `../details-maubeuge-nord.md`.

## T655, fiche et premier paquet (27 déc.)

**Hors jeu** (`horsJeu`) jusqu'au raccord avec `maubeuge2`, étape à part.

- `croisee`, repère au cap de la fin de `maubeuge2` (50°) ; recouvrement de 3 m.
- Trois boîtes : la rue droite (362 m), le carrefour (élargi à l'ouest), puis le tronçon vers le nord tourné de 18° à gauche (le relevé, au lieu des 15° d'une ligne droite entre les portes).
- Hauteurs : `etages` sur 79 immeubles du relevé d'après la hauteur à la gouttière BD TOPO (`data.geopf.fr`, 27 déc., non commité), moyenne pondérée par recouvrement, `n = arrondi((h - 4,3) / 3,1) + 1`. Non comparé après construction.
- Sens : le relevé OpenStreetMap donne la rue en sens unique vers le sud jusqu'au carrefour (couloir de bus à droite, soit à l'ouest), ce qui contredit « nord [V] » de `details-maubeuge-nord.md`. Profil de `maubeuge2` : couloir bus et vélo sans séparateur à l'ouest, voitures garées à l'est. Au nord du carrefour, garées des deux côtés.
- Saint-Vincent-de-Paul et la gare du Nord : non vus aux poses essayées (`notables.json`), donc pas de volume.
- Vérifié par `lieu.mjs maubeuge3 --neuf` : tout OK, aucun ATTENTION. 1 257 964 octets (60 %), 938 854 téléchargés, 32 077 triangles au pire (53 %), 22 appels (55 %), 16,7 Mio de textures (70 %). Vues : 30 à 46 appels, 48 000 à 84 000 triangles. Restent libres les 3 000 triangles et 11 appels de la vue lointaine de `maubeuge4`.

**Vu** : rez-de-chaussée répétés (mêmes vitrines et arcades) ; carrefour très nu (ni îlot central visible, ni terre-plein, ni mobilier propre) ; barrières de chantier en travers des rues de côté.

**Reste** : façades d'après photos et commerces (dont le théâtre du carrefour), îlot et marquages du carrefour, kiosque, grille, jardinières, comparaison des largeurs avec le relevé, raccord (`porte-maubeuge3` dans `maubeuge2`, vues lointaines, retrait de `horsJeu`).

**Pas vérifié** : hauteurs en jeu contre l'IGN, carte, iPhone, temps d'image, suite de rendu.
