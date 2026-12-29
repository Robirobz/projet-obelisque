# Capucines : boulevard des Capucines et début du boulevard des Italiens (T800)

Relevé du 29 décembre 2026, premier jet (lieu `capucines`, hors jeu). Repère du lieu : y le long du boulevard depuis la porte (0 à 362 m), x en travers, négatif au nord, positif au sud. Axe droit, cap 40,17° dans le repère du jeu.

## Portes et cadre
- Entrée (507,0 ; 893,0), normale (0,764 ; 0,645), sur le bord de l'aire de `garnier`. La porte prévue (520 ; 904) tombait sur la chaussée mais 17 m au-delà de cette aire : reculée le long de l'axe.
- Sortie vers `montmartre` : (783 ; 1126), soit y 361, x 0.

## Dimensions (bordures de la Ville de Paris et emprises du relevé, précision de l'ordre de 0,5 m)
- Chaussée : 16,8 à 17,3 m (bordures à x -7,2/-9,0 et +8,4/+9,5).
- Trottoirs : environ 9 m de chaque côté.
- Façades à x -16,3/-17,5 (nord) et +17,5/+18,8 (sud), soit environ 35 m de façade à façade.
- Hauteurs à l'égout (BD TOPO) : 19 à 24,5 m en général (6 à 9 niveaux), un immeuble à 34,5 m (sud, y 289), 27,5 à 28 m au sud vers y 342-361.
- Travées et hauteurs d'étage : non mesurées.

## Arbres (Ville de Paris)
- Boulevard des Capucines : 32 platanes, hauteur médiane 15 m, circonférence 101 cm, un tous les 6 m, x -8,5 et +11.
- Boulevard des Italiens : 61 arbres (42 ptérocaryas, 17 micocouliers, 1 chêne, 1 toona), médiane 9 m, 84 cm, un tous les 6 m, x ±10.

## Mobilier
- Métro (hors bande ou derrière les portes) : bouches Rue de la Paix (25 ; -26), Rue Taitbout (-11 ; 379), Marivaux (10 ; 388). Un édicule Guimard (auteur mort en 1942) hors bande, au sud.
- Kiosques (OpenStreetMap) : (x -10 ; y 15), (15 ; 124), (-11 ; 241) ; colonne d'affichage (-11 ; 357).
- Arrêts de bus : (-9 ; 39), (-11 ; 268), (8 ; 216). 4 bancs, 40 points vélos dans le relevé.

## Vu sur les photos
Photos de rue Panoramax (Etalab 2.0), huit sphériques datées d'octobre 2026, vues en petit :
- grand café à l'angle avec de longs stores rouges et terrasse, colonne d'affichage à côté ;
- pierre blonde haussmannienne à balcons filants, combles gris ;
- un immeuble d'angle arrondi à coupole verte ;
- un grand immeuble blanc des années 1930 à angle arrondi et bandes horizontales ;
- un long front blanc à pignons et tourelles ;
- platanes jaunissants, passages piétons à chaque rue, terrasses serrées au nord comme au sud.
Aucune attribution de ces immeubles à une adresse n'a été vérifiée. Aucune photo Wikimedia Commons (erreur 429). Ni Google Maps ni Street View.

## Teintes (lues à l'œil, à confirmer)
- Pierre : (0,82 ; 0,76 ; 0,64). Blanc des années 1930 : (0,88 ; 0,87 ; 0,83). Zinc : (0,42 ; 0,45 ; 0,48). Coupole : (0,35 ; 0,55 ; 0,46). Stores du café : (0,62 ; 0,08 ; 0,07).
- Feuillages des ptérocaryas et micocouliers dans la fiche : estimés.

## Édifices (liste et état : `tools/lieux/capucines/notables.json`)
Dates et auteurs ci-dessous : de mémoire, non vérifiés.
- Ancien siège du Crédit Lyonnais, 19 boulevard des Italiens (W. Bouwens van der Boijen, mort en 1907) : libre.
- Palais Berlitz, ancien emplacement du pavillon de Hanovre (vers 1930, C. Lemaresquier, mort en 1972) : **œuvre peut-être protégée**.
- Pathé Palace, 2 boulevard des Capucines : réaménagement récent (R. Piano, vivant) : **protégé**, ne dessiner que la façade ancienne.
- Cinémas : UGC Opéra (34), Pathé (31) boulevard des Italiens.

## Limites du premier jet
- **Au raccord** : une façade de `garnier` ferme encore le boulevard entre y 15 et 35 (`garnier-murs`) ; `test/t715-murs` échoue sur `garnier > capucines` tant que `garnier` n'est pas rebâti avec ce pan ôté.
- Aire tenue à la main (boîtes dans la fiche), amorces de 20 à 35 m des rues latérales : Chaussée-d'Antin, Louis-le-Grand (amorce courte, environ 10 m), Michodière, Helder (8 m), Choiseul, Italiens, Taitbout, Gramont, Laffitte.
- Façades ordinaires, relief réduit (`style.relief` 1,5) ; aucune devanture, aucun monument dessiné ; terrasses vitrées basses du relevé retirées.
- Sources : OpenStreetMap (© les contributeurs, ODbL), Ville de Paris (ODbL), IGN BD TOPO (Licence Ouverte 2.0), Panoramax.
