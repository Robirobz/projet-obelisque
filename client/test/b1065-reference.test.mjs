// B1065 : `raccord.mjs` ne compare plus le code à lui-même. Un petit dépôt git : deux livraisons fusionnées dans `origin/main`.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { reference } from './lieu/reference.mjs';

let d; const c = {};
const git = (...a) => spawnSync('git', a, { cwd: d, encoding: 'utf8' }), bon = (...a) => { const q = git(...a); if (q.status) throw new Error(q.stderr); return q.stdout.trim(); };
const ecrire = (f, t) => { fs.mkdirSync(path.dirname(path.join(d, f)), { recursive: true }); fs.writeFileSync(path.join(d, f), t); };
const noter = (nom, f, t) => { ecrire(f, t); bon('add', '-A'); bon('commit', '-qm', nom); c[nom] = bon('rev-parse', 'HEAD'); };
beforeAll(() => {
  d = fs.mkdtempSync(path.join(os.tmpdir(), 'reference-')); bon('init', '-q', '-b', 'main'); bon('config', 'user.name', 'essai'); bon('config', 'user.email', 'essai@noreply'); bon('config', 'commit.gpgsign', 'false');
  noter('base', 'client/a.txt', '1'); bon('switch', '-qc', 'tache'); noter('defaut', 'client/a.txt', '2'); noter('suite', 'tools/b.txt', '1');
  bon('switch', '-q', 'main'); bon('merge', '-q', '--no-ff', '-m', 'fusion', 'tache'); c.fusion = bon('rev-parse', 'HEAD'); noter('plan', 'PLAN.md', 'x'); bon('update-ref', 'refs/remotes/origin/main', 'HEAD');
});
afterAll(() => fs.rmSync(d, { recursive: true, force: true }));

describe('B1065 : la référence de `raccord`', () => {
  it('une branche qui apporte du code se compare à origin/main, et le dit avec le commit', () => {
    bon('switch', '-qC', 'neuve', 'main'); ecrire('client/a.txt', '3');
    expect(reference(git)).toEqual({ ref: c.plan, nom: `origin/main (${c.plan.slice(0, 8)})` });
    bon('commit', '-qam', 'neuf'); expect(reference(git).ref).toBe(c.plan); bon('switch', '-q', 'main');
  });
  it('code déjà fusionné : l\'état d\'avant la fusion, par-dessus un commit de documents ou depuis la branche de la tâche', () => {
    const r = reference(git); expect(r.ref).toBe(c.base); expect(r.nom).toBe(`${c.base.slice(0, 8)}, l'état d'avant ${c.fusion.slice(0, 8)} (le code jugé est déjà sur origin/main)`);
    bon('switch', '-q', 'tache'); expect(reference(git).ref).toBe(c.defaut); bon('switch', '-q', 'main');
  });
  it('le même code sous d\'autres commits, fusionné en un seul, est déjà là aussi', () => {
    bon('switch', '-qC', 'copie', c.base); ecrire('client/a.txt', '2'); ecrire('tools/b.txt', '1'); bon('add', '-A'); bon('commit', '-qm', 'copie'); expect(reference(git).ref).toBe(c.base); bon('switch', '-q', 'main');
  });
  it('`--ref` est pris tel quel ; inconnue ou sans parent : rien à comparer', () => {
    expect(reference(git, 'tache')).toEqual({ ref: c.suite, nom: `tache (${c.suite.slice(0, 8)})` }); expect(reference(git, 'absente')).toEqual({ ref: null, nom: 'absente' });
    bon('switch', '-qC', 'debut', c.base); expect(reference(git).ref).toBe(null); bon('switch', '-q', 'main');
  });
});
