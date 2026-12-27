# Place Vendôme (lieu `vendome`)

Demande du propriétaire, 27 décembre 2026 : « Et mettre en place place Vendôme ». Lieu enfant de `rivoli`, par la rue de Castiglione ; cadre d'essai x 340 à 570, y 240 à 570 (repère du jeu), colonne vers (453 ; 464). Marche à suivre : compétence `ajouter-un-lieu`. Branche : celle de la session (pas de `lieu-vendome` : la session ne pousse sur aucune autre), une seule fusion à la fin.

| Tâche | Étape | État |
|---|---|---|
| T657 | Relevé, commerces, premier brouillon (`horsJeu`) | fait, à relire |
| T658 | Volumes, lumière, sol ; B929 : ordonnance vraie (nombre d'étages et corniche mesurée) | à faire |
| T659 | Façades de Hardouin-Mansart, vitrines et enseignes inventées | à faire |
| T660 | Colonne et bas-reliefs, autres notables | à faire |
| T661 | Vie : passants, voitures garées, mobilier | à faire |
| T662 | Raccord à `rivoli`, ouverture | à faire |
| T663 | Relecture unique, puis corrections | à faire |

## T657 : brouillon (27 déc.)

Relevé : `docs/details-vendome.md`, commerces : `docs/details-vendome-commerces.md`, notables : `tools/lieux/vendome/notables.json`. `vendome-v1` : 809 360 octets (39 %), 602 399 téléchargés (38 %), 20 522 triangles au pire (34 %), 9 appels (23 %), 16,0 Mio de textures (67 %, feuille de sol réduite à 768 × 1152).

**Reste au raccord (T662)**
- Porte (422 ; 242) : plus au sud, à moins de 210 m et en vue de celle de `rohan`. Il faut que l'aire de `rivoli` monte la rue de Castiglione jusque-là (version de `rivoli` à monter). Essai avec une porte à y 194 : refusée.
- La barrière `porte` n'est bâtie que pour un lieu à `style.repere` (cap 82,13°) avec `style.aire` à la main : à poser en T658.
- `lointain-ville` (blocs peints de la place) est dessiné dans la place Vendôme et la rue : à découper en une pièce remplaçable dans `client/src/lointain.ts`, comme `rivoli-loin` (B876).
- La rue de Castiglione est aussi fermée vers 100 m de Rivoli par un îlot du lointain (`rivoli-loin`, `louvre.md`, B876) : à mettre dans `catalogue.remplace` de `vendome`, et la colonne à montrer depuis `rivoli` (vue lointaine tirée du paquet enfant).
- D'où quatre lignes `vendome` dans `client/test/lieu/exceptions.mjs`, à retirer au raccord.
