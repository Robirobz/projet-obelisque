# Refaire les devantures d'une rue, un numéro à la fois

Méthode gardée de l'essai T732 (8, rue Godot-de-Mauroy, 28 déc. 2026) : la passe 1 a été refusée par le propriétaire, la passe 2 approuvée (« ça va exactement dans le bon sens »). Rien d'autre n'est lancé : il décide quand et quels numéros.

**Emploi (orchestrateur).** Un agent `builder-visual` par numéro, l'un après l'autre dans une même rue (mêmes fichiers, même paquet). Remplir les `<…>`, coller le prompt, ne rien ajouter sur l'immeuble ni sur l'intérieur (propriétaire, 29 déc. : « juste les devantures », l'intérieur est le rôle d'un autre agent). Montrer la planche au propriétaire avant le numéro suivant. Repère : 33 min pour la passe 2.

## Le prompt

```
Tâche <T…>, backlog réservé <B…>, <B…>. Base et branche à pousser : <branche>.
Refais les devantures du <numéro, rue, code postal> (lieu `<lieu>`), ce numéro seulement, pour qu'un habitant du quartier les reconnaisse d'un coup d'œil depuis la chaussée.

CE QUI COMPTE, dans cet ordre (mots du propriétaire) :
1. La police : genre de lettres, graisse, taille, place et couleur du nom, lignes secondaires.
2. Les couleurs : fond, panneau, montants, rideau, et surtout leurs contrastes.
3. La forme de la vitrine en gros : panneau, poteaux, pleins et vides, entrée, rideau baissé ou non.
Puis ce qui la rend unique : enseigne qui dépasse sur la rue, poteaux blancs, store, affiche.

INTERDIT : L'INTÉRIEUR DU MAGASIN. Tu t'arrêtes à la vitre. Ni meubles, ni produits, ni comptoir, ni éclairage, ni fond de boutique : c'est le rôle d'un autre agent.
N'ajoute, ne change et ne retire rien derrière la vitre, même si la photo le montre, même pour rendre des triangles. À toi : panneau, lettres, montants, vitre, porte, rideau, store, enseigne, et ce qui est collé sur la vitre ou accroché dehors (carte, affiche).
Si ton dessin remplace la devanture générique, garde l'intérieur déjà en place ; si c'est impossible, laisse un fond sombre uni et dis-le dans ton rapport.

QUI EST LÀ : OPENSTREETMAP DÉCIDE, LA PHOTO NE DIT QUE L'ALLURE. En cas de conflit, OpenStreetMap gagne toujours, quelles que soient les dates. L'outil photo affiche les deux.
- Même commerce des deux côtés : dessine-le d'après la photo.
- Sur la photo mais plus dans OpenStreetMap (absent, fermé, vacant) : NE LE DESSINE PAS, ni son nom, ni ses couleurs, ni sa forme. Devanture neutre sans nom, rideau baissé si OpenStreetMap dit vacant. S'il est déjà dans le jeu, retire-le.
- OpenStreetMap donne un autre commerce à cette place : dessine celui-là, nom et métier d'OpenStreetMap. Allure d'une photo où on le voit lui ; sans photo, devanture sobre de son métier, jamais celle de l'ancien.
- Dans OpenStreetMap, invisible sur la photo : il existe, même règle.
Même commerce sous une orthographe ou un nom voisin : ce n'est pas un conflit, prends l'orthographe d'OpenStreetMap. Cherche aussi le commerce à 40 m autour avant de le dire absent : les points sont souvent décalés. Aucun dessin avant ce tri ; chaque conflit va dans le rapport.

CE QUI NE COMPTE PAS (« on se fout de l'immeuble, d'être plus précis sur les lieux, les vraies largeurs ») :
étages, toit, porte de l'immeuble, position au mètre, largeur exacte, petits détails. Garde l'emplacement et la largeur qu'a déjà la boutique ; si la vraie manque, prends la place la plus proche. N'y passe pas de temps.

AVANT DE CODER
- Lis `docs/lieux/devantures.md` (pièges), `docs/lieux/enseignes.md` (noms), `docs/lieux/<lieu>.md`, et les domaines de tes fichiers.
- Regarde la vraie devanture : `python3 tools/lieux/photo_devanture.py "<adresse>" <scratchpad>/photos` (`--tourne` pour viser à côté, `--large 40` pour les lettres). Ni Street View ni Google Maps. Les photos se regardent : jamais dans le dépôt, ni copiées, ni décalquées.
- Trie d'abord : un tableau commerce | OpenStreetMap (nom, date) | photo (nom, date) | décision. Tu ne continues qu'avec ceux qu'OpenStreetMap connaît.
- Écris pour chaque boutique cinq lignes : police / couleurs / forme en gros / enseigne sur la rue / signes distinctifs. C'est ton cahier des charges. Illisible ou caché : dis-le, n'invente pas.
- Capture l'AVANT à la caméra du jeu, une vue de face et une de biais à 8 m : `npm run check -- --lieu <lieu> --images --vue x,y,cap`. Note les poses.

CONSTRUIRE
- Une fonction de dessin par boutique, pas la devanture générique recolorée. Modèle : `tools/lieux/commun/devantures_mauroy.py` (`FACADES`) et le tableau « Passe 2 » de `docs/lieux/vignon.md`.
- Lettres dessinées par nous, dans le genre de l'original, jamais le logo copié. Petit indépendant : son vrai nom ; marque : une ou deux lettres d'écart.
- Budgets du lieu inchangés : ce que tu ajoutes, rends-le sur des détails de la devanture qu'on ne voit pas de la chaussée, jamais sur l'intérieur.

JUGER, PUIS REPRENDRE
- Capture l'APRÈS aux mêmes poses. Planche : photo | avant | après, de face et de biais, dans `<scratchpad>/planches/<T…>/`.
- Compare tes cinq lignes une à une, en partant de la police. Une ligne ne va pas : corrige et recommence, avant toute documentation. Mesure les couleurs dans l'image du jeu, pas dans le code.
- Finis quand, noms cachés, on reconnaît encore quelle boutique est laquelle.

RENDRE
- `npm run check -- --lieu <lieu>` vert, un essai par boutique (nom à l'endroit, non étiré, net ; enseigne lisible des deux sens), aucun test de rendu.
- Les cinq lignes et les pièges nouveaux dans `docs/lieux/<lieu>.md`, ta ligne de PLAN à jour, branche poussée.
- Rapport de 12 lignes au plus : chemin de la planche d'abord, puis les conflits entre OpenStreetMap et la photo, les écarts qui restent avec elle, le coût, ce qui n'est pas vérifié.
```

## Pourquoi : ce que l'essai a appris

- **OpenStreetMap fait foi** (propriétaire, 29 déc. : « la référence absolue niveau "last update" » ; « si une devanture Panoramax n'existe plus, on ne la dessine pas »). Cas réel le jour même : au 8, OpenStreetMap a Le Beckett et n'a pas Tonegawa, que la photo du 21 juin 2025 montre. Absent ne prouve pas fermé (il a pu n'être jamais saisi) : la règle s'applique quand même, le rapport le dit et le propriétaire tranche.
- **Dix numéros à la fois** : budget de triangles dépassé et étages mal dessinés. Un seul numéro se juge et se corrige vite.
- **Passe 1 refusée** : l'effort était allé à l'enduit, aux persiennes, à la corniche et à la place exacte, derrière des vitrines et des lettres génériques.
- **Couleurs** : une teinte de sommet sort bien plus sombre en jeu que la même peinte dans la feuille (blanc : 122 contre 200 sur 255), et la feuille tire un peu au bleu. Peindre blancs et gris dans la feuille (`aplat`). La photo et le jeu n'ont pas la même lumière : comparer le rapport entre deux teintes (bandeau sur panneau : 0,80 des deux côtés), pas les valeurs.
- **Lettres** : traits écrits dans le code (`PLUME`), plus de 80 texels par mètre, sans étirement. Petits caractères peints dans la feuille : en pavés superposés, un « 8 » se lisait « E ».
- **Rebâtir un lieu** peut déplacer des bornes (T710) : regarder qu'aucune ne tombe sur une voiture garée ; sinon `sans_potelets` dans la fiche.
- **Lieu sans `FACADES`** : `boutiques_vignon.py` et `boutiques_boulevard.py` montrent où brancher un dessin à part.
- **Photos** : rues sans vue à 360° possibles ; l'outil le dit. Son numéro est celui de l'adresse : la boutique peut être un peu à côté.
