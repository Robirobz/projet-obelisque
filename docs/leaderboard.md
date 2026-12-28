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
remonter le suivant. Ni adresse IP ni autre donnée sur le joueur.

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

**Limites acceptées.** Un temps faux mais plausible passe (on l'annule en base) ; un pseudo n'est pas un compte. Plus tard si besoin :
identifiant secret par téléphone, contrôle des temps par le serveur.

**Au propriétaire.** Créer le projet Neon, mettre son adresse dans `DATABASE_URL` sur Render (jamais dans le dépôt), redéployer (avec H8).

**Essais.** Tableau et annulation ; `POST` refusé (origine, cadence, pseudo, temps) ; redémarrage qui garde tout ; base en panne puis
revenue ; solo hors ligne puis en ligne ; vieille page avec serveur neuf et l'inverse.
