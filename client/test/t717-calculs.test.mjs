// T717 : les calculs raccourcis des lieux rendent les mêmes octets (tools/lieux/commun/essai_calculs.py)
import { expect, it } from 'vitest';
import { spawnSync } from 'node:child_process';
import path from 'node:path';

const LIEUX = path.resolve(__dirname, '../../tools/lieux');
const py = (...a) => spawnSync('python3', a, { encoding: 'utf8' });
const essai = nom => { const r = py(path.join(LIEUX, 'commun/essai_calculs.py'), nom); expect(r.stderr + r.stdout).toBe(`${nom} : ok\n`); };
const outils = py('-c', 'import numpy, PIL, shutil; assert shutil.which("cc")').status === 0;

it('bâtis de front, les lieux sont ceux d\'une suite ; `--tours` s\'arrête quand plus rien ne bouge', () => essai('tournee'), 60_000);
// GitHub n'a pas numpy : cette moitié ne tourne que là où l'on bâtit des lieux
it.skipIf(!outils)('la boucle en C et le dessin écourté rendent ce que rendait le calcul entier', () => essai('pixels'), 60_000);
