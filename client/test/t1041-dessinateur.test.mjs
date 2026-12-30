// T1041 : les outils d'un dessinateur de devantures. Le contrôle court ne saute aucun essai sans le dire, et un échec dit quoi faire.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { essaisDevanture, filtre, numerosDe, tousLieux } from './lieu/devanture.mjs';
import { messageEchec } from './lieu/images.mjs';
import { lieuxDemandes, optionsImages, sansServeur } from './lieu/noms.mjs';

const lire = f => fs.readFileSync(path.join(import.meta.dirname, f), 'utf8');
const NUMEROS = path.resolve(import.meta.dirname, '../../tools/lieux/commun/numeros');
/** Les noms, à la façon de vitest, de `t553` et `t425`, lus dans leurs sources : ceux d'un lieu y sont mis en boucle. */
function noms() {
  const liste = (texte, debut) => { const a = texte.indexOf(debut), b = texte.slice(a); expect(a).toBeGreaterThan(0); return b.slice(0, b.indexOf(';')); };
  const t425 = lire('t425.test.mjs'), t553 = lire('t553-commerces.test.mjs');
  const poses = [...liste(t425, 'const PLAFONDS').matchAll(/(\w+): \{ couvert/g)].map(m => m[1]);
  const lieux = [...liste(t553, 'const LIEUX').matchAll(/(\w+): \[/g)].map(m => m[1]);
  const bloc = t => /describe\('(.+?)'/.exec(t)[1], textes = t => [...t.matchAll(/^ {0,2}it\((['"`])((?:\\.|(?!\1).)+)\1/gm)].map(m => m[2]);
  return { poses, lieux, tous: [...poses.map(l => `${bloc(t425)} > ${l}`), ...textes(t425).map(n => `${bloc(t425)} > ${n}`), ...lieux.flatMap(l => [`T553, T557, T570 : commerces du lieu ${l} > un essai`]), ...textes(t553).map(n => `T722 : les noms > ${n}`)] };
}

describe('T1041 : `npm run check -- --devanture <lieu>`', () => {
  const { poses, lieux, tous } = noms();
  it('n’écarte, dans les essais des commerces et de la caméra, que ceux d’un autre lieu', () => {
    expect(poses.length).toBeGreaterThan(6); expect(lieux.length).toBeGreaterThan(3); expect(tous.length).toBeGreaterThan(20);
    for (const l of tousLieux()) {
      const re = new RegExp(filtre(l)), autres = [...poses, ...lieux].filter(q => q !== l && tousLieux().includes(q));
      expect(tous.filter(n => !re.test(n)).map(n => /(?:poses > |du lieu )([\w-]+)/.exec(n)?.[1]).sort(), l).toEqual(autres.sort());
    }
  });
  it('garde ce qui n’est à personne : un essai nouveau, le porche écrit « Havre », les noms de T722', () => {
    const re = new RegExp(filtre('havre'));
    for (const n of ['un bloc nouveau > un essai nouveau', tous.find(t => t.includes('porche de la rue du Havre')), tous.find(t => t.startsWith('T722')), 'T425 > la caméra à pied sur toutes les poses > havre']) expect(re.test(n), n).toBe(true);
    // un lieu dont le nom commence comme un autre n'est pas pris pour lui
    expect(new RegExp(filtre('a', ['a', 'b'])).test('commerces du lieu bois > x')).toBe(true); expect(new RegExp(filtre('a', ['a', 'b'])).test('commerces du lieu b > x')).toBe(false);
  });
  it('chaque numéro de rue est dans un essai lancé, et tout fichier qui parle du lieu est lancé ou annoncé', () => {
    const fichiers = fs.readdirSync(import.meta.dirname).filter(f => /\.test\.\w+$/.test(f)), vus = new Set();
    for (const l of tousLieux()) {
      const N = numerosDe(l); N.forEach(n => vus.add(n)); if (!N.length) continue;
      const { lances, laisses, sansEssai } = essaisDevanture(l), texte = lances.map(lire).join('\n');
      expect(N.filter(n => !texte.includes(n) && !fs.existsSync(path.join(import.meta.dirname, 'numeros', `${n}.mjs`))), l).toEqual(sansEssai);
      expect(fichiers.filter(f => new RegExp(`(?<![\\w-])${l}(?![\\w-])`).test(lire(f)) && !lances.includes(f) && !laisses.includes(f)), l).toEqual([]);
    }
    expect(fs.readdirSync(NUMEROS).filter(f => /^[^_].*\.py$/.test(f) && !vus.has(f.slice(0, -3)))).toEqual([]);
    expect(() => essaisDevanture('nulle-part')).toThrow(/lieu inconnu « nulle-part »/);
  });
  it('se lit comme --lieu, et `--seul` arrive jusqu’à la capture', () => {
    expect(lieuxDemandes(['--devanture', 'havre', '--images'], '--devanture')).toEqual(['havre']); expect(lieuxDemandes(['--devanture=havre'])).toEqual([]);
    expect(() => lieuxDemandes(['--devanture'], '--devanture')).toThrow(/--devanture attend/);
    expect(optionsImages(['--devanture', 'havre', '--images', '--seul', '--vue', '1,2,3'])).toEqual(['--images', '--seul', '--vue', '1,2,3']);
  });
});

describe('T1041 : un échec dit quoi faire', () => {
  it('`ws` absent du serveur : la commande à lancer, sinon rien', () => {
    const d = fs.mkdtempSync(path.join(os.tmpdir(), 't1041-'));
    try {
      expect(sansServeur(d)).toMatch(/ÉCHEC.*ws[\s\S]*npm ci --prefix \.\.\/server/);
      fs.mkdirSync(path.join(d, 'node_modules/ws'), { recursive: true }); fs.writeFileSync(path.join(d, 'node_modules/ws/package.json'), '{}');
      expect(sansServeur(d)).toBeNull();
    } finally { fs.rmSync(d, { recursive: true }); }
  });
  it('une capture perdue : l’étape, la durée, la charge, et un conseil qui dépend de la cause', () => {
    const m = o => messageEchec({ etape: 'départ du jeu', secondes: 600, raison: 'page.waitForFunction: Timeout 600000ms exceeded.\nCall log: …', charge: 1, coeurs: 4, ...o });
    expect(m({})).toMatch(/ÉCHEC de la capture, étape « départ du jeu », après 600 s : page\.waitForFunction: Timeout 600000ms exceeded\.\n/); expect(m({})).not.toContain('Call log');
    expect(m({})).toMatch(/à faire : machine libre et page bloquée/); expect(m({ charge: 12 })).toMatch(/à faire : la machine est surchargée/);
    expect(m({ raison: 'Target crashed', charge: 12 })).toMatch(/à faire : la page a été coupée/); expect(m({ erreurs: ['x is not a function'], charge: 12 })).toMatch(/erreurs de page : x is not a function[\s\S]*à faire : le jeu a une erreur/);
    expect(m({ prises: ['/a/b.jpg'] })).toContain('gardées : /a/b.jpg');
  });
});
