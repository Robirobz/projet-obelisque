// T506 : les lieux demandés à `check.mjs --lieu a b` (ou `--lieu=a,b`, plusieurs fois). Un seul était contrôlé, sans le dire.
/** Les noms, sans doublon, dans l'ordre ; vide si l'option est absente ; lève une erreur si elle n'a pas de nom. */
export function lieuxDemandes(argv) {
  const noms = [];
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] !== '--lieu' && !argv[i].startsWith('--lieu=')) continue;
    const ici = argv[i] === '--lieu' ? [] : argv[i].slice(7).split(',');
    while (argv[i + 1] && !argv[i + 1].startsWith('--')) ici.push(...argv[++i].split(','));
    if (!ici.some(Boolean)) throw new Error('--lieu attend le nom d\'un lieu, ou de plusieurs (tools/lieux/<nom>/)');
    noms.push(...ici.filter(Boolean));
  }
  return [...new Set(noms)];
}

/** T748 : les options d'images de `check.mjs --lieu`, à passer à `lieu.mjs` (elles se perdaient : « OK » sans rien écrire). */
export function optionsImages(argv) {
  const o = [];
  for (let i = 0; i < argv.length; i++) {
    if (['--images', '--court', '--net'].includes(argv[i]) || argv[i].startsWith('--vue=')) o.push(argv[i]);
    else if (argv[i] === '--vue') o.push(argv[i], argv[++i] ?? '');
  }
  return o;
}
