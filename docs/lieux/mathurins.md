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

## T588, le dessin (27 déc.)

Paquet v2, toujours `horsJeu`. **Aucune photo lue** : les hôtes d'images de Panoramax et de Commons sont refusés par le réseau de la session (`details-mathurins.md`). Tout ce qui suit vient du relevé, des notices et de l'estime : les deux théâtres restent « à faire » dans `notables.json` tant qu'ils ne sont pas contrôlés sur photo.

- **Commerces** : 20 devantures sur la rue, de `tools/lieux/commun/boutiques_mathurins.py` (18 lignes `mt-…` de `BOUTIQUES`, plus `lainiers` et `marionnette` de la rue Tronchet), posées par `style.commerces` ; 2 autres déclarées rue de l'Arcade, pas vues sur les captures ; enseignes au nom du jeu, vitrines selon le métier, stores, drapeaux.
- **Théâtre du no 36** (`th-mathurins`) : pierre sombre au rez-de-chaussée, trois portes de laiton entre deux affiches, marquise plate de 2 m au nom rouge, avant-corps clair de 6,5 m à trois hautes baies, lame lumineuse en drapeau. **No 38** (`th-michel`) : portail à deux colonnes, entablement au mot « THÉÂTRE » en rouge, fronton bas, portes rouge sombre, deux affiches. Affiches inventées, sans texte (`f-affiches`).
- **Consoles** : lanternes de façade aux points du relevé, sur les seuls fronts à commerce : 7 des 11 attendues d'après la fiche, non comptées dans le paquet (manquent sud 172, nord 114, 153, 196).
- **Outil** : `style.boutiques` (nom du module de boutiques du lieu, chargé par le brouillon) ; `style.blocs` : 1 (un seul bloc, façades comprises : la rue fait 204 m).
- **Mesuré** (`lieu.mjs --neuf`, rendu logiciel) : 982 536 octets (47 %), 730 731 téléchargés, 21 487 triangles au pire (36 %), **19 appels** (22 au brouillon : 6 de moins par le bloc unique, 3 de plus pour les boutiques), 18,3 Mio de textures (76 % de 24). Part du carrefour (26 appels, 20 Mio, dont 6 appels pour les barrières de T591) : il reste 1 appel et 1,7 Mio.
- **Reste** : contrôle sur photos des deux théâtres et des rez-de-chaussée sans commerce (nos 40 à 48, 27) ; terrasses d'été sur la file de stationnement, horloge de rue (s = 157), bornes au pas réel, plaques de rue ; retours de devanture dans les rues Greffulhe et de l'Arcade ; fond vers la rue Pasquier et le square Louis XVI (inchangé depuis le brouillon) ; noms du jeu à chercher sur le web. Raccord : T591.
- **Limites** : la pierre de la rive nord, à l'ombre, reste très sombre à la caméra du jeu (c'était le cas au brouillon) ; les portes du no 36 se lisent comme des panneaux clairs ; les lanternes n'éclairent pas la nuit ; temps d'image non mesuré ; rien sur iPhone.
