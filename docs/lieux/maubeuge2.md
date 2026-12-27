# Rue de Maubeuge, de s 304 à 678 (lieu `maubeuge2`)

Quatrième des six lieux (`maubeuge.md`), de la porte de `maubeuge1` (884,3 ; 1919,6) à celle de `maubeuge3` (1095,3 ; 2220,7). Relevé : `../details-maubeuge-sud.md`.

## T654, fiche et premier paquet (27 déc.)

**Hors jeu** (`horsJeu`) jusqu'au raccord avec `maubeuge1`, étape à part.

- Porte au bout réel de l'aire de `maubeuge1`, normale (0,476 ; 0,880) ; recouvrement de 3 m.
- `croisee`, repère au cap de la porte (61,6°) : deux boîtes, la seconde tournée de 11,6° à droite à partir de y 151 (axe mesuré sur les façades du relevé, 16 m).
- Hauteurs : `etages` immeuble par immeuble d'après la gouttière BD TOPO (`data.geopf.fr`, 27 déc., non commité), par crans de 3,1 m : écart de 1,6 m au plus visé, non comparé après construction. Deux immeubles impairs absents de la requête, pris au relevé.
- Chaussée : `style.profil` avec `axe` (rue en biais), couloir bus et vélo sans séparateur côté impair (tirets à 2,6 m), pictogrammes ; `grain_route` [0,08 ; 0,07]. Le profil ne couvre que la partie droite (y 8 à 161) : au-delà, les rives découpées par les baies ne tiennent pas 6 m d'un trait.
- Voitures garées à droite (côté pair), dans le sens du sud.
- `profil_rue.py` : ajout de `axe` et de la bordurette nulle ; paquet `fayette` rebâti, identique à l'octet.

**Mesuré** (`lieu.mjs maubeuge2 --neuf`, tout OK, aucun ATTENTION) : 1 041 588 octets (50 %), 777 878 téléchargés, 17 002 triangles au pire (28 %), 22 appels (55 %), 16,7 Mio de textures (70 %). Vues à la caméra du jeu : 27 à 62 appels, 44 000 à 96 000 triangles. Réservé à la vue lointaine de `maubeuge3` : 3 000 triangles, 11 appels (libres).

**Vu sur la planche** : rez-de-chaussée répétés (mêmes vitrines et arcades) ; un pignon beige nu vers le milieu ; vers la porte, le lointain manque (fragments flottants : `maubeuge1` n'est pas chargé ni raccordé) ; aucune ligne de couloir après le coude.

**Reste** : façades d'après photos et commerces, placette, square de Maubeuge, arbres comptés, marquages après le coude, bordures (6,1 m relevés entre elles contre 8 m avec la baie), raccord (`porte-maubeuge2` dans `maubeuge1`, vues lointaines, retrait de `horsJeu`).

**Pas vérifié** : hauteurs en jeu contre l'IGN, notables en jeu, carte, iPhone, temps d'image, suite de rendu.
