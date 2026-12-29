# Quel modèle pour quelle tâche, et quelle taille de tâche

Écrit le 28 déc. d'après les journaux de Saint-Lazare → place de Clichy (24 agents, 179 M de jetons, 8 h 40). Lu par l'orchestrateur avant un brief ; ce n'est pas une règle du jeu.

## Choisir le modèle
Le critère : **une commande peut-elle dire que c'est juste ?** Oui : `sonnet`. S'il faut un œil, ou comprendre plusieurs mécanismes à la fois : `builder-visual` (`opus`).

| Tâche | Modèle | Ce qui protège la qualité |
|---|---|---|
| Relevé, dimensions, notables, tableau des commerces | `sonnet` | sources citées ; l'orchestrateur vérifie que des photos ont été vues (T616 n'en avait vu aucune) |
| Premier brouillon par `lieu.py --nouveau` | `sonnet` | `check --lieu` vert |
| Poser d'après un tableau : enseignes, bancs, potelets, arbres déjà modelés | `sonnet`, à l'essai | budget donné, puis une planche regardée par l'orchestrateur ; raté une fois : `opus` |
| Traversées à pied et en voiture, essais rouges, mise à jour d'essais | `sonnet` | l'essai rougit sans la correction ; ne jamais élargir un seuil pour passer au vert |
| Réseau simple (`BORNE_M`, `ZONES_PROTO`), catalogue, versions, docs, archivage | `sonnet` | essais ciblés, `docs.mjs` |
| Reconstruire, mesurer, comparer des octets | `sonnet` | la sortie de la commande dans le rapport |
| Fusion sans conflit de code | `haiku` (`checker-merger`) | tsc, essais ciblés |
| Fusion avec conflits dans le moteur, la carte ou les outils | `opus` | paquets rebâtis et comparés |
| Volumes, façades, lumière, sculptures, monuments | `builder-visual` | planche avant/après |
| Devanture en haute définition, base d'un métier (`devantures-hd.md`) | `builder-devanture` (`opus`) | photos avant/après à la même pose, éteinte puis allumée |
| Géométrie d'un raccord, vues lointaines, atlas, règles de portes | `builder-visual` ou `opus` | porte ouverte et fermée, de face et de biais |
| Relecture finale | `goldfish-reviewer`, jamais un modèle plus petit | elle trouve ce que les essais ratent |

## Tailler la tâche
- **Un brief, un livrable.** L'agent T668 a coûté 20 M de jetons (4 à 6 M d'ordinaire) sans tourner en rond : son brief réunissait six livrables (atlas, vue lointaine, collisions, catalogue, images, traversée) sur cinq paquets. En 22 appels il avait déjà 124 k de contexte, relus par les 88 appels suivants ; 20 appels n'étaient que de l'attente (4,1 M). Il a pourtant ouvert la rue, là où T666, arrêté net au plafond, n'avait rien livré.
- **`builder-visual` : `opus`, effort `medium` d'office** (propriétaire, 29 déc.) ; `effort: "high"` au lancement pour un monument ou des façades vues de près. Chiffres plus bas.
- Effort des raccords, fusions et corrections : voir la compétence `ajouter-un-lieu` (essai en `low` demandé par le propriétaire le 28 déc.).
- Donc **pas de blocage au nombre d'appels** : 50 est un repère. Un raccord se découpe en trois briefs : géométrie et budgets ; traversées et essais ; voisins rebâtis, catalogue et docs. Seul le premier demande un modèle fort.

## Attendre un calcul
Le cache d'un agent expire à 5 minutes : au-delà, tout son contexte est repayé (21 fois sur ce lieu, 3,9 M de jetons ; aucune fois sous 4 minutes). L'agent garde sa tâche et attend par tranches de 3 min 30 au plus.

## Compacter
`.claude/settings.json` (`autoCompactWindow`) doit compacter sessions et agents vers 200 k de contexte, au lieu d'environ 370 k (pour les agents, pas encore constaté : voir la fin). Un modèle ne peut pas lancer `/compact` lui-même : à la fin de chaque étape l'orchestrateur écrit l'état dans les fichiers, puis le propriétaire peut taper `/compact`. Un résumé perd des détails : chiffres et décisions vont dans les fichiers au fur et à mesure.

## Ce que les quatre rues en rouge ont coûté (28 déc.)
Malesherbes, Pépinière, Mathurins, Vignon : environ 704 M de jetons (relectures de cache comprises), 51 agents, une journée. Corrections 44 %, raccords 19 %, dessin 9 % seulement. Trois causes, trois règles :

1. **Relire trop tôt.** Une vingtaine d'agents de correction. L'outil de raccord, relancé sur les versions refusées par T712 et T713, voit une partie des défauts (façade lointaine devant les boutiques, chocs de voiture à la porte de Sèze), et `t715-murs` les murs d'un voisin dans la rue. Donc **pas de relecture avant que `npm run raccord` rende 0 sur chaque porte du lieu**, `horsJeu` ôté (l'outil refuse un lieu fermé), et `check -- --lieu` vert ; les deux sorties vont dans le brief du relecteur. Il ne cherche plus que ce qu'aucun outil ne voit : trou de ciel, aspect fermé et ouvert, enseignes.
2. **Refusionner `main` à chaque étape.** Trois agents de fusion : 74 M, 10 % du total, surtout pour des noms d'enseignes changés partout pendant que les rues se dessinaient. **Un changement qui rebâtit beaucoup de lieux (noms, format de paquet, budgets) attend que les rues du tableau « Rues en cours » soient fusionnées**, ou passe avant leur dessin. Sur une rue, `main` se fusionne une fois, juste avant la PR.
3. **Quatre rues voisines à la fois.** Elles rebâtissaient les mêmes parents (`tronchet`, `madeleine`, `haussmann`, `augustin`). Deux rues qui partagent un parent se raccordent **l'une après l'autre** ; leurs relevés et leurs dessins peuvent aller ensemble.

**Le compactage à 200 k n'a pas agi sur les agents.** Mesuré : la session principale se compacte vers 170 à 235 k, mais T715 et T725, lancés après le réglage, ont attendu 367 k. Cause non établie (session ouverte avant le réglage, ou réglage ignoré par les agents). À vérifier au premier long agent d'une session neuve ; d'ici là, seul un brief court protège : à la fin d'un livrable, rendre la suite à un agent neuf.

## Effort de `builder-visual` : `high` contre `medium` (essai du 29 déc., T739)
Les n° 1, 3 et 5 de la rue de la Paix, dessinés deux fois : même brouillon, même brief, `opus` (le modèle d'office d'alors, `fable`, à sa limite), relecture à l'aveugle sur les mêmes vues.

| | `medium` | `high` |
|---|---|---|
| Durée, appels d'outils | 28 min, 61 | 37 min, 97 |
| Jetons écrits, relus en cache | 90 k, 3,4 M | 120 k, 6,5 M |
| Octets, triangles ajoutés | 225 552, 10 536 | 225 332, 8 725 |
| Fidélité au relevé, finitions, code | 8, 7,5, 8,5 | 7, 5, 7 |
| Relief, devantures | 6, 6 | 8, 7,5 |
| Total sur 60 (budget : 9 chacun) | 45 | 43,5 |

`high` coûte environ 40 % de plus au tarif de l'API et donne plus de matière (moulures, cariatides, vitrines), avec un défaut grave (pointillés aux fenêtres) ; `medium` est plus propre et plus exact, mais plus lisse. Le relecteur garde `high`, de peu, après correction. **Un seul essai : une tendance, pas une preuve**, et aucune comparaison avec `fable`. Le propriétaire a choisi `opus` et `medium` d'office le jour même, `high` gardé pour les monuments et les façades vues de près.
Passe de correction de la version gardée, à `low` : 13 min, 36 appels d'outils, 35 k jetons écrits ; tous les défauts graves et moyens ôtés, cause des pointillés trouvée.
