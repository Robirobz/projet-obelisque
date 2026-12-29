# Les Invalides (lieu `invalides`, T786)

L'Hôtel des Invalides, de la grille du fossé au pied du Dôme. Enfant d'`esplanade`, brouillon **fermé** (`horsJeu`). Mètres du jeu, relevé OpenStreetMap du 29 déc. Repère de la fiche : origine (−200 ; −965), y vers le Dôme (cap −68,6°), x vers l'ouest. Dessin : `tools/lieux/commun/invalides.py` (le contour OSM de l'hôtel n'a pas de trous, ses cours seraient pleines).

## Parcours (y du repère) et passages réels
Porte (y 11) → pont et grille (25 à 33) → esplanade basse (42 à 149) → porche nord (145 à 172) → cour d'honneur (170 à 269) → angles sud, corridors de Metz et de Nîmes (x ±35, 264 à 344) → flancs du Dôme → pied de sa façade sud (413 à 445), où est sa vraie entrée. Tous existent dans OSM (les corridors en `access=yes`). La cour est `access=private` dans OSM ; elle se visite par la porte nord (musée de l'Armée). Galeries de la cour, fossé, église et cours latérales : non praticables.

## Cotes
| Ouvrage | Dessiné | Source |
|---|---|---|
| Façade nord | 195 m, égout 16 m, comble à 22,5 m ; pavillon central 22 m, cintre à 28,5 m | musée : 195 m, 22 m au centre ; le reste à l'estime |
| Fossé, parapets | bord intérieur du relevé (y 26 et 41, x ±101), parapet 1,2 m ; fossé non creusé | OSM ; hauteur à l'estime |
| Pavillons d'entrée | 5,6 × 4,5 m, 7,4 m au faîte | emprises OSM (4 × 5,3 m) ; hauteur à l'estime, petits sur la photo |
| Cour d'honneur | 64 × 100 m, deux étages d'arcades (7 et 14 m), travées de 5,3 m, galeries de 0,8 m | musée : 102 × 64 m ; hauteurs et travées à l'estime |
| Lucarnes | fronton de pierre, simples (les vraies : environ 3 × 2,5 m, à trophées, une soixantaine dans la cour) | musée |
| Saint-Louis | nef 28 m, égout 25,5, faîte 33 m | OSM |
| Dôme | socle 54 × 68 m, 28 m ; tambour 28 à 56 ; coupole 56 à 78 ; flèche à 101 m | OSM pour le plan ; musée « plus de 101 m » (Wikipédia : 107 ; OSM s'arrête à 86) ; niveaux à l'estime d'après photo |
| Ailes | 15 m, comble à 20 m | OSM, approchées |

## Teintes (à l'œil sur les photos, non mesurées au pixel)
Pierre (204, 192, 166), pâle (217, 207, 184), ardoise (78, 84, 100), plomb de la coupole (92, 98, 108), dorures (202, 164, 74), canons en bronze (74, 92, 76), ifs (44, 62, 40).

## Sources et photos
- Musée de l'Armée : fiches « La façade nord » et « église royale », dossier pédagogique de l'Hôtel (PDF) ; Wikipédia (Hôtel et Dôme) ; Mérimée PA00088714 (non ouverte).
- Regardées : façade nord 1, Dôme dehors 2, lucarnes 2, plan et coupe 2. **Aucune** vue d'ensemble de la cour, de la façade de Saint-Louis, des canons de près ni des corridors (Wikimedia Commons a limité le débit). Rien n'est recopié ni versionné.

## Droits et noms
- Architecture et sculptures du XVIIe siècle (Bruant, Hardouin-Mansart, Coustou, Coysevox) : domaine public. Le relief équestre (Coustou, repris par Cartellier selon Wikipédia) et la statue de la cour sur Saint-Louis (Seurre, d'après les textes, dates non vérifiées) sont des silhouettes sans visage.
- « La Défense du Foyer » (Émile Boisseau, 1842-1923) : libre, hors de l'aire, non dessinée. Buste de Gouraud, stèle de Taine, monument voisin : auteurs **à confirmer**, non dessinés.
- Commerces : aucun sur le parcours (une billetterie dans l'hôtel), rien dans `commerces.md`.

## Reste
- **T787** : lucarnes à trophées, pots à feu, statues, portail de Saint-Louis, hauteurs d'après d'autres photos, teintes mesurées, fossé creusé.
- **Raccord (T788)** : la porte est passée de (−205 ; −965) à (−196 ; −975,2) : l'aire d'`esplanade` descend 11 m plus loin au sud que prévu et ne doit pas dépasser la porte. Rebâtir `esplanade` avec `invalides` pour enfant (garder 2 400 triangles et 5 appels), ouvrir son bord sud sur le pont (x −6 à 6), ôter son bout sud (ses façades de fond sont dans l'aire d'ici : cas connu `esplanade > invalides` de `t715-murs.test.mjs`, à retirer). Ici, `sans_bout` "soe" évite l'inverse, et la carte lointaine du dôme (`dome-loin`) est dans `remplace`.
- **Serveur** : `BORNE_M` 3 500 suffit ; `ZONES_PROTO` 16, redéploiement à la main avec la chaîne.
