# Boulevard Haussmann, côté Opéra (lieu `opera`)

## T559, `haussmann` coupé en deux (26 déc.)

`haussmann` était plein (v10 : 203 triangles, aucun appel, 0,3 Mio ; v12, sans les vélos cuits : 0,3 Mio). L'ouest garde le nom `haussmann` (v13 : Le Printanier, portes de `tronchet`, `havre` et `augustin`) ; l'est devient `opera` (v1 : Galeries Fayolette, leur Gourmet, l'arrière de l'Opéra, le futur siège de banque), enfant de `haussmann`. L'histoire d'avant : `haussmann.md`.

**La porte est à 223,9 m de l'origine du boulevard, (201,96 ; 1073,52)**, barrière basse rouge et blanche d'un trottoir à l'autre.
- Aucun grand magasin n'est coupé : au nord un immeuble ordinaire (205,1 à 236,6) entre Le Printanier (fini à 193) et les Fayolette ; au sud la boulangerie finit et le Gourmet commence (223).
- 232 m jusqu'à la porte de Tronchet, 245 m jusqu'à celle du Havre, 290 m jusqu'à celle de l'ouest (règle : 210).
- L'immeuble du nord est tout entier dans `haussmann` ; `opera` a en double ses faces de 220,9 à 236,6, là où l'on passe à son pied (sinon un mur arrêtait sans être dessiné). Mêmes triangles, mêmes teintes : rien ne se voit quand les deux sont là.

**Une seule construction, deux paquets** (`tools/lieux/commun/partage.py`, constructeur `partage`, champ `style.partage` de `haussmann`). Le boulevard se bâtit d'un tenant, lumière comprise, puis se répartit ; rien n'est redessiné.
- La vue lointaine de l'autre bout est faite de ses propres triangles, ceux qu'on voit d'où l'on peut être (`loin-opera-*` et `repli-*`). Ajouts : un prisme pour les troncs au-delà de 34 m, les bandes des passages piétons en couleur de sommet.
- Les feuilles vues au loin sont versées dans le maillage des arbres d'ici et n'en sortent plus : ouvert, l'autre lieu dessine les mêmes triangles à la même place. Un appel de moins par porte (celles de `augustin` aussi).
- Le sol est la même feuille entière des deux côtés. L'aile de l'Opéra vue de l'ouest est cuite en couleurs de sommet (pas de texture `opera` dans `haussmann`).
- `vcFlatP` est versé dans `vcFlat` : dans un lieu, c'est le même matériau sans la photo de la place. Un maillage par matière.
- `opera` a son atlas de grands magasins, 1024 × 624 (ce qui ne sert qu'au loin y est à moitié), et un atlas de façades sans les rangs vides.
- `opera` a `releve_de: "haussmann"` ; `augustin` (v7) voit `loin-opera-*` comme le reste du boulevard (`voisin.py`).
- **Bâtir** `haussmann`, `opera`, puis `augustin` à tout changement du boulevard. `havre` v10 et `tronchet` v14 n'ont pas été rebâtis : leurs vues du boulevard ne changent que par la découpe de quelques triangles.

**Rien de perdu** (`t559-raccord`) : 273 solides, 78 arbres, 141 meubles, 44 voitures garées (24 + 20) et 6 vélos à conduire (3 + 3, T563), comme en v12. `LANES` et `AI_CARS` inchangés. Vitrines à enfants : six à l'ouest, quatre à l'est (`enfants.ts`, `PORTE_X`). Une partie enregistrée à l'est reprend dans `opera` : on garde la position, pas le lieu.

**En ligne** : `proto` 4, comme `haussmann` ; `ZONES_PROTO` ne bouge pas. Un relais en place connaît ces positions par l'ancienne aire de `haussmann`.

**Mesuré** (`lieu.mjs`), avec ce qui reste sous le plafond :

| | Octets | Triangles au pire | Appels | Textures |
|---|---|---|---|---|
| `haussmann` v10 | 1 897 928 (reste 199 224) | 59 797 (203) | 40 (0) | 23,7 Mio (0,3) |
| `haussmann` v13 | 1 709 896 (387 256) | 48 683 (11 317) | 38 (2) | 21,6 Mio (2,4) |
| `opera` v1 | 1 485 792 (611 360) | 29 382 (30 618) | 22 (18) | 20,0 Mio (4,0) |

Téléchargé, en plus de la limite par lieu (1 600 000) : 1 277 959 et 1 111 183.

**À la caméra du jeu, les deux lieux ouverts près de la porte** (six vues, v10 puis v11 et `opera`, avant l'arrivée des vélos) : 36 à 72 appels devenus 38 à 83, 73 000 à 122 000 triangles devenus 64 000 à 133 000. Temps d'image non mesuré.

**Vite** (`t550-portes`) : à 8 et 14 m/s, dans les deux sens, de Tronchet, du Havre et de l'ouest, la porte est ouverte à temps, deux lieux au plus.

**Pas vérifié** : sur un iPhone ; la fluidité quand les deux paquets sont montés (deux feuilles de sol et deux atlas en mémoire).

**Reste (T559)** : siège de la Société générale vers (382 ; 1098), troisième magasin « Maison », commerces.
