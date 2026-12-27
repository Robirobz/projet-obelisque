# Place de l'Étoile (lieu `etoile`, T615)

Cotes : `docs/details-arc.md`, `docs/details-etoile.md`. **`horsJeu`** : attend son parent `georgev` et le raccord.

## Premier brouillon (27 déc.)

- **Constructeur `etoile`** (`commun/etoile.py`), une croisée de rues : aucun style ne couvre une place ronde, et `croisee` donne seule les boîtes tournées, les barrières de ville et la feuille de sol d'un seul tenant. Repère : origine à la porte (-1890 ; -3), y vers l'Arc (cap 180°).
- **Aire** : six boîtes tournées de 30° (disque de 127,5 à 132 m), la boîte des Champs, onze bouts d'avenue de 14 m fermés. Grilles des jardins sur les côtés du polygone. Là où une boîte mord un front, le mur devient un solide.
- **L'Arc** : volume simple (quatre piles solides, deux arches percées, entablement, attique), sur le matériau de couleurs de la place. Ni relief, ni frise, ni bouclier.
- **Sol** : une feuille de 512 × 736. Circulation automatique : aucune (voies communes à toute la carte), voitures garées en épis sur l'anneau.
- **Pour le raccord** : quand `georgev` est poussé, mettre `parent` « georgev », `porte` -2, `fermeture` « barriere », `voisin`/`repli`, ôter `horsJeu`, puis `lieu.py --catalogue`. `ZONES_PROTO` à 10. Serveur : `LOIN` à porter à 2 500 (`details-etoile.md`).
- **Notables** : rangs 1 et 2 « à faire » (T615) : l'Arc, les hôtels des Maréchaux, la tombe, l'hôtel Landolfo-Carcano, le cinéma.
- **Reste** : décor de l'Arc, façades de Hittorff, commerces, candélabres propres à la place (espacés 2,4 fois plus qu'en rue pour tenir le budget), écorce reprise du paquet `royale` (Poly Haven hors réseau).

## Limites

Cotes de l'Arc de mémoire sauf emprise et hauteurs ; monde plat ; aucune mesure de temps d'image, rien sur iPhone, jamais à plusieurs.
