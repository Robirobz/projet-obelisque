# Leaderboard en base (T706) : plan

Propriétaire, 27 et 28 déc. : une vraie base pour les records absolus ; la table s'appelle `leaderboard` ; le solo compte aussi ;
on repart de zéro, sans reprise de l'historique. Rien n'est encore codé. Une fois fait, les règles passent dans
`docs/domaines/reseau.md` et ce fichier est supprimé.

**Pourquoi.** Le tableau actuel (`shared/records.ts`) vit dans la mémoire du serveur, perdue à chaque sommeil ou redémarrage. Les
téléphones le lui rendent : absents, les records manquent ; et chacun peut y glisser un faux temps au nom d'un autre, ineffaçable.

**Base.** Postgres chez Neon, offre gratuite, Francfort (proposé, à confirmer) : elle s'endort mais garde ses données. Écartés :
Postgres gratuit de Render (supprimé après 30 jours, plus 14 de grâce), Supabase (en pause après une semaine calme), fichier ou SQLite
(pas de disque sur l'offre gratuite de Render). Paquet `pg` ordinaire, pour pouvoir déménager.

**Table `leaderboard`.** `id`, `epreuve`, `pseudo`, `secondes`, `cree_le`, `annule` (faux par défaut). Une ligne de plus quand un joueur
bat son propre temps ; le tableau est le meilleur temps non annulé de chaque pseudo, trois par épreuve. Annuler un faux temps fait
remonter le suivant. Ni adresse IP ni compte.

**Serveur.** Seul à parler à la base ; il lit au démarrage, garde le tableau en mémoire et n'écrit que les nouveaux temps.
- `GET /leaderboard` : le tableau. `POST /leaderboard` : un temps (épreuve, pseudo, secondes). Mêmes contrôles qu'aujourd'hui
  (`cleanName`, `PLANCHERS`), origine admise (`origineAdmise`, plus CORS), cadence par adresse, corps de taille bornée.
- Le message `rec` ne sert plus qu'à montrer le tableau en direct aux joueurs connectés ; reçu d'un téléphone, il est ignoré.
- Base absente ou en panne : le jeu continue, le serveur réessaie, et un temps n'est confirmé au téléphone qu'une fois écrit.
- Sans `DATABASE_URL` (local, essais) : en mémoire.

**Page, solo et multi par le même chemin (HTTP).**
- À l'ouverture, `GET /leaderboard` remplace l'appel à `/health` : il réveille le serveur et rapporte le tableau.
- À l'arrivée d'une épreuve, le temps est envoyé s'il peut entrer au tableau. Sans réponse (hors ligne, serveur endormi), il attend sur
  le téléphone et repart plus tard, jusqu'à confirmation. Le jeu n'attend jamais.
- Le tableau reçu remplace celui du téléphone, sans mélange : un temps annulé disparaît partout.
- Pseudo en solo : aujourd'hui il est vide. JOUER reste immédiat ; le dernier pseudo validé sert s'il existe, sinon une petite carte le
  demande au premier temps qui entre au tableau, après l'arrivée, avec une suggestion.
- L'artefact ne joint aucun serveur : il reste sans leaderboard. Seule la page GitHub Pages compte.

**Départ à zéro.** Table vide ; `obelisque.absolus` est effacé des téléphones et les anciens records personnels, toujours affichés, ne
sont pas envoyés.

**Contre la triche (proposé le 28 déc., à confirmer) : la trace.** Le temps seul ne se vérifie pas, le trajet si.
- Pendant une épreuve, le téléphone note sa position deux fois par seconde, en mémoire. La trace (1 à 2 Ko, estimé) part avec le temps,
  après l'arrivée, et seulement s'il peut entrer au tableau : rien de plus pendant le jeu.
- Le serveur la relit avec les règles de `shared/` : départ, passages dans l'ordre (tour complet et ligne, étoiles, tours de piste),
  arrivée, ni saut ni vitesse au-delà de ce que permet le véhicule, les skis ou la course, durée égale au temps annoncé (pénalités du
  biathlon à part). Marges à régler sur de vraies parties : un joueur honnête ne doit jamais être refusé.
- Trace gardée avec la ligne (colonne `trace`) pour juger un temps douteux ; jamais publiée ; identique à une autre, refusée.
- Origine stricte (idée du propriétaire, 28 déc.) : en ligne, seule la page `guillim.github.io` peut envoyer un temps. Le navigateur écrit
  l'en-tête `Origin` lui-même : une copie du jeu publiée ailleurs est refusée. `origineAdmise` laisse aussi passer les pages locales, même
  sur Render : le leaderboard a besoin de sa propre règle. Un script hors navigateur peut forger l'en-tête : la trace reste nécessaire.
- La version du jeu part avec le temps (colonne `version`) : pas une preuve (un tricheur la recopie), mais de quoi annuler d'un coup les
  temps d'une version boguée. Une empreinte de la page ne prouverait rien de plus.
- Écartés : rejouer toute la partie sur le serveur (circulation, passants, version exacte du jeu : lourd et fragile) ; un ticket daté au
  départ (n'impose au tricheur que d'attendre, et pénalise le hors-ligne) ; cacher une clé dans la page (elle est publique).

**Contre l'usurpation (proposé, à confirmer) : le pseudo réservé.** Table `pseudos` : `cle` (unique), `pseudo`, `empreinte`, `cree_le`.
- Au premier temps qui entre au tableau, le pseudo est réservé au téléphone, qui garde une clé secrète tirée au sort ; la base n'en garde
  que l'empreinte. Un autre téléphone doit choisir un autre pseudo, au tableau comme en multi (sauf base en panne : on laisse entrer).
- `cle` ignore majuscules, accents, espaces, tirets et lettres jumelles : « paul » ou « Pàul » ne passent pas pour « Paul ».
- Un code court, montré à la réservation, rend le pseudo sur un autre téléphone ou après un effacement des données de Safari ; essais
  limités. Code perdu : le propriétaire libère le pseudo en base.

**Limites acceptées.** Un jeu modifié qui reste dans les vitesses permises, ou une trace fabriquée avec soin, passe encore ; la trace ne
prouve pas les tirs du biathlon. On annule alors le temps en base.

**Au propriétaire.** Créer le projet Neon, mettre son adresse dans `DATABASE_URL` sur Render (jamais dans le dépôt), redéployer (avec H8).

**Essais.** Tableau et annulation ; `POST` refusé (origine, cadence, pseudo, temps) ; redémarrage qui garde tout ; base en panne puis
revenue ; solo hors ligne puis en ligne ; vieille page avec serveur neuf et l'inverse ; traces honnêtes
acceptées, trafiquées refusées (saut, vitesse, passage manqué, durée) ; pseudo pris, jumeau, rendu par le code.
