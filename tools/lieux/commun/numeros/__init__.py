"""Les numéros dont les devantures sont dessinées une à une (T747, docs/lieux/devantures.md) : un fichier `<rue>_<numéro>.py` par numéro, ici, trouvé tout seul.
Un fichier donne `LIEU`, `FACADES` {clef : dessin(F, s0, s1, H)}, `LOIN` {clef : bandes}, `images()` {nom : plaque} et, s'il change la liste, `LIGNES` {clef : ligne}.
Sans numpy ni Pillow : ce module ne dessine rien."""
import importlib.util
import os
import zlib

ICI = os.path.dirname(os.path.abspath(__file__))


def stop(texte): raise SystemExit('numeros : ' + texte)


class Numeros:
    """Les fichiers d'un lieu réunis, dans l'ordre de leurs noms : l'ordre des images fait la feuille du lieu."""
    def __init__(self, fichiers):
        self.fichiers = fichiers; self.facades, self.loin, self.lignes = {}, {}, {}; qui = {}
        for f, m in fichiers:
            manque = [n for n, t in (('LIEU', str), ('FACADES', dict), ('LOIN', dict)) if not isinstance(getattr(m, n, None), t)] + ([] if callable(getattr(m, 'images', None)) else ['images()'])
            if manque: stop('%s ne donne pas %s' % (f, ', '.join(manque)))
            if set(m.FACADES) != set(m.LOIN): stop('%s : une entrée de LOIN par entrée de FACADES, pas pour %s' % (f, ', '.join(sorted(set(m.FACADES) ^ set(m.LOIN)))))
            lignes = getattr(m, 'LIGNES', {})
            for cle, q in lignes.items():
                if len(q) != 9 or not isinstance(q[8], dict): stop('%s : la ligne de %s n’a pas la forme de celles de LISTE (9 champs, les retouches en dernier)' % (f, cle))
            for cle in sorted(set(m.FACADES) | set(lignes) | {q[3] for q in lignes.values()}):
                if cle in qui: stop('la clef de boutique « %s » est prise par %s et par %s' % (cle, qui[cle], f))
                qui[cle] = f
            self.facades.update(m.FACADES); self.loin.update(m.LOIN); self.lignes.update({cle: (f, q) for cle, q in lignes.items()})

    def images(self, prises=()):
        """Toutes les plaques ; `prises` : les noms que la feuille du lieu a déjà."""
        r, qui = {}, {n: 'la feuille du lieu' for n in prises}
        for f, m in self.fichiers:
            for nom, q in m.images().items():
                if nom in qui: stop('le nom d’image « %s » est pris par %s et par %s' % (nom, qui[nom], f))
                qui[nom] = f; r[nom] = q
        return r

    def appliquer(self, liste, ambiances):
        """`liste` (celle de `boutiques_vignon`, ambiances déjà données) avec les lignes des numéros, et le rang de chacune, qui fait ses lettres, sa porte et son allège.
        Une ligne reprise garde sa place et son rang ; une ligne ajoutée va à la fin, son rang tiré de sa clef : aucune autre ne bouge."""
        r = list(liste); rangs = list(range(len(r)))
        for cle, (f, q) in self.lignes.items():
            q = (*q[:8], dict(q[8])); neuve = q[3]; la = [i for i, v in enumerate(liste) if v[3] == cle]
            if not la and neuve != cle: stop('%s : « %s » n’est pas dans LISTE ; une boutique ajoutée porte la même clef dans sa ligne (%s)' % (f, cle, neuve))
            # la ligne qui nomme la boutique avant celles qui la redisent d'un autre côté ; puis la même rue, la plus proche
            i = min(la, key=lambda i: (liste[i][4] is None, liste[i][0] != q[0], abs(liste[i][1] - q[1]))) if la else None
            if neuve != cle and any(v[3] == neuve for v in liste): stop('%s : la clef « %s » est déjà celle d’une autre boutique de LISTE' % (f, neuve))
            if q[4] and q[5] in ('tables', 'cafe') and not {'pieces', 'fond'} & set(q[8]):
                avant = liste[i] if la and liste[i][5] in ('tables', 'cafe') else None
                if avant and 'fond' in avant[8]: q[8].update({k: avant[8][k] for k in ('fond', 'pieces') if k in avant[8]})
                elif not avant: q[8]['fond'], q[8]['pieces'] = ambiances[zlib.crc32(neuve.encode()) % len(ambiances)]
            if not la: r.append(q); rangs.append(zlib.crc32(neuve.encode()) % 9973); continue
            r[i] = q
            # les autres fronts de la même boutique (lignes sans nom) suivent son changement de clef
            if neuve != cle and liste[i][4] is not None:
                for k in la:
                    if k != i and liste[k][4] is None: r[k] = (*liste[k][:3], neuve, *liste[k][4:])
        connues = {v[3] for v in r}
        for f, m in self.fichiers:
            if set(m.FACADES) - connues: stop('%s : FACADES dessine %s, qu’aucune ligne ne porte' % (f, ', '.join(sorted(set(m.FACADES) - connues))))
        return r, rangs


def charger(lieu, dossier=ICI):
    """Les fichiers de `dossier` dont `LIEU` est `lieu`."""
    r = []
    for f in sorted(os.listdir(dossier)):
        if not f.endswith('.py') or f.startswith('_'): continue
        spec = importlib.util.spec_from_file_location('numeros.' + f[:-3], os.path.join(dossier, f)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        if not isinstance(getattr(m, 'LIEU', None), str): stop('%s ne donne pas LIEU' % f)
        if m.LIEU == lieu: r.append((f, m))
    return Numeros(r)
