"""Regarder une vraie devanture avant de la dessiner (`docs/lieux/devantures.md`) : photos à 360° de Panoramax, redressées face à une adresse.

    python3 tools/lieux/photo_devanture.py "8 rue Godot-de-Mauroy 75009" <dossier hors du dépôt> [--large 40] [--tourne 25]

Liste d'abord les commerces qu'OpenStreetMap connaît à moins de 40 m : lui seul dit qui est là aujourd'hui, la photo ne dit que l'allure.
Écrit une image par prise de vue (les trois plus proches de la campagne la plus récente, puis la plus proche de la précédente) et dit de chacune sa date, sa distance et sa licence.
À regarder seulement : jamais dans le dépôt, ni copiée, ni décalquée (photos CC BY-SA) ; ni visage ni plaque."""
import argparse, io, json, math, pathlib, urllib.parse, urllib.request
import numpy as np
from PIL import Image

DEPOT = pathlib.Path(__file__).resolve().parents[2]


def lire(url):
    with urllib.request.urlopen(url, timeout=60) as r: return r.read()


def redresser(im, vers, haut, large, w=1400, h=1100):
    """Vue plane de `large` degrés, tournée de `vers` degrés depuis le milieu du panorama et levée de `haut`."""
    H, W = im.shape[:2]; f = w / 2 / math.tan(math.radians(large / 2)); a = math.radians(haut)
    u, v = np.meshgrid(np.arange(w) - w / 2, np.arange(h) - h / 2)
    y, z = f * math.sin(a) - v * math.cos(a), f * math.cos(a) + v * math.sin(a)
    lon, lat = np.degrees(np.arctan2(u, z)) + vers, np.degrees(np.arctan2(y, np.hypot(u, z)))
    return im[np.clip((.5 - lat / 180) * H, 0, H - 1).astype(int), ((lon / 360 + .5) % 1 * W).astype(int) % W]


METIERS = ('shop', 'amenity', 'office', 'craft', 'tourism', 'healthcare', 'leisure')
FERMES = ('disused:', 'was:', 'abandoned:', 'closed:', 'old_')
MOBILIER = {'bench', 'waste_basket', 'bicycle_parking', 'motorcycle_parking', 'parking', 'parking_space', 'parking_entrance', 'recycling', 'vending_machine', 'post_box', 'telephone', 'drinking_water', 'bicycle_rental', 'charging_station', 'toilets', 'fountain', 'taxi', 'artwork', 'information', 'loading_dock'}


def commerces(x, y, kx, ky, d):
    """Commerces d'OpenStreetMap, du plus proche au plus loin : mètres, numéro, nom, métier, fermé ou non, date de la donnée."""
    E = json.loads(lire(f'https://api.openstreetmap.org/api/0.6/map.json?bbox={x - d / kx},{y - d / ky},{x + d / kx},{y + d / ky}'))['elements']
    noeuds = {e['id']: (e['lon'], e['lat']) for e in E if e['type'] == 'node'}; r = []
    for e in E:
        t = e.get('tags', {}); vu = [(k, t[k]) for k in METIERS if k in t and t[k] not in MOBILIER]
        mort = [(k, v) for k, v in t.items() if k.startswith(FERMES) and k.split(':')[-1] in METIERS + ('name',)]
        P = [noeuds[n] for n in e.get('nodes', ()) if n in noeuds] or ([noeuds[e['id']]] if e['type'] == 'node' else [])
        if not P or not (vu or mort): continue
        a, b = sum(q[0] for q in P) / len(P), sum(q[1] for q in P) / len(P)
        etat = 'VACANT OU FERMÉ' if t.get('shop') == 'vacant' or not vu else 'ouvert'
        r.append((math.hypot((a - x) * kx, (b - y) * ky), t.get('addr:housenumber', '?'), t.get('name', '(sans nom)'), ' '.join(f'{k}={v}' for k, v in vu + mort), etat, f"modifié {e['timestamp'][:10]}", 'vérifié ' + t.get('check_date', t.get('survey:date', '?'))))
    return sorted(r)


def main():
    p = argparse.ArgumentParser(); p.add_argument('adresse'); p.add_argument('dossier', type=pathlib.Path)
    p.add_argument('--large', type=float, default=80, help='champ en degrés : 80 la devanture, 40 le lettrage')
    p.add_argument('--haut', type=float, default=8, help='degrés au-dessus de l\'horizon')
    p.add_argument('--tourne', type=float, default=0, help='degrés vers la droite (négatif : la gauche), si la boutique est à côté du numéro'); o = p.parse_args()
    ici = o.dossier.resolve()
    if ici == DEPOT or DEPOT in ici.parents: p.error('dossier dans le dépôt : ces photos n\'y entrent jamais')
    ici.mkdir(parents=True, exist_ok=True)
    lieu = json.loads(lire('https://data.geopf.fr/geocodage/search?limit=1&q=' + urllib.parse.quote(o.adresse)))['features'][0]
    x, y = lieu['geometry']['coordinates']; kx, ky = 111320 * math.cos(math.radians(y)), 111200
    print(lieu['properties']['label'], f'({y}, {x})')
    d = 40; zone = f'{x - d / kx},{y - d / ky},{x + d / kx},{y + d / ky}'
    print('OpenStreetMap (qui est là, référence) :')
    for m, *q in commerces(x, y, kx, ky, d): print(f'  {m:4.0f} m  n° ' + ' | '.join(q))
    print('Panoramax (l\'allure seulement) :')
    prises = []
    for f in json.loads(lire(f'https://api.panoramax.xyz/api/search?limit=500&bbox={zone}'))['features']:
        q = f['properties']
        if q.get('pers:interior_orientation', {}).get('field_of_view') != 360 or 'view:azimuth' not in q: continue
        e, n = (x - f['geometry']['coordinates'][0]) * kx, (y - f['geometry']['coordinates'][1]) * ky
        if math.hypot(e, n) > 27: continue
        prises.append((q['datetime'][:10], math.hypot(e, n), math.degrees(math.atan2(e, n)) - q['view:azimuth'], q.get('license'), f))
    jours = sorted({t[0] for t in prises}, reverse=True)
    if not jours: raise SystemExit('aucune photo à 360° à moins de 25 m : chercher sur Wikimedia Commons, ou le dire')
    choix = [t for i, j in enumerate(jours[:2]) for t in sorted((t for t in prises if t[0] == j), key=lambda t: t[1])[:1 if i else 3]]
    for jour, m, vers, licence, f in choix:
        im = np.asarray(Image.open(io.BytesIO(lire(f['assets']['hd']['href']))).convert('RGB'))
        nom = ici / f'{jour}-{m:.0f}m-{f["id"][:8]}-{o.large:.0f}-{o.tourne:.0f}.jpg'
        Image.fromarray(redresser(im, vers + o.tourne, o.haut, o.large)).save(nom, quality=90); print(nom, f'{m:.1f} m', licence)


if __name__ == '__main__': main()
