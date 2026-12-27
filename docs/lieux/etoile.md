# Place de l'Étoile (lieu `etoile`, T615)

Cotes : `docs/details-arc.md`, `docs/details-etoile.md`. Parent `georgev` (chaîne déclarée), **`horsJeu`** comme lui : raccord des vues à faire.

## Premier brouillon (27 déc.)

- **Constructeur `etoile`** (`commun/etoile.py`), une croisée de rues : aucun style ne couvre une place ronde, et `croisee` donne seule les boîtes tournées, les barrières de ville et la feuille de sol d'un seul tenant. Repère : origine à la porte (-1890 ; -3), y vers l'Arc (cap 180°).
- **Aire** : six boîtes tournées de 30° (disque de 127,5 à 132 m), la boîte des Champs, onze bouts d'avenue de 14 m fermés. Grilles des jardins sur les côtés du polygone. Là où une boîte mord un front, le mur devient un solide.
- **L'Arc** : volume simple au brouillon, refait par T617 (plus bas).
- **Sol** : une feuille de 512 × 736. Circulation automatique : aucune (voies communes à toute la carte), voitures garées en épis sur l'anneau.
- **Pour le raccord** : `voisin` chez `georgev`, `repli` ici, puis ôter `horsJeu`, puis `lieu.py --catalogue`. `ZONES_PROTO` à 10. Serveur : `LOIN` à porter à 2 500 (`details-etoile.md`).
- **Notables** : rangs 1 et 2 « à faire » (T615) : l'Arc, les hôtels des Maréchaux, la tombe, l'hôtel Landolfo-Carcano, le cinéma.
- **Reste** : façades de Hittorff, commerces, candélabres propres à la place (espacés 3 fois plus qu'en rue pour tenir le budget), écorce reprise du paquet `royale` (Poly Haven hors réseau).

## L'Arc de triomphe (T617, 27 déc., paquet v2)

- **Fichiers** : `commun/arc_etoile.py` (volumes, atlas, solides) et `commun/arc_etoile_figures.py` (cuit le relief des sculptures dans `figures/arc-etoile-relief.webp` et la saillie des groupes dans `figures/arc-etoile-groupes.png` ; à relancer seulement si une composition change, 30 s). Contrôle : `client/test/t617-arc.test.mjs`.
- **Volumes** aux cotes de `details-arc.md` : quatre piles, grande arche (14,62 m, clef à 29,19) et passage transversal (8,44 m, clef à 18,68) ouverts, socles, piédestaux, imposte qui rentre sous la voûte, archivoltes et clef, architrave, frise, corniche à modillons (saillie 1,5 m), attique à trente boucliers, couronnement à têtes et palmettes, voûtes à caissons à rosace (8 × 7 sous la grande arche, 5 × 6 sous les petites ; le vrai compte n'est pas suivi), noms gravés suggérés par des traits sans lettre sur les faces intérieures.
- **Un atlas de 1024 × 1024** sur deux maillages (au soleil, à l'ombre), comme l'arc du Carrousel : appareil à joints croisés, coulures sous l'architrave, et le relief cuit des sculptures. À 2048 × 1024 les textures du lieu passaient à 25,2 Mio (plafond 24) : l'atlas a été replié, les murs y sont à 53 texels par mètre, le bas des piles et les piédestaux à 128.
- **Sculptures, sans photo ni scan de l'Arc** : composées par le code à partir des figures et des scans libres déjà dans le dépôt (soldats du Carrousel, cavalier, figures drapées, génie ailé), d'après le souvenir des œuvres. Frise : une file de 22,4 m répétée six fois. Bas-reliefs : deux compositions (une bataille, des funérailles) pour les six panneaux. Renommées : une figure ailée par écoinçon, en miroir. Elles ressemblent par la masse et la pose, pas trait pour trait.
- **Quatre groupes en relief vrai** (Rude au nord-est, Cortot au sud-est, Étex côté Grande-Armée) : chacun est une nappe de 28 × 52 mailles à normales lissées, à la saillie de ses figures (jusqu'à 1,85 m), fondue dans le mur sur ses bords et habillée de son morceau d'atlas. **Ni niveaux ni noyau, contre la consigne, et pourquoi** : le premier essai (figures fondues puis réduites à 2 600, 1 100 et 200 triangles) donnait des éclats dès le niveau moyen, et quatre appels de plus ; la nappe n'a ni dos ni face cachée, ne change jamais de forme (aucun saut à surveiller) et ne coûte aucun appel.
- **Solides** : les quatre piles et les quatre piédestaux, `zone-palais` (la caméra n'y entre pas) ; on traverse à pied sous les deux arches.
- **Tombe** : dalle sombre bordée de bronze, trois lignes de bronze, bouclier rond et flamme en deux cartes croisées, dans les volumes du lieu.
- **Coût mesuré** (`lieu.py`, `lieu.mjs`) : paquet 1 193 956 → 1 509 248 octets (+315 292) ; textures 14,5 → 19,8 Mio ; appels du lieu 20 → 22 ; l'Arc fait 10 012 triangles (4 132 au soleil, 5 880 à l'ombre, dont environ 1 700 par groupe), le lieu au pire 35 895 → 45 647. Vues en rendu logiciel, avant → après : à 4 m du piédestal 35 appels et 63 607 triangles → 37 et 74 863 ; depuis l'avenue 41 et 79 299 → 44 et 90 467 ; côté Grande-Armée 52 et 97 081 → 55 et 108 081. Aucun temps d'image mesuré.
- **Reste, par ordre d'effet** : l'axe de la Grande-Armée est fermé par un long immeuble (pas de lointain d'avenue : à ouvrir avec le raccord) ; les modillons et les boucliers sont peints, sans volume ; les Renommées sont petites et sans trompette ; six bas-reliefs pour deux dessins ; de près, à la caméra du jeu, on ne voit que les piédestaux (les groupes commencent à 5,9 m).

## Limites

Cotes de l'Arc de mémoire sauf emprise et hauteurs ; monde plat ; aucune mesure de temps d'image, rien sur iPhone, jamais à plusieurs.
