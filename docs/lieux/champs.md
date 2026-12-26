# Bas des Champs-Élysées et avenue Winston-Churchill (lieu `champs`)

## T490, premier jet (26 déc.)

Cotes et sources : `docs/details-champs.md`. Première sortie à l'ouest de la place (porte 2) : on y entre à pied, en voiture, à moto, en quad.

- **Constructeur** `champs` (`tools/lieux/commun/champs.py`) : le brouillon `boulevard`, plus les deux palais posés sur leur façade du relevé (`PALAIS`), le reste de leur tour (`_flancs`) et leur dedans en solides rentrés sous les murs en biais (`_emplir` : les boîtes de 2 m du brouillon dépassaient d'autant que le mur penche).
- **Dessin des palais** : `palais.py`, en couleurs de sommet, sans texture ni programme : `mur` (baies cintrées à vraie embrasure), `refends`, `colonne`, `entablement`, `balustrade`, `pot`, `figure`, `groupe`, `quadrige`, `anneau`, `voute`, `comble`, `perron_rond`, `dome`, `nef`, `aile`, puis `petit` et `grand` (refaits d'après photos, voir plus bas). Réutilisable pour tout palais à colonnade.
- **Le lointain de l'ouest est découpé** (B716, moitié ouest) : maillage `champs-loin`, images `champs-massifs`, chaussée `champs-chaussee`, que le lieu remplace. L'ordre des tirages est gardé : le reste de la ville ne bouge pas. Trois appels de plus en regardant l'ouest, lieu fermé.
- **Le lointain ment moins** : des îlots haussmanniens bordaient l'avenue de x -446 à -770 ; le relevé y a des jardins. Ils sont tirés sans être dessinés, des massifs prennent leur place. Le pont doré est dans l'axe de l'avenue Winston-Churchill.
- **Seine et quai gardés** : `voile` sans `t38-seine` ni `t111-quai` (l'avenue finit sur eux), par `style.main`.
- **Feuille du sol au pas de 4 niveaux** sur 256 : 70 Ko de moins. Le même arrondi avant la mise en forme alourdissait le paquet (les teintes `sol-c` ne se compriment plus).
- **Budgets** (`lieu.mjs`) : voir la dernière ligne ci-dessous. Au-dessus des 75 % conseillés à un premier paquet : ce premier jet contient déjà les palais, il n'est pas suivi d'une passe de monuments.
- **Écorce des platanes** : `zones_royale_platanes.py` reprend celle du paquet `royale` quand le site de la photo est injoignable.
- **Essai** : `client/test/champs.test.mjs` (aller et retour en voiture par la place Clemenceau et entre les palais, silhouettes, pont dans l'axe).
- `proto` 7, `ZONES_PROTO` 7 : **un serveur pas redéployé laisse la sortie fermée en ligne** ; hors ligne elle s'ouvre. (6 est à `augustin`.)

**Mesures v1** : 1 920 360 octets (92 %), 36 appels sur 40, textures 17,0 Mio sur 24, 150 passants, 44 voitures garées.

**Poids** : avec ce paquet (1,43 Mo en gzip), l'ensemble des paquets passe de 14,84 à 16,27 Mo téléchargeables, sous le plafond de 25 Mo (propriétaire, 26 déc.). Aucun joueur ne télécharge tout d'un coup : une zone ne se charge qu'à son approche. `augustin`, compté lui aussi, pèse 1,31 Mo.

**Non vérifié** : iPhone, temps d'image. **Reste** : théâtre et restaurant d'après photos, l'avenue au-delà de x -606.

## T561, édifices notables (26 déc.)

Liste : `tools/lieux/champs/notables.json`. **Reconnus en jeu** : Petit Palais, Grand Palais (paquet v2), chevaux de Marly, Arc de triomphe au bout de l'axe.
- **Pont doré** : pylônes nus à bloc jaune, sans figures ni candélabres ; ramenés à x -509, ils se dressent devant les porches vus d'en face.
- **Absents** : théâtre Marigny (un front d'immeubles inexistant à sa place), grille du Coq, Clemenceau, de Gaulle, mémorial Jean Moulin. **Méconnaissables** : les quatre pavillons des jardins, les trois bassins sans vasque. Ordre : B864, puis B865.
- **Œuvres encore protégées, au propriétaire de décider** : Bouquet of Tulips (-326 ; -161) et `Salon` (-170 ; -83), artistes vivants ; de Gaulle et le mémorial Jean Moulin, sculpteurs morts en 2020 et 2013.
- **Photos** : Panoramax, liens dans la liste. Wikimedia a refusé presque toutes les demandes (429) ; les traits donnés de mémoire portent une `note`.

## Les deux palais d'après photos (26 déc., paquet v2)

Demande de Paul. Cotes et photos : `docs/details-champs.md`.

- **Petit Palais** : grand arc à trois ressauts, grille dorée cintrée, marches en éventail, groupes sculptés, colonnade à pots à feu, pavillons à toit bombé, dôme et lanterne derrière l'arc. Avant : petit porche, dôme trop bas de 7 m.
- **Grand Palais** : porche droit à colonnes entre deux massifs (avant : trois arches), attiques à cartouche et groupes, arc vert du transept, nef arrondie aux bouts, quadriges de bronze.
- **Maillage `champs-palais-fin`, `portee` 230** : chapiteaux, bases, denticules, balustres, joints et petites figures, écrits par `palais.py` dans `R.fin` ; au-delà le jeu ne les dessine plus. `lieu.mjs` les compte quand même partout.
- **`_flancs`** ne couvre plus ce qui est à moins de 3,2 m de la façade : les ailes du Petit Palais sont en retrait de 2,7 m, le mur percé du tour les cachait.
- **Reste** : les pylônes du pont (T562) masquent encore le milieu du Grand Palais vu d'en face.

**Mesures v2** : 2 000 400 octets (95 %), 59 200 triangles au pire sur 60 000 (dont le maillage à portée, que le jeu n'y dessine pas), 37 appels sur 40, textures 17,0 Mio. Il ne reste presque rien pour la suite du lieu.

**Non vérifié** : iPhone, temps d'image.
