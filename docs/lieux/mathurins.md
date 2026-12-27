# Rue des Mathurins (lieu `mathurins`)

Relevé et cotes : `docs/details-mathurins.md`. Demande : `rues-liaison.md`.

## T587, le brouillon (27 déc.)

Paquet v1, `horsJeu` (porte pas encore ouverte), `parent` `tronchet`, `proto` 9, voitures admises. Brouillon style `rue` tenu à la main dans un repère tourné (`style.repere`), rien de dessiné à la main.

- **Aire** : 204 m sur 9,25 m, amorces de 3 m dans les rues Greffulhe et de l'Arcade, fermées par des barrières.
- **Maisons** : 27 dans `style.fronts`, étages d'après les volumes de la Ville, corniches à l'estime.
- **Outil** (`commun/brouillon.py`, sans effet sur les autres lieux) : `garees_cote` (-1 : voitures d'un seul côté), `garees_axe` (bordure proche de l'axe admise), `garees_plus` (places ajoutées).
- **Mesuré** (`lieu.mjs --neuf`, paquet rendu) : 840 180 octets (40 %), 19 103 triangles au pire (32 %), 22 appels, 15,7 Mio de textures (66 %). Vues de jeu : 49 à 57 appels, 64 000 à 85 000 triangles.
- **Exception** `catalogue` : porte à 23 m de celle de `haussmann`, jusqu'au carrefour (T582).
- **Reste (T588)** : les 24 commerces, les deux théâtres, consoles au lieu de rien (`mats` vide), bornes au pas réel, terrasses d'été, horloge, plaques ; fond à la rue Pasquier (square Louis XVI non dessiné). Raccord : T591.
- **Limites** : aucune photo lue ; temps d'image non mesuré ; rien sur iPhone.
