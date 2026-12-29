# `paix` : début de la rue de la Paix (essai, T738)

Relevé : `docs/details-paix.md`. Enfant de `vendome`, porte (465 ; 555), cap 82,13°, cadre [440,515,550,665]. **Fermé (`horsJeu`)** : ni raccord ni `ZONES_PROTO`. Façades dessinées : n° 1, 3 et 5 (T739) ; le reste est le brouillon (T740).

Budget (v2) : 1 006 220 octets (747 695 téléchargés), 19 722 triangles, 13 appels pour le lieu, textures 23,8 Mio sur 24 : **plus de place pour une image**, T740 doit d'abord en rendre (la feuille des façades fait 1024 × 1280). Sans les bras des Capucines et de Casanova (B1085).

## Trois vues, hauteur de joueur (`cd client`)
- enfilade depuis la porte : `node test/lieu.mjs paix --vue 465.7,560,82`
- à 8 m, face au n° 3 : `node test/lieu.mjs paix --vue 469.3,618,172`
- à 4 m d'une devanture (n° 1) : `node test/lieu.mjs paix --vue 461.9,593.8,172`

## Les n° 1, 3 et 5 (T739, `tools/lieux/commun/facades_paix.py`)
- **Une image par façade** (`facades_paix_atlas.py`, 21 px au mètre environ, devantures plus fines) et un vrai relief : baies creusées de 0,30 à 0,45 m, encadrements, frontons, corniches, consoles. Deux maillages : `paix-fronts` (pierre, matière `t38-vitres`), `paix-fronts-fer` (balcons, `grille-fer`) ; aucun programme de dessin nouveau.
- **La fiche** : `style.facades_propres` (voir `fiche.md`). La construction refuse si les maisons ont bougé de plus de 0,3 m.
- **`remplace: vendome-loin`** : la silhouette lointaine de la place Vendôme passait devant les n° 1 et 3.
- **Essai** : `client/test/t739-paix.test.mjs` (travées, creux, hauteurs, voisins sans image commune, budget).
- **Limites** : retour du n° 1 sur les Capucines au brouillon ; sa porte est centrée sur la 4e travée, à 1 m environ du relevé ; ni buis au n° 5, ni souches de cheminée ; marche de seuil de 17 cm au n° 5 (le bord de l'aire arrête à 1,3 m du vantail).
