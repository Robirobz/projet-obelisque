"""Boulevard Malesherbes, de la Madeleine à Saint-Augustin (T584) : ses commerces, relevés sur photos d'avril et de juin 2025 du nord de y 117, à l'estime
au sud (docs/details-malesherbes.md), l'hôtel Sédille (n° 28) et les rampes du parc de stationnement. Constructeur `boutiques_malesherbes` : une croisée de
rues (`croisee.py`) dont les boutiques sont celles du boulevard (`boutiques_boulevard.py`, `style.boulevard`), plus les lignes ci-dessous. Pièces en plus dans
`style.pieces` : `kiosque` { `x`, `y`, `cap`, `hw`, `hh`, `haut` } et `rampe` { `x0`, `y0`, `x1`, `y1`, `bas` : 1 si elle descend vers les y croissants, -1 sinon }. Aucun vrai nom ici : `enseignes.md`."""
import io, json, math, os

import numpy as np
from PIL import Image

import boutiques as BO
import boutiques_boulevard as BL
import croisee as C
import enseignes_rue as ER
from boutiques import ACIER, B, BLANC, NOIR, PIERRE
from enseignes_rue import E
from silhouettes import teinte
from repere import Repere
import voisin as VS
from repere import RepereLieu
from voisin import joindre
from zones_outils import ReliefRenvoi, trancher
from facades import RENVOI
import raccord as RA

OR, CREME, BLOND, CHENE, FONTE = (206, 172, 98), (240, 232, 208), (216, 208, 190), (150, 100, 54), (36, 38, 40)
BETON, FOND_RAMPE = (150, 146, 138), ((66, 66, 70), (50, 50, 54), (36, 36, 40), (24, 24, 27), (15, 15, 17), (9, 9, 10))


def losange(d, x, y, t, c, f): ER.poly(d, x, y, t, c, [(0.0, 0.44), (0.4, 0.0), (0.0, -0.44), (-0.4, 0.0)])


ER.RUE.update({
    # côté sud-ouest, de la Madeleine vers Saint-Augustin
    'm-tesselia': E('TESSELIA', (26, 26, 28), BLANC, 'baton', 0.18, 0.5), 'm-samsonnet': E('SAMSONNET', (17, 17, 19), BLANC, 'baton', 0.2, 0.3), 'm-pinson': E('PINSON ET PINSON', (24, 24, 26), BLANC, 'baton', 0.17, 0.3),
    'm-banque-r': E('BANQUE', (200, 16, 46), BLANC, 'baton', 0.2, 0.3), 'm-mesurier': E('Maison Mesurier', (36, 56, 44), OR, 'plume'), 'm-brogan': E('BROGAN', (35, 33, 31), (236, 230, 214), 'plume', 0.18, 0.4),
    'm-menfort': E('Menfort', (150, 62, 44), (244, 236, 214), 'plume'), 'm-stanbrook': E('STANBROOK', (58, 60, 70), BLANC, 'baton', 0.18, 0.3), 'm-genereuse': E('SOCIÉTÉ GÉNÉREUSE', (18, 18, 20), BLANC, 'baton', 0.2, 0.26, emb=losange, ce=(230, 0, 40)),
    'm-matin': E('matin salades', (40, 150, 130), BLANC, 'baton', 0.2, 0.18), 'm-rodrere': E('MAISON ROZIER', (206, 196, 174), (140, 106, 52), 'plume', 0.18, 0.3), 'm-lena': E('SANDWICHS', (30, 84, 60), (244, 238, 220), 'plume', 0.2, 0.4),
    'm-cafe-bd': E('Café du Boulevard', (226, 214, 184), (60, 44, 34), 'plume'), 'm-regence': E('Régence Bureaux', (26, 28, 30), BLANC, 'baton', 0.17, 0.2), 'm-avocats': E('AVOCATS', (60, 70, 70), BLANC, 'baton', 0.17, 0.5),
    'm-bertram': E('Bertram et Barnes', (176, 40, 38), BLANC, 'plume'), 'm-consenza': E('CONSENZA', (22, 22, 24), BLANC, 'baton', 0.17, 0.5), 'm-pintade': E('PINTADE', (20, 20, 24), BLANC, 'baton', 0.17, 0.6),
    'm-indigo': E('indigo', (30, 36, 84), BLANC, 'main', 0.2, 0.16, 0.2), 'm-bel': E('Maison Bel', (214, 52, 44), BLANC, 'plume'), 'm-mallet': E('jérémie mallet', (232, 228, 220), (30, 30, 32), 'baton', 0.16, 0.18),
    'm-caveneuve': E('La Cave Neuve', (22, 22, 24), BLANC, 'plume'), 'm-vitro': E('CRISTALUNE', (24, 58, 52), OR, 'plume', 0.2, 0.5), 'm-assemble': E('ASSEMBLE', (70, 72, 76), BLANC, 'baton', 0.2, 0.4),
    'm-comete': E('Comète Sushi', (30, 26, 30), BLANC, 'baton', 0.18, 0.2, emb=ER.comete, ce=(226, 40, 130)), 'm-germain': E('Octave Germain', (18, 18, 20), BLANC, 'baton', 0.16, 0.2), 'm-fermiere': E('La Belle Fermière', (63, 107, 53), BLANC, 'main', 0.2, 0.14, 0.15),
    'm-finchley': E('FINCHLEY', (26, 34, 52), OR, 'plume', 0.18, 0.4), 'm-eve': E("OPTIQUE POMME D'ÈVE", (238, 238, 234), (26, 26, 28), 'baton', 0.18, 0.3),
    # côté nord-est
    'm-faucheval': E('HÔTEL FAUCHEVAL', (24, 22, 24), (226, 150, 170), 'baton', 0.16, 0.5), 'm-voltalis': E('VINVOLT', (28, 30, 34), BLANC, 'baton', 0.18, 0.6), 'm-aircimes': E('AIR CIMES', (238, 236, 232), (181, 18, 27), 'baton', 0.2, 0.3),
    'm-floralie': E('Hôtel Floralie', (32, 40, 48), OR, 'plume'), 'm-basilico': E('Menthella', (40, 44, 40), (236, 228, 204), 'plume'), 'm-mutuelle': E('MUTUELLE', (240, 240, 238), (36, 80, 140), 'baton', 0.2, 0.3, emb=losange, ce=(0, 150, 220)),
    'm-partages': E('bureaux partagés', (222, 226, 228), (30, 60, 110), 'baton', 0.17, 0.18), 'm-francpanier': E('franc panier', (244, 242, 236), (226, 74, 30), 'baton', 0.24, 0.16), 'm-hotel': E('HÔTEL', (24, 24, 26), CREME, 'plume', 0.2, 0.5),
    'm-capeline': E('Capeline', (240, 238, 232), (24, 24, 26), 'plume', 0.18, 0.2), 'm-copie': E('COPIE ÉCLAIR', (214, 36, 40), BLANC, 'baton', 0.22, 0.2), 'm-gerance': E('GÉRANCE', (22, 22, 24), BLANC, 'baton', 0.17, 0.4),
    'm-koali': E('KOALI VOYAGES', (132, 138, 132), (236, 238, 240), 'baton', 0.18, 0.3), 'm-agence': E('AGENCE IMMOBILIÈRE', (206, 196, 174), (120, 96, 50), 'plume', 0.17, 0.3), 'm-tabac': E('TABAC', (40, 30, 28), (236, 64, 52), 'baton', 0.22, 0.4),
    'm-nacre': E('La Nacre Noire', (20, 20, 22), OR, 'plume'), 'm-roddys': E('RODRIGUE PASDELOUP', (226, 220, 206), (26, 26, 28), 'baton', 0.2, 0.3), 'm-cedre': E('Cèdre Royal', (26, 26, 28), BLANC, 'plume'), 'm-comptoir': E('Comptoir du Boulevard', (236, 232, 222), (26, 26, 28), 'plume')})

BO.BOUTIQUES.update({
    'm-tesselia': B('auto', 'P', PIERRE, 'm-tesselia', pierre=True, bas=0.15, cadre=(30, 30, 32)), 'm-samsonnet': B('telephones', 'E', (20, 20, 22), 'm-samsonnet', pierre=True, bas=0.2, cadre=(24, 24, 26)),
    'm-pinson': B('sacs', 'P', (26, 26, 28), 'm-pinson', bas=0.3, cadre=(60, 58, 56), store=(52, 52, 56)), 'm-banque-r': B('banque', 'T', (238, 236, 230), 'm-banque-r', pierre=True, cadre=(200, 16, 46), bas=0.6, porte=0.2),
    'm-mesurier': B('homme', 'E', (36, 56, 44), 'm-mesurier', 1, store=(36, 56, 44), cadre=OR), 'm-brogan': B('chaussures', 'T', (35, 33, 31), 'm-brogan', cadre=(90, 84, 78), bas=0.5),
    'm-menfort': B('chaussures', 'E', (43, 36, 33), 'm-menfort', 1, store=(150, 62, 44), cadre=(190, 150, 90), porte=0.85), 'm-stanbrook': B('homme', 'E', (58, 60, 70), 'm-stanbrook', 2, store=(30, 38, 84), cadre=(30, 38, 84), bas=0.25, fond='f-blanc'),
    'm-genereuse': B('banque', 'E', (20, 20, 22), 'm-genereuse', cadre=(34, 34, 38), bas=0.3, porte=0.12), 'm-genereuse2': B('banque', 'T', (20, 20, 22), 'm-genereuse', cadre=(34, 34, 38), bas=0.3, porte=None, fond='f-gris', pieces=()), 'm-louer': B('vide', 'T', (44, 44, 48), 'bientot', fond='f-gris'),
    'm-matin': B('bio', 'E', (240, 240, 236), 'm-matin', store=(40, 150, 130), cadre=(47, 107, 79), terrasse=(0.75,), porte=0.2), 'm-rodrere': B('cavistes', 'P', PIERRE, 'm-rodrere', pierre=True, cadre=OR, bas=0.7, porte=None),
    'm-lena': B('tables', 'E', (28, 56, 44), 'm-lena', store=(30, 84, 60), cadre=(200, 180, 130), terrasse=(0.75,), pieces=('comptoir', 'table1')), 'm-cafe-bd': B('cafe', 'E', (74, 48, 36), 'm-cafe-bd', store=(226, 214, 184), cadre=(190, 150, 90), terrasse=(0.75, 2.05)),
    'm-regence': B('hotel', 'T', (26, 28, 30), 'm-regence', fond='f-hall', bas=0.2, cadre=(60, 62, 66)), 'm-avocats': B('hotel', 'T', (70, 84, 82), 'm-avocats', fond='f-hall', bas=0.1, cadre=ACIER),
    'm-bertram': B('the', 'E', (34, 30, 30), 'm-bertram', store=(176, 40, 38), cadre=OR, dr='dr-tasse'), 'm-rideau-vert': B('vide', 'T', (36, 110, 100), 'bientot', fond='f-rideau', porte=None, bas=0.2),
    'm-rideau-gris': B('vide', 'T', (100, 104, 108), 'travaux', fond='f-rideau', porte=None, bas=0.2), 'm-consenza': B('cuisine', 'E', (24, 24, 26), 'm-consenza', bas=0.2, fond='f-noir', cadre=(50, 50, 52)),
    'm-pintade': B('homme', 'E', (22, 22, 26), 'm-pintade', 3, bas=0.2, cadre=(44, 44, 50), fond='f-blanc', pieces=('chemise1', 'chemise3', 'chemise2')), 'm-indigo': B('mode', 'T', (30, 36, 84), 'm-indigo', 2, cadre=(70, 80, 140)),
    'm-bel': B('tables', 'E', (120, 84, 56), 'm-bel', store=(214, 52, 44), cadre=(150, 110, 76), terrasse=(0.75,), pieces=('table1',)), 'm-mallet': B('mode', 'E', (232, 228, 220), 'm-mallet', 4, pierre=True, cadre=(40, 40, 42), bas=0.15, fond='f-blanc', pieces=('tailleur1', 'manteau2')),
    'm-caveneuve': B('cavistes', 'T', (26, 24, 24), 'm-caveneuve', 1, store=(22, 22, 24), cadre=(110, 90, 70)), 'm-vitro': B('cristal', 'E', (24, 58, 52), 'm-vitro', cadre=OR, bas=0.5),
    'm-assemble': B('bio', 'T', (60, 62, 64), 'm-assemble', 1, store=(70, 72, 76), cadre=(120, 122, 124), porte=0.8), 'm-comete': B('comptoir-japonais', 'T', (22, 20, 22), 'm-comete', store=(30, 26, 30), cadre=(196, 24, 110), porte=0.2),
    'm-germain': B('homme', 'P', (18, 18, 20), 'm-germain', 1, bas=0.15, cadre=(36, 36, 40), fond='f-blanc', pieces=('costume', 'chemise2', 'costume')), 'm-fermiere': B('bio', 'T', (196, 160, 110), 'm-fermiere', store=(63, 107, 53), cadre=(63, 107, 53), pieces=('cageots', 'bocaux'), porte=0.85),
    'm-finchley': B('chaussures', 'E', (26, 34, 52), 'm-finchley', cadre=OR, bas=0.5, dr='dr-soulier'), 'm-eve': B('optique', 'T', (238, 238, 234), 'm-eve', cadre=(30, 30, 32)),
    'm-faucheval': B('hotel', 'P', (138, 113, 89), 'm-faucheval', pierre=True, cadre=(138, 113, 89), fond='f-hall'), 'm-voltalis': B('garage', 'P', (34, 36, 40), 'm-voltalis', bas=0.12, cadre=(70, 72, 76), porte=0.9),
    'm-aircimes': B('voyages', 'E', (238, 236, 232), 'm-aircimes', cadre=(181, 18, 27), bas=0.4), 'm-floralie': B('hotel', 'E', (32, 40, 48), 'm-floralie', store=(32, 40, 48), cadre=OR, fond='f-hall'),
    'm-basilico': B('tables', 'E', (53, 66, 47), 'm-basilico', store=(40, 44, 40), cadre=(120, 130, 100), terrasse=(0.75, 2.05), pieces=('table2', 'comptoir')), 'm-mutuelle': B('banque', 'E', (120, 124, 126), 'm-mutuelle', cadre=(236, 236, 232), bas=0.3, fond='f-gris', porte=0.85),
    'm-partages': B('hotel', 'E', (214, 218, 220), 'm-partages', cadre=(236, 238, 240), fond='f-hall', bas=0.1, porte=0.3), 'm-francpanier': B('bio', 'P', (238, 236, 230), 'm-francpanier', cadre=(232, 99, 42), bas=0.3, porte=0.3, pieces=('cageots', 'bocaux', 'cageots')),
    'm-hotel': B('hotel', 'E', (28, 28, 30), 'm-hotel', store=(24, 24, 26), cadre=(70, 70, 72), fond='f-hall'), 'm-capeline': B('homme', 'P', (240, 238, 232), 'm-capeline', 1, cadre=(250, 248, 244), bas=0.2, fond='f-blanc', pieces=('costume', 'chemise1', 'costume', 'chemise3')),
    'm-copie': B('envois', 'T', (214, 36, 40), 'm-copie', cadre=(214, 36, 40), bas=0.4), 'm-gerance': B('banque', 'T', (24, 24, 26), 'm-gerance', bas=0.5, fond='f-lames'),
    'm-sedille': B('vide', 'T', BLOND, store=BLOND, porte=None, pieces=()), 'm-koali': B('voyages', 'E', (132, 138, 132), 'm-koali', cadre=(170, 176, 170), bas=0.5),
    'm-agence': B('banque', 'T', (50, 44, 40), 'm-agence', pierre=True, cadre=(60, 50, 44), bas=0.6, fond='f-blanc'), 'm-tabac': B('cafe', 'T', (40, 30, 28), 'm-tabac', cadre=(170, 40, 36)),
    'm-nacre': B('brasserie', 'P', (20, 20, 20), 'm-nacre', store=(20, 20, 22), cadre=OR, terrasse=(0.75, 2.05)), 'm-roddys': B('chaussures', 'E', (226, 220, 206), 'm-roddys', 1, pierre=True, cadre=(30, 30, 32), bas=0.4, fond='f-sable'),
    'm-cedre': B('tables', 'T', (22, 22, 24), 'm-cedre', store=(26, 26, 28), cadre=(47, 91, 58), pieces=('table2',)), 'm-comptoir': B('cafe', 'E', (40, 36, 34), 'm-comptoir', store=(236, 232, 222), cadre=(58, 42, 34), terrasse=(0.75,))})

H_SEDILLE = (5.0, 8.4, 12.0, 14.6)                                                 # planchers et corniche de l'hôtel, lus sur la photo d'avril 2025 (à 0,5 m près)


def sedille(F, s0, s1, H, pierre):
    """Hôtel Sédille (n° 28, monument historique) : quatre niveaux de pierre blonde à bossages, porte de chêne au milieu sous un encadrement sculpté, baies à
    grilles, long balcon à consoles sous des croisées à frontons, attique bas. Posé 5 cm devant le front de la rue, qu'il couvre jusqu'à sa corniche."""
    m, L = (s0 + s1) / 2, s1 - s0; z1, z2, z3, zc = H_SEDILLE; ombre, clair, vitre = teinte(BLOND, 0.62), teinte(BLOND, 1.07), (104, 116, 124)
    F.pan(s0, s1, 0.0, zc, 0.05, BLOND); F.pan(s0, s1, 0.0, 0.55, 0.08, teinte(BLOND, 0.9)); [F.pan(s0, s1, z, z + 0.07, 0.056, ombre) for z in [0.55 + 0.48 * k for k in range(1, 17)] if z < z2 - 0.3]
    for z, d, h in ((z1 - 0.2, 0.16, 0.2), (z2 - 0.24, 0.72, 0.2), (z3 - 0.18, 0.14, 0.18), (zc - 0.3, 0.42, 0.3)): F.bloc(s0, s1, 0.05, d, z, z + h, clair, 'fhb')
    F.bloc(m - 1.45, m + 1.45, 0.05, 0.24, 0.0, 3.7, clair, 'fgd'); F.bloc(m - 1.75, m + 1.75, 0.05, 0.4, 3.7, 3.98, clair, 'fgdhb'); F.pan(m - 1.0, m + 1.0, 0.0, 3.3, 0.25, CHENE)
    for g in (-1, 1): [F.pan(m + g * 0.5 - 0.36, m + g * 0.5 + 0.36, a, b, 0.26, teinte(CHENE, k)) for a, b, k in ((0.25, 1.0, 0.82), (1.15, 2.2, 1.14), (2.35, 3.15, 0.5))]
    F.pan(m - 0.02, m + 0.02, 0.0, 3.3, 0.262, teinte(CHENE, 0.5)); n = max(2, round((L / 2 - 2.6) / 3.2)); pas = (L / 2 - 2.2) / n; X = [m + g * (2.2 + pas * (k + 0.5)) for g in (-1, 1) for k in range(n)]
    for x in X:
        F.pan(x - 0.6, x + 0.6, 1.25, 3.1, 0.058, vitre); [F.pan(x + u - 0.03, x + u + 0.03, 1.25, 3.1, 0.07, FONTE) for u in (-0.4, -0.2, 0.0, 0.2, 0.4)]; [F.pan(x - 0.6, x + 0.6, z, z + 0.06, 0.07, FONTE) for z in (1.6, 2.2, 2.8)]; F.bloc(x - 0.78, x + 0.78, 0.05, 0.13, 3.1, 3.3, clair, 'fgdhb'); F.bloc(x - 0.74, x + 0.74, 0.05, 0.16, 1.1, 1.25, clair, 'fgdh')
        F.pan(x - 0.62, x + 0.62, z1 + 0.9, z1 + 2.9, 0.058, vitre); [F.pan(x - 0.62, x + 0.62, z, z + 0.05, 0.075, FONTE) for z in (z1 + 0.95, z1 + 1.3)]; F.bloc(x - 0.8, x + 0.8, 0.05, 0.14, z1 + 2.9, z1 + 3.05, clair, 'fb')
        F.pan(x - 0.66, x + 0.66, z2, z2 + 2.5, 0.058, vitre); F.bloc(x - 0.9, x + 0.9, 0.05, 0.2, z2 + 2.55, z2 + 2.7, clair, 'fhb'); F.E.rel([F.q(x - 0.9, 0.12, z2 + 2.7), F.q(x + 0.9, 0.12, z2 + 2.7), F.q(x, 0.12, z2 + 3.15)], (*F.n, 0), clair, 1.0)
        F.pan(x - 0.5, x + 0.5, z3 + 0.7, z3 + 1.9, 0.058, vitre); [F.bloc(x + g * 0.95 - 0.12, x + g * 0.95 + 0.12, 0.05, 0.62, z2 - 0.7, z2 - 0.24, clair, 'fgd') for g in (-1, 1)]
    for a, b in zip(sorted(X), sorted(X)[1:]):
        if b - a < pas + 0.1: c = (a + b) / 2; F.bloc(c - 0.3, c + 0.3, 0.05, 0.13, z1 + 1.5, z1 + 2.5, clair, 'fgdhb')
    k = max(8, round(L / 0.22)); [F.pan(s0 + L * (i + 0.5) / k - 0.014, s0 + L * (i + 0.5) / k + 0.014, z2, z2 + 0.95, 0.7, FONTE) for i in range(k)]; [F.pan(s0, s1, z, z + 0.05, 0.705, FONTE) for z in (z2 + 0.08, z2 + 0.92)]


BL.FACADES['m-sedille'] = sedille


def construire(nom, fiche):
    f = os.path.join(C.B.DONNEES, nom + '.json')
    if not os.path.exists(f): raise SystemExit('relevé absent : python3 tools/lieux/lieu.py %s --releve' % nom)
    M = Malesherbes(nom, fiche, json.load(open(f, encoding='utf-8'))); sim, vie, mailles, textures, mats, *reste = M.rendre()
    if 'place' in M.st: place(M, mailles, textures, mats, M.st['place'])
    return (sim, vie, mailles, textures, mats, *reste)


class PorteLien(VS.Porte):
    """Le repère d'une porte qui n'est pas celle du parent : origine (x, y), y du repère vers (nx, ny), x à sa droite."""
    def __init__(self, x, y, nx, ny): RepereLieu.__init__(self, x, y, math.degrees(math.atan2(ny, nx))); self.retour = RepereLieu(*self.lieu(0, 0), 90.0 - math.degrees(self.a))


def _moitie(P, t):
    """Une texture du paquet voisin à demi-taille, même de hauteur impaire (`voisin._demi` veut des côtés pairs)."""
    r = {**{k: v for k, v in t.items() if k != 'o'}, 'l': t['l'] // 2, 'h': t['h'] // 2}
    if t['c']: v = P.image(t)[:r['h'] * 2, :r['l'] * 2].astype(float); r['data'] = np.round((v[::2, ::2] + v[1::2, ::2] + v[::2, 1::2] + v[1::2, 1::2]) / 4).astype(np.uint8).tobytes(); return r
    s = io.BytesIO(); Image.open(io.BytesIO(P.octets(t))).resize((r['l'], r['h']), Image.BOX).save(s, 'WEBP', quality=88, method=6); r['data'] = s.getvalue(); return r


def place(B, mailles, textures, mats, r):
    """T596 : la place de la Madeleine vue du boulevard, tirée de son paquet (`voisin.raccorder`), sol compris. `style.place` : { `porte` [x, y, nx, ny] (mètres du jeu,
    normale vers la place), `barriere` [x0, x1, y] dans le repère de cette porte, `coin` (polygone de sol, mètres du jeu, premier point dans le cadre), puis les champs de `repli` }. Ses façades lisent son atlas, serré autrement que celui d'ici : il vient à demi-taille, sous un autre nom."""
    q = PorteLien(*r['porte']); au_sol = tuple(B.nom + '-' + k for k in ('sol', 'bordures', 'peinture')); n = len(mailles)
    for e in mailles:
        if e['nom'].startswith(au_sol): e['m'] = q.percer(e['m'], y=r['sol'][1])
    # T601 : le coin de trottoir devant le pan coupé du sud, hors du cadre d'ici et que la place ne dessine plus quand ce lieu est montré : au ton du sol le plus proche
    sol = next(e['m'] for e in mailles if e['nom'] == B.nom + '-sol'); P = np.array(sol.a['position']).reshape(-1, 3); i = int(np.argmin(np.hypot(P[:, 0] - r['coin'][0][0], -P[:, 2] - r['coin'][0][1]) + 1e3 * (np.abs(P[:, 1]) > 0.05)))
    sol.face([(x, y, 0.0) for x, y in r['coin']], (0, 0, 1), uv=[tuple(sol.a['uv'][2 * i:2 * i + 2])] * len(r['coin']))
    VS.raccorder(B, mailles, textures, mats, 'madeleine', q, 'loin-madeleine', 1, r); P = VS.Paquet('madeleine'); T = {t['nom']: t for t in P.doc['tex']}; N = {m['nom']: m for m in P.doc['mats']}
    for e in mailles[n:]:
        if e['mat'].startswith('z-mur'):
            k = 'z-place-' + e['mat'][2:]
            if all(m['nom'] != k for m in mats): mats.append({**N[e['mat']], 'nom': k, 'tex': {a: 'place-' + t for a, t in N[e['mat']]['tex'].items()}})
            e['mat'] = k
    textures += [{**_moitie(P, T[t]), 'nom': 'place-' + t} for t in ('facade', 'facade-m')]; mailles[:] = [e for e in mailles if e['m'].tri()]
    # T601 : la barrière du lien, contre le bord de l'aire d'ici (2,5 m passé la porte) ; elle s'enfonce quand la place est là
    W = ReliefRenvoi(B.O, (1, 1, 1), RENVOI, 0.4); RA.barriere(Repere(W, q.x, q.y, q.a), *r['barriere']); mailles.append(dict(nom='porte-madeleine', mat='vcFlat', m=W))


class Malesherbes(C.Croisee):
    def fermer_rue(self, u, w):
        """T673 : rien de fixe en travers du débouché sur la place de la Madeleine. Le brouillon fermait ce bout d'aire sans mur par des barrières et des potelets, solides,
        0,55 m dans la place : porte ouverte, on ne passait ni à pied ni en voiture. La barrière `porte-madeleine` ferme le débouché, et s'efface quand la place est là.
        Seules les rangées le long du plan de la porte partent ; celles des côtés (au nord et au sud du débouché) restent."""
        r = self.st.get('place')
        if r:
            gx, gy, nx, ny = r['porte']; a, b = self.rl.jeu(*u), self.rl.jeu(*w)
            if all(abs((x - gx) * nx + (y - gy) * ny) < 4.5 for x, y in (a, b)) and abs((b[0] - a[0]) * nx + (b[1] - a[1]) * ny) < 0.3 * math.dist(a, b): return
        super().fermer_rue(u, w)

    def _matieres(self, mailles, textures, mats, copies):
        """T596 : le relief des boutiques et les volumes rejoignent les blocs du mobilier, taillés aux mêmes plans (même matière, même portée) : quatre appels de moins,
        qui paient les barrières et les vues lointaines des deux portes."""
        super()._matieres(mailles, textures, mats, copies); K = {e['nom']: e for e in mailles}; nom = self.nom; blocs = sorted(n for n in K if n.startswith(nom + '-mobilier'))
        axe, long = ('x', self.p.x1 - self.p.x0) if self.s['nx'] else ('y', self.p.y1 - self.p.y0); o = self.p.x0 if axe == 'x' else self.p.y0
        for base in ('-boutiques-relief', '-volumes'):
            L = [e for e in mailles if e['nom'].startswith(nom + base)]; reste = L[0]['m']; [joindre(reste, e['m']) for e in L[1:]]; mailles[:] = [e for e in mailles if e not in L]
            for i, n in enumerate(blocs, 1):
                a, reste = trancher(reste, axe, o + long * i / len(blocs)) if i < len(blocs) else (reste, None)
                if a.tri(): joindre(K[n]['m'], a)

    def p_kiosque(self, q):
        """Sortie des piétons du parc : édicule de fer vert sombre à pans de verre (le verre des vitrines, sans appel de plus), toit plat débordant."""
        R = self._place(q); hw, hh, h = q['hw'], q['hh'], q['haut']; fer = (30, 52, 44); glace = lambda P: self.BO.E[1].verre.face(P, (0, 0, 1), uv=[(0.01, 0.51), (0.99, 0.51), (0.99, 0.99), (0.01, 0.99)])
        R.bloc(-hw - 0.15, -hh - 0.15, hw + 0.15, hh + 0.15, h, h + 0.12, fer, 'hbsnoe'); R.bloc(-hw, -hh, hw, hh, 0.0, 0.5, fer, 'snoe'); [R.bloc(x - 0.05, y - 0.05, x + 0.05, y + 0.05, 0.5, h, fer, 'snoe') for x in (-hw, hw) for y in (-hh, 0.0, hh)]
        for x in (-hw, hw): glace([(*R.p(x, y), z) for y, z in ((-hh, 0.5), (hh, 0.5), (hh, h), (-hh, h))])
        for y in (-hh, hh): glace([(*R.p(x, y), z) for x, z in ((-hw, 0.5), (hw, 0.5), (hw, h), (-hw, h))])
        R.solide(0, 0, hw, hh, 'zone-borne', h); self.prendre(q['x'], q['y'], max(hw, hh) + 1); self.ombre(q['x'], q['y'], hw, hh, h, 0.6)

    def p_rampe(self, q):
        """Rampe du parc de stationnement, contre la bordure : muret de béton et garde-corps de fer sur trois côtés, lisse rouge et blanche à l'entrée, sol qui s'assombrit vers le bas. Le sol
        du lieu n'est pas percé : la rampe est un solide plein, on n'y descend pas."""
        x0, y0, x1, y1 = q['x0'], q['y0'], q['x1'], q['y1']; R = Repere(self.F, x0, y0, 0.0, self.solide); l, L = x1 - x0, y1 - y0; n = len(FOND_RAMPE); bas = q.get('bas', 1)
        for k, c in enumerate(FOND_RAMPE if bas > 0 else FOND_RAMPE[::-1]): R.plan([(0.2, L * k / n, 0.04), (l - 0.2, L * k / n, 0.04), (l - 0.2, L * (k + 1) / n, 0.04), (0.2, L * (k + 1) / n, 0.04)], c, (0, 0, 1))
        fond = L if bas > 0 else 0.0; murs = [(0.0, 0.0, 0.2, L), (l - 0.2, 0.0, l, L), (0.0, fond - 0.2 * (bas > 0), l, fond + 0.2 * (bas < 0))]
        for a, b, c, d in murs: R.bloc(a, b, c, d, 0.0, 0.42, BETON, 'hsnoe')
        for a, b, c, d in murs:
            u, v = (a + c) / 2, (b + d) / 2; long = d - b > c - a; m = max(1, round((d - b if long else c - a) / 1.5))
            for z in (0.74, 1.04): R.bloc(u - 0.025 if long else a, b if long else v - 0.025, u + 0.025 if long else c, d if long else v + 0.025, z, z + 0.05, FONTE, 'hsnoe')
            for i in range(m + 1): s = i / m; x, y = (u, b + (d - b) * s) if long else (a + (c - a) * s, v); R.bloc(x - 0.03, y - 0.03, x + 0.03, y + 0.03, 0.42, 1.09, FONTE, 'snoe')
        y = 0.0 if bas > 0 else L; R.bloc(0.25, y - 0.1, 0.45, y + 0.1, 0.0, 1.1, (120, 122, 126), 'hsnoe'); k = 6          # la lisse levante de l'entrée : ce qui arrête se voit
        for i in range(k): R.bloc(0.45 + (l - 0.75) * i / k, y - 0.04, 0.45 + (l - 0.75) * (i + 1) / k, y + 0.04, 0.94, 1.04, (236, 236, 232) if i % 2 else (204, 44, 40), 'hbsn')
        R.solide(l / 2, L / 2, l / 2, L / 2, 'zone-borne', 1.1); self.ombre((x0 + x1) / 2, (y0 + y1) / 2, l / 2, L / 2, 0.5, 0.4); [self.prendre((x0 + x1) / 2, y0 + L * (i + 0.5) / 8, l / 2 + 0.6) for i in range(8)]
