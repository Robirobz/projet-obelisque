"""T737 (docs/lieux/devantures-hd.md) : les paquets proches des devantures d'un lieu, et leur coupe dans le paquet du lieu.

  python3 tools/lieux/lieu.py <nom> --pres         # les deux, sur le paquet déjà construit, en quelques secondes

`paquet.pres` dit où est chaque devanture (contrat du moteur) et jusqu'à quelle hauteur elle remplace la simple (`haut`) ; sa recette est
dans `tools/lieux/<nom>/pres.py` (`RECETTES`). `paquet.pres_coupe` nomme les maillages qui cèdent : `entiers`, triangle par triangle,
seulement ceux qui tiennent dans la boîte de la devanture ; `tailles`, coupés net à ses côtés (les murs et le fond peint qui passent
derrière la glace). Rien ne change à l'image tant qu'aucune devanture proche n'est montrée : les bouts restent dessinés."""
import importlib.util, math, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI, os.path.join(ICI, '..', '..', 'map')]
import numpy as np

import annexe as AN
import fiches
import zones as Z
from zones_outils import Maille

DEVANT, DERRIERE, JEU = 1.3, 2.6, 0.12                                            # la boîte d'une devanture : banne comprise, étal simple compris
ROGNE = 0.05                                                                      # les murs taillés s'arrêtent dans l'épaisseur des murs de la pièce
TRIANGLES, OCTETS, TEXTURES = 6000, 400_000, 4 * 1024 * 1024                      # bornes du moteur (shared/zones.ts, `PRES`)


def coins(p):
    """Pied de la façade à gauche puis à droite, vu de la rue."""
    m, t = np.array((p['x'], p['y'])), np.array((-p['ny'], p['nx'])); return m - t * p['demi'], m + t * p['demi']


def paquet(nom, p, recettes):
    recette, plafond = recettes.RECETTES[p['cle']]; A = recette(*coins(p)); A.cuire(recettes.PROF, plafond); lus = A.mailles(); tex, mats = A.textures(); mailles = []
    for k, q in enumerate(lus):
        idx = q.pop('idx'); m = Maille({n: v.shape[1] for n, v in q.items()}); m.idx = idx
        for n, v in q.items(): m.a[n] = v.reshape(-1).tolist()
        mailles.append(dict(nom='pres-%s%s' % (p['cle'], '-voile' * k), mat=mats[k]['nom'], m=m, plans=1, ordre=k))
    b64, _ = Z.paquet('%s-pres-%s' % (nom, p['cle']), p['version'], {'aire': [], 'solides': [], 'trottoirs': []}, {'gens': [], 'garees': [], 'mobilier': []}, mailles, tex, mats)
    tri = sum(len(m['m'].idx) // 3 for m in mailles)
    print('%s : %d triangles, %d octets, %.2f Mio de textures ; %s' % (p['cle'], tri, len(b64), A.octets_textures() / 1048576, A.compte))
    if tri > TRIANGLES or len(b64) > min(OCTETS, p.get('octetsMax', OCTETS)) or A.octets_textures() > TEXTURES: raise SystemExit('%s : AU-DESSUS DES BORNES (%d triangles, %d octets)' % (p['cle'], TRIANGLES, OCTETS))
    fiches.ecrire(os.path.join(fiches.SORTIE, '%s-pres-%s-v%d.txt' % (nom, p['cle'], p['version'])), b64); return A


def couper(nom, fiche):
    """Range à la fin des maillages du lieu, sous `pres/<cle>`, ce que chaque devanture proche remplace. Garde les coupes des annexes ; relancer refait la même."""
    regle = fiche['paquet']['pres_coupe']; chemin = os.path.join(fiches.SORTIE, fiches.nom_paquet(nom, fiche)); prof = charger(nom).PROF
    if not os.path.exists(chemin):                                                # nouvelle version : le dernier paquet construit
        v = next(v for v in range(fiche['paquet']['version'] - 1, 0, -1) if os.path.exists(os.path.join(fiches.SORTIE, '%s-v%d.txt' % (nom, v)))); os.rename(os.path.join(fiches.SORTIE, '%s-v%d.txt' % (nom, v)), chemin)
    doc, binaire = AN.lire(chemin); neufs, avant = {}, sum(m['tri'] for m in doc['mailles'])
    for m in doc['mailles']:
        if m['nom'] not in regle['entiers'] + regle['tailles']: continue
        pl, size = bool(m.get('plans')), 4 if m['u32'] else 2
        A = {k: AN.tableau(binaire, o, n, '<f4', 4 * c if pl else 0).reshape(-1, c) for k, (o, n, c) in m['att'].items()}; idx = AN.tableau(binaire, *m['idx'], '<u%d' % size, size if pl else 0).astype(int).reshape(-1, 3)
        bouts, o = [], len(idx) - sum(n for _, n in m.get('coupes', [])); tete = [idx[:o]]
        for c, n in m.get('coupes', []): (tete if c.startswith('pres/') else bouts).append(idx[o:o + n] if c.startswith('pres/') else (c, idx[o:o + n])); o += n
        reste, neuves = np.concatenate(tete), []
        for p in fiche['paquet']['pres']:
            a, b = coins(p); t = (b - a) / np.linalg.norm(b - a); n = np.array((p['nx'], p['ny']))
            def repere(P): q = np.stack([P[:, 0], -P[:, 2]], 1) - a; return np.stack([q @ t, q @ n, P[:, 1]], 1)
            if m['nom'] in regle['tailles']:
                L = 2 * p['demi']; plans = lambda q: (ROGNE - q[:, 0], q[:, 0] - L + ROGNE, q[:, 1] + 0.02, -prof - 0.02 - q[:, 1], q[:, 2] - p['haut'] + 0.1); dedans, dehors = reste, []
                q = repere(A['position'])[reste]; loin = (np.stack(plans(q.reshape(-1, 3)), 1).reshape(-1, 3, 5) > -1e-3).all(1).any(1) | (q[..., 2].max(1) < 0.3)                                                          # tout entier d'un côté, ou le sol
                dehors.append(reste[loin]); dedans = reste[~loin]
                for k in range(5):
                    if not len(dedans): break
                    A, dedans = AN.couper_plan(A, dedans, plans(repere(A['position']))[k]); g = plans(repere(A['position']))[k][dedans].mean(1) < 0; dehors.append(dedans[~g]); dedans = dedans[g]
                pris, reste = dedans, np.concatenate(dehors)
            else:
                q = repere(A['position'])[reste]; ici = ((q[..., 0] > -JEU) & (q[..., 0] < 2 * p['demi'] + JEU) & (q[..., 1] > -DERRIERE) & (q[..., 1] < DEVANT) & (q[..., 2] < p['haut'])).all(1); pris, reste = reste[ici], reste[~ici]
            if len(pris): neuves.append(('pres/' + p['cle'], pris))
        bouts += neuves; m.pop('coupes', None); neufs[m['nom']] = (A, np.concatenate([reste, *(s for _, s in bouts)]))
        if bouts: m['coupes'] = [[k, len(s)] for k, s in bouts]
    doc['version'] = fiche['paquet']['version']; octets = AN.ecrire(doc, binaire, neufs, chemin)
    print('%s : %d octets, %d triangles (%+d) ; cèdent %s' % (os.path.basename(chemin), octets, sum(m['tri'] for m in doc['mailles']), sum(m['tri'] for m in doc['mailles']) - avant, {p['cle']: {m['nom']: n for m in doc['mailles'] for c, n in m.get('coupes', []) if c == 'pres/' + p['cle']} for p in fiche['paquet']['pres']}))


def charger(nom):
    s = importlib.util.spec_from_file_location('pres_' + nom, os.path.join(ICI, '..', nom, 'pres.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def construire(nom, paquets=True):
    fiche = fiches.fiches()[nom]
    if paquets: recettes = charger(nom); [paquet(nom, p, recettes) for p in fiche['paquet']['pres']]
    couper(nom, fiche); fiches.empreinte(nom, fiche)


if __name__ == '__main__': construire(sys.argv[1], '--coupe' not in sys.argv)
