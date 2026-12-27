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
