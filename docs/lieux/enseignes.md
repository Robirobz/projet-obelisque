# Les vrais commerces, sous un nom proche

Décision du propriétaire (26 déc.), après les grands magasins du boulevard : « pour chaque emplacement, on fasse des recherches réelles sur les magasins qui y sont actuellement et qu'on mette l'équivalent en charte graphique, en logo approximatif, pour avoir une version de Paris au plus proche de ce qui est possible ». Vaut pour tout lieu nouveau et pour les lieux déjà faits. Modèle : T530 (`haussmann.md`, `details-haussmann.md` section 6).

## Le relevé (étape b)
- **Qui est là** : `shop`, `amenity`, `tourism`, `office`, `name` et `brand` du relevé OpenStreetMap, avec l'adresse et la date de la donnée ; recoupés par des photos de moins de deux ans (Panoramax, Wikimedia Commons, Mapillary) et par le site du commerce. Un commerce fermé ou changé : prendre l'actuel. **Ni Google Maps ni Street View.**
- **Un tableau par lieu** dans `docs/details-<nom>.md` : position et longueur de façade, métier, nom réel, nom du jeu, teintes mesurées (devanture, store, lettres, lumière), forme et place de l'enseigne, ce que montre la vitrine, source et date. Les vrais noms ne sont écrits que là : ni dans le jeu, ni dans le code, ni dans un nom de fichier ou d'essai.
- **Trier** : devant les vues principales et les plus connus, enseigne et vitrine propres ; les autres, métier et couleurs justes avec un nom court ; le reste, devanture ordinaire à la bonne teinte.

## Le nom et le dessin
- Un nom **proche mais différent**, qu'on reconnaît par clin d'œil (« Galeries Fayolette », « Le Printanier »). Chercher sur le web qu'aucun commerce ne le porte ; le registre INPI refuse les robots, donc noter « à vérifier à la main ».
- **Reprendre** : couleurs, matière de la devanture, proportions et place de l'enseigne, genre de lettres (fines, grasses, à empattements), éclairage, ambiance de vitrine.
- **Dessiner nous-mêmes** lettres et emblème. Jamais le vrai nom, le vrai logo, un décalque, un monogramme ou un motif déposé identique, un slogan, un personnage, une vraie affiche, ni un produit copié.
- **Un petit commerce indépendant ou au nom d'une personne** n'est pas une marque connue : garder métier et couleurs, avec un nom tout à fait inventé.
- Jamais de moquerie ni de texte qui nuise au vrai commerce. Écoles, lieux de culte et de soin, ambassades : aucun détournement, un nom de métier neutre (« Pharmacie », « Banque ») suffit.
- Un même vrai commerce a le même nom partout : regarder d'abord `commerces.md` et la liste d'`enseignes.py`.
- La mention « enseignes inventées, sans lien avec des marques existantes » reste au README. Une imitation peut être contestée même avec un autre nom : à revoir si le jeu rapporte un jour de l'argent, ou si un commerce le demande (l'enseigne se retire en changeant une ligne).

## La fabrication (étape c, sujet 2)
- Noms déjà choisis, tri et coût par lieu : `commerces.md` (T552).
- `enseignes_rue.py` (enseignes des rues, bas de casse), `enseignes.py` (lettres, emblèmes), `devantures.py`, `silhouettes.py`, `store`, `auvent`. Aucun programme de shader nouveau ; toutes les enseignes d'un lieu dans une même feuille d'atlas ; une enseigne est un rectangle, pas des lettres en volume.
- **Pièces toutes faites (T553)** : `boutiques.py` (une ligne de `BOUTIQUES` par commerce : métier, rang, teinte, enseigne, porte, store, drapeau, terrasse), `pieces_vitrine.py` (65 objets et 16 fonds, rangés en 33 métiers dans `METIERS`), `enseignes_rue.py`. La fiche dit où, `style.commerces` (`fiche.md`). Un nouveau métier : une ligne dans `METIERS`, ses objets dans `PIECES`. T557 y ajoute bazar, beignets, disques et livres, téléphones, grillades, tables, brasserie, banque, bottines (18 objets, 7 fonds) ; `faste=True` : brasserie de 1900, piles de mosaïque, marquise et banc d'huîtres. B980 : 21 objets, 3 fonds et 13 métiers de quartier (`fleurs`, `primeur`, `epicerie`, `cave`, `laverie`, `animaux`, `voyages`, `motos`, `agence`, `emploi`, `cles`, `outils`, `billard`), sans un mot ni une marque ; une pièce plus large que sa glace y est réduite (moto et billard font 2 m) : donner alors `porte` 0, pour une seule glace.
- **Boulevard (T570)** : `boutiques_boulevard.py`, `style.boulevard` à côté de `commerces` : ses enseignes et objets, quatre façades à part (`FACADES`), un seul maillage texturé pour les deux côtés de la rue (la face au soleil reçoit la normale de l'ombre), et des panneaux plats pour les lieux voisins (`du-voisin-commerces`, `voisin.py`). `style.rdc_plat` garde le rez-de-chaussée peint entre les commerces.
- **`boutiques_avenue.py` (T616)** : les commerces de l'avenue des Champs-Élysées, une ligne par commerce et par enseigne, sur les pièces et les métiers existants.
- **`boutiques_georgev.py` (T624)** : ceux du lieu `georgev`, même principe ; les commerces déjà nommés ailleurs y gardent leur enseigne.
- **`boutiques_rondpoint.py` (T625)** : les commerces du Rond-Point, posés par point sur des murs en biais (`[[x, y], longueur, clef]`).
- **`boutiques_est.py`, `siege_banque.py` (T569)** : façade de grand magasin à marquise et à bannières, siège de banque ; `LOIN` met un nom en grand sur l'entresol quand on ne voit la boutique que de 30 m. Clef de fiche : `style.commerces_est`. **`boutiques_garnier.py` (T622)** : les lignes d'un lieu ajoutées aux tables à l'import, sans toucher `boutiques.py` (aucun autre paquet périmé).
- **Commerces décrits par la fiche (T651)** : `commerces_fiche.py`, clef `style.boutiques` { clef : métier, rang, bois, `nom` ou `ens`, teintes, lettres, store, drapeau }. Un lieu neuf n'ajoute plus de ligne à `BOUTIQUES` ni à `RUE` (plusieurs lieux se bâtissent en même temps) ; une clef commune se nomme toujours dans `style.commerces`. Un store demande un nom ; une clef déjà prise par un autre dessin arrête la construction.
- Un **mât** du relevé peut tomber devant un nom : l'essai `t553-commerces` le voit à moins de 1,5 m du mur ; le glisser entre deux boutiques (`mats_cap`).
- Vitrines profondes (1,3 m) pour 3 à 10 commerces par lieu, les autres à 0,9 ou 0,6 m. Deux voisines jamais pareilles.
- Les vitrines blanchissent côté soleil : fond soutenu derrière des objets clairs. Un commerce à drapeau garde 55 cm libres de chaque côté du nom.
- Se lire à 8 m à la caméra du jeu, jamais à l'envers ni coupée par un store ou une porte.
- Budgets inchangés : par paquet (téléchargement compris) et par vue, sans total pour la carte (propriétaire, 26 déc. ; `zones.md`, Budgets). Ce qui s'ajoute se reprend ailleurs.
