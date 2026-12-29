// T747 : un fichier par numéro (`tools/lieux/commun/numeros/`), trouvé tout seul, sans que deux numéros se marchent dessus. Python seul, sans numpy ni Pillow ;
// sauté là où python3 manque.
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { afterAll, describe, expect, it } from 'vitest';

const commun = path.resolve(import.meta.dirname, '../../tools/lieux/commun');
const racine = fs.mkdtempSync(path.join(os.tmpdir(), 'numeros-'));
afterAll(() => fs.rmSync(racine, { recursive: true, force: true }));
const outils = spawnSync('python3', ['-V']).status === 0;

/** Un fichier de numéro : `lignes` est du Python, `dessins` les clefs dessinées, `images` les noms de ses plaques. */
const numero = ({ lieu = 'ici', lignes = '{}', dessins = [], images = [] } = {}) => `LIEU = '${lieu}'
LIGNES = ${lignes}
FACADES = {${dessins.map(c => `'${c}': print`).join(', ')}}
LOIN = {${dessins.map(c => `'${c}': ()`).join(', ')}}
def images(): return {${images.map(n => `'${n}': 0`).join(', ')}}
`;
const ligne = (cle, nom, metier = 'tables') => `('GE', 10, 4, '${cle}', ${nom === null ? 'None' : `'${nom}'`}, '${metier}', 'T', 'A', {})`;
const LISTE = `[('GE', 10, 4, 'a', 'A', 'tables', 'T', 'A', {'fond': 'f1', 'pieces': ('p',)}), ('GE', 20, 4, 'b', 'B', 'vide', 'T', 'A', {}), ('GO', 30, 4, 'a', None, 0, 0, 0, {})]`;

/** Écrit les fichiers dans un dossier neuf, charge le lieu `ici` et rend ce qu'imprime `code` (du JSON). */
function charger(fichiers, code) {
  const d = fs.mkdtempSync(path.join(racine, 'd-'));
  for (const [nom, texte] of Object.entries(fichiers)) fs.writeFileSync(path.join(d, nom), texte);
  const r = spawnSync('python3', ['-c', `import json, sys\nsys.path.insert(0, sys.argv[1])\nimport numeros\nN = numeros.charger('ici', sys.argv[2])\nLISTE = ${LISTE}\n${code}`, commun, d], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  return { erreur: r.stderr.trim(), ok: r.status === 0, lu: r.status === 0 ? JSON.parse(r.stdout) : null };
}
const appliquer = "r, rangs = N.appliquer(LISTE, (('fx', ('q',)),))\nprint(json.dumps([r, rangs]))";

describe.skipIf(!outils)('numeros (T747)', () => {
  it('trouve les fichiers du lieu dans l’ordre de leurs noms, et laisse ceux d’un autre lieu', () => {
    const r = charger({ 'rue_012.py': numero({ images: ['deux'] }), 'rue_008.py': numero({ images: ['un'] }), 'ailleurs_001.py': numero({ lieu: 'autre', images: ['un'] }), '_note.py': 'raise Exception' },
      'print(json.dumps([[f for f, _ in N.fichiers], list(N.images())]))');
    expect(r.erreur).toBe('');
    expect(r.lu).toEqual([['rue_008.py', 'rue_012.py'], ['un', 'deux']]);
  });

  it('une clef ou un nom d’image pris deux fois : l’erreur nomme les deux fichiers', () => {
    for (const [a, b] of [[{ dessins: ['a'] }, { dessins: ['a'] }], [{ lignes: `{'a': ${ligne('neuf', 'N')}}` }, { lignes: `{'neuf': ${ligne('neuf', 'M')}}` }]]) {
      const r = charger({ 'rue_008.py': numero(a), 'rue_012.py': numero(b) }, 'print(0)');
      expect(r.ok).toBe(false);
      expect(r.erreur).toMatch(/clef de boutique « (a|neuf) » est prise par rue_008\.py et par rue_012\.py/);
    }
    const r = charger({ 'rue_008.py': numero({ images: ['x'] }), 'rue_012.py': numero({ images: ['x'] }) }, 'N.images()');
    expect(r.erreur).toMatch(/« x » est pris par rue_008\.py et par rue_012\.py/);
    expect(charger({ 'rue_008.py': numero({ images: ['x'] }) }, "N.images({'x'})").erreur).toMatch(/la feuille du lieu et par rue_008\.py/);
  });

  it('un fichier incomplet, ou un dessin sans ligne, arrête tout', () => {
    for (const [texte, dit] of [["LIEU = 'ici'\nFACADES, LOIN = {}, {}\n", 'images()'], ['', 'LIEU'], ["LIEU = 'ici'\nFACADES = {'a': print}\nLOIN = {}\ndef images(): return {}\n", 'LOIN']]) {
      const r = charger({ 'rue_008.py': texte }, 'print(0)');
      expect(r.erreur).toContain('rue_008.py'); expect(r.erreur).toContain(dit);
    }
    expect(charger({ 'rue_008.py': numero({ dessins: ['zz'] }) }, appliquer).erreur).toMatch(/rue_008\.py : FACADES dessine zz/);
  });

  it('une ligne reprise garde sa place et son rang ; renommée, ses autres fronts la suivent', () => {
    const r = charger({ 'rue_008.py': numero({ lignes: `{'a': ${ligne('z', 'Z')}}` }) }, appliquer);
    expect(r.erreur).toBe('');
    const [liste, rangs] = r.lu;
    expect(liste.map(q => q[3])).toEqual(['z', 'b', 'z']); expect(rangs).toEqual([0, 1, 2]);
    // le restaurant qui en remplace un prend son décor
    expect(liste[0][8]).toEqual({ fond: 'f1', pieces: ['p'] });
  });

  it('une boutique ajoutée va à la fin : ni son rang ni son décor ne dépendent des autres numéros', () => {
    const neuf = { 'rue_012.py': numero({ lignes: `{'n': ${ligne('n', 'N')}}` }) };
    const seul = charger(neuf, appliquer).lu, avec = charger({ ...neuf, 'rue_008.py': numero({ lignes: `{'m': ${ligne('m', 'M')}}` }) }, appliquer).lu;
    const de = ([l, r]) => { const i = l.findIndex(q => q[3] === 'n'); return [l[i], r[i]]; };
    expect(de(avec)).toEqual(de(seul));
    expect(seul[0].slice(0, 3).map(q => q[3])).toEqual(['a', 'b', 'a']); expect(seul[1].slice(0, 3)).toEqual([0, 1, 2]);
    expect(de(seul)[0][8]).toEqual({ fond: 'fx', pieces: ['q'] });
  });
});
