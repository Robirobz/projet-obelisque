# Quel modèle pour quelle tâche, et quelle taille de tâche

Écrit le 28 déc. d'après les journaux de Saint-Lazare → place de Clichy (24 agents, 179 M de jetons, 8 h 40). Lu par l'orchestrateur avant un brief ; ce n'est pas une règle du jeu.

## Choisir le modèle
Le critère : **une commande peut-elle dire que c'est juste ?** Oui : `sonnet`. S'il faut un œil, ou comprendre plusieurs mécanismes à la fois : `builder-visual` (`opus` si son modèle manque ou est à sa limite).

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
| Géométrie d'un raccord, vues lointaines, atlas, règles de portes | `builder-visual` ou `opus` | porte ouverte et fermée, de face et de biais |
| Relecture finale | `goldfish-reviewer`, jamais un modèle plus petit | elle trouve ce que les essais ratent |

## Tailler la tâche
- **Un brief, un livrable.** L'agent T668 a coûté 20 M de jetons (4 à 6 M d'ordinaire) sans tourner en rond : son brief réunissait six livrables (atlas, vue lointaine, collisions, catalogue, images, traversée) sur cinq paquets. En 22 appels il avait déjà 124 k de contexte, relus par les 88 appels suivants ; 20 appels n'étaient que de l'attente (4,1 M). Il a pourtant ouvert la rue, là où T666, arrêté net au plafond, n'avait rien livré.
- Effort des raccords, fusions et corrections : voir la compétence `ajouter-un-lieu` (essai en `low` demandé par le propriétaire le 28 déc.).
- Donc **pas de blocage au nombre d'appels** : 50 est un repère. Un raccord se découpe en trois briefs : géométrie et budgets ; traversées et essais ; voisins rebâtis, catalogue et docs. Seul le premier demande un modèle fort.

## Attendre un calcul
Le cache d'un agent expire à 5 minutes : au-delà, tout son contexte est repayé (21 fois sur ce lieu, 3,9 M de jetons ; aucune fois sous 4 minutes). L'agent garde sa tâche et attend par tranches de 3 min 30 au plus.

## Compacter
`.claude/settings.json` (`autoCompactWindow`) compacte sessions et agents vers 200 k de contexte, au lieu d'environ 370 k. Un modèle ne peut pas lancer `/compact` lui-même : à la fin de chaque étape l'orchestrateur écrit l'état dans les fichiers, puis le propriétaire peut taper `/compact`. Un résumé perd des détails : chiffres et décisions vont dans les fichiers au fur et à mesure.
