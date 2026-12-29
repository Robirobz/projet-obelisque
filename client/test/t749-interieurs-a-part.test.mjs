// T749 (docs/lieux/devantures-hd.md, « Intérieurs à part ») : une boutique marquée `aPart` dans sa fiche n'est jamais rebâtie sans ordre nommé.
// Trois étages : les fiches publiées, sans rien lancer ; la règle de `fiches.py` sur une fiche d'essai, python3 seul ; l'outil entier sur une copie
// du dépôt, là où numpy et pillow sont (la machine de GitHub n'a pas numpy : c'est là que l'on bâtit des lieux).
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { afterAll, describe, expect, it } from 'vitest';

const DEPOT = path.resolve(__dirname, '../..'), sha = f => createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 't749-'));
afterAll(() => fs.rmSync(tmp, { recursive: true, force: true }));
const lire = f => JSON.parse(fs.readFileSync(f, 'utf8'));
const ecrire = (f, c) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, typeof c === 'string' ? c : JSON.stringify(c, null, 1)); };

/** Ce qui ne va pas dans les boutiques marquées d'un arbre : [] quand tout est tenu. */
function fautes(racine) {
  const l = [], dos = path.join(racine, 'tools/lieux');
  for (const nom of fs.readdirSync(dos)) {
    const f = path.join(dos, nom, 'fiche.json'); if (!fs.existsSync(f)) continue;
    for (const p of lire(f).paquet.pres ?? []) {
      if (!('aPart' in p)) continue;
      const q = path.join(racine, 'client/public/zones', `${nom}-pres-${p.cle}-v${p.version}.txt`);
      if ('metier' in p) l.push(`${p.cle} : métier`);
      if (!p.aPart.demande || !p.aPart.date) l.push(`${p.cle} : demande`);
      if (!fs.existsSync(q)) l.push(`${p.cle} : absent`); else if (sha(q) !== p.aPart.sha256) l.push(`${p.cle} : empreinte`);
    }
  }
  return l;
}

it('les fiches publiées : chaque intérieur à part n\'a pas de métier, son paquet est là, à l\'empreinte de sa marque', () => {
  expect(fautes(DEPOT)).toEqual([]);
});

/** Un arbre d'une boutique marquée, `t`, dans `essai`. */
function arbre(nom, f = () => {}) {
  const r = path.join(tmp, nom), paquet = path.join(r, 'client/public/zones/essai-pres-t-v1.txt'); ecrire(paquet, 'paquet de la boutique');
  const p = { cle: 't', version: 1, x: 0, y: 0, nx: 1, ny: 0, demi: 4, haut: 3, aPart: { demande: 'une autre vitrine', date: '2026-12-29', sha256: sha(paquet) } };
  const fiche = { rang: 1, paquet: { version: 1, pres: [p] } }; f(p, paquet);
  ecrire(path.join(r, 'tools/lieux/essai/fiche.json'), fiche); ecrire(path.join(r, 'tools/lieux/commun/metiers.json'), { boulangerie: { version: 1 } });
  return r;
}
const py = (racine, code) => spawnSync('python3', ['-c', `import sys; sys.path.insert(0, sys.argv[1]); import fiches as F\n${code}`, path.join(DEPOT, 'tools/lieux/commun')],
  { encoding: 'utf8', env: { ...process.env, LIEUX_RACINE: racine, PYTHONDONTWRITEBYTECODE: '1' } });
const verifier = (r, refaire = '()') => py(r, `print(F.verifier_a_part('essai', F.fiche('essai'), ${refaire}))`);

describe('la règle, sur une fiche d\'essai', () => {
  const CAS = [
    ['métier', p => { p.metier = 'boulangerie'; }, /a encore `metier`/],
    ['demande', p => { delete p.aPart.demande; }, /demande du propriétaire/],
    ['absent', (p, f) => fs.rmSync(f), /t : essai-pres-t-v1\.txt manque/],
    ['empreinte', (p, f) => fs.appendFileSync(f, 'x'), /n'est pas le paquet de sa marque/],
  ];
  it('en règle : la boutique est gardée ; nommée, elle ne l\'est plus', () => {
    const r = arbre('bon'); expect(fautes(r)).toEqual([]);
    expect(verifier(r).stdout.trim()).toBe("['t']"); expect(verifier(r, "['t']").stdout.trim()).toBe('[]');
    expect(verifier(r, "['u']").stderr).toContain('aucune boutique à part');
  });
  it.each(CAS)('%s : l\'essai le voit, et l\'outil refuse', (nom, casser, message) => {
    const r = arbre(nom, casser); expect(fautes(r)).toEqual([`t : ${nom}`]);
    const q = verifier(r); expect(q.status).toBe(1); expect(q.stderr).toMatch(message);
  });
  it('l\'empreinte s\'écrit dans la marque de la boutique nommée, et nulle part ailleurs', () => {
    const r = arbre('noter'), f = path.join(r, 'tools/lieux/essai/fiche.json');
    const texte = v => `{"rang": 1, "paquet": {"version": 1, "pres": [\n  {"cle": "u", "aPart": {"demande": "a {b}", "date": "d", "sha256": "${v[0]}"}},\n  {"cle": "t", "aPart": {${v[1]}"demande": "c", "date": "d"}}\n]}}\n`;
    ecrire(f, texte(['vieux', ''])); expect(py(r, "F.noter_a_part('essai', 't', 'neuf')").status).toBe(0);
    expect(fs.readFileSync(f, 'utf8')).toBe(texte(['vieux', '"sha256": "neuf", ']));
    expect(py(r, "F.noter_a_part('essai', 'u', 'autre')").status).toBe(0);
    expect(fs.readFileSync(f, 'utf8')).toBe(texte(['autre', '"sha256": "neuf", ']));
  });
});

const outils = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
describe.skipIf(!outils)('l\'outil entier, sur une copie du dépôt', () => {
  /** La rue du Havre et de quoi la bâtir, ailleurs. */
  function copie(nom) {
    const r = path.join(tmp, nom), sans = { recursive: true, filter: s => !/__pycache__|[/\\]data$/.test(s) };
    for (const d of ['tools/lieux', 'tools/map']) fs.cpSync(path.join(DEPOT, d), path.join(r, d), sans);
    const z = 'client/public/zones'; fs.mkdirSync(path.join(r, z), { recursive: true });
    for (const f of fs.readdirSync(path.join(DEPOT, z))) if (/^(havre|metier)-/.test(f)) fs.copyFileSync(path.join(DEPOT, z, f), path.join(r, z, f));
    const C = {
      r, z: path.join(r, z), fiche: path.join(r, 'tools/lieux/havre/fiche.json'),
      paquet: (cle, v = 1) => path.join(r, z, `havre-pres-${cle}-v${v}.txt`),
      changer(f, a, b) { const q = path.join(r, f), t = fs.readFileSync(q, 'utf8'); expect(t, a).toContain(a); fs.writeFileSync(q, t.replace(a, b)); },
      marquer(cle, f = () => {}) { const d = lire(C.fiche), p = d.paquet.pres.find(p => p.cle === cle); p.aPart = { demande: 'une autre vitrine', date: '2026-12-29' }; f(p); ecrire(C.fiche, d); return p; },
      entree: cle => lire(C.fiche).paquet.pres.find(p => p.cle === cle),
      outil: (...a) => spawnSync('python3', [path.join(r, 'tools/lieux/lieu.py'), 'havre', ...a], { encoding: 'utf8', env: { ...process.env, LIEUX_RACINE: r, PYTHONDONTWRITEBYTECODE: '1' } }),
    };
    return C;
  }
  const PRES = 'tools/lieux/havre/pres.py', BO = 'tools/lieux/commun/metier_boulangerie.py';

  it('métier en nouvelle version et recette retouchée : la marquée reste à l\'octet près, jusqu\'à l\'ordre nommé ; altérée ou effacée, tout s\'arrête', () => {
    const C = copie('fige'), f = C.paquet('helmia'), avant = fs.readFileSync(f), paulo = fs.readFileSync(C.paquet('paulino', 2));
    C.marquer('helmia', p => { p.aPart.sha256 = sha(f); });
    C.changer(PRES, "'c-blanc': (238, 236, 230)", "'c-blanc': (120, 40, 30)");
    C.changer(BO, "'c-mie': (240, 196, 132)", "'c-mie': (90, 60, 40)"); C.changer('tools/lieux/commun/metiers.json', '"version": 1', '"version": 2');
    let q = C.outil('--pres'); expect(q.stderr + q.stdout).toContain('helmia : intérieur à part (une autre vitrine, 2026-12-29), gardé tel quel'); expect(q.status).toBe(0);
    expect(fs.readFileSync(f).equals(avant)).toBe(true); expect(fs.existsSync(path.join(C.z, 'metier-boulangerie-v2.txt'))).toBe(true); expect(fs.readFileSync(C.paquet('paulino', 2)).equals(paulo)).toBe(false);
    // toujours coupée du lieu, toujours au catalogue, sans la marque
    expect(q.stdout).toMatch(/cèdent \{'helmia': \{'havre-sol'/); const cat = fs.readFileSync(path.join(C.r, 'shared/lieux/havre.ts'), 'utf8'); expect(cat).toContain('helmia'); expect(cat).not.toContain('aPart');
    expect(Object.keys(lire(path.join(C.r, 'tools/lieux/havre/empreinte.json')).pres)).toContain('havre-pres-helmia-v1.txt');
    q = C.outil('--pres', '--refaire-a-part', 'helmia'); expect(q.status, q.stderr).toBe(0); expect(fs.readFileSync(f).equals(avant)).toBe(false);
    expect(C.entree('helmia').aPart.sha256).toBe(sha(f)); expect(fautes(C.r)).toEqual([]);
    fs.appendFileSync(f, 'A'); const lieu = sha(path.join(C.z, 'havre-v22.txt')), voisin = sha(C.paquet('marceau'));
    C.changer(PRES, "CHAUD = (1.14, 1.0, 0.8)", "CHAUD = (1.0, 1.0, 0.8)");
    q = C.outil('--pres'); expect(q.status).toBe(1); expect(q.stderr).toContain('pas le paquet de sa marque'); expect([sha(path.join(C.z, 'havre-v22.txt')), sha(C.paquet('marceau'))]).toEqual([lieu, voisin]);
    fs.rmSync(f); q = C.outil('--pres'); expect(q.status).toBe(1); expect(q.stderr).toContain('manque'); expect(fs.existsSync(f)).toBe(false);
  }, 180_000);

  it('une standard devient à part : les matières et les pièces du métier dans son atlas, dans les bornes', () => {
    const C = copie('passe');
    C.changer(PRES, "Atelier('paulino', a, b, {", "Atelier('paulino', a, b, {**BO.MATIERES, ");
    C.changer(PRES, "{'c-lettre': (244, 232, 204), 'c-cafe': (140, 92, 58)}", "{**BO.COULEURS, 'c-lettre': (244, 232, 204)}");
    C.changer(PRES, ", metier=BO.palette(), taille=(592, 200), y0=0, libres=((512, 0, 592, 200),))", ")\n    BO.peindre(A)");
    const d = lire(C.fiche), p = d.paquet.pres.find(p => p.cle === 'paulino'); delete p.metier; p.version = 3; p.aPart = { demande: 'un Paulo un peu différent', date: '2026-12-29' }; ecrire(C.fiche, d);
    let q = C.outil('--pres'); expect(q.status).toBe(1); expect(q.stderr).toContain('manque'); expect(fs.existsSync(C.paquet('paulino', 3))).toBe(false);
    q = C.outil('--pres', '--refaire-a-part', 'paulino'); expect(q.status, q.stderr).toBe(0);
    // les pièces posées sont dans son paquet : avec elles, près de 6 000 triangles ; sans elles, moins de 2 000
    const tri = Number(/paulino : (\d+) triangles/.exec(q.stdout)[1]); expect(tri).toBeGreaterThan(5500); expect(tri).toBeLessThanOrEqual(6000);
    expect(C.entree('paulino').aPart.sha256).toBe(sha(C.paquet('paulino', 3))); expect(fautes(C.r)).toEqual([]); expect(q.stdout).not.toContain('métier boulangerie');
  }, 180_000);
});
