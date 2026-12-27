# Gare Saint-Lazare — intérieur (`lazare`)

Lieu intérieur de la gare Saint-Lazare, **enfant de `havre`** (`parent: "havre"`, `sansPlace: 0`). On y entre depuis la cour de Rome par les trois travées centrales (6, 7 et 8) du corps bas de la façade sud. Fiche : `tools/lieux/lazare/fiche.json` ; constructeur : `tools/lieux/commun/lazare.py` ; spécification d'origine : `docs/details-lazare.md`.

## Repère et emprise

- Origine locale au nu extérieur de la façade sud (`d = -1,25 m`, travée 7) : `(-229,74 ; 1189,756)`, cap `126,54°` vers les voies (`y` local entrant, `x` local vers l'est).
- **Salle des pas perdus** (`y = 0,55..26,8`, largeur `70,8 m`, `69,2 × 25,8 m` marchables) : murs sud à 15 travées (3 ouvertes), murs est/ouest à boutiques rez-de-chaussée + mezzanine `+1` vitrée (décorative), charpente métallique Polonceau restaurée en acier gris-bleu clair, grande verrière zénithale translucide.
- **Deux trémies** (`x = ±6,4..±20,2`, `y = 9,6..20,6`) vers le niveau `-1` (décoratif) : escaliers mécaniques croisés en inox, vitrines et bandeau `GALERIE COMMERCIALE -1`, garde-corps vitrés et main courante inox. Un solide plein par trémie empêche d'y tomber.
- **Quai transversal** (`y = 26,8..40,4`) : poutre portique allégée, plafond à caissons ivoire lumineux, **grande horloge monumentale ronde double face** (16 pans, chiffres romains XII/III/VI/IX, axe entièrement dégagé depuis la porte), deux grands tableaux de départs suspendus, signalétique directionnelle (`← VOIES 1 – 12`, `VOIES 13 – 24 →`, `M MÉTRO ↓`, et `↑ SORTIE COUR DE ROME` au-dessus des portes sud), bancs en bois (24 sièges jouables), piano droit public, bornes libre-service, et ligne de portiques automatiques à `y = 40,4`.
- **Halles et voies** (décor au-delà des portiques, `y = 40,9..116,0`) : 5 quais béton à bande podotactile jaune, 10 voies ferrées, butoirs rouges, 3 rames modernes originales (livrées bleu nuit, carmin et émeraude, sans marque ni logo), 4 halles vitrées en berceau brisé ouvertes au nord sur le vrai ciel parisien.

## Raccord avec `havre` v14

- Dans `havre` v14 (`tools/lieux/commun/raccord_lazare.py`) :
  - Les vitrages des travées 6, 7, 8 (21 triangles à `d = -0,75`) et le panneau reflet d'immeuble (`d = 17,50`, 2 triangles) sont extraits de `havre-verre` vers `loin-lazare-verre`.
  - `porte-lazare` : trois barrières rouges et blanches de `3,5 m` (156 triangles, `vcFlat`) posées au seuil des embrasures (`y_local = 0,08`, hors de l'aire marchable de `havre`).
  - **T668b** : `raccord_lazare.py` tourne dans la construction de `havre` (`style.lazare`, v17) ; `rasante` 0,31 : du nord de la cour du Havre la salle cède sa place à la rue d'Amsterdam (`moteur.md`, « Chained zones »).
- À l'ouverture de `lazare`, `remplace: ["zone-havre-loin-lazare-verre"]` retire le vitrage des trois baies d'entrée et le miroir intérieur ; `repli: ["repli-sol", "repli-volumes"]` est masqué tant que `havre` est chargé.
- `porte` (côté `lazare`, `y_local = -3,45`) n'apparaît que dans un essai autonome hors chaîne.

## Enseignes et matériaux

- **Aucun programme de shader nouveau** (`0` écart) : réutilisation stricte de `sol`, `t38-vitres`, `nappe-eau`, `vcFlat`, `vcMetal`.
- **Atlas unique `1024 × 1024` (WebP)** avec police `DejaVuSans-Bold` (accents et flèches natifs, ajustement automatique de taille) : pierre appareillée, plafond à caissons, 8 grandes vitrines `256 × 176` (`PAULINO`, `STARBRICK`, `CROQUIGNOLE`, `PHARMACIE`, `FRÉNAC`, `MANDARINE`, `HELMIA`, `LYNX VOLANT`), 4 kiosques (`BILLETTERIE`, `PRESSE`, `FLEURS`, `CAFÉ DU QUAI`), tableau de départs contrasté, signalétique et cadran d'horloge. Aucune marque réelle ni logo ferroviaire.
- **Sol granit `512 × 768`** peint directement sans le motif procédural diagonal `grand` (`masque` neutre), avec bandes de guidage, joints doux, ombres des fermes et rayons de soleil passant par les trois portes ouvertes.
- **Orientation des textures** : `_pane` aligne automatiquement l'axe `u` sur le vecteur droite du spectateur (`(-ny, nx)`), évitant tout texte en miroir sur les murs est/ouest et les parois des trémies.

## Mesures (`lieu.mjs`)

| Paquet | Octets | Téléchargés | Triangles au pire | Appels | Textures | Passants | Sièges |
|---|---|---|---|---|---|---|---|
| v1 | 475 512 (23 %) | 354 647 (22 %) | 5 315 (9 %) | 8 / 40 (20 %) | 7,7 Mio / 24 (32 %) | 133 | 24 |

## Limites connues

- Niveau `-1` (métro / galerie commerciale basse) et mezzanine `+1` purement décoratifs (simulation plate à `SLAB_H = 0,10`).
- Entrée centrale unique (travées 6-7-8) ; les accès latéraux cour du Havre / rue d'Amsterdam ne sont pas ouverts en v1.
- Éclairage de nuit, temps d'image sur téléphone, essai multijoueur et rendu iPhone non testés.
