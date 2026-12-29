"""Planche « noms cachés » (`docs/lieux/devantures.md`) : couleurs et forme suffisent-elles à reconnaître une boutique redessinée ?

    python3 tools/lieux/planche_aveugle.py <entree.json> <dossier des planches> <dossier des réponses> [--graine 3]
    python3 tools/lieux/planche_aveugle.py --corrige "A=3 B=aucun C=1" --cle <dossier des réponses>/corrige.json

La première commande écrit `manche_a.jpg` (images du jeu A, B…, photos vraies et leurres mêlées 1, 2…, noms masqués) seule dans le dossier des planches ;
`manche_b.jpg` (noms visibles, une ligne par boutique : photo puis jeu), qui donne la réponse, et la clé `corrige.json` vont dans celui des réponses.
Les deux dossiers sont hors du dépôt, ni l'un dans l'autre ni côte à côte. Au témoin : le chemin de `manche_a.jpg` seul ; celui de `manche_b.jpg`, après sa réponse.

L'entrée (chemins d'images relatifs au JSON) :

    {"boutiques": [{"nom": "…", "jeu": VUE, "photo": VUE}, …], "leurres": [VUE, … au moins quatre]}
    VUE = {"image": "x.jpg", "cadre": [x0, y0, x1, y1], "masques": [[x0, y0, x1, y1], …], "flous": [[…], …]}

Tous les rectangles sont en pixels de l'image d'origine. `masques` : TOUT ce qui nomme la boutique ou une voisine (bandeau, enseigne sur la rue,
lettres sur la vitre ou le store, menu, numéro) ; chacun est agrandi au hasard, pour que sa taille ne désigne pas la paire, puis rempli de sa teinte médiane : le fond
du panneau reste, les lettres partent. UN masque par panneau, sur toute sa longueur (mot à mot, la disposition des blocs désigne la paire), sans déborder sur une
autre teinte, et plus large que les lettres : si elles en couvrent plus de la moitié, c'est leur couleur qui reste.
Une vue sans aucune lettre le dit : `"sans_lettres": true` à la place de `masques`. `flous` : visages et plaques d'immatriculation, TOUJOURS (les deux planches).
Cadrer serré sur une devanture, à peu près en 5:4 (la forme d'une case), pour le jeu comme pour la photo. Images du jeu : les vues `net` de
`npm run check -- --lieu <nom> --images --net --vue x,y,cap` (la devanture doit y occuper au moins 300 px de large)."""
import argparse, json, pathlib, random, re
from PIL import Image, ImageDraw, ImageFont, ImageStat

DEPOT = pathlib.Path(__file__).resolve().parents[2]
# manche A : trois cases par ligne, 1998 px ; manche B : deux cases plus grandes, pour juger les lettres
CASE_A, CASE_B, COLONNES, MARGE, TITRE, FOND = (650, 520), (975, 780), 3, 12, 56, (128, 128, 128)


class Refus(Exception):
    pass


def rectangle(r, quoi):
    if not (isinstance(r, list) and len(r) == 4 and all(isinstance(v, (int, float)) for v in r) and r[0] < r[2] and r[1] < r[3]):
        raise Refus(f'{quoi} : rectangle [x0, y0, x1, y1] attendu, reçu {r}')
    return [round(v) for v in r]


def lire_vue(v, base, quoi):
    """Valide une VUE et rend (image, cadre, masques, flous)."""
    if not isinstance(v, dict) or 'image' not in v or 'cadre' not in v: raise Refus(f'{quoi} : il faut "image" et "cadre"')
    chemin = base / v['image']
    if not chemin.is_file(): raise Refus(f'{quoi} : fichier absent : {chemin}')
    im = Image.open(chemin).convert('RGB'); c = rectangle(v['cadre'], f'{quoi}, cadre')
    if c[0] < 0 or c[1] < 0 or c[2] > im.width or c[3] > im.height: raise Refus(f'{quoi} : cadre {c} hors de l\'image ({im.width} × {im.height})')
    masques = [rectangle(r, f'{quoi}, masque') for r in v.get('masques', [])]
    if bool(masques) == (v.get('sans_lettres') is True): raise Refus(f'{quoi} : donner des "masques", ou bien "sans_lettres": true')
    for m in masques:
        if m[0] >= c[2] or m[2] <= c[0] or m[1] >= c[3] or m[3] <= c[1]: raise Refus(f'{quoi} : masque {m} hors du cadre {c}')
    return im, c, masques, [rectangle(r, f'{quoi}, flou') for r in v.get('flous', [])]


def flouter(im, flous):
    """Rend une copie dont chaque rectangle est réduit à quelques pavés."""
    im = im.copy()
    for x0, y0, x1, y1 in flous:
        boite = (max(0, x0), max(0, y0), min(im.width, x1), min(im.height, y1))
        if boite[0] >= boite[2] or boite[1] >= boite[3]: continue
        bout = im.crop(boite); pave = max(1, max(bout.size) // 5)
        im.paste(bout.resize((max(1, bout.width // pave), max(1, bout.height // pave)), Image.BOX).resize(bout.size, Image.BILINEAR), boite[:2])
    return im


def masquer(im, masques, hasard):
    """Remplit chaque masque, agrandi au hasard par côté, de la teinte médiane du rectangle demandé : le fond du panneau, les lettres y étant minoritaires."""
    sortie = im.copy()
    for x0, y0, x1, y1 in masques:
        teinte = ImageStat.Stat(im.crop((max(0, x0), max(0, y0), min(im.width, x1), min(im.height, y1)))).median
        d = [round(min(x1 - x0, y1 - y0) * hasard.uniform(.04, .2)) + 1 for _ in range(4)]
        sortie.paste(tuple(teinte), (max(0, x0 - d[0]), max(0, y0 - d[1]), min(im.width, x1 + d[2]), min(im.height, y1 + d[3])))
    return sortie


def case(im, cadre, taille):
    """Le cadre, agrandi ou réduit sans étirement, centré sur un fond gris de la taille d'une case."""
    bout = im.crop(cadre); k = min(taille[0] / bout.width, taille[1] / bout.height)
    bout = bout.resize((max(1, round(bout.width * k)), max(1, round(bout.height * k))), Image.LANCZOS)
    fond = Image.new('RGB', taille, FOND); fond.paste(bout, ((taille[0] - bout.width) // 2, (taille[1] - bout.height) // 2))
    return fond


def police(corps):
    """DejaVu si la machine l'a : la police de secours de Pillow n'a pas les accents des noms."""
    try: return ImageFont.truetype('DejaVuSans.ttf', corps)
    except OSError: return ImageFont.load_default(size=corps)


def planche(groupes, taille, colonnes):
    """Empile des groupes (titre, [(étiquette, case)]) en lignes de `colonnes` cases, chaque case sous son étiquette."""
    lignes = [(titre if i == 0 else None, cases[i:i + colonnes]) for titre, cases in groupes for i in range(0, len(cases), colonnes)]
    large = MARGE + max(len(c) for _, c in lignes) * (taille[0] + MARGE)
    im = Image.new('RGB', (large, sum((TITRE if t else 0) + TITRE + taille[1] + MARGE for t, _ in lignes)), 'white')
    d = ImageDraw.Draw(im); fonte = police(36); y = 0
    for titre, cases in lignes:
        if titre:
            d.rectangle((0, y, large, y + TITRE - 6), fill=(30, 30, 30)); d.text((MARGE, y + 4), titre, font=fonte, fill='white'); y += TITRE
        for i, (nom, bout) in enumerate(cases):
            x = MARGE + i * (taille[0] + MARGE)
            d.text((x, y + 4), nom, font=fonte, fill='black'); im.paste(bout, (x, y + TITRE))
        y += TITRE + taille[1] + MARGE
    return im


def fabriquer(entree, planches, reponses, graine=None):
    planches, reponses = planches.resolve(), reponses.resolve()
    for d in (planches, reponses):
        if d == DEPOT or DEPOT in d.parents: raise Refus('dossier dans le dépôt : ces photos n\'y entrent jamais')
    if planches == reponses or planches in reponses.parents or reponses in planches.parents or planches.parent == reponses.parent:
        raise Refus('le dossier des réponses doit être loin des planches : ni le même, ni dedans, ni à côté')
    if not entree.is_file(): raise Refus(f'fichier absent : {entree}')
    q = json.loads(entree.read_text(encoding='utf-8')); base = entree.resolve().parent
    boutiques, leurres = q.get('boutiques', []), q.get('leurres', [])
    if not boutiques: raise Refus('aucune boutique')
    if len(leurres) < 4: raise Refus(f'au moins 4 leurres, reçu {len(leurres)}')
    noms = [b.get('nom') for b in boutiques]
    if not all(noms) or len(set(noms)) != len(noms): raise Refus('chaque boutique a un "nom", différent des autres')
    jeux = [(b['nom'], lire_vue(b.get('jeu'), base, f'{b["nom"]}, jeu')) for b in boutiques]
    photos = [(b['nom'], lire_vue(b.get('photo'), base, f'{b["nom"]}, photo')) for b in boutiques]
    photos += [(None, lire_vue(v, base, f'leurre {i + 1}')) for i, v in enumerate(leurres)]
    hasard = random.Random(graine)

    def cachee(_, vue):
        im, cadre, masques, flous = vue
        return case(masquer(flouter(im, flous), masques, hasard), cadre, CASE_A)

    ordre_jeux, ordre_photos = hasard.sample(jeux, len(jeux)), hasard.sample(photos, len(photos))
    lettres = [chr(65 + i) for i in range(len(ordre_jeux))]
    a = planche([('Images du jeu', [(k, cachee(*v)) for k, v in zip(lettres, ordre_jeux)]),
                 ('Photos de la rue', [(str(i + 1), cachee(*v)) for i, v in enumerate(ordre_photos)])], CASE_A, COLONNES)
    lignes = []
    for (nom, jeu), (_, photo) in zip(jeux, photos):
        lignes += [(nom if i == 0 else '', case(flouter(v[0], v[3]), v[1], CASE_B)) for i, v in enumerate((photo, jeu))]
    b = planche([('Noms visibles : à gauche la photo, à droite le jeu', lignes)], CASE_B, 2)
    numeros = [nom for nom, _ in ordre_photos]
    cle = {k: {'boutique': nom, 'photo': numeros.index(nom) + 1} for k, (nom, _) in zip(lettres, ordre_jeux)}
    planches.mkdir(parents=True, exist_ok=True); reponses.mkdir(parents=True, exist_ok=True)
    a.save(planches / 'manche_a.jpg', quality=90); b.save(reponses / 'manche_b.jpg', quality=90)
    (reponses / 'corrige.json').write_text(json.dumps({'photos': len(numeros), 'lettres': cle}, ensure_ascii=False, indent=1), encoding='utf-8')


def corriger(reponse, cle):
    """Une ligne par lettre, puis le total. La réponse donne chaque lettre une fois : un numéro de la planche, ou « aucun »."""
    if not cle.is_file(): raise Refus(f'clé absente : {cle}')
    q = json.loads(cle.read_text(encoding='utf-8'))
    mots = [re.fullmatch(r'([A-Z])=(\d+|aucun)', m) for m in reponse.split()]
    if not all(mots) or sorted(m[1] for m in mots) != sorted(q['lettres']) or any(m[2] != 'aucun' and not 1 <= int(m[2]) <= q['photos'] for m in mots):
        raise Refus(f'réponse attendue : {" ".join(k + "=?" for k in q["lettres"])} (1 à {q["photos"]}, ou aucun), reçu « {reponse} »')
    dit = {m[1]: m[2] for m in mots}; justes = 0; lignes = []
    for k, v in q['lettres'].items():
        bon = dit[k] == str(v['photo']); justes += bon
        lignes.append(f'{k} = {v["boutique"]} : ' + (f'juste (photo {v["photo"]})' if bon else f'FAUX (répondu {dit[k]}, c\'était la photo {v["photo"]})'))
    return '\n'.join(lignes + [f'{justes}/{len(q["lettres"])} reconnues'])


def main():
    p = argparse.ArgumentParser(); p.add_argument('chemins', nargs='*', type=pathlib.Path, help='entrée, dossier des planches, dossier des réponses')
    p.add_argument('--graine', type=int, help='fixe le mélange (essais seulement)')
    p.add_argument('--corrige', help='la dernière ligne du témoin'); p.add_argument('--cle', type=pathlib.Path); o = p.parse_args()
    try:
        if o.corrige is not None:
            if not o.cle or o.chemins: p.error('--corrige va avec --cle, seuls')
            print(corriger(o.corrige, o.cle))
        else:
            if len(o.chemins) != 3 or o.cle: p.error('il faut : entrée, dossier des planches, dossier des réponses')
            fabriquer(*o.chemins, graine=o.graine)
            print(o.chemins[1].resolve() / 'manche_a.jpg', o.chemins[2].resolve() / 'manche_b.jpg', sep='\n')
    except Refus as e:
        p.error(str(e))
    except json.JSONDecodeError as e:
        p.error(f'JSON illisible : {e}')


if __name__ == '__main__': main()
