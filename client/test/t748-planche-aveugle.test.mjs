// T748 : la planche « noms cachés » (`tools/lieux/planche_aveugle.py`), sur des images fabriquées. Sauté là où python3 ou pillow manquent : outil de fabrication, pas le jeu.
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';

const outil = path.resolve(import.meta.dirname, '../../tools/lieux/planche_aveugle.py');
const outils = spawnSync('python3', ['-c', 'import PIL']).status === 0;
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'aveugle-'));
afterAll(() => fs.rmSync(tmp, { recursive: true, force: true }));
const lancer = (...args) => spawnSync('python3', [outil, ...args], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
const python = (code, ...args) => {
  const r = spawnSync('python3', ['-c', code, ...args], { encoding: 'utf8' });
  expect(r.stderr).toBe('');
  return r.stdout && JSON.parse(r.stdout);
};

// Chaque boutique a sa couleur (jeu et photo la même), les leurres d'autres ; un bandeau blanc sur la façade porte des « lettres » magenta.
const COULEURS = { Alpha: [30, 60, 200], Beta: [30, 150, 60], Gamma: [200, 140, 20] };
const LEURRES = [[70, 60, 90], [120, 20, 20], [100, 100, 100], [20, 140, 160]];
const PANNEAU = [100, 40, 400, 120];
const vue = (image, plus) => ({ image, cadre: [0, 0, 500, 400], ...(plus ?? { masques: [PANNEAU] }) });
const entree = () => ({ boutiques: Object.keys(COULEURS).map(nom => ({ nom, jeu: vue(`${nom}.png`), photo: vue(`${nom}.png`) })), leurres: LEURRES.map((_, i) => vue(`l${i}.png`)) });
let n = 0;
/** Écrit l'entrée et lance l'outil vers deux dossiers neufs, loin l'un de l'autre. */
function fabriquer(q, ...options) {
  const d = path.join(tmp, `essai${++n}`), planches = path.join(d, 'a', 'planches'), reponses = path.join(d, 'b', 'reponses');
  const json = path.join(tmp, `entree${n}.json`);
  fs.writeFileSync(json, JSON.stringify(q));
  return { ...lancer(json, planches, reponses, ...options), planches, reponses };
}
const cle = r => JSON.parse(fs.readFileSync(path.join(r.reponses, 'corrige.json'), 'utf8'));
// Manche A : cases de 650 × 520 sous une étiquette de 56, marge 12, trois par ligne ; les images de 500 × 400 y sont agrandies 1,3 fois.
const LIRE = `
import json, sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB'); jeux, photos = int(sys.argv[2]), int(sys.argv[3])
def case(x, y): return im.crop((x, y, x + 650, y + 520))
haut = lambda i: 56 + 56 + i // 3 * (56 + 520 + 12)
debut = 56 + ((jeux + 2) // 3) * (56 + 520 + 12) + 56 + 56
C = [case(12 + i % 3 * 662, haut(i)) for i in range(jeux)] + [case(12 + i % 3 * 662, debut + i // 3 * (56 + 520 + 12)) for i in range(photos)]
def compte(c, f): return sum(k for k, q in c.getcolors(650 * 520) if f(*q))
print(json.dumps(dict(taille=im.size, cases=[dict(fond=c.getpixel((325, 420)), bandeau=c.getpixel((325, 104)),
    lettres=compte(c, lambda r, v, b: r > 180 and v < 80 and b > 180), blanc=compte(c, lambda r, v, b: min(r, v, b) > 225)) for c in C])))`;
const lire = r => python(LIRE, path.join(r.planches, 'manche_a.jpg'), '3', '7');
const proche = (a, b) => a.every((v, i) => Math.abs(v - b[i]) < 12);

describe.skipIf(!outils)('planche_aveugle.py', () => {
  beforeAll(() => {
    const vues = [...Object.entries(COULEURS), ...LEURRES.map((c, i) => [`l${i}`, c]), ['noire', [11, 11, 11]]];
    spawnSync('python3', ['-c', `
import json, sys
from PIL import Image, ImageDraw
for nom, c in json.loads(sys.argv[2]):
    im = Image.new('RGB', (500, 400), tuple(c)); d = ImageDraw.Draw(im)
    d.rectangle((100, 40, 399, 119), fill=(240, 240, 240))
    for x in range(130, 370, 30): d.rectangle((x, 60, x + 11, 99), fill=(255, 0, 255))
    im.save(sys.argv[1] + '/' + nom + '.png')`, tmp, JSON.stringify(vues)]);
  });

  it('masque les lettres partout en manche A, dans la teinte du panneau et sans taille commune ; la manche B les montre', () => {
    const r = fabriquer(entree(), '--graine', '1');
    expect(r.stderr).toBe('');
    const { taille, cases } = lire(r);
    expect(taille[0]).toBe(1998);
    for (const c of cases) {
      expect(c.lettres).toBe(0);
      expect(proche(c.bandeau, [240, 240, 240])).toBe(true);
    }
    // chaque masque déborde du panneau (300 × 80 px, agrandi 1,3 fois), et pas tous pareil
    const aire = (PANNEAU[2] - PANNEAU[0]) * (PANNEAU[3] - PANNEAU[1]) * 1.3 ** 2;
    for (const c of cases) expect(c.blanc).toBeGreaterThan(aire * 1.02);
    expect(new Set(cases.map(c => c.blanc)).size).toBeGreaterThan(5);
    // témoin : sans masque, les lettres sont là
    const q = entree();
    for (const v of q.leurres) Object.assign(v, { masques: undefined, sans_lettres: true });
    expect(lire(fabriquer(q, '--graine', '1')).cases.filter(c => c.lettres > 1000)).toHaveLength(4);
    const b = python(`
import json, sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB')
print(json.dumps(sum(k for k, (r, v, b) in im.getcolors(im.width * im.height) if r > 180 and v < 80 and b > 180)))`, path.join(r.reponses, 'manche_b.jpg'));
    // la manche B donne la réponse : rien d'autre que la manche A à côté d'elle
    expect(fs.readdirSync(r.planches)).toEqual(['manche_a.jpg']);
    expect(b).toBeGreaterThan(20_000);
  }, 60_000);

  it('la clé dit vrai : la case lettrée et la photo numérotée sont la même boutique', () => {
    for (const graine of ['2', '3']) {
      const r = fabriquer(entree(), '--graine', graine);
      const { cases } = lire(r), k = cle(r);
      expect(k.photos).toBe(7);
      expect(Object.keys(k.lettres)).toEqual(['A', 'B', 'C']);
      Object.values(k.lettres).forEach((v, i) => {
        expect(proche(cases[i].fond, COULEURS[v.boutique])).toBe(true);
        expect(proche(cases[3 + v.photo - 1].fond, COULEURS[v.boutique])).toBe(true);
      });
    }
  }, 60_000);

  it('mélange au hasard, et pareil à graine égale', () => {
    const k = (...o) => JSON.stringify(cle(fabriquer(entree(), ...o)));
    expect(k('--graine', '5')).toBe(k('--graine', '5'));
    expect(new Set([1, 2, 3, 4, 5, 6].map(() => k())).size).toBeGreaterThan(1);
  }, 60_000);

  it('floute les rectangles demandés', () => {
    const q = entree();
    for (const v of q.leurres) Object.assign(v, { masques: undefined, sans_lettres: true, flous: [PANNEAU] });
    // les « lettres » nettes des quatre leurres disparaissent dans les pavés
    expect(lire(fabriquer(q, '--graine', '1')).cases.filter(c => c.lettres > 1000)).toHaveLength(0);
  }, 60_000);

  it('refuse, sans rien écrire', () => {
    const cas = {
      'au moins 4 leurres lisibles, reçu 3': q => q.leurres.pop(),
      'trop sombre (clarté 11': q => { q.boutiques[0].photo = vue('noire.png'); },
      // 200 × 200 : 20 % de la vue tel quel, 40 % une fois agrandi
      'couvrent 40%': q => { q.boutiques[0].photo.masques = [[100, 40, 300, 240]]; },
      'fichier absent': q => { q.leurres[0].image = 'rien.png'; },
      'hors de l\'image': q => { q.boutiques[0].jeu.cadre = [0, 0, 501, 400]; },
      'donner des "masques"': q => { delete q.boutiques[0].photo.masques; },
      'ou bien "sans_lettres"': q => { q.leurres[0].sans_lettres = true; },
      'hors du cadre': q => { q.leurres[0].masques = [[600, 0, 700, 50]]; },
    };
    for (const [message, casser] of Object.entries(cas)) {
      const q = entree();
      casser(q);
      const r = fabriquer(q);
      expect(r.status).toBe(2);
      expect(r.stderr).toContain(message);
      expect(fs.existsSync(r.planches) || fs.existsSync(r.reponses)).toBe(false);
    }
    const json = path.join(tmp, 'bon.json'), depot = path.resolve(import.meta.dirname, '../../qa/t748'), loin = path.join(tmp, 'x', 'r');
    fs.writeFileSync(json, JSON.stringify(entree()));
    expect(lancer(json, depot, loin).stderr).toContain('dans le dépôt');
    expect(lancer(json, loin, depot).stderr).toContain('dans le dépôt');
    for (const reponses of ['y/p', 'y/r', 'y/p/r', 'y']) expect(lancer(json, path.join(tmp, 'y/p'), path.join(tmp, reponses)).stderr).toContain('loin des planches');
    expect(fs.existsSync(depot) || fs.existsSync(path.join(tmp, 'y'))).toBe(false);
  }, 60_000);

  it('laisse un leurre illisible de côté, et le dit', () => {
    const q = entree();
    q.leurres.push(vue('noire.png'));
    const r = fabriquer(q);
    expect(r.status).toBe(0);
    expect(r.stderr).toContain('leurre 5 : trop sombre');
    expect(cle(r).photos).toBe(7);
  }, 60_000);

  it('réserve de rue : cadrée et masquée une fois, jamais l’adresse jugée ; refusée sans six adresses', () => {
    // six adresses, dont celle qu'on juge ; elle seule est magenta sous son masque et bleue autour
    const noms = ['Alpha', 'l0', 'l1', 'l2', 'l3', 'Gamma'], d = path.join(tmp, 'reserve'), json = path.join(tmp, 'reserve.json');
    const demande = L => { fs.writeFileSync(json, JSON.stringify({ leurres: L })); return lancer('--reserve', json, d); };
    const L = noms.map((n, i) => ({ ...vue(`${n}.png`), adresse: `${i + 1}, rue d'Essai` }));
    expect(demande(L.slice(1)).stderr).toContain('6 adresses au moins');
    expect(demande([{ ...L[0], adresse: 'rue sans numéro' }, ...L.slice(1)]).stderr).toContain('avec le numéro');
    expect(demande([...L, { ...vue('noire.png'), adresse: '9 rue d\'Essai' }]).stderr).toContain('trop sombre');
    expect(fs.existsSync(d)).toBe(false);
    fs.writeFileSync(json, JSON.stringify({ leurres: L }));
    const depot = path.resolve(import.meta.dirname, '../../qa/t748');
    expect(lancer('--reserve', json, depot).stderr).toContain('dans le dépôt');
    expect(fs.existsSync(depot)).toBe(false);
    expect(demande(L).status).toBe(0);
    // les originaux ne servent plus : la réserve se suffit
    const q = { boutiques: [{ nom: '1 Rue d’Essai', jeu: vue('Alpha.png'), photo: vue('Alpha.png') }], leurres: 'reserve/leurres.json' };
    for (const graine of ['1', '2', '3']) {
      const r = fabriquer(q, '--graine', graine), { cases } = python(LIRE, path.join(r.planches, 'manche_a.jpg'), '1', '6'), juste = cle(r).lettres.A.photo;
      expect(cases.map(c => c.lettres)).toEqual([0, 0, 0, 0, 0, 0, 0]);
      expect(cases.slice(1).flatMap((c, i) => proche(c.fond, COULEURS.Alpha) ? [i + 1] : [])).toEqual([juste]);
    }
    q.boutiques[0].nom = 'Alpha';
    expect(fabriquer(q).stderr).toContain('chaque boutique donne son "adresse"');
  }, 60_000);

  it('--corrige : juste ou faux par boutique, et le total ; réponse incomplète refusée', () => {
    const r = fabriquer(entree(), '--graine', '4'), L = cle(r).lettres, f = path.join(r.reponses, 'corrige.json');
    const corrige = s => lancer('--corrige', s, '--cle', f);
    const juste = `A=${L.A.photo} B=${L.B.photo} C=${L.C.photo}`;
    expect(corrige(juste).stdout).toContain('3/3 reconnues');
    const s = corrige(`A=${L.A.photo} B=aucun C=${L.C.photo % 7 + 1}`).stdout;
    expect(s).toContain(`A = ${L.A.boutique} : juste`);
    expect(s).toContain(`B = ${L.B.boutique} : FAUX (répondu aucun, c'était la photo ${L.B.photo})`);
    expect(s).toContain(`C = ${L.C.boutique} : FAUX`);
    expect(s).toContain('1/3 reconnues');
    for (const faux of ['A=1 B=2', `${juste} A=1`, 'A=1 B=2 C=8', 'A=1 B=2 D=3', 'n\'importe quoi']) expect(corrige(faux).status).toBe(2);
  }, 60_000);
});
