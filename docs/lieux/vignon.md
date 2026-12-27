# Lieu `vignon`

## T589

Relevé et brouillon (27 déc.), `horsJeu` en attendant le raccord (T591). Relevé : `docs/details-vignon.md`. Fiche `tools/lieux/vignon/` : constructeur `croisee`, repère (81,3 ; 667,7) cap 106,2° (y le long de la rue Vignon), cinq boîtes : Vignon (deux), Godot-de-Mauroy, Mathurins, Sèze. La boucle se ferme par la rue Tronchet, qui est dans `tronchet`.

- **Porte** : rue des Mathurins (13,5 ; 951,3), vers l'est, parent `tronchet`, `proto` 9. Deuxième passage (bouche de la rue Vignon, vers (13 ; 891)) et lien `madeleine` (rue de Sèze) : T591.
- **Exception** `lieu/exceptions.mjs`, règle `catalogue` : la porte est à 16 m de celle du boulevard Haussmann ; attend le carrefour du moteur (T582). Ligne à retirer au raccord.
- **Paquet v1** (`lieu.mjs`) : 995 140 octets (47 %), 741 756 téléchargés (46 %), 24 933 triangles au pire (42 %), 21 appels (53 %), textures 16,1 Mio (67 %). Les 681 m tiennent dans un paquet ; restent environ 1,1 Mo et 35 000 triangles pour les commerces et les vues des voisins (au départ : 3 000 triangles, 11 appels et 150 Ko par porte).
- **Reste (T590)** : tous les commerces (`style.commerces`), lanternes en console, devantures inscrites, hôtels, vraies hauteurs de maisons (`fronts`), bouts fermés vus de près (aucune image regardée en jeu), vue lointaine depuis `tronchet` et `madeleine` (T591).
