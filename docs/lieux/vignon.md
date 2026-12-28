# Lieu `vignon`

## T589

Relevé et brouillon (27 déc.), `horsJeu` en attendant le raccord (T591). Relevé : `docs/details-vignon.md`. Fiche `tools/lieux/vignon/` : constructeur `croisee`, repère (81,3 ; 667,7) cap 106,2° (y le long de la rue Vignon), cinq boîtes : Vignon (deux), Godot-de-Mauroy, Mathurins, Sèze. La boucle se ferme par la rue Tronchet, qui est dans `tronchet`.

- **Porte** : rue des Mathurins (13,5 ; 951,3), vers l'est, parent `tronchet`, `proto` 13. Deuxième passage (bouche de la rue Vignon, vers (13 ; 891)) et lien `madeleine` (rue de Sèze) : T591.
- **Exception** `lieu/exceptions.mjs`, règle `catalogue` : la porte est à 16 m de celle du boulevard Haussmann ; attend le carrefour du moteur (T582). Ligne à retirer au raccord.
- **Paquet v1** (`lieu.mjs`) : 995 140 octets (47 %), 741 756 téléchargés (46 %), 24 933 triangles au pire (42 %), 21 appels (53 %), textures 16,1 Mio (67 %). Les 681 m tiennent dans un paquet ; restent environ 1,1 Mo et 35 000 triangles pour les commerces et les vues des voisins (au départ : 3 000 triangles, 11 appels et 150 Ko par porte).
- **Reste (T590)** : tous les commerces (`style.commerces`), lanternes en console, devantures inscrites, hôtels, vraies hauteurs de maisons (`fronts`), bouts fermés vus de près (aucune image regardée en jeu), vue lointaine depuis `tronchet` et `madeleine` (T591).

## T590

Dessin d'après photos (27 déc.), paquet v2, toujours `horsJeu` (raccord : T591). Photos et corrections : `docs/details-vignon.md`, section « T590 ».

- **Commerces** : 135 devantures (131 commerces) dans `tools/lieux/commun/boutiques_vignon.py`, qui est aussi le constructeur du lieu (`paquet.constructeur`) : une ligne de `LISTE` par devanture fait l'enseigne, la boutique et sa place ; `python3 tools/lieux/commun/boutiques_vignon.py` récrit `style.commerces` de la fiche. Pièces et toile de `boutiques_boulevard.py` ; cinq objets de vitrine en plus (jambons, annonces, clefs, parapluies, timbres).
- **Notables faits** : la devanture de miel (Au rucher d'Antan : boiseries bleu canard, lettres et abeille dorées, pots sur fond d'alvéoles) ; l'ancienne confiserie (marbre gris, deux baies en plein cintre, sans nom) ; l'exposition (ex « Expérience Europe ») à l'angle de la rue de Sèze ; les hôtels à façade sur rue (Équerre d'Or, Vignes, Sylvestre, Céruléen, la Sèze, la Romancière).
- **Appels** : 21 → 20 avec les commerces. Un seul maillage texturé pour l'ombre et le soleil, en deux blocs à portée 200 m, et une nappe de glaces ; volumes et relief des devantures passent dans le mobilier, lui-même en deux blocs (`style.blocs`).
- **Coût** (`lieu.mjs`, v1 → v2) : 995 140 → 1 656 432 octets (79 %), 741 756 → 1 236 771 téléchargés (77 %), 24 933 → 52 428 triangles au pire (87 %), 21 → 20 appels, textures 16,1 → 22,3 Mio.
- **Budget du carrefour non tenu pour les textures** : 22,3 Mio contre 20 (dont 150 Ko à laisser à T591). La toile des commerces fait 1024 × 1120 : enseignes 619 rangées de 1024 texels, objets 258, fonds 183. Pour 20 Mio il faudrait 688 rangées : les enseignes seules en prennent 619 à leur taille lisible (28 et 22 texels de haut). Proposition : `vignon` à 22,5 Mio et `mathurins` (24 commerces) à 17,5, la somme du carrefour reste sous 88 Mio (le chiffre de `mathurins` n'est pas vérifié) ; sinon retirer les 24 fonds peints propres aux métiers (-0,9 Mio) et baisser les enseignes simples à 18 texels (-1,1 Mio), ce qui se verrait à 4 m. Appels (20 + 6 pour T591), triangles (52 428 + 3 000) et octets tiennent.
- **Limites** : les maisons gardent les hauteurs et les façades du brouillon ; entre deux commerces de la liste, le rez-de-chaussée ordinaire du brouillon (arcades, devantures teintées) ; pas de lanternes en console ; bouts fermés non regardés de près ; terrasses : quatre (Le Choisi, Le Phare d'Orient, Le Brillantin, Sans Remords) ; l'hôtel de la Romancière a son nom sur un store de 5 m, petit à 8 m. Temps d'image non mesuré, rien vu sur un vrai iPhone.
- **Reste** : lanternes, hauteurs des maisons (`fronts`), façades d'étage d'après photos, bouts fermés, vue lointaine depuis `tronchet` et `madeleine` (T591), noms du jeu à vérifier un par un.
- **Essai** : `client/test/t590-vignon.test.mjs` (fiche : 130 devantures au moins, deux voisines jamais pareilles ; paquet : deux blocs à portée, une nappe de glaces, ni volumes ni relief à part).

## T599

Maisons, lanternes et bouts (27 déc.), paquet v3, toujours `horsJeu` (portes : T591). Sources et ce qui a été regardé : `docs/details-vignon.md`, section « T599 ». Tout est dans `tools/lieux/commun/boutiques_vignon.py`, aucun fichier commun touché.

- **Maisons** (`MAISONS`, `maisons_de`) : le constructeur enveloppe `FA.rangee` et donne à chaque front des quatre rues ses propres maisons : 84 sur huit côtés, largeurs et étages des volumes bâtis de la Ville (jamais sous la corniche du relevé, dont le noyau dépasserait), un des trois dessins de l'atlas par maison d'après les photos (pierre blonde à balcons filants, enduit peint à persiennes, pierre grise à refends). Le deuxième ton de l'atlas passe à l'enduit blanc (238, 235, 228) pour ce lieu seul. Avant : les immeubles du relevé, dessin tiré au sort, et un seul immeuble de 209 m pour le côté est de la rue Vignon.
- **Rez-de-chaussée entre les commerces** : un vide de 6 m ou plus entre deux commerces de la liste, ou une maison sans commerce, devient un rez-de-chaussée de pierre à croisées avec sa porte (genre `c`) au lieu des devantures teintées du brouillon. Sous 6 m : la porte de l'immeuble et un mur, comme avant.
- **Lanternes** (`CONSOLES`, `lanterne`) : 29 des 35 consoles de la Ville, platine, bras de 1,5 m et vasque éclairée par-dessous, à 7,2 m, dans les blocs du mobilier. Les 6 autres tombent à plus de 2,5 m d'un front ou à moins de 0,6 m de son bout : non posées, non cherchées une à une.
- **Dalle beige de la vue (70 ; 668) vers l'est** : c'était le noyau nu de l'îlot au sud de la rue de Sèze, à son angle arrondi sur le débouché de la place de la Madeleine, que le relevé laisse sans front. Deux pans d'une travée percée (`FLANCS`). Vu aussi de (78 ; 676) vers le sud.
- **Coût** (`lieu.mjs`, v2 → v3) : 1 656 432 → 1 694 656 octets (81 %), 1 236 771 → 1 264 392 téléchargés (79 %), 52 428 → 56 386 triangles au pire (94 %, 3 614 libres), 20 appels inchangés, textures 22,3 Mio inchangées (plafond du lieu 22,5 ; `CARREFOUR.textures` non touché, somme du carrefour non mesurée : `mathurins` est en cours ailleurs). Restent aux portes : 6 appels, 3 614 triangles, 335 Ko.
- **Limites** : à la caméra du jeu on voit surtout les deux premiers étages, le changement des étages se lit de loin dans l'enfilade ; trois dessins seulement, donc ni la poste (s 212 est), ni l'immeuble de 1900 (s 103 ouest), ni les deux immeubles récents du bout nord de la rue Godot-de-Mauroy n'ont leur vraie façade ; balcons isolés et persiennes ne varient pas d'une maison à l'autre ; les lanternes n'éclairent pas la nuit. Temps d'image non mesuré, rien vu sur un vrai iPhone.
- **Non fait** : les noms du jeu n'ont pas été cherchés sur le web (131 noms). Deux à changer d'abord, de mémoire et sans recherche : « LA GAULOISE » (nom courant de brasserie) et « OYSHANA » (à une lettre d'une chaîne de mode). Les commerces non vus de T590 : aucune photo plus récente (voir le relevé). Bouts fermés (Sèze est, Godot nord et sud, Mathurins est) regardés sur des vignettes de 600 px seulement : façades à croisées et barrières, rien vu d'autre ; au bout nord de la rue Vignon, un immeuble de l'autre côté de la rue Tronchet montre un flanc nu au-dessus du vide tant que `tronchet` n'est pas chargé (T591). Rez-de-chaussée de pierre non regardés de près. Essai : les lanternes ne sont pas comptées dans le paquet.
- **Essai** : `client/test/t599-vignon.test.mjs` (table des maisons : huit côtés, pas plus de quatre façades pareilles de suite, trois hauteurs ; 35 consoles ; version du paquet).


## T603

Noms du jeu cherchés sur le web (27 déc.) : liste dans `docs/details-vignon.md`, section « T603 ». Neuf enseignes au nom déjà porté remplacées et l'angle de la rue de Sèze renommé « Exposition » (« Ikiru », sans devanture, corrigé au seul tableau) ; paquet v4, 1 695 600 octets sur 2 097 152.

## T605

Noms de T604 appliqués (27 déc.), paquet v5 : treize enseignes renommées, la poste en « POSTE », l'hôtel partagé avec `tronchet` passé sur une clef propre (`ceruleen`). Détail : `docs/details-vignon.md`, « T605 ».

- **Coût** (`npm run check -- --lieu vignon pepiniere`, v4 → v5) : 1 695 600 → 1 697 144 octets (81 %), 1 266 532 téléchargés (79 %), 56 386 triangles au pire (94 %) et 20 appels inchangés, textures 22,4 Mio (93 % ; 22,3 en v3, plafond du lieu 22,5).
- **Non vérifié** : dix des treize enseignes renommées non regardées en jeu ; nuit, temps d'image, iPhone ; aucun test de rendu ni vitest entier lancé.

## T607

Paquet v6, toujours `horsJeu` (lien `madeleine` à faire). Deuxième passage `vignon` à la bouche de la rue Vignon (13,5 ; 887,8) ; annexes `vignon-tronchet` (vide : 1 701 triangles de la rue Tronchet partent quand `tronchet` est montré, 12 solides ôtés) et `vignon-tronchet-vignon` (barrière). Le lot de platanes, 16 copies toutes dans la rue Tronchet ou le boulevard, est parti avec ses modèles : 18 appels. Mesuré : 1 687 624 octets, 57 398 triangles au pire (96 %), 22,4 Mio. Reste dans le paquet : le matériau `z-platane` et sa texture (0,08 Mio), plus lus. Détail et limites : `rues-liaison.md`, « T607 ».

## T672

Paquet v7, toujours `horsJeu`. Le front est de la placette suit `MAISONS` (`PLACETTE`, `boutiques_vignon.py`) : l'immeuble d'angle blond puis la poste, au lieu de deux maisons tirées au sort. Quand `tronchet` est montré, ce front au nord de la poste, et les toits et murs de fond des copies de la rue Tronchet, partent (`oter` de l'annexe) : `tronchet` y dessine les cinq commerces. `z-platane` et sa texture retirés. Mesuré : 1 632 232 octets, 57 473 triangles au pire (96 %), 18 appels, 22,3 Mio. Détail et limites : `rues-liaison.md`, « T672 ».

## T709 (28 déc.) : la porte de la rue de Sèze, sur la place de la Madeleine

**État : `vignon` v8, `madeleine` v8, `tronchet` v21, `royale` v27. Repris par T711 (plus bas) ; `vignon` reste `horsJeu`.**

- **Où elle est.** Le brief donnait (63,6 ; 655) : c'est la façade nord que la place dessinait droite, en y 662. Le relevé (cadastre et bordures de la Ville) met le front nord-est en y 672,7 et l'angle du front est en (64,5 ; 662,6) : la rue sort entre les deux. Porte en (64,5 ; 667,4), vers l'est.
- **La place change** (`tools/lieux/commun/seze.py`, appelé par `zones_royale.py`) : la dernière maison du front nord recule de dix mètres, de x 38,7 à la rue. La maison d'avant (x 14,2 à 38,7) garde son avancée en y 662 : le relevé la met aussi en y 672,7, mais la reculer rouvre la rue Tronchet (son front est commence en y 662). Traversée du nord et ses feux décalés de 8,5 m vers l'ouest ; traversée neuve à l'entrée de la rue.
- **Un propriétaire par morceau.** La place : le front jusqu'à x 48,5 (limite de maison des deux côtés) et le sol jusqu'au plan de la porte. `vignon` : tout le reste. Porte fermée, la place montre la rue avec ses propres façades (bout fermé, `garde`, aucune texture), au dessin 2 de son atlas : ses maisons blondes n'ont pas les balcons filants de `vignon`.
- **Commerces aux bouts fermés** (`aplats.py`, refait par T711) : panneau, glace et bandeau à la couleur de la vraie devanture, à sa place. Rue de Sèze depuis la place ; rue Vignon au sud de la couture depuis `tronchet` (`style.aplats_voisin`, 26 commerces), la limite connue de T672. Sans enseigne lisible.
- **Vue de la place depuis la rue**, place non chargée : annexe `vignon-madeleine` (239 008 octets, 3,57 Mio, 2 384 triangles, 7 maillages) avec le front ouest, l'église et les arbres. `voisin.py` : le bout fermé d'un voisin en `garde` n'entre plus dans sa vue lointaine.
- **Bouche** : `debouches` de la place sur les plans x 61 et x 41 ; boîtes d'aire du coin ; `style.mure` 1 et boîtes au pied des murs, la file de potelets devant les façades de la rue de Sèze est partie (79 potelets copiés, puis 39). `style.sieges` : les chaises des terrasses servent ; une terrasse de plus, celle du relevé rue Godot-de-Mauroy.
- **Au catalogue ouvert** (`horsJeu` ôté le temps des essais, puis remis) : le frein des barrières (`bord`, `shared/portes.ts`) cherchait le bord de l'aire en partant de 12 m derrière la porte, déjà dans les façades pour les deux portes de la rue Tronchet vues de `vignon` : la voiture tapait la barrière à 16 m/s. Il part maintenant du premier point de la rue ; les 30 autres portes ne bougent pas. Trois voitures garées de `tronchet` barraient la rue Vignon : `style.debouches`.
- **Une quatrième voisine à la Madeleine** : trois places seulement (T608), donc un paquet peut être demandé deux fois dans un trajet (`t550-portes` l'admet pour deux lieux au plus, un avant).
- **Masque** (`moteur.md`, « What is outside the picture ») : du coin nord-est, `tronchet` n'est plus dessiné.
- **Reste** : les cinq points laissés (devantures en aplat, bord d'aire invisible rue Vignon, frein à 1,7 %, trajets et vues non faits) sont traités ci-dessous.

## T711 (28 déc.) : bouts fermés, bouche de la rue Vignon, barrières

Mêmes numéros de paquets que T709 (jamais publiés) : `vignon` v8, `madeleine` v8, `tronchet` v21, `royale` v27. `vignon` reste `horsJeu`.

- **Devantures vraies aux bouts fermés** (`aplats.py`) : les commerces de `vignon` vus porte fermée sont construits par le même code que les autres (`Bout`, une `Devanture` appliquée sur le mur : soubassement, montants, porte, vitrine de la toile du lieu, reflet, enseigne). Les cinq de la rue de Sèze sont à la toile de `madeleine`, les deux de la porte (Exposition, Oyshana) avec leur enseigne et leurs fonds (`SZ.ENSEIGNES`, `SZ.PIECES`, 464 → 480 rangs ; à 496 le carrefour de la Madeleine passait ses 92 Mio de 17 Ko) ; de la rue Tronchet, quatre enseignes lisibles à la barrière (`style.enseignes_voisin`), les autres sans nom. Entre deux commerces, des croisées de pierre au lieu des rectangles bleus (`rez`).
- **Bouche de la rue Vignon** : l'aire est en huit boîtes qui vont jusqu'aux murs et à la barrière ; la placette au nord de la bouche se parcourt. Le bord que la voiture tapait à 10,6 m/s n'existe plus.
- **Ce que la barrière remplace** : les boîtes `ferme` de l'annexe `vignon-vignon` suivent les bacs et s'arrêtent au ras des vitrines (Éden Square) ; trop larges, elles emportaient le bas des vitrines, trop étroites, elles laissaient des éclats de haie en travers.
- **`t550-portes`, l'élan en biais** : au plus petit angle qui donne 20 m, et la liste des portes en biais est vérifiée : `vignon` 12 degrés rue des Mathurins et 50 rue Vignon (la rue y arrive à 65). Les autres, droit devant. Le témoin sans frein suit la vitesse le long de la normale (18 m/s au lieu de 20 à 50 degrés).
- **`bord` (`shared/portes.ts`)** : part de la porte, recule jusqu'à la rue (12 m au plus), puis va au bord. Les autres portes bougent de 5 cm au plus.
- **Frein de 1,7 %, « Tronchet, retour »** : la table des étapes était vieille. Le chantier de `tronchet` compte 2 030 étapes, dont environ 1 900 tirages au hasard pour placer 150 passants ; ce compte va de 1 205 à 1 956 selon la seule graine, pour les mêmes 34 maillages. `ETAPES` dit maintenant ce qui est mesuré (`tronchet` 2 030, `vignon` 2 258).
- **Masque** : vérifié par lancer de rayons sur les triangles livrés, aux bords et au milieu de la boîte, caméra à 1,5, 4, 5, 8, 9 et 14 m, porte fermée et ouverte : aucun point de la rue Tronchet n'est visible de là. Seule sa barrière l'est, et le masque ne la touche pas.
- **Essai** : `client/test/t711-bouts.test.mjs` (les quatre tombent avec les paquets et l'aire d'avant).
- **Coût** (`lieu.mjs`) : `madeleine` 59 504 triangles sur 60 000, 47 appels (exception de T709, inchangée), 21,6 Mio, 2 058 420 octets ; `tronchet` 55 218 triangles, 37 appels, 23,9 Mio, 1 823 252 octets.
- **Trajets** (sonde, paquets photos et personnages chargés, rendu logiciel, catalogue ouvert le temps de l'essai) : à pied Tronchet, Mathurins, Godot-de-Mauroy, Sèze, place : 0 arrêt, 0 choc, 131 appels et 235 446 triangles au plus. En voiture à 25 km/h (33 au plus), place, Sèze, Vignon, Tronchet : 0 arrêt, 0 choc, 114 appels, 211 524 triangles. En voiture de Tronchet à la place : arrivée, 131 appels, 208 456 triangles, 7 touchers du pilote automatique, tous à moins de 2,4 m d'un potelet, d'un feu ou d'une barrière de trottoir dessinés (croisement Mathurins et Godot, coins de la rue de Sèze et du passage de la place). À pied au ras des façades de la rue de Sèze : 136 appels et 308 952 triangles au plus, 4 arrêts contre une corbeille, des potelets ou le mur.
- **Limites** : les étages du bout fermé de la rue de Sèze restent au dessin de la place, plus clair et sans refends : la façade change à l'ouverture ; la vitrine de la poste (sud) n'a pas les mêmes affiches fermée et ouverte ; `madeleine` n'a plus que 496 triangles libres.
- **Non vérifié** : iPhone, temps d'image, nuit ; `regression`, `ab`, `perf`, `multi` et vitest entier non lancés.
