// T1056 (docs/lieux/devantures-hd.md, « Pose automatique ») : une boutique posée par l'outil n'est jamais bouchée par un mur, d'ici ou d'un voisin, ni ouverte sur la rue d'à côté. Posée à blanc, dans un arbre d'essai :
// des façades qui sortaient bouchées ou de travers avant la règle (B1486, B1489, B1491), sans rien poser dans le jeu.
import { execFileSync, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { nomPaquet, ZONES } from '@shared/zones';
import { deBase64, decompresser, lirePaquet } from '../src/zones/paquet';

const DEPOT = fileURLToPath(new URL('../..', import.meta.url)), Z = 'client/public/zones', tmp = fs.mkdtempSync(path.join(os.tmpdir(), 't1056-')), env = { ...process.env, LIEUX_RACINE: tmp, PYTHONDONTWRITEBYTECODE: '1' };
const python = spawnSync('python3', ['-c', 'import numpy, PIL']).status === 0;
/** Des relevés de `pres_auto.py`, tels quels. */
const VUES = {
  vignon: {
    europe: {boutique: 'europe', commerce: 'ecran', a: [73.7396, 672.6469], b: [69.9563, 685.7001], zh: 2.78, zs: 0.2, av: 0.1, piles: [0.2, 13.39], porte: [6.145, 7.445], baies: [[0.2, 6.045], [7.545, 13.39]], c: [236, 238, 240], cadre: [255, 255, 255], pierre: false, rang: 'E'},
    pasta: {boutique: 'pasta', commerce: 'tables', a: [22.8704, 848.1591], b: [22.1327, 850.7043], zh: 2.78, zs: 0.42, av: 0.1, piles: [0.2, 2.45], porte: [0.2, 1.101], baies: [[1.201, 2.45]], c: [46, 48, 51], cadre: [62, 64, 68], pierre: false, rang: 'T'},
    faubourgs: {boutique: 'faubourgs', commerce: 'optique', a: [21.9365, 851.3814], b: [19.9878, 858.1047], zh: 2.78, zs: 0.3, av: 0.1, piles: [0.2, 6.8], porte: [0.995, 2.295], baies: [[0.2, 0.895], [2.395, 6.8]], c: [96, 104, 112], cadre: [129, 140, 151], pierre: false, rang: 'T'},
    azur: {boutique: 'azur', commerce: 'tables', a: [37.3918, 839.7406], b: [38.5135, 835.9011], zh: 2.78, zs: 0.3, av: 0.1, piles: [0.2, 3.8], porte: [0.2, 1.5], baies: [[1.6, 3.8]], c: [27, 36, 64], cadre: [36, 48, 86], pierre: false, rang: 'T'},
    finchley: {boutique: 'finchley', commerce: 'chaussures', a: [120.4974, 672.7683], b: [125.4973, 672.7985], zh: 2.78, zs: 0.3, av: 0.1, piles: [0.2, 4.8], porte: [0.2, 1.5], baies: [[1.6, 4.8]], c: [24, 24, 26], cadre: [32, 32, 35], pierre: false, rang: 'E'},
    eglantine: {boutique: 'eglantine', commerce: 'chocolat', a: [81.6284, 924.3359], b: [83.3042, 916.5134], zh: 2.78, zs: 0.42, av: 0.02, piles: [0.34, 7.66], porte: [3.35, 4.65], baies: [[0.34, 3.25], [4.75, 7.66]], c: [226, 222, 212], cadre: [255, 255, 255], pierre: true, rang: 'E'},
    francpanier: {boutique: 'francpanier', commerce: 'bio', a: [77.5513, 894.8435], b: [75.856, 902.6618], zh: 2.78, zs: 0.55, av: 0.1, piles: [0.2, 7.8], porte: [5.555, 6.855], baies: [[0.2, 5.455], [6.955, 7.8]], c: [70, 36, 40], cadre: [94, 48, 54], pierre: false, rang: 'E'},
    pouilles: {boutique: 'pouilles', commerce: 'bio', a: [79.9892, 883.601], b: [78.7177, 889.4648], zh: 2.78, zs: 0.3, av: 0.1, piles: [0.2, 5.8], porte: [0.2, 1.5], baies: [[1.6, 5.8]], c: [24, 60, 40], cadre: [32, 81, 54], pierre: false, rang: 'E'},
    chemins: {boutique: 'chemins', commerce: 'bio', a: [66.592, 948.9541], b: [64.2922, 959.5007], zh: 2.78, zs: 0.3, av: 0.1, piles: [0.2, 10.594], porte: [1.564, 2.864], baies: [[0.2, 1.464], [2.964, 10.594]], c: [29, 122, 69], cadre: [39, 164, 93], pierre: false, rang: 'E'},
    jambon: {boutique: 'jambon', commerce: 'pain', a: [71.936, 920.7392], b: [70.8764, 925.6257], zh: 2.78, zs: 0.42, av: 0.1, piles: [0.2, 4.8], porte: [1.85, 3.15], baies: [[0.2, 1.75], [3.25, 4.8]], c: [238, 238, 234], cadre: [255, 255, 255], pierre: false, rang: 'E'}
  },
  malesherbes: {
    meve: {boutique: 'm-eve', commerce: 'optique', a: [-436.5274, 793.6644], b: [-440.0124, 796.5114], zh: 3.1, zs: 0.42, av: 0.1, piles: [0.2, 4.3], porte: [1.6, 2.9], baies: [[0.2, 1.5], [3.0, 4.3]], c: [238, 238, 234], cadre: [30, 30, 32], pierre: false, rang: 'T'},
    mroddys: {boutique: 'm-roddys', commerce: 'chaussures', a: [-431.4744, 833.8111], b: [-425.8706, 828.8162], zh: 3.1, zs: 0.4, av: 0.02, piles: [0.34, 7.167], porte: [3.103, 4.403], baies: [[0.34, 3.003], [4.503, 7.167]], c: [226, 220, 206], cadre: [30, 30, 32], pierre: true, rang: 'E'}
  },
  pepiniere: {
    psentiment: {boutique: 'p-sentiment', commerce: 'restaurant', a: [-119.438, 1030.4559], b: [-111.9601, 1027.6131], zh: 2.78, zs: 0.42, av: 0.1, piles: [0.2, 7.8], porte: [3.35, 4.65], baies: [[0.2, 3.25], [4.75, 7.8]], c: [60, 34, 28], cadre: [81, 45, 37], pierre: false, rang: 'E'},
    parche: {boutique: 'p-arche', commerce: 'cafe', a: [-183.1004, 990.664], b: [-171.4726, 993.6294], zh: 2.78, zs: 0.42, av: 0.1, piles: [0.2, 11.8], porte: [5.35, 6.65], baies: [[0.2, 5.25], [6.75, 11.8]], c: [26, 34, 60], cadre: [35, 45, 81], pierre: false, rang: 'E'}
  },
  augustin: {
    vieverte: {boutique: 'vieverte', commerce: 'bio', a: [-402.6899, 903.4409], b: [-416.2518, 899.9655], zh: 3.1, zs: 0.42, av: 0.1, piles: [0.2, 13.8], porte: [10.04, 11.34], baies: [[0.2, 9.94], [11.44, 13.8]], c: [28, 32, 28], cadre: [96, 160, 70], pierre: false, rang: 'T'}
  }
};
const AUTOUR = ['vignon', 'malesherbes', 'pepiniere', 'augustin', 'haussmann', 'tronchet', 'madeleine', 'havre', 'opera'];      // les lieux dont un mur touche ces façades
const CLES = Object.fromEntries(Object.entries(VUES).filter(([l]) => l !== 'augustin').map(([l, v]) => [l, Object.keys(v).filter(c => !['finchley', 'europe'].includes(c))]));
const lancer = code => { const q = spawnSync('python3', ['-c', `import sys, json, os, io, contextlib; sys.path[:0] = ['tools/lieux/commun', 'tools/map']\nimport pres_auto as PA, fiches, annexe as AN\n${code}`], { cwd: tmp, encoding: 'utf8', env, maxBuffer: 1 << 26 }); expect(q.status, q.stderr).toBe(0); return JSON.parse(q.stdout.trim().split('\n').pop()); };

describe.skipIf(!python)('T1056 : murs voisins, angles, pieds de mur', () => {
  beforeAll(() => {
    for (const d of ['tools/lieux', 'tools/map', 'shared/lieux']) fs.cpSync(path.join(DEPOT, d), path.join(tmp, d), { recursive: true, filter: s => !/__pycache__|[/\\]data$/.test(s) });
    fs.mkdirSync(path.join(tmp, Z), { recursive: true }); for (const z of ZONES) if (AUTOUR.includes(z.nom) && fs.existsSync(path.join(DEPOT, Z, nomPaquet(z)))) fs.copyFileSync(path.join(DEPOT, Z, nomPaquet(z)), path.join(tmp, Z, nomPaquet(z)));
    for (const [l, v] of Object.entries(VUES)) fs.writeFileSync(path.join(tmp, 'tools/lieux', l, 'devantures.json'), JSON.stringify(v));
  });
  afterAll(() => fs.rmSync(tmp, { recursive: true, force: true }));

  it('à un angle aigu, une salle qui sortirait dans la rue d\'à côté est refusée, avec le fond mesuré ; 14 m tout juste passent', () => {
    const r = lancer(`print(json.dumps({'fond': [PA.fond_libre(PA.releve('vignon')[c]) for c in ('europe', 'finchley', 'azur')]} | {l: {c: non for c, m, g, non in PA.trier(l, PA.releve(l), fiches.fiches()[l]['paquet'].get('pres', []))} for l in ('vignon', 'malesherbes', 'pepiniere', 'augustin')}))`);
    expect(r.vignon.finchley).toMatch(/sort de l'immeuble dans la rue d'à côté : 1\.\d m de fond/); expect(r.fond[0]).toBeLessThan(1); expect(r.fond[1]).toBeLessThan(2); expect(r.fond[2]).toBe(3); expect(r.augustin.vieverte ?? '').not.toMatch(/trop large/);
    for (const [l, c] of [['vignon', 'faubourgs'], ['vignon', 'azur'], ['malesherbes', 'meve'], ['malesherbes', 'mroddys'], ['pepiniere', 'psentiment']]) expect(r[l][c] ?? null, c).toBeNull();
  }, 120000);
  it('une boutique neuve refusée, ou qu\'un mur traverse encore, est laissée de côté : la rue continue ; déjà livrée, l\'outil s\'arrête', () => {
    const r = lancer(`
import pres_paquets as PP
vues = PA.releve('vignon'); f = fiches.LIEUX + '/vignon/fiche.json'; texte = open(f).read(); poses = lambda: [p['cle'] for p in json.load(open(f))['paquet']['pres'] if p.get('auto')]
def essai(cles, livrees=()):
    F = json.loads(texte); F['paquet']['pres'] = [p for p in F['paquet'].get('pres', []) if not p.get('auto')] + [PA.entree(c, PA.ranger(vues[c])[0], vues[c], 0) for c in cles]; json.dump(F, open(f, 'w'))
    chemin = lambda c: PA.paquet_de('vignon', next(p for p in json.load(open(f))['paquet']['pres'] if p['cle'] == c)); fichiers = {c: chemin(c) for c in cles}; [open(fichiers[c], 'w').close() for c in livrees]
    def paquet(nom, p, *a):
        if p['cle'] == 'azur': raise PA.Refus('azur : trop de triangles')
        open(fichiers[p['cle']], 'w').close()
    PP.paquet = paquet; PP.metier = lambda n: None; PA.degager = lambda nom, l: {p['cle']: vues[p['cle']] for p in l}; PA.intrus = lambda nom, v: {c: ['augustin'] for c in v if c == 'pasta'}
    PA.retraits = PA.oubliees_du_lieu = lambda *a: {}; fiches.generer = lambda *a: None; fiches.empreinte = lambda *a: None; fiches.verifier_versions = lambda *a: None; s = io.StringIO(); arret = None
    try:
        with contextlib.redirect_stdout(s): PA.batir('vignon')
    except (SystemExit, PA.Refus) as e: arret = str(e)
    q = poses(), [c for c in cles if os.path.exists(fichiers[c])], [l for l in s.getvalue().split('\\n') if 'LAISS' in l], arret; [os.remove(x) for x in fichiers.values() if os.path.exists(x)]; open(f, 'w').write(texte); return q
print(json.dumps([essai(['azur', 'pasta', 'jambon']), essai(['pasta'], ['pasta']), essai(['azur'], ['azur'])]))`);
    expect(r[0].slice(0, 2)).toEqual([['jambon'], ['jambon']]); expect(r[0][2]).toHaveLength(2); expect(r[0][2].join()).toMatch(/azur : trop de triangles.*pasta : un mur traverse encore sa salle \(augustin\)/); expect(r[0][3]).toBeNull();
    expect(r[1][3]).toMatch(/un mur caché traverse encore/); expect(r[2][3]).toMatch(/azur : trop de triangles/);
  }, 60000);
  it('`royale` et `madeleine` se relèvent par leur propre constructeur, ou disent quel relevé manque', () => {
    const r = lancer(`
import zones, tempfile
F = fiches.fiches(); r = {}
for nom in ('royale', 'madeleine'):
    try: PA.constructeur(nom, F[nom]); r[nom] = 'prêt'
    except SystemExit as e: r[nom] = str(e)
zones.HERE = tempfile.mkdtemp(); os.mkdir(zones.HERE + '/data'); zones.projection = lambda: 'projection'
for nom in ('royale', 'madeleine'):
    source = F[nom]['paquet'].get('releve_de', nom); open(zones.HERE + '/data/' + source + '.osm', 'w').write('x'); setattr(zones, nom, lambda src, proj: [os.path.basename(src), proj]); r[nom + ' relevé'] = PA.constructeur(nom, F[nom])()
print(json.dumps(r))`);
    for (const l of ['royale', 'madeleine']) { expect(r[l]).toMatch(/prêt|relevé absent, tools\/map\/data\/royale\.osm/); expect(r[l + ' relevé']).toEqual(['royale.osm', 'projection']); }
  }, 60000);
  // Le chemin de `batir` sans ses photos : la coupe du lieu, puis celle des voisins. `reste` est ce que `batir` refuse de livrer.
  it('les murs et le décor d\'ici et des voisins s\'ôtent, sans rien nommer dans la fiche ; ce qui ne peut pas l\'être est dit', () => {
    fs.writeFileSync(path.join(tmp, 'cles.json'), JSON.stringify(CLES));
    const r = lancer(`
import numpy as np, pres_paquets as PP, avant_photos
def rouvrir(ici, l):                                                                # le jour où ces rues seront posées pour de bon, leurs murs repartent d'ici comme avant la pose
    d, b = AN.lire(ici); neufs = {}
    for m in PA.dessinees(d):
        if any(k.startswith(('pres/', l + '/')) for k, _ in m.get('coupes', [])):
            A, I = PA.tableaux(m, b); tete, q = PA.bouts(m, I); a = lambda k: k.startswith(('pres/', l + '/')); neufs[m['nom']] = (A, np.concatenate([tete, *(i for k, i in q if a(k)), *(i for k, i in q if not a(k))])); m['coupes'] = [[k, len(i)] for k, i in q if not a(k)]
    if neufs: AN.ecrire(d, b, neufs, ici)
r = {}
for l, cles in json.load(open(os.environ['LIEUX_RACINE'] + '/cles.json')).items():
    f = fiches.LIEUX + '/%s/fiche.json' % l; F = json.load(open(f)); vues = PA.releve(l); F['paquet']['pres'] = [p for p in F['paquet'].get('pres', []) if not p.get('auto')] + [PA.entree(c, PA.ranger(vues[c])[0] or 'vetements', vues[c], 0) for c in cles]; json.dump(F, open(f, 'w'))
    if not os.path.exists(fiches.LIEUX + '/%s/pres.py' % l): open(fiches.LIEUX + '/%s/pres.py' % l, 'w').write('PROF = 3.0\\nRECETTES = {}\\n')
    paquet = lambda n: os.path.join(fiches.SORTIE, fiches.nom_paquet(n, fiches.fiches()[n])); tous = [n for n in fiches.fiches() if fiches.fiches()[n].get('paquet') and os.path.exists(paquet(n))]
    with contextlib.redirect_stdout(io.StringIO()):
        for n in tous: rouvrir(paquet(n), l)
        PA.retraits(l); fi = fiches.fiches()[l]; vues = {c: PA.releve(l)[c] for c in cles}; avant = PA.intrus(l, vues)
        d, b = avant_photos.lire(l, paquet(l)); d, b, _ = PA.ouvrir_chez(l, d, b); PP.couper(l, fi, d, b, paquet(l))
        for n in sorted({n for q in avant.values() for n in q} - {l}): d, b, _ = PA.ouvrir_chez(n, *AN.lire(paquet(n))); AN.ecrire(d, b, {}, paquet(n))
    r[l] = {'avant': avant, 'reste': PA.intrus(l, vues), 'oubli': PA.oubliees_du_lieu(l, vues)}
print(json.dumps(r))`);
    const vu = (l, c, n) => expect(r[l].avant[c] ?? [], `${c} : ${n}`).toContain(n);
    for (const c of ['azur', 'pasta', 'faubourgs']) vu('vignon', c, 'haussmann'); vu('malesherbes', 'meve', 'augustin'); vu('pepiniere', 'psentiment', 'havre');      // des murs dans le plan de la glace, ou dans l'ouverture
    for (const c of ['eglantine', 'francpanier', 'pouilles', 'chemins', 'jambon']) vu('vignon', c, 'vignon');      // B1491 : un flanc d'immeuble rangé avec le décor
    expect(r.vignon.reste).toEqual({}); expect(r.malesherbes.reste).toEqual({}); expect(r.vignon.oubli).toEqual({}); expect(r.malesherbes.oubli).toEqual({});
    expect(r.pepiniere.reste).toEqual({ parche: ['pepiniere'] });                    // dessinée aussi par `augustin` : `batir` la laisse de côté, jamais posée bouchée
  }, 600000);
});
