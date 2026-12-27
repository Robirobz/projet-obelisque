# Champs-Élysées, avenue basse (`elysees`)

Détails et commerces : `docs/details-elysees.md`.

## T613 (27 déc. 2026) : relevé et premier brouillon
- Rang 21, `proto` 10, **`horsJeu`** : le parent `rondpoint` n'était pas poussé. Cadre x -1465 à -1000 ; porte (-1000, -3), normale (-1, 0) ; bout libre à -1465.
- Repère [-1000, -3, 180] : y local vers l'Étoile, x vers le nord. Aire tenue à la main (crans aux édicules, six bouches de rues) ; `_barrer` pose les barrières.
- Mesuré (`test/lieu.mjs`) : paquet 1 201 292 octets (57 %), 37 907 triangles au pire (63 %), 22 appels, textures 15,9 Mio. Il reste plus de 3 000 triangles et 11 appels pour la vue lointaine.
- `relief` 1,5, relief entier sur les 120 premiers mètres : partout, 57 082 triangles.
- **Au raccord** : `catalogue.parent` "rondpoint", `fermeture` "barriere", `porte` -2 (au lieu de "grille" et -1), rang après celui du parent, retirer `horsJeu`, `lieu.py --catalogue`, puis `lieu.mjs` et `voisin` des deux côtés.
- **À faire** : enseignes (`style.commerces`), notables (`tools/lieux/elysees/notables.json`, Païva en premier), vue lointaine de `georgev`, passages piétons et terrasses sur photos, carte.
- **Limites** : teintes et façades à l'estime ; monde plat ; pas de voitures IA ; une case d'arrêt invisible à la bouche du Colisée (exception) ; dos à la porte, vide tant qu'il n'y a pas de parent ; rien vu sur iPhone.
- **Œuvres à ne pas dessiner** (auteurs vivants ou protégés) : aucune identifiée dans le cadre au relevé ; non cherchées sur photos.
