// B1065 : le commit auquel `raccord.mjs` compare. `origin/main`, sauf si le code jugé y est déjà : comparé à lui-même, un défaut qu'une
// livraison vient d'apporter se lirait « déjà là ». On compare alors à l'état d'avant le dernier commit qui a changé le jeu.
const JEU = ['client', 'shared', 'server', 'tools'];

/** `git(...a)` : { status, stdout }, lancé à la racine du dépôt ; `demandee` : le `--ref` de la ligne de commande. Rend { ref, nom }, `ref` null si rien à comparer. */
export function reference(git, demandee) {
  const lire = (...a) => { const q = git(...a); return q.status === 0 ? q.stdout.trim() : null; }, commit = r => lire('rev-parse', '-q', '--verify', `${r}^{commit}`), court = c => c.slice(0, 8);
  const main = commit(demandee ?? 'origin/main');
  if (!main) return { ref: null, nom: demandee ?? 'origin/main' };
  if (demandee) return { ref: main, nom: `${demandee} (${court(main)})` };
  const propre = lire('status', '--porcelain', '--', ...JEU) === '', deja = propre && (git('diff', '--quiet', 'HEAD', main, '--', ...JEU).status === 0 || git('merge-base', '--is-ancestor', 'HEAD', main).status === 0);
  if (!deja) return { ref: main, nom: `origin/main (${court(main)})` };
  // premier parent seulement : une fusion compte pour un changement, son parent est la branche d'avant
  const dernier = lire('rev-list', '-1', '--first-parent', git('merge-base', '--is-ancestor', 'HEAD', main).status === 0 ? 'HEAD' : main, '--', ...JEU), avant = dernier && commit(`${dernier}^1`);
  return avant ? { ref: avant, nom: `${court(avant)}, l'état d'avant ${court(dernier)} (le code jugé est déjà sur origin/main)` } : { ref: null, nom: `l'état d'avant (le code jugé est déjà sur origin/main, et son parent manque ici)` };
}
