# Le tour de l'Opéra Garnier (T620, relevé du 27 déc.)

Source : extrait `api.openstreetmap.org` (bbox 2.3290,48.8698,2.3345,48.8735) et relevé de `lieu.py --releve` (© OpenStreetMap contributors, Ville de Paris ODbL). Mètres du jeu. Ni Commons ni photos consultés.

## Tracé et portes
Tour : rue Scribe (ouest), rue Auber, place de l'Opéra (sud), rue Halévy (est), rue Gluck et place Diaghilev (au dos). Axes : Scribe x 289 à 322, de y 1101 à 911 ; Auber y 933 à 902 ; Halévy x 466 à 434, de y 926 à 1116 ; Gluck de (326 ; 1081) à (422 ; 1053).
- **Une seule porte vers `opera`** : `chaine.mjs` refuse un lien vers la parente (« plus d'une porte avec ») ; la boucle se ferme dans le lieu.
- Porte en haut de Scribe **(299,5 ; 1059), normale (0,245307 ; -0,969445)** : au bord du boulevard (291,5 ; 1081) elle est à 90 m de la porte `haussmann`-`opera` et visible d'elle (règle : 210 m, ou 70 m et cachées).
- **À faire dans `opera` avant que le contrôle passe** : un bras d'aire dans Scribe jusqu'à la porte (environ 25 m). Seul défaut : « porte hors de l'aire de opera ». Aucun code moteur.
- Cadre du relevé : x 270 à 490, y 860 à 1125 (220 × 265 m). Aire : de la porte, 218 m au plus loin ; 13 561 m² atteints. Longueur de la boucle : environ 550 m (somme des axes, à l'estime).

## Cotes
| Élément | Mesure | Source |
|---|---|---|
| Emprise du palais (axe tourné de 14,2°) | 115 × 154 m, x 316 à 456, y 916 à 1064 | OSM w54667456 |
| Corps | 26 m (corps), 29, 35 et 44 m (parties) | OSM building:part |
| Coupole de la salle | 51 m, x 371 à 406, y 969 à 1004 | OSM |
| Cage de scène (pignon) | 58 m, x 332 à 401, y 977 à 1044 | OSM |
| Rotonde est | dôme à 36,5 m, x 408 à 425, y 1010 à 1027 | OSM |
| Métro | édicule Guimard (333 ; 911), bouche (337 ; 916), bouche Halévy (404 ; 1116) | OSM |
| Arbres, lampadaires (fenêtre autour du palais) | 25 et 25 | OSM |

**Non relevé** : largeurs de chaussée et de trottoirs, hauteur de façade, pavillons, double rampe de la rotonde de l'Empereur (côté Scribe), lampadaires à statues et colonnes rostrales, passages, teintes. À mesurer. Arrière : `commun/opera.py`. L'arrière est décrit dans `details-haussmann.md` (« Opera, rear ») et dessiné par `commun/opera.py`.

## Œuvres et noms (de mémoire, à vérifier)
- « La Danse » : Carpeaux (mort en 1875), domaine public ; en place, copie de Paul Belmondo (mort en 1982, protégé jusqu'à fin 2052). Défaut proposé : un groupe dessiné d'après l'original de Carpeaux.
- Monument à Garnier (1903, côté Scribe) : buste d'après Carpeaux, domaine public.
- « Opéra Garnier » : édifice public, le nom peut s'écrire. Banques, grands magasins, cinéma, parfumeur, hôtels de la place : noms de jeu à choisir (`commerces.md`, non fait).

## Notables proposés
Rang 1 : palais, siège de banque au dos (fait dans `opera`). Rang 2 : édicule Guimard, monument à Garnier, immeubles de la place et de la rue Halévy. `--notables` sort 12 candidats.

## Brouillon de fiche (hors du dépôt tant que le contrôle est rouge)
À écrire dans `tools/lieux/garnier/fiche.json` puis `python3 tools/lieux/lieu.py garnier` (octets 1 207 260, 31 304 triangles, 18 appels, 16,3 Mio). Restent aussi 372 cases `marche-mur-invisible` (coin Scribe et Auber (304 ; 940), front sud (342 ; 931) et (443 ; 902)) : palais à dessiner.

```json
{"//":{"releve":"T620, relevé et brouillon : docs/details-garnier.md. `aire` calculée de l'emprise des immeubles du relevé, à 14 m des axes du tour","porte":"bout nord de la rue Scribe, sur le bord sud de l'aire d'`opera` ; une seule porte : un lien vers le parent est refusé"},"rang":16,"paquet":{"version":1,"constructeur":"brouillon","releve":{"bbox":[2.3294,48.8704,2.334,48.8736],"cadre":[270.0,490.0,860.0,1125.0]},"style":{"genre":"rue","gorge":5.0,"hauteur":20.0,"maisons":true,"allege":1,"repere":[299.5,1059.0,-75.8],"aire":[[-140.7,24.5,-123.7,189.5],[-3.7,-3,9.3,149.5],[9.3,104.5,24.3,211.5],[-151.7,-20.5,-134.7,69.5],[-47.7,-3,14.3,1.5],[-141.7,169.5,-76.7,187.5],[-115.7,167.5,-100.7,218.5],[-32.7,134.5,26.3,149.5],[-160.7,197.5,-138.7,218.5],[-153.7,25.5,-100.7,42.5],[-56.7,147.5,-30.7,162.5],[-7.7,-3,9.3,83.5],[-82.7,161.5,-52.7,174.5],[-101.7,14.5,-76.7,28.5],[6.3,56.5,14.3,183.5],[-78.7,1.5,-60.7,16.5],[-144.7,65.5,-122.7,119.5],[24.3,103.5,33.3,131.5],[-149.7,183.5,-131.7,204.5],[-62.7,-7.5,-39.7,6.5],[-162.7,45.5,-123.7,66.5],[10.3,185.5,28.3,218.5],[-140.7,141.5,-116.7,187.5],[-45.7,141.5,-19.7,156.5],[-68.7,155.5,-41.7,168.5],[-110.7,19.5,-88.7,35.5],[-20.7,1.5,13.3,9.5],[-115.7,187.5,-92.7,203.5],[-19.7,127.5,27.3,134.5]],"main":[],"cadre":[-185,45,-35,235],"sol":[768,1024],"etages_max":7}},"catalogue":{"octetsMax":2097152,"fermeture":"barriere","porte":-2,"proto":4,"pietons":true,"x":299.5,"y":1059.0,"nx":0.245307,"ny":-0.969445,"aire":[[453.909,987.699,8.5,82.5,14.2],[314.754,987.301,6.5,76.25,14.2],[321.972,901.706,7.5,53.5,14.2],[444.335,1070.377,8.5,45.0,14.2],[315.506,1063.824,31.0,2.25,14.2],[449.151,912.742,32.5,9.0,14.2],[451.738,898.439,7.5,25.5,14.2],[337.436,922.124,29.5,7.5,14.2],[495.65,894.078,11.0,10.5,14.2],[431.154,1057.242,26.5,8.5,14.2],[379.887,919.456,13.0,7.5,14.2],[308.598,1019.784,8.5,43.25,14.2],[406.343,912.74,15.0,6.5,14.2],[391.249,1060.038,12.5,7.0,14.2],[318.952,940.14,4.0,63.5,14.2],[369.278,1067.373,9.0,7.5,14.2],[451.806,1002.124,11.0,27.0,14.2],[300.404,938.025,4.5,14.0,14.2],[483.491,905.442,9.0,10.5,14.2],[349.013,1072.044,11.5,7.0,14.2],[452.062,1039.839,19.5,10.5,14.2],[330.342,858.438,9.0,16.5,14.2],[464.621,931.097,12.0,23.0,14.2],[367.752,922.574,13.0,7.5,14.2],[392.753,915.491,13.5,6.5,14.2],[402.9,1056.797,11.0,8.0,14.2],[304.436,1054.576,17.0,4.0,14.2],[448.474,895.034,11.5,8.0,14.2],[327.951,931.07,23.5,3.5,14.2]],"carte":{"noms":[["Place de l'Opéra",407,905],["Rue Scribe",313,976],["Rue Halévy",450,1011],["Rue Gluck",350,1076]],"reperes":[]},"parent":"opera","voile":[{"recul":120,"noms":["t163-peinture","t244-traces","ombres-mobilier","bordure","eau-bassin","t111-quai","t38-seine"]},{"recul":200,"noms":["t64-mosaique","t64-cabines","t64-porte","noel-porte-cabine","d5-balpierre","d5-balustres","d5-drapeaux","ouv-lisses","moto-bequille"]}],"remplace":[]},"horsJeu":"brouillon (T620) : ni raccord avec `opera` (barrière, vues lointaines) ni palais dessiné"}
```
