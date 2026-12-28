# Les commerces de la carte : noms, tri, coût, ordre (T552)

Relevé du 26 décembre 2026. Bâtis : rue Tronchet (T553, `tronchet.md`), rue du Havre et abords de la gare (T557, `havre.md`), rue Royale et place de la Madeleine (T566, `royale.md`, `madeleine.md`) ; les autres à faire (T557). Règle : `enseignes.md`. Tableaux façade par façade : `details-royale-tuileries.md` (rue Royale, place de la Madeleine), `details-tronchet.md`, `details-haussmann.md` section 7, `details-havre.md`, `details-augustin.md`, `details-concorde.md`. Les deux grands magasins sont faits (T530).

## Ce qui est sûr, ce qui ne l'est pas
- **Qui est là** : OpenStreetMap, chargé les 25 et 26 décembre. La date de chaque ligne est celle du dernier passage noté sur le point ; plusieurs ont plus de deux ans.
- **À quoi ça ressemble** : photos Panoramax redressées sur le plan de chaque façade, avec des outils jetables. Sûr : Tronchet, Havre, est de la Madeleine (octobre 2026). Moyen : Haussmann, Augustin (février 2025). Vieux : rue Royale (novembre 2024), ouest de la Madeleine (juin 2024).
- **T570 (27 déc.)** : OSM relu (dates de 2026 pour les grands noms du boulevard), photos sphériques d'octobre 2026 au haut de la rue Tronchet : trois commerces de plus. Ailleurs sur le boulevard, rien de plus récent que février et juillet 2025. Guirlande, Tempérance et Ilvanelle : cherchés sur le web, aucun commerce du même métier trouvé ; registre non consulté.
- **Wikimedia Commons n'a pas servi** : le site a refusé nos demandes (erreur 429). Ni Google Maps ni Street View.
- **Rien vu** : boulevard Haussmann au sud entre s 290 et 440, bout nord-ouest de la rue Royale, arcades de Rivoli, intérieur du passage du Havre.
- Travaux et palissades vus sur les photos : ne pas les dessiner.

## Les noms
En **gras** : cherché sur le web et au registre des sociétés, aucun commerce du même métier trouvé. T553 a remplacé 48 noms qui ne changeaient qu'une lettre ou un son : au moins une syllabe diffère, et `t553-commerces.test.mjs` refuse un écart de moins de deux lettres, ou de deux sons (T571 : consonnes doubles, muettes, `c`/`k`, voyelles longues ramenées au même signe). T571 a changé trois noms qui sonnaient trop comme le vrai, ou en reprenaient l'emblème ; T574 les deux derniers. Les autres : registre seul, sans homonyme du même métier relevé, ou nom trop courant pour conclure (« Pain d'Épice »). **La base des marques de l'INPI refuse les robots : tout est à vérifier à la main** avant que le jeu rapporte de l'argent.

| Réel | Jeu | Réel | Jeu | Réel | Jeu |
|---|---|---|---|---|---|
| Maxim's | **Maximin's** | Minim's | Minimin's | Christofle | Christorelle |
| Lalique | **Laliane** | Bernardaud | Bernardouin | Saint-Louis | Saint-Lothaire |
| Bonpoint | Bon Pompon | Breitling | Breitwald | Marli | Marliane |
| Audemars Piguet | Audemont Piguel | Gucci | **Gucielli** | Villeroy & Boch | Villebois & Brosch |
| A.P.C. | A.P. Coton | Chanel | **Chanterel** | Dior | Diaurel |
| Daum & Haviland | Dauphin & Avilonne | Herbelin | Herberine | Iro | Irolie |
| Rolex | Rolvix | Wempe | Wemperlé | Ladurée | **Ladorinette** |
| Gérard Darel | **Gaspard Dentelle** | Vilebrequin | Grande Manivelle | Marina Rinaldi | Marina Rinelli |
| Massimo Dutti | Maximo Duetti | Ralph Lauren | Ralf Laurier | Lucas Carton | Lucas Carafon |
| Tesla | Tesselia | Samsung | Samsonnet | Fauchon | **Faucheval** |
| L'Écluse | L'Éclusette | Prunier | Prunelier | Caviar Kaspia | La Kaspienne |
| Mariage Frères | Mariage Cousins | Maison de la Truffe | Maison Truffier | LDLC | Eldélo |
| Leroy Merlin | Leroy Mage | Darty | Dartigo | Kenzo | Kenzaro |
| Decathlon | **Heptathlon** | Marella | Marellina | Figaret | Figarolle |
| Oysho | Oyshana | Kujten | Kujtali | Michel Cluizel | Cluzeraie |
| Saint James | **Saint-Corentin** | COS | Kozème | Petit Bateau | **Bambin Baleine** |
| Ikks Junior | Iksolo Junior | Jacadi | Jacadabra | Arthur | **Roi Artus** |
| Etam | **Étamine** | Aubade | **Sérénade** | Princesse tam.tam | Princesse Tic-Tac |
| Sabon | Savonine | Comptoir des Cotonniers | **Comptoir des Lainiers** | Marionnaud | Marionnette |
| Pain de Sucre | Pain d'Épice | Eres | Érénie | Carel | Carélise |
| Madura | Madurelle | Falconeri | Falconetta | La Bagagerie | La Sacocherie |
| Le Creuset | **Le Chaudron** | Palais des Thés | Palais des Tisanes | Bolia | Bolivelle |
| Bleu Forêt | Bleu Clairière | Rosa Clará | Rosa Clarence | Natalys | Natalune |
| Eden Park | Éden Square | Café Coton | Café Lin | Pret A Manger | Prêt à Grignoter |
| Venchi | Venchetto | JD Sports | Jadis Sports | Paul | Paulino |
| Bocage | Bosquet | bulthaup | Bultenhof | Pop Mart | **Pop Kermesse** |
| & Other Stories | & Other Tales | Adidas | **Adelias** | Zara | **Zarabelle** |
| Mango | Manguier | HEMA | **Helmia** | Caroll | Carolombe |
| Morgan | Morganelle | Orange | **Mandarine** | Flying Tiger Copenhagen | **Le Lynx Volant** |
| Krispy Kreme | **Croquignole** | Fnac | Frénac | Geox | Géodix |
| Dr. Martens | Dr Marteau | Burger King | **Burger Marquis** | Drinks&Co | Verres & Co |
| Le Pain Quotidien | Le Pain du Jour | Brasserie Mollard | Brasserie Morillard | KFC | Crousti-Bec |
| Starbucks | **Starbrick Coffee** | Okaïdi | Okili | FedEx | Fastex |
| Damart | Damarine | Payot | Payolette | GrandOptical | Grand'Optique |
| Aroma-Zone | Aroma-Sphère | Éric Bompard | Bomperche | La Vie Claire | La Vie Verte |
| Le Chat Bleu | Le Chien Bleu | Nicolas | **Nicodème** | Clarks | Clarkelin |
| Afflelou | Affleury | La Compagnie du Lit | **La Compagnie des Songes** | Renault | **Renaudot** |
| Voisin | Voisinage | Monoprix | **Monoprune** | Maison de la Literie | Maison de la Couette |
| Guerlain | Guirlande | Tempur | Tempérance | Ilva | Ilvanelle |
| Slowear | Le Temps Lent | Louis Pion | Pivoinet | Luca Faloni | Lucien Falaise |
| Café Lapérouse | Café des Amiraux | Smith&Son | Smythe & Daughter | Galeries Lafayette Gourmet | Galeries Fayolette Gourmet |
| Société Générale | **Société Généreuse** | Galeries Lafayette Maison | Galeries Fayolette Maison | H&M | **Henri & Mila** |
| Sephora | **Séphirine** | Bottega Veneta | Bottega Laguna | Uniqlo | **Unikoto** |
| Lindt | Lindemont | Nespresso | Nectarino | Fragonard | Fragolin |
| Apple Store | Reinette Store | Café de la Paix | Café de l'Entente | Lancel | Lancelot |
| Swatch | Tictoc | Camper | Campagnol | Intimissimi | Intimella |
| Manoukian | Malounian | Claudie Pierlot | Claudine Perlette | Amorino | Amandino |
| Pathé Palace | Cinéma Palatin | Paris Story | Paris Raconté | Le Chocolat Alain Ducasse | Le Cacaoyer |

Même commerce, même nom partout (Paulino et Prêt à Grignoter servent deux fois). Les indépendants, et les maisons au nom d'une personne peu connue, ont un nom inventé, donné dans les tableaux et cherché au registre des sociétés seulement. Banques et pharmacies : « Banque », « Pharmacie ».
Écartés, car déjà pris : Herbemont, Herbelune, Payotine, Bolinette, Morgane, Tempora, Maillon, Kenzou, La Malletterie, Damaris, Clerks, Burger Baron, Heima, Prêt à Goûter, Prêt à Croquer, Le Comptoir du Malt, Mariella, L'Échappée, L'Arceau, Le Mirador, Le Moussaillon.

## Les enseignes
`tools/lieux/commun/enseignes_rue.py` : un alphabet au trait, capitales et bas de casse, en trois genres (bâton, plume à empattements, penché), les enseignes (une ligne chacune : texte, fond, lettres, graisse, part du bandeau) et seize drapeaux à pictogramme de métier. `python3 enseignes_rue.py planche.png` les dessine ; la construction refuse des lettres sous 60 % du bandeau ou un trait sous 0,16.
- **Emblèmes à nous** : baleine, macaron, cadran, javelot, beignet, comète, lune, quartier de mandarine, grappe. Retirés à la relecture, trop près d'une forme déposée : voilier (T571), montagne, double chevron, carré orange. Interdits de même : couronne, losange, trois bandes, sirène, lettres croisées ou dos à dos, damier.
- Les teintes de la planche sont remontées à la main depuis les photos ; les mesures brutes sont dans les tableaux.

## Le tri
- **`royale`**. Vitrine profonde : Maximin's, Laliane, Bon Pompon, Rolvix, Gucielli, Chanterel, Ladorinette, Ralf Laurier. Enseigne propre : Minimin's, Christorelle, Bernardouin, Saint-Lothaire, Breitwald, Audemont Piguel, Dauphin & Avilonne, Joaillerie Montclar, Diaurel, Wemperlé, Maximo Duetti. Le reste en devanture teintée.
- **`madeleine`**. Vitrine profonde : Tesselia, Faucheval, La Kaspienne, Heptathlon. Enseigne propre : Le Sculpteur de Cacao, Moutardes Corvisart, Faucheval, Prunelier, Maison Truffier, Leroy Mage, Café Mirandole, Le Londinium, Figarolle, Oyshana. Le reste en devanture teintée.
- **`tronchet`**. Vitrine profonde : Bambin Baleine, Roi Artus, Étamine, Madurelle, Le Chaudron, Rosa Clarence. Enseigne propre : Café de la Colonnade, Cluzeraie, Saint-Corentin, Kozème, Jacadabra, Le Dimanche, Sérénade, Pierrot et Violine, Comptoir des Lainiers, Marionnette, Pain d'Épice, Érénie, Pierre Vaudelin, Carélise, Falconetta, La Sacocherie, Le Village du Temple, Palais des Tisanes, Bolivelle, Natalune, Éden Square, Venchetto. Le reste en devanture teintée.
- **`haussmann`**. Vitrine profonde : Zarabelle, Jadis Sports, Pop Kermesse. Enseigne propre : Les Thés de Rosalie, Bosquet, Manguier, Paulino, Guirlande, Venchetto, Adelias, Galeries Fayolette Gourmet. Le reste en devanture teintée.
- **`opera`** (fait, T569). Vitrine profonde : Fayolette Maison, Fayolette Gourmet. Enseigne propre : Henri & Mila, Étamine, Séphirine. Le reste en devanture teintée. Siège de banque : Société Généreuse.
- **`havre`**. Vitrine profonde : Helmia, Le Lynx Volant, Croquignole, Frénac, Burger Marquis. Enseigne propre : Paulino, Carolombe, Morganelle, Mandarine, Frénac, Buffet du Havre, À la Ville d'Alençon, Verres & Co, Grande Pharmacie, Brasserie Morillard, Starbrick Coffee. Le reste en devanture teintée.
- **`malesherbes`** (T584). Vitrine profonde : Tesselia, Pinson et Pinson, Maison Rozier, Nicodème, Octave Germain, Hôtel Faucheval, Vinvolt, franc panier, Capeline, La Nacre Noire. Les autres et leurs teintes : `details-malesherbes.md` ; lignes : `boutiques_malesherbes.py`.
- **`augustin`**. Vitrine profonde : Aroma-Sphère, Nicodème, La Compagnie des Songes, Renaudot, Caves Anselme. Enseigne propre : Damarine, Grand'Optique, Bomperche, Le Major Poivre, Le Chien Bleu, Brasserie Réglisse, Le Grand Triolet, Affleury, L'Arche Rousse, Maison de l'Anneau, Voisinage, Café Augustelle, Monoprune, Maison de la Couette, L'Escampille, Pharmacie. Le reste en devanture teintée.

## L'essai de trois devantures
Roi Artus, Étamine et Sérénade, rue Tronchet côté ouest, y 831 à 856, posées dans la page qui tourne ; rien n'en reste dans Git.
- **835 triangles pour 25 m** : une vitrine profonde à trois mannequins 243, cinq simples 80 chacune, une porte 10, un bandeau et son enseigne 12, un store 8, un drapeau 10. Les façades peintes et la terrasse inventée retirées au même endroit en comptaient 1 227 : **refaire une façade peut en rendre**, à condition d'ôter l'ancienne.
- Trois maillages de plus. Trois programmes de plus dans l'essai, parce que ses matières sont des copies ; T553 doit reprendre celles du jeu.
- Corrigé par T553 : **les lettres fines se perdent dès 8 m**, donner aux lettres au moins 60 % de la hauteur du bandeau ; **les trois boutiques montrent les mêmes robes**, il faut des pièces par métier (lingerie, enfant, cocottes, montres, pains, chocolats, flacons) ; un tronc ou un mât cache souvent l'enseigne, la répéter sur le store ou en drapeau ; fermer le jour entre le haut des vitrines et le bandeau.

## Le coût
Compté avec les pièces de l'essai (P 380 triangles, E 135, T 12), une enseigne de 256 × 32 texels (128 × 24 pour T), la moitié des silhouettes de T530, 0,136 octet par texel mesuré sur la planche compressée ; 30 octets par triangle est une **estimation**. Sans compter ce que rendent les façades ôtées.

| Lieu | P / E / T | Triangles posés | Feuille 1024 × | Mio | Octets | Marge du paquet : triangles, appels, Mio, octets |
|---|---|---|---|---|---|---|
| `royale` (fait) | 8 / 11 / 15 | voir `royale.md` | 1024 | 2.7 | 313 ko | 23 724, 10, 1.5, 481 924 (T566) |
| `madeleine` (fait) | 5 / 12 / 13 | voir `madeleine.md` | 1024 | 2.6 | 335 ko | 3 967, 1, 2.6, 108 628 (T566, boulevard et dôme compris) |
| `tronchet` (fait) | 6 / 22 / 24 | voir `tronchet.md` | 624 | 3.3 | 139 ko | 10 255, 1, 0.4, 330 352 (v15) |
| `haussmann` (fait) | 3 / 8 / 10 | voir `haussmann.md` | 384 | — | — | 5 289, 1, 0,1, 155 184 |
| `opera` (fait) | 2 / 3 / 1 | voir `opera.md` | — | — | — | 20 078, 15, 0.9, 431 108 (T569, siège de banque et Maison compris) |
| `havre` (fait) | 5 / 11 / 13 | voir `havre.md` | 416 | 2,3 | 107 ko | 1 192, 5, 4,1, 312 680 (v11) |
| `augustin` (fait) | 5 / 14 / 14 | voir `augustin.md` | 496 | — | — | 523, 4, 1,0, 25 732 (T570) |

Appels : 2 à 3 par lieu (une feuille par bloc de rue, une vitre) ; 0 sur le boulevard, où tout entre dans les maillages de T530. **Aucun programme nouveau.**

**Où le reprendre**
- `royale` et `madeleine` : `facade-m` est déjà à 256 × 512 (T556) ; le sol pèse 12 Mio contre 3,6 à 6,3 dans les quatre autres rues : le réduire rend plusieurs Mio, mais il est sous les yeux, à juger à la caméra du jeu.
- `augustin` (T570) : rangs vides de l'atlas des façades ôtés, triangles jamais vus retirés (`caches.py`), rez-de-chaussée à plat entre les commerces. `caches.py` sert à tout lieu plein.

**Téléchargement** : plus de plafond pour toute la carte (propriétaire, 26 déc., `louvre.md`, « Poids »), un par lieu : 2 097 152 octets, 1 600 000 téléchargés (`zones.md`, Budgets ; règle `budget-octets`). La colonne « Octets » est donc la seule contrainte ; le total n'est qu'affiché par `node test/lieu.mjs`. Estimations : 1,1 Mo pour les commerces des six lieux, 0,3 pour le découpage ci-dessous (sol et murs en double).

## Découper `royale` à la Madeleine
**Fait (T556), à y 443 et non 457 : `madeleine.md`.** La proposition d'origine :
- **`royale`** garde la rue, y 213 à 457 ; **`madeleine`** prend la place et l'église, y 457 à 662. Les maillages propres à la place et à l'église font déjà 27 467 triangles : deux paquets d'environ 30 000, moitié pleins, chacun avec sa feuille de façades.
- `madeleine` devient l'enfant de `royale` et le parent de `tronchet` : deux lieux chargés au plus, comme aujourd'hui.
- **Le prix** : l'église ferme la rue Royale, il faut sa façade sud en doublure dans `royale` (`voisin.py`), et la rue en doublure vue des marches. Place de la porte, règle `catalogue` et passage sans à-coup : à prouver avant de dessiner les boutiques. Tâche à part, avant les commerces de la rue.

**« Société Généreuse » : nom validé par le propriétaire le 27 déc.** (siège de banque du boulevard Haussmann, `opera`).

## Ordre conseillé (T557)
1. **Tronchet** : fait (T553). Prêt à Grignoter et Venchetto, au-delà de y 960, sont dans `haussmann` (T570).
2. **Havre** : fait (T557).
3. **Royale et Madeleine** : faits (T566). Aucune photo plus récente trouvée.
4. **Haussmann** (ouest) et **Augustin** : faits (T570) ; l'est du boulevard est T569, dans `opera`.
5. **Vendôme** : place et rue de Castiglione faites (T659, `vendome_decor.py` ; vitrines en volume T690, `vendome_vitrines.py` ; noms dans `details-vendome-commerces.md`) ; rue Saint-Honoré : à faire.

## amsterdam (T616, T618, T622, 27 déc.) : relevé ; 58 commerces dessinés (T622)

Ordre et position d'après OSM ; « vue MM/AA » : lu sur une photo (T618, vues de `details-amsterdam.md`), « OSM seul » : non vu. y en mètres depuis la porte côté gare. Noms : au moins deux sons d'écart à l'oreille, jugés à la main ; homonymes non cherchés, registre non consulté. Même nom qu'ailleurs pour les chaînes déjà nommées.

**Côté pair (nord-est)**

| y | Réel | Jeu | Source |
|---|---|---|---|
| 0 | Grand hôtel de Normandie | Grand Hôtel de Neustrie | OSM seul |
| -9 | La Ville d'Argentan (brasserie) | À la Ville d'Alençon | photo 10/26 de `details-havre.md` ; passée de `havre` à ce lieu (T668b), le mur étant à lui |
| 14 | La Poste | La Postille | OSM seul ; T668b : le vrai nom et ses couleurs étaient à l'écran. Jaune paille et bleu ardoise, aucun logo ; recherche web du 27 déc. : aucun commerce de ce nom trouvé, registre INPI à vérifier à la main |
| 26 | Okaïdi | Okili | vue 07/26 |
| 37 | King Jouet | Roi Joujou | vue 07/26 |
| 42 | Deskeo | Burelio (bureaux) | OSM seul |
| 54 | La Caravelle | La Caraque | vue 07/26 (tabac, store rouge) |
| 75 | Grand Hôtel du Havre | Grand Hôtel de l'Estuaire | vue 09/23, 07/26 (pierre, lettres dorées) |
| 81 | Pita Kebab | Broche du Coin | OSM seul |
| 89 | Hôtel du Calvados | Hôtel du Pays d'Ouche | OSM seul |
| 97 | Hôtel de Dieppe | Hôtel des Valleuses | OSM seul |
| 100 | Mélodie | Brasserie Fredon | vue 07/26 (brasserie, lettres rouges) |
| 107 | Hôtel Phileas | Hôtel Passepartout | OSM seul |
| 114 | Austin's Saint-Lazare | Hôtel Marlowe | OSM seul |
| 120 | L'Atlantique | La Lame de Fond | vue 07/26 (brasserie noire) |
| 124 | Éphèse, ERA | Milet, Agence Ligérienne | OSM seul |
| 183 | Pret A Manger (place, en retrait) | Prêt à Grignoter | OSM seul |
| 196 | Kiosque à journaux | Journaux | OSM seul |
| 205 | Hôtel de Genève (en retrait) | Hôtel du Lac Romand | OSM seul |
| 214 | Les Hirondelles (en retrait) | Les Bergeronnettes | vue 07/25 (angle y 214, store rouge et blanc) |
| 232 | Maison Dujardin | Maison Dupotager | OSM seul |
| 234 | GrandOptical ; Hainque-Perrin | Grand'Optique ; Copies Perrault | GrandOptical vue 07/25 ; l'autre OSM |
| 243 | Hôtel Opéra Deauville | Hôtel Lyrique Cabourg | vue 07/26 (store bleu) |
| 250 | Ultra | Extrême | OSM seul |
| 262 | Maxi destockage | Grand Déstock | OSM seul |
| 302 | Krys | Optique Prisme Bleu | vue 07/26 (bleu, angle de Milan) |
| 323 | La Belle Quille | La Jolie Quille | OSM seul |
| 326 | Pixou | Pixelou | OSM seul |
| 330 | Melina M Styliste | Coiffure Malina | OSM seul |
| 333 | Mikä | Lunettes Nika | OSM seul |
| 343 | Tim Pouce (deux vitrines) | Poucinet | vue 07/26 (pierre, lettres dorées) |
| 378 | Land&Monkeys | Terre et Singes | vue 07/26 (devanture bleu clair, nom non lu) |
| 392 | Saga des marques | La Geste des Griffes | OSM seul |
| 396 | Stock Griffes | Réserve Couture | OSM seul |
| 405 | R & S | Seigle et Raisin | OSM seul |
| 407 | La Dinette de Louis (angle de Liège) | Le Couvert de Léonce | OSM seul |

**Côté impair (la gare, puis sud-ouest)**

| y | Réel | Jeu | Source |
|---|---|---|---|
| 16 | 13 Dunkin' | Dunkerque Donuts | OSM ; rien sur la rue (gare) |
| 36 | Aux Merveilleux | Aux Meringués | OSM ; rien sur la rue (gare) |
| 57 | Starbucks | Starbrick Coffee | OSM ; rien sur la rue (gare) |
| 122 | Avis et Budget | Avril et Pécule (location) | OSM seul |
| 168 | Mini Market | Petit Marché | vue 07/26 |
| 179 | Club des Vapoteurs | Cercle des Vapeurs | OSM seul |
| 191 | 21 Pacha Kebab | Vizir Braise | vue 07/25 (rouge) |
| 195 | Pharmacie d'Amsterdam | Pharmacie | vue 07/25, 07/26 |
| 235 | Midoré | Miche Blonde | OSM seul |
| 247 | Bro's | Les Deux Cadets | OSM seul |
| 251 | Bai Wei | Palais Jadeline | OSM seul |
| 257 | Europe Audition | Audition Continentale | OSM seul |
| 273 | Europe Vision | Optique Continentale | OSM seul |
| 279 | Hôtel Exe Paris Centre | Hôtel Axe | vue 07/26 |
| 294 | 31 Pharmacie de l'Europe | Pharmacie | OSM seul |
| 311 | Sergio Bossi | Coiffure Silvio | vue 07/26 (rouge) |
| 318 | Optical Service | Service Lunettes | OSM seul |
| 323 | Yapoké | Poké Yama | OSM seul |
| 328 | Urbano Café | Café Citadin | OSM seul |
| 334 | Frichti | Fricassou | OSM seul |
| 341 | La Bonbonnerie | La Berlingoterie | OSM seul |
| 347 | 39 La Gavotte | Crêperie Passepied | vue 07/26 (crêperie) |
| 355 | Saga Des Marques | La Geste des Griffes | OSM seul |
| 362 | Promotion 7 | Rabais Neuf | OSM seul |
| 370 | Poké'up | Bol Levant | OSM seul |
| 379 | Entier | Complet | vue 07/26 (vert sombre) |
| 384 | Mister Garden | Monsieur Potager | vue 07/26 (store bleu) |
| 389 | Howard's | Chez Oswald | OSM seul |
| 392 | Millions Bijoux | Dix Mille Carats | OSM seul |
| 395 | cordonnier (sans nom) | Cordonnerie | OSM seul |
| 399 | Tabac Le Liège ; Demain Peut être (angle) | Tabac le Bouchon ; Un de ces Quatre | OSM seul |
| 411 | Le Kiosque de Paris | Journaux | OSM seul |

**Vus, absents du relevé** : y -5 pair, restauration rapide Burger King (09/23, « Burger Marquis » comme au `havre`) ; vers y 270 pair, matériel médical (nom lu en partie) → « Santé Confort » ; angle de Liège, banque (logo vert, 04/26) → « Banque » ; La Grande Récré (09/23) a laissé la place à King Jouet.

**Sans boutique** : aucune devanture vue sur le flanc de la gare (y 30–130) : les trois enseignes OSM y 16, 36, 57 sont sans doute à l'intérieur, à ne pas dessiner.

**Noms trop proches d'une grande marque, à changer (proposés, pas appliqués ; partout à la fois)** : Starbrick Coffee → « Le Grain Voyageur » ; Prêt à Grignoter → « Croque-Pressé » ; Grand'Optique → « Lunettes Grand Angle » ; Dunkerque Donuts → « Les Beignets du Phare » ; Roi Joujou → « La Toupie Folle ». Les trois premiers sont déjà en jeu ou retenus au `havre` et à `tronchet`.

**Dessiné (T622, `amsterdam.md`)** : 58 devantures de la fiche, 30 côté pair et 28 côté impair, dans l'ordre du tableau, réparties dans la maison qui les porte (les largeurs ne sont pas mesurées). **Pas dessinés** : les commerces des deux immeubles modernes (pair y 24–44, impair y 122 : leurs lignes de `BOUTIQUES` existent, le genre `v` ne les perce pas), l'agence et les copies (place prise), ceux de la place de Budapest en retrait, les kiosques, la banque de l'angle de Liège, les trois enseignes de l'intérieur de la gare.

**Noms changés par T622** (24, colonne « Jeu » ci-dessus à jour) : ceux qu'un commerce du même genre porte très probablement ailleurs (jugé de mémoire, non prouvé), remplacés par des noms plus inventés. Recherche web du 27 déc. sur 24 noms nouveaux, en quatre requêtes groupées : aucun commerce trouvé à ces noms ; une brasserie réelle à une lettre près a fait écarter un premier choix. La recherche groupée est peu fiable, les 34 autres noms n'ont pas été cherchés, le registre des marques non plus : **à vérifier à la main**. « Starbrick Coffee », « Prêt à Grignoter », « Grand'Optique », « Roi Joujou » et « Dunkerque Donuts » restent (décision de l'orchestrateur, T622).

**T660** : posés en plus Okili, Roi Joujou (pair y 25–41), Avril et Pécule (impair y 123,5–131,5) sous les immeubles modernes, et Prêt à Grignoter sous l'immeuble courbe de la place de Budapest : 62 devantures. Restent non dessinés : Burelio, Copies Perrault, l'hôtel et le café de l'îlot au nord de la place, les kiosques, la banque de l'angle de Liège.

## Rue d'Amsterdam haute et place de Clichy (T617)

OSM, relevé du 27 décembre 2026. **Façades et enseignes non relevées une à une** (brasserie et banques aperçues sur Panoramax). T621 : dessinés autour de la place et dans la rue à partir de 185 m (`commun/clichy.py`, `ENSEIGNES`) ; sous 185 m, rien encore (budget). Cherchés sur le web le 27 déc. (T621), aucun commerce du même genre trouvé : Brasserie Vauplaine, La Roxane, Petite Sicile, Librairie des Deux Rives, Mangoustan ; en une seule requête groupée, donc faible : Tabac de la Trinidad, Cercle de la Butte, Studios Tempo, Le Bal Minuit. Changés car ils existent : Rapido Burger (restauration rapide à Marseille), Le Chat Botté (dîner-spectacle), L'Entracte (nom de bar courant) ; leurs remplaçants (Burger Dare-Dare, Aux Sept Cailloux, La Récré Tardive) et tous les autres noms ne sont **pas cherchés** ; registre : à vérifier à la main. Non passés à `t553-commerces` (ils ne sont pas dans la fiche). Mètres depuis la rue de Liège.

### Droite en montant, depuis la rue de Liège

| Où | Métier | Réel | Jeu |
|---|---|---|---|
| 10 | banque | Crédit Agricole | Banque |
| 18 | vêtements | Passé Simple | Futur Antérieur |
| 24 | restaurant | Au 62 | Le Comptoir Rond |
| 24 | restauration rapide | Enfin ! | Tout de Même |
| 32 | épicerie | Carrefour Express | Croisillon Minute |
| 37 | vêtements | 1Pas2plus | Trois Pas Menus |
| 47 | café de travail | Hubsy | La Ruche à Tasses |
| 55 | vêtements | Crystal'S | Verre Bleu |
| 60 | vêtements | Sonia L | Nadège R |
| 65 | vêtements | Jay Collection | Atelier Pinson |
| 71 | vêtements | SV Collection | Maison Aubépine |
| 76 | restaurant | Chonbou | Le Bambou Doré |
| 106 | restaurant | Loyal | La Table Franche |
| 119 | maquettes | Au Pullman | Au Wagon-Lit |
| 128 | salon de thé | Xing Fu Tang | Perle de Lune |
| 132 | soins | Mïsa Thaï | Lotus Paisible |
| 140 | restauration rapide | O bun's | La Brioche Ronde |
| 146 | livres | Le Passé Composé | L'Imparfait |
| 173 | café | Le Parme | La Violette |
| 189 | boulangerie | Gabin dans le Pétrin | Léon sous la Farine |
| 196 | informatique | OrdiPhone Services | Répar'Mobile |
| 203 | ongles | Bar À Ongles | Le Vernis Gai |
| 227 | intérim | Saint-Lazare Intérim | Gare Emploi |
| 231 | garde d'enfants | Kangourou kids | Koala Gardes |
| 244 | épicerie | NOUS anti-gaspi | Rien ne se Perd |
| 293 | bar | Infinity Club | Le Cercle Huit |
| 302 | papeterie | Bureau Vallée | Plume & Trombone |
| 330 | café | Mia café | Café Lou |
| 338 | restauration rapide | Pleiku | Delta Bol |
| 359 | restaurant | Yakiochi | Braise Nippone |

### Gauche en montant

| Où | Métier | Réel | Jeu |
|---|---|---|---|
| 13 | bar | Brasserie Jaja | Brasserie du Canon |
| 16 | téléphones | PRC | Allô Réparation |
| 28 | restaurant | Cava | La Bulle Catalane |
| 33 | restaurant | Mitsumi | Le Pin Vert |
| 38 | restaurant | Mi Jia | Chez Nous Nouilles |
| 46 | opticien | Optic 2000 | Lunettes d'Or |
| 60 | hôtel | New Hotel Saint-Lazare | Hôtel de la Verrière |
| 117 | syndic | La boutique de copropriétés | Le Syndic Aimable |
| 164 | restaurant | Mi Tierra | Terre Natale |
| 170 | restauration rapide | ByCaliceAlto | La Grande Timbale |
| 173 | coiffeur | Sylvie | Coiffure Odette |
| 259 | café | Lets | Café Pourquoi Pas |
| 296 | herboristerie | Herboristerie de la Place Clichy | Herboristerie des Simples |
| 332 | menuiserie | Lapeyre | Portes & Croisées |
| 340 | courtier | Meilleurtaux | Le Bon Prêt |
| 352 | conseil | Aremis | Cabinet Orme |
| 374 | banque | CIC | Banque |
| 389 | boîte de nuit | La Fête | Le Bal Minuit |

### Autour de la place, du nord-est par le nord, puis l'ouest, le sud et l'est

| Où | Métier | Réel | Jeu |
|---|---|---|---|
| NE | kiosque | Kiosque de Paris | Kiosque |
| NE | journaux | (sans nom) | Journaux |
| N | brasserie | Brasserie Wepler | Brasserie Vauplaine |
| N | banque | LCL | Banque |
| N | journaux | (sans nom) | Journaux |
| NO | restauration rapide | Quick | Burger Dare-Dare |
| NO | bar | Break Time | La Récré Tardive |
| NO | livres | Librairie de Paris | Librairie des Deux Rives |
| NO | studios de sport | Episod | Studios Tempo |
| O | café | Le Cyrano | La Roxane |
| O | café | Le Petit Poucet | Aux Sept Cailloux |
| O | restaurant | Little Italy | Petite Sicile |
| S | banque | BNP Paribas | Banque |
| SE | jeux | Club Montmartre | Cercle de la Butte |
| E | restauration rapide | Pitaya | Mangoustan |
| E | restauration rapide | Dunkin' | Dunkerque Donuts |
| E | tabac | La Havane | Tabac de la Trinidad |
| E | pharmacie | Pharmacie Européenne | Pharmacie |

T661 : les mêmes noms par paires, au format que lit `t553-commerces` (écart d'au moins deux lettres et deux sons).

| Réel | Jeu | Réel | Jeu | Réel | Jeu |
|---|---|---|---|---|---|
| Crédit Agricole | Banque | Passé Simple | Futur Antérieur | Au 62 | Le Comptoir Rond |
| Enfin ! | Tout de Même | Carrefour Express | Croisillon Minute | 1Pas2plus | Trois Pas Menus |
| Hubsy | La Ruche à Tasses | Crystal'S | Verre Bleu | Sonia L | Nadège R |
| Jay Collection | Atelier Pinson | SV Collection | Maison Aubépine | Chonbou | Le Bambou Doré |
| Loyal | La Table Franche | Au Pullman | Au Wagon-Lit | Xing Fu Tang | Perle de Lune |
| Mïsa Thaï | Lotus Paisible | O bun's | La Brioche Ronde | Le Passé Composé | L'Imparfait |
| Le Parme | La Violette | Gabin dans le Pétrin | Léon sous la Farine | OrdiPhone Services | Répar'Mobile |
| Bar À Ongles | Le Vernis Gai | Saint-Lazare Intérim | Gare Emploi | Kangourou kids | Koala Gardes |
| NOUS anti-gaspi | Rien ne se Perd | Infinity Club | Le Cercle Huit | Bureau Vallée | Plume & Trombone |
| Mia café | Café Lou | Pleiku | Delta Bol | Yakiochi | Braise Nippone |
| Brasserie Jaja | Brasserie du Canon | PRC | Allô Réparation | Cava | La Bulle Catalane |
| Mitsumi | Le Pin Vert | Mi Jia | Chez Nous Nouilles | Optic 2000 | Lunettes d'Or |
| New Hotel Saint-Lazare | Hôtel de la Verrière | La boutique de copropriétés | Le Syndic Aimable | Mi Tierra | Terre Natale |
| ByCaliceAlto | La Grande Timbale | Sylvie | Coiffure Odette | Lets | Café Pourquoi Pas |
| Herboristerie de la Place Clichy | Herboristerie des Simples | Lapeyre | Portes & Croisées | Meilleurtaux | Le Bon Prêt |
| Aremis | Cabinet Orme | CIC | Banque | La Fête | Le Bal Minuit |
| Kiosque de Paris | Kiosque | (sans nom) | Journaux | Brasserie Wepler | Brasserie Vauplaine |
| LCL | Banque | (sans nom) | Journaux | Quick | Burger Dare-Dare |
| Break Time | La Récré Tardive | Librairie de Paris | Librairie des Deux Rives | Episod | Studios Tempo |
| Le Cyrano | La Roxane | Le Petit Poucet | Aux Sept Cailloux | Little Italy | Petite Sicile |
| BNP Paribas | Banque | Club Montmartre | Cercle de la Butte | Pitaya | Mangoustan |
| Dunkin' | Dunkerque Donuts | La Havane | Tabac de la Trinidad | Pharmacie Européenne | Pharmacie |
| Pathé Wepler | Cinéma Pénombre |   |   |   |   |
