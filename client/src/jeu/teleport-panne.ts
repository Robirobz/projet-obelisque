// T751 (owner, 29 déc. : « les bugs doivent avoir une raison ») : pourquoi une téléportation a échoué, en mots de joueur, et la
// raison technique pour le rapport copié. Pur : ni page ni monde.

/** horsligne, reseau (rien ne vient), lent (encore en route au bout du délai), appareil (arrivé mais pas monté à temps), absent (la
 *  publication n'a plus ce paquet), ancienne (et la version publiée est une autre), serveur (en ligne, il n'a pas ce lieu), page
 *  (cette page n'a pas les lieux), sol (nulle part où poser les pieds), autre. */
export type Quoi = 'horsligne' | 'reseau' | 'lent' | 'appareil' | 'absent' | 'ancienne' | 'serveur' | 'page' | 'sol' | 'autre';
export interface Panne { quoi: Quoi; technique: string; /** Même le départ n'a pas rouvert : on est au départ habituel. */ auDepart?: boolean }

const TEXTES: Record<Exclude<Quoi, 'autre'>, string> = {
  horsligne: 'pas de connexion Internet.',
  reseau: 'le réseau ne répond pas.',
  lent: 'réseau trop faible.',
  appareil: 'le téléphone a mis trop de temps à préparer le lieu.',
  absent: 'lieu introuvable. Recharge la page.',
  ancienne: 'nouvelle version du jeu, recharge la page.',
  serveur: 'le serveur en ligne n\'a pas encore ce lieu.',
  page: 'les lieux ne sont pas disponibles sur cette page.',
  sol: 'pas de place pour arriver là.',
};
/** La raison technique, raccourcie pour tenir à l'écran. */
const COURT = 40;
export function messagePanne(p: Panne): string {
  const t = p.quoi === 'autre' ? `erreur (${p.technique.slice(0, COURT) || 'inconnue'}).` : TEXTES[p.quoi];
  return `Téléportation impossible : ${t}${p.auDepart ? ' Retour au départ.' : ''}`;
}

/** Les messages d'un `fetch` sans réponse, selon le navigateur (Chrome, Safari, Firefox). */
const RESEAU = /failed to fetch|load failed|networkerror|network error/i;
/** La panne d'une zone qui ne s'est pas ouverte : son état et sa raison au moment de l'échec (client/src/zones/). */
export function panneZone(z: { nom: string; etat: string; raison: string }, horsLigne: boolean): Panne {
  const r = z.raison, technique = `${z.nom} ${z.etat}${r ? ` (${r})` : ''}`, p = (quoi: Quoi): Panne => ({ quoi, technique });
  const statut = /^paquet absent \((\d+)\)/.exec(r)?.[1];
  if (statut) return p(statut === '404' || statut === '410' ? 'absent' : 'reseau');
  if (r === 'pas de paquet ici') return p('page');
  // le chantier commence une fois tout reçu : le réseau n'y est pour rien
  if (z.etat === 'chantier') return p('appareil');
  if (horsLigne) return p('horsligne');
  if (RESEAU.test(r)) return p('reseau');
  if (z.etat === 'charge' || r.startsWith('rien reçu')) return p('lent');
  return { quoi: 'autre', technique: r || technique };
}

const VERSION = /^[0-9a-f]{7,40}$/;
/** Vrai seulement si l'on sait que la version publiée (version.txt, T317) n'est pas celle de la page. */
export const autreVersion = (publiee: string, page: string): boolean => VERSION.test(publiee) && VERSION.test(page) && publiee !== page;
