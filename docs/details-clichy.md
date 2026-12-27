# Rue d'Amsterdam (rue de Liège → place de Clichy) et place de Clichy (T617)

Relevé du 27 décembre 2026. Repère du lieu : origine à la rue de Liège (-298, 1607 du jeu), y le long de la rue (cap 114,25°), x à droite.

## Sources
- OpenStreetMap (ODbL) : voies, emprises, commerces. Ville de Paris (ODbL), par `releves.py` : trottoirs, mobilier, arbres.
- Photos Panoramax de l'instance OSM France (CC BY-SA, regardées seulement) : a637d124, 40054d86, 599e867b (mars 2025), 36891b89, e591c8b3, 53c2f6ff (juillet 2026), ff19146b (juin 2026). Commons : 429, non réessayé ; Wikipédia refusé.

## Mesuré au plan
- Rue droite, environ 410 m jusqu'à la place, **12 m de mur à mur**, sens unique. Trottoirs : bordures de la Ville, largeurs non cotées une à une.
- Place : environ 110 × 70 m entre façades (x -44 à 68, y 399 à 470), ouverte à l'ouest (boulevard des Batignolles, terre-plein planté), au nord (avenue de Clichy), au nord-est (boulevard de Clichy), au sud-est (rue de Clichy).
- Terre-plein central : octogone d'environ 34 m, centre (18,5 ; 430), soit (-458, 2007). Monument : emprise 7 × 7 m.
- Métro : bouches à (-495, 2014) et (-432, 2028), édicule Guimard (-437, 2030). Non dessinés.

## Vu sur photo (teintes à l'œil, non mesurées)
Rue en pierre beige, balcons de fer noir, portes vert sombre et lie-de-vin, potelets noirs. Place : façades blanc crème à toits d'ardoise, immeuble moderne blanc à stores bruns à l'ouest du monument, réverbères à l'ancienne, colonne Morris et kiosque verts. Angle sud : banque à bandeau noir sur immeuble blanc à refends, boutique d'angle rose. Brasserie : longs stores rouges à médaillons blancs. **Cinéma non vu.**

## Monument au maréchal Moncey (Doublemard, 1870 ; domaine public)
Pièce `commun/moncey.py`, d'après a637d124 (à un mètre près, distance prise au plan) : environ 12 m. Socle à ressauts jusqu'à 2,5 m ; tambour nu (diamètre 3 m) ; bas-relief **de pierre** de 3,5 à 5 m ; frise à médaillons ; corniche (3,5 m) à 6,6 m. Groupe de bronze sombre d'environ 5 m : la Ville de Paris drapée, hampe levée ; le maréchal debout, épée au sol ; défenseur blessé à demi couché ; canon. Simplifiés : visages, plis, bas-relief, inscriptions. Orientation (maréchal au nord) : à vérifier.

## Façades
Ordonnance haussmannienne de la bibliothèque : corniche 21 m, 7 étages au plus. Teintes et devantures génériques : ni l'immeuble moderne, ni l'angle rose, ni la brasserie, ni l'édicule, ni le cinéma ne sont encore dessinés.

## Lieu et limites
- **Un seul paquet suffit** : environ 1 Mo sur 2, au pire 20 000 triangles sur 60 000 et 24 appels sur 40.
- Hors du jeu (`horsJeu`). À la fusion avec `amsterdam` : `parent: "amsterdam"`, `fermeture: "barriere"`, `porte: -2` (porte (-298, 1607), direction (-0,4198, 0,9076), pas de `pietons`), retirer `horsJeu`, puis `lieu.py --catalogue` et les vues lointaines (`voisin`/`repli`).
- y jusqu'à 2 075 m : `BORNE_M` (T611). `proto` 11 : `ZONES_PROTO` non changé.
- Amorces des cinq voies fermées par des façades et des barrières, sans vue travaillée.
