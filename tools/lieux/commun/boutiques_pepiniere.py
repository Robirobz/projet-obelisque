"""Commerces de la rue de la Pépinière, de la rue de Rome et du bout nord de la rue de l'Arcade (T586, repris d'après photos T597) : une ligne par commerce du relevé
(docs/details-pepiniere.md, où sont les vrais noms et ce qui a été vu ou non sur photo). Enseignes et devantures entrent dans les tables de
`boutiques.py` et d'`enseignes_rue.py` à l'import ; la fiche les place (`style.commerces`), le constructeur `pepiniere.py` importe ce fichier.
Métiers de soin, banques, assurances, intérim, consulat : un nom de métier neutre (docs/lieux/enseignes.md)."""
import boutiques as BO
import boutiques_boulevard as BL
import enseignes_rue as ER
from boutiques import BLANC, NOIR, B
from enseignes_rue import CREME, E, comete, poly

OR, CLAIR, ECRU, BORDEAUX, SAPIN, ROUGE, BLEU = (226, 186, 96), (240, 240, 237), (226, 216, 190), (110, 28, 36), (30, 70, 48), (206, 36, 40), (30, 70, 160)
SUIE, VERMILLON, PIERRE, FER = (22, 22, 24), (222, 78, 38), (212, 202, 180), (40, 42, 46)                    # devantures noires, stores orangés et lettres sur la pierre : vus sur les photos de 2024 et 2025


def losange(d, x, y, t, c, f): poly(d, x, y, t, c, [(0, 0.47), (0.2, 0), (0, -0.47), (-0.2, 0)])


def fronton(d, x, y, t, c, f):
    """Banque : un fronton sur trois colonnes, dessin de métier sans marque."""
    poly(d, x, y, t, c, [(-0.42, 0.18), (0, 0.42), (0.42, 0.18)], [(-0.42, -0.36), (0.42, -0.36), (0.42, -0.27), (-0.42, -0.27)], *[[(u - 0.06, -0.24), (u + 0.06, -0.24), (u + 0.06, 0.12), (u - 0.06, 0.12)] for u in (-0.24, 0.0, 0.24)])


def fleche(d, x, y, t, c, f): poly(d, x, y, t, c, [(-0.42, -0.08), (0.42, 0.3), (0.12, -0.3)])


ER.ACCENTS.update({'û': ('u', 0)})
ER.DRAPEAUX.update({'dr-carotte': (losange, (236, 232, 222), (204, 30, 34)), 'dr-poste': (fleche, (250, 206, 40), (24, 36, 110)), 'dr-banque': (fronton, (24, 50, 130), BLANC)})
ER.RUE.update({
    # T605 : le hall d'automobiles en noir et blanc (photo 2025-07), et non le jaune du lieu `augustin`
    'p-renaudot': E('renaudot', (20, 20, 20), BLANC, 'baton', 0.2, 0.18),
    # rue de la Pépinière, côté nord
    'p-midorel': E('MIDOREL', SUIE, BLANC, 'baton', 0.2, 0.3), 'p-vivarola': E('VIVAROLA', SUIE, BLANC, 'baton', 0.18, 0.34), 'p-blague': E('LA BLAGUE DORÉE', BORDEAUX, OR, 'plume'),
    'p-zestine': E('Zestine', CLAIR, SUIE, 'main', 0.18, 0.16, 0.2), 'p-dentaire': E('CENTRE DENTAIRE', SUIE, BLANC, 'baton', 0.18, 0.3), 'p-cendre': E('LE CLUB SANS CENDRE', CLAIR, (206, 60, 30), 'baton', 0.18, 0.26, filet=VERMILLON),
    'p-pressing': E('PRESSING', (52, 62, 78), BLANC, 'plume', esp=0.5), 'p-velours': E('SUSHI VELOURS', SUIE, BLANC, 'baton', 0.2, 0.28, emb=BL.pastille, ce=(214, 30, 44)), 'p-optique1': E('OPTIQUE', SUIE, BLANC, 'baton', 0.2, 0.34),
    'p-opale': E("ONGLES D'OPALE", VERMILLON, BLANC, 'baton', 0.18, 0.26), 'p-partronde': E('LA PART RONDE', (214, 70, 36), CREME, 'baton', 0.26, 0.2), 'p-traiteur': E('Traiteur Asiatique', (150, 142, 132), (30, 28, 28), 'main', 0.18, 0.16, 0.2, emb=BL.pastille, ce=(200, 40, 36)),
    'p-centrale': E('OPTIQUE CENTRALE', SUIE, BLANC, 'baton', 0.26, 0.22), 'p-belvalon': E('BELVALON', (22, 40, 34), BLANC, 'plume', esp=0.4), 'p-assurance1': E('ASSURANCE', (200, 204, 206), (20, 120, 130), 'baton', 0.2, 0.3, filet=(40, 170, 180)),
    'p-ordinaire': E('Ordinaire', (150, 226, 208), SUIE, 'baton', 0.2, 0.2, part=0.7), 'p-coupons': E('Coupons Saint-Paulin', CLAIR, (200, 40, 40), 'baton', 0.18, 0.18, part=0.7), 'p-petille': E('PÉTILLE VR', SUIE, BLANC, 'baton', 0.22, 0.3),
    'p-croisee': E('Croisée Ville', CLAIR, (28, 128, 70), 'baton', 0.22, 0.2, part=0.7), 'p-diamantine': E('HÔTEL DIAMANTINE', SUIE, OR, 'plume', esp=0.3), 'p-gazette': E('Bonne Gazette', (34, 36, 40), BLANC, 'baton', 0.18, 0.16, part=0.7),
    'p-adieux': E('LE QUAI DES ADIEUX', (124, 30, 32), OR, 'plume'),
    # côté sud
    'p-optique2': E('OPTIQUE', SUIE, BLANC, 'baton', 0.2, 0.34), 'p-etabli': E("L'ÉTABLI DU TAILLEUR", PIERRE, FER, 'baton', 0.16, 0.3), 'p-assurance2': E('ASSURANCE', PIERRE, BLEU, 'baton', 0.2, 0.3),
    'p-tournure': E('Tournure', PIERRE, FER, 'main', 0.18, 0.16, 0.2), 'p-tbmer': E('TB MER', CLAIR, (30, 60, 170), 'baton', 0.26, 0.3, 0.2), 'p-consulat': E('CONSULAT', (206, 196, 174), (64, 58, 50), 'plume', esp=0.34),
    'p-eclair': E('Éclair Danse', (206, 178, 138), (50, 40, 34), 'baton', 0.18, 0.18, part=0.7), 'p-atlantoise': E('HÔTEL ATLANTOISE', (60, 64, 70), BLANC, 'plume'), 'p-seoul': E('COSMÉTIQUE DE SÉOUL', (40, 90, 190), BLANC, 'baton', 0.18, 0.26),
    'p-oeilneuf': E('OEIL NEUF', CLAIR, SUIE, 'baton', 0.18, 0.34), 'p-fleurs': E('FLEURS', (244, 206, 50), SUIE, 'baton', 0.22, 0.34), 'p-medical': E('CENTRE MÉDICAL', (190, 206, 214), (56, 86, 118), 'baton', 0.18, 0.3),
    'p-optique3': E('OPTIQUE', SUIE, BLANC, 'baton', 0.24, 0.3), 'p-audition2': E('AUDITION', SUIE, BLANC, 'baton', 0.2, 0.3), 'p-poste': E('POSTE', PIERRE, (24, 36, 110), 'baton', 0.24, 0.34),
    'p-laser': E('SOINS LASER', CLAIR, (110, 112, 116), 'baton', 0.17, 0.34), 'p-parvis': E('LE PARVIS DE ROME', VERMILLON, CREME, 'plume'),
    # rue de Rome
    'p-assurance3': E('ASSURANCE', PIERRE, (26, 60, 140), 'baton', 0.2, 0.3), 'p-banque3': E('BANQUE', PIERRE, (24, 34, 110), 'plume', esp=0.34), 'p-balancier': E("L'Atelier du Balancier", (120, 122, 124), (30, 30, 32), 'main', 0.18, 0.16, 0.2),
    'p-copie': E('COPIE-COMÈTE', SUIE, BLANC, 'baton', 0.2, emb=comete, ce=(232, 84, 36)), 'p-finsbridge': E('FINSBRIDGE', SUIE, CREME, 'plume', esp=0.3), 'p-audition': E('AUDITION', ROUGE, BLANC, 'baton', 0.2, 0.3),
    'p-lecteur': E('Franc Lecteur', (70, 100, 150), BLANC, 'baton', 0.18, 0.18, part=0.7, emb=BL.pastille, ce=(240, 130, 40)), 'p-papeterie': E('PAPETERIE', (236, 232, 222), (30, 30, 32), 'plume', esp=0.3), 'p-trigodon': E('Le Trigodon', (214, 70, 36), OR, 'main', 0.18, 0.16, 0.2),
    'p-tourier': E('Chocolats du Tourier', (40, 30, 24), OR, 'plume'), 'p-cabinet': E('CABINET MÉDICAL', (206, 196, 174), (64, 58, 50), 'plume'), 'p-interim1': E('INTÉRIM', (108, 114, 120), (236, 242, 244), 'baton', 0.24, 0.3, filet=(40, 150, 180)),
    'p-interim3': E('INTÉRIM', CLAIR, BLEU, 'baton', 0.22, 0.3, filet=(236, 120, 40)), 'p-kaou': E('KAOU', (226, 226, 222), (214, 60, 30), 'baton', 0.26, 0.4), 'p-lointaine': E('VIA LOINTAINE', SUIE, BLANC, 'baton', 0.17, 0.3),
    'p-cape': E('La Cape de Laine', (52, 82, 60), CREME, 'plume'), 'p-rinaldo': E('Petit Rinaldo', (24, 60, 44), CREME, 'main', 0.18, 0.16, 0.2), 'p-sentiment': E('Le Doux Sentiment', (214, 70, 36), CREME, 'plume'), 'p-banque4': E('BANQUE', CLAIR, BLEU, 'baton', 0.2, 0.3),
    'p-burons': E('Coutellerie des Burons', (120, 84, 54), CREME, 'plume'), 'p-cinqmers': E('CHAI DES CINQ MERS', SUIE, (196, 124, 74), 'baton', 0.18, 0.3),
    # rue de l'Arcade
    'p-conseil': E('CENTRE CONSEIL', CLAIR, BLEU, 'baton', 0.18, 0.3), 'p-jofane': E('COIFFURE JOFANE', CLAIR, (214, 50, 36), 'baton', 0.2, 0.26), 'p-grill': E('GRILL', SUIE, (214, 160, 90), 'plume', esp=0.4),
    'p-tapis': E('TAPIS', CLAIR, SUIE, 'baton', 0.22, 0.4), 'p-arche': E("L'ARCHE DU BOULEVARD", (22, 26, 40), BLANC, 'baton', 0.17, 0.26)})

DEPOLI = dict(fond='f-blanc', pieces=(), bas=0.9)                                    # soin : verre dépoli, rien en vitrine
BO.BOUTIQUES.update({
    'p-midorel': B('pain', 'E', NOIR, 'p-midorel', store=SUIE), 'p-vivarola': B('restaurant', 'E', NOIR, 'p-vivarola', cadre=(64, 60, 56)), 'p-blague': B('cafe', 'E', (96, 28, 34), 'p-blague', store=BORDEAUX, dr='dr-carotte', pieces=('comptoir', 'table1')),
    'p-zestine': B('mode', 'T', (238, 238, 234), 'p-zestine', 3, bas=0.2, cadre=(60, 60, 62)), 'p-dentaire': B('vide', 'T', NOIR, 'p-dentaire', cadre=(70, 72, 76), porte=0.2, **DEPOLI), 'p-cendre': B('savon', 'T', (240, 240, 238), 'p-cendre', cadre=VERMILLON, porte=0.85),
    'p-pressing': B('homme', 'T', (52, 62, 78), 'p-pressing', 2, fond='f-plis', pieces=('chemise1', 'chemise3', 'chemise2')), 'p-velours': B('comptoir-japonais', 'E', NOIR, 'p-velours', cadre=(60, 20, 22)), 'p-optique1': B('optique', 'T', NOIR, 'p-optique1', dr='dr-besicles'),
    'p-opale': B('beaute', 'T', (40, 40, 42), 'p-opale', store=VERMILLON, porte=0.15), 'p-partronde': B('tables', 'E', (214, 70, 36), 'p-partronde', cadre=(236, 226, 204), pieces=('comptoir', 'table2')),
    'p-traiteur': B('comptoir-japonais', 'T', (150, 142, 132), 'p-traiteur', 1, store=(236, 230, 214), porte=0.85), 'p-bsalon': B('coiffure', 'T', (60, 62, 66), None, 1, cadre=(196, 196, 196)),
    'p-centrale': B('optique', 'E', NOIR, 'p-centrale', 1, bas=0.3, fond='f-blanc'), 'p-belvalon': B('brasserie', 'E', (22, 40, 34), 'p-belvalon', cadre=(44, 70, 58)), 'p-assurance1': B('banque', 'T', (196, 200, 202), 'p-assurance1', cadre=(40, 170, 180), bas=0.6, porte=0.2),
    'p-ordinaire': B('bazar', 'P', (30, 30, 32), 'p-ordinaire', cadre=(120, 214, 196), bas=0.25, porte=0.3), 'p-coupons': B('rideaux', 'E', (240, 240, 236), 'p-coupons', cadre=(200, 40, 40)), 'p-petille': B('ecran', 'T', NOIR, 'p-petille', 1, fond='f-noir', porte=0.3),
    'p-croisee': B('bio', 'P', (206, 208, 208), 'p-croisee', cadre=(40, 150, 80), bas=0.3, porte=0.7), 'p-diamantine': B('hotel', 'E', NOIR, 'p-diamantine', store=SUIE), 'p-gazette': B('cafe', 'T', (34, 36, 40), 'p-gazette', 1, pieces=('comptoir', 'fauteuil')),
    'p-adieux': B('brasserie', 'E', (110, 28, 30), 'p-adieux', 1, store=(124, 30, 32), terrasse=(0.75,)),
    'p-optique2': B('optique', 'T', NOIR, 'p-optique2', 2, dr='dr-besicles'), 'p-etabli': B('homme', 'E', (206, 196, 174), 'p-etabli', 1, pierre=True, cadre=FER), 'p-renaudot': B('auto', 'E', (20, 20, 20), 'p-renaudot', pierre=True, cadre=(236, 236, 232), bas=0.2, porte=0.9),
    'p-assurance2': B('banque', 'T', (206, 196, 174), 'p-assurance2', 1, pierre=True, cadre=FER, bas=0.6, porte=0.8), 'p-tournure': B('mode', 'E', (206, 196, 174), 'p-tournure', 1, pierre=True, cadre=FER, bas=0.2, fond='f-blanc'), 'p-tbmer': B('bottines', 'E', (236, 236, 232), 'p-tbmer', store=(30, 60, 170)),
    'p-plaque': B('vide', 'T', (60, 52, 44), None, fond='f-rideau', pieces=(), bas=0.9), 'p-consulat': B('vide', 'T', (30, 32, 32), 'p-consulat', pierre=True, fond='f-rideau', pieces=(), bas=0.9), 'p-eclair': B('mode', 'T', (206, 178, 138), 'p-eclair', 2, bas=0.3),
    'p-atlantoise': B('hotel', 'E', (70, 74, 80), 'p-atlantoise', 1, store=(60, 64, 70)), 'p-seoul': B('beaute', 'T', (40, 90, 190), 'p-seoul', 1, cadre=(236, 240, 246)), 'p-oeilneuf': B('optique', 'T', (238, 238, 236), 'p-oeilneuf', 3, cadre=(40, 40, 44), porte=0.85),
    'p-fleurs': B('vide', 'T', (40, 40, 36), 'p-fleurs', store=(244, 206, 50), fond='f-feuilles', pieces=(), bas=0.3), 'p-medical': B('vide', 'T', (186, 204, 212), 'p-medical', cadre=(214, 226, 232), porte=0.8, **DEPOLI),
    'p-optique3': B('optique', 'T', NOIR, 'p-optique3', 4, porte=0.2, dr='dr-besicles'), 'p-audition2': B('vide', 'T', NOIR, 'p-audition2', cadre=(70, 72, 76), porte=0.5, **DEPOLI), 'p-poste': B('envois', 'E', (206, 196, 174), 'p-poste', pierre=True, cadre=FER, bas=0.5, dr='dr-poste'),
    'p-laser': B('beaute', 'T', (238, 238, 236), 'p-laser', 1, fond='f-blanc', bas=0.8, porte=0.2), 'p-parvis': B('cafe', 'E', (44, 36, 32), 'p-parvis', 2, store=VERMILLON, terrasse=(0.75, 2.05)),
    'p-assurance3': B('banque', 'T', (206, 196, 174), 'p-assurance3', 2, pierre=True, cadre=(30, 70, 160), bas=0.6), 'p-banque3': B('banque', 'T', (206, 196, 174), 'p-banque3', pierre=True, cadre=FER, porte=0.86, bas=0.9),
    'p-balancier': B('vide', 'T', (112, 114, 116), 'p-balancier', fond='f-rideau', pieces=(), bas=0.2, porte=None), 'p-copie': B('ecran', 'T', NOIR, 'p-copie', cadre=(232, 84, 36), porte=0.2), 'p-finsbridge': B('chaussures', 'E', NOIR, 'p-finsbridge', store=SUIE, dr='dr-soulier'),
    'p-audition': B('vide', 'T', (238, 238, 236), 'p-audition', cadre=ROUGE, porte=0.5, **DEPOLI), 'p-lecteur': B('culture', 'E', (70, 100, 150), 'p-lecteur', dr='dr-livre', bas=0.4), 'p-papeterie': B('culture', 'T', (90, 60, 44), 'p-papeterie', 1),
    'p-clarkelin': B('chaussures', 'E', NOIR, 'clarkelin', 2, bas=0.3), 'p-nicodeme': B('cavistes', 'E', (112, 24, 34), 'nicodeme', dr='dr-grappe'), 'p-trigodon': B('brasserie', 'E', (44, 32, 28), 'p-trigodon', 2, store=(214, 70, 36), terrasse=(0.75,)),
    'p-tourier': B('chocolat', 'E', (40, 30, 24), 'p-tourier', store=(30, 26, 24)), 'p-cabinet': B('vide', 'T', (60, 52, 44), 'p-cabinet', pierre=True, cadre=(70, 62, 54), **DEPOLI),
    'p-interim1': B('banque', 'T', (140, 144, 148), 'p-interim1', 2, bas=0.15), 'p-interim3': B('banque', 'T', (238, 238, 236), 'p-interim3', 4, cadre=(190, 194, 198), bas=0.5, porte=0.85),
    'p-kaou': B('huiles', 'T', (150, 152, 154), 'p-kaou'), 'p-lointaine': B('chaussures', 'T', NOIR, 'p-lointaine', 1, fond='f-noir', bas=0.35), 'p-cape': B('maille', 'E', (52, 82, 60), 'p-cape', cadre=(214, 190, 130)),
    'p-rinaldo': B('restaurant', 'E', (30, 40, 34), 'p-rinaldo', 1, store=(24, 60, 44), terrasse=(0.75,)), 'p-sentiment': B('restaurant', 'E', (60, 34, 28), 'p-sentiment', 2, store=(214, 70, 36), terrasse=(0.75,)), 'p-banque4': B('banque', 'T', (236, 236, 232), 'p-banque4', 1, cadre=BLEU, bas=0.7, porte=0.2),
    'p-burons': B('couteaux', 'E', (120, 84, 54), 'p-burons', dr='dr-couteau', bas=0.6), 'p-cinqmers': B('cave', 'E', NOIR, 'p-cinqmers', cadre=(184, 116, 70)), 'p-conseil': B('banque', 'T', (238, 238, 236), 'p-conseil', 5, cadre=BLEU, bas=0.5),
    'p-jofane': B('coiffure', 'E', (30, 30, 32), 'p-jofane', cadre=(70, 70, 74)), 'p-grill': B('grill', 'T', (60, 26, 26), 'p-grill'), 'p-bureaux': B('vide', 'T', (44, 46, 50), None, cadre=(70, 72, 76), **DEPOLI),
    'p-tapis': B('rideaux', 'T', (236, 236, 232), 'p-tapis', 1), 'p-arche': B('cafe', 'E', (26, 34, 60), 'p-arche', 3, store=(22, 22, 26), terrasse=(0.75,))})
# T605 : les banques portent une enseigne en drapeau (vue bleue sur les photos), sans nom
for k in [k for k in BO.BOUTIQUES if k.startswith('p-banque')]: BO.BOUTIQUES[k]['dr'] = 'dr-banque'
