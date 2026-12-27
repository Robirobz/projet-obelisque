# Lieu `vignon`

## T589

Relevé et brouillon (27 déc.), `horsJeu` en attendant le raccord (T591). Relevé : `docs/details-vignon.md`. Fiche `tools/lieux/vignon/` : constructeur `croisee`, repère (81,3 ; 667,7) cap 106,2° (y le long de la rue Vignon), cinq boîtes : Vignon (deux), Godot-de-Mauroy, Mathurins, Sèze. La boucle se ferme par la rue Tronchet, qui est dans `tronchet`.

- **Porte** : rue des Mathurins (13,5 ; 951,3), vers l'est, parent `tronchet`, `proto` 9. Deuxième passage (bouche de la rue Vignon, vers (13 ; 891)) et lien `madeleine` (rue de Sèze) : T591.
- **Exception** `lieu/exceptions.mjs`, règle `catalogue` : la porte est à 16 m de celle du boulevard Haussmann ; attend le carrefour du moteur (T582). Ligne à retirer au raccord.
- **Paquet v1** (`lieu.mjs`) : 995 140 octets (47 %), 741 756 téléchargés (46 %), 24 933 triangles au pire (42 %), 21 appels (53 %), textures 16,1 Mio (67 %). Les 681 m tiennent dans un paquet ; restent environ 1,1 Mo et 35 000 triangles pour les commerces et les vues des voisins (au départ : 3 000 triangles, 11 appels et 150 Ko par porte).
- **Reste (T590)** : tous les commerces (`style.commerces`), lanternes en console, devantures inscrites, hôtels, vraies hauteurs de maisons (`fronts`), bouts fermés vus de près (aucune image regardée en jeu), vue lointaine depuis `tronchet` et `madeleine` (T591).

## T590

Dessin d'après photos (27 déc.), paquet v2, toujours `horsJeu` (raccord : T591). Photos et corrections : `docs/details-vignon.md`, section « T590 ».

- **Commerces** : 135 devantures (131 commerces) dans `tools/lieux/commun/boutiques_vignon.py`, qui est aussi le constructeur du lieu (`paquet.constructeur`) : une ligne de `LISTE` par devanture fait l'enseigne, la boutique et sa place ; `python3 tools/lieux/commun/boutiques_vignon.py` récrit `style.commerces` de la fiche. Pièces et toile de `boutiques_boulevard.py` ; cinq objets de vitrine en plus (jambons, annonces, clefs, parapluies, timbres).
- **Notables faits** : la devanture de miel (Au rucher d'Antan : boiseries bleu canard, lettres et abeille dorées, pots sur fond d'alvéoles) ; l'ancienne confiserie (marbre gris, deux baies en plein cintre, sans nom) ; Expérience Europe à l'angle de la rue de Sèze ; les hôtels à façade sur rue (Équerre d'Or, Vignes, Sylvestre, Céladon, la Sèze, la Romancière).
- **Appels** : 21 → 20 avec les commerces. Un seul maillage texturé pour l'ombre et le soleil, en deux blocs à portée 200 m, et une nappe de glaces ; volumes et relief des devantures passent dans le mobilier, lui-même en deux blocs (`style.blocs`).
- **Coût** (`lieu.mjs`, v1 → v2) : 995 140 → 1 656 432 octets (79 %), 741 756 → 1 236 771 téléchargés (77 %), 24 933 → 52 428 triangles au pire (87 %), 21 → 20 appels, textures 16,1 → 22,3 Mio.
- **Budget du carrefour non tenu pour les textures** : 22,3 Mio contre 20 (dont 150 Ko à laisser à T591). La toile des commerces fait 1024 × 1120 : enseignes 619 rangées de 1024 texels, objets 258, fonds 183. Pour 20 Mio il faudrait 688 rangées : les enseignes seules en prennent 619 à leur taille lisible (28 et 22 texels de haut). Proposition : `vignon` à 22,5 Mio et `mathurins` (24 commerces) à 17,5, la somme du carrefour reste sous 88 Mio (le chiffre de `mathurins` n'est pas vérifié) ; sinon retirer les 24 fonds peints propres aux métiers (-0,9 Mio) et baisser les enseignes simples à 18 texels (-1,1 Mio), ce qui se verrait à 4 m. Appels (20 + 6 pour T591), triangles (52 428 + 3 000) et octets tiennent.
- **Limites** : les maisons gardent les hauteurs et les façades du brouillon ; entre deux commerces de la liste, le rez-de-chaussée ordinaire du brouillon (arcades, devantures teintées) ; pas de lanternes en console ; bouts fermés non regardés de près ; terrasses : quatre (Le Choisi, Le Phare d'Orient, Le Diamant, Sans Remords) ; l'hôtel de la Romancière a son nom sur un store de 5 m, petit à 8 m. Temps d'image non mesuré, rien vu sur un vrai iPhone.
- **Reste** : lanternes, hauteurs des maisons (`fronts`), façades d'étage d'après photos, bouts fermés, vue lointaine depuis `tronchet` et `madeleine` (T591), noms du jeu à vérifier un par un.
- **Essai** : `client/test/t590-vignon.test.mjs` (fiche : 130 devantures au moins, deux voisines jamais pareilles ; paquet : deux blocs à portée, une nappe de glaces, ni volumes ni relief à part).
