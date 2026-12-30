import fs from 'node:fs';
import path from 'node:path';

// T506 : les lieux demandés à `check.mjs --lieu a b` (ou `--lieu=a,b`, plusieurs fois). Un seul était contrôlé, sans le dire.
/** Les noms, sans doublon, dans l'ordre ; vide si l'option est absente ; lève une erreur si elle n'a pas de nom. */
export function lieuxDemandes(argv, option = '--lieu') {
  const noms = [];
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] !== option && !argv[i].startsWith(`${option}=`)) continue;
    const ici = argv[i] === option ? [] : argv[i].slice(option.length + 1).split(',');
    while (argv[i + 1] && !argv[i + 1].startsWith('--')) ici.push(...argv[++i].split(','));
    if (!ici.some(Boolean)) throw new Error(`${option} attend le nom d'un lieu${option === '--lieu' ? ', ou de plusieurs' : ''} (tools/lieux/<nom>/)`);
    noms.push(...ici.filter(Boolean));
  }
  return [...new Set(noms)];
}

/** T748 : les options d'images de `check.mjs --lieu`, à passer à `lieu.mjs` (elles se perdaient : « OK » sans rien écrire). */
export function optionsImages(argv) {
  const o = [];
  for (let i = 0; i < argv.length; i++) {
    if (['--images', '--court', '--net', '--seul'].includes(argv[i]) || argv[i].startsWith('--vue=')) o.push(argv[i]);
    else if (argv[i] === '--vue') o.push(argv[i], argv[++i] ?? '');
  }
  return o;
}

/** T1041 : l'essai `relais` construit et lance le serveur ; dans un dossier de travail neuf, `ws` manque. Ce qu'il faut faire, ou null. */
export function sansServeur(serveur = path.resolve(import.meta.dirname, '../../../server')) {
  if (fs.existsSync(path.join(serveur, 'node_modules/ws/package.json'))) return null;
  return `ÉCHEC avant de commencer : la bibliothèque « ws » du serveur manque, l'essai « relais » tomberait.\n  à faire (quelques secondes) : npm ci --prefix ../server   puis relancer la même commande\n  une devanture seule n'en a pas besoin : npm run check -- --devanture <lieu>`;
}
