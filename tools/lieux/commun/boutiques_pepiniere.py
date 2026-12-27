"""Commerces de la rue de la Pépinière, de la rue de Rome et du bout nord de la rue de l'Arcade (T586) : une ligne par commerce du relevé
(docs/details-pepiniere.md, où sont les vrais noms et ce qui a été vu ou non sur photo). Enseignes et devantures entrent dans les tables de
`boutiques.py` et d'`enseignes_rue.py` à l'import ; la fiche les place (`style.commerces`), le constructeur `pepiniere.py` importe ce fichier.
Métiers de soin, banques, assurances, intérim, consulat : un nom de métier neutre (docs/lieux/enseignes.md)."""
import boutiques as BO
import boutiques_boulevard as BL
import enseignes_rue as ER
from boutiques import BLANC, NOIR, B
from enseignes_rue import CREME, E, comete, poly

OR, CLAIR, ECRU, BORDEAUX, SAPIN, ROUGE, BLEU = (226, 186, 96), (240, 240, 237), (226, 216, 190), (110, 28, 36), (30, 70, 48), (206, 36, 40), (30, 70, 160)


def losange(d, x, y, t, c, f): poly(d, x, y, t, c, [(0, 0.47), (0.2, 0), (0, -0.47), (-0.2, 0)])


ER.ACCENTS.update({'û': ('u', 0)})
ER.DRAPEAUX.update({'dr-carotte': (losange, (236, 232, 222), (204, 30, 34))})
ER.RUE.update({
    # rue de la Pépinière, côté nord
    'p-pousse': E('La Pousse', ECRU, (48, 108, 60), 'plume'), 'p-midoria': E('midoria', (146, 198, 178), BLANC, 'baton', 0.2, 0.16, part=0.7), 'p-blague': E('LA BLAGUE DORÉE', BORDEAUX, OR, 'plume'),
    'p-dentaire': E('CENTRE DENTAIRE', CLAIR, BLEU, 'baton', 0.18, 0.3), 'p-cendre': E('LE CLUB SANS CENDRE', (22, 22, 24), BLANC, 'baton', 0.18, 0.26), 'p-valmarin': E('Pressing Valmarin', (34, 44, 96), BLANC, 'plume'),
    'p-hanabi': E('SUSHI HANABI', (20, 20, 22), BLANC, 'baton', 0.2, 0.28, emb=BL.pastille, ce=(214, 30, 44)), 'p-optique1': E('OPTIQUE', (58, 60, 64), BLANC, 'baton', 0.2, 0.34), 'p-opale': E("Ongles d'Opale", (238, 196, 204), (34, 30, 32), 'main', 0.18, 0.16, 0.2),
    'p-partronde': E('LA PART RONDE', (200, 44, 34), CREME, 'baton', 0.26, 0.2), 'p-centrale': E('OPTIQUE CENTRALE', CLAIR, ROUGE, 'baton', 0.24, 0.22), 'p-bellevue': E("Le Bellevue d'Augustin", BORDEAUX, OR, 'plume'),
    'p-assurance1': E('ASSURANCE', CLAIR, (26, 130, 72), 'baton', 0.2, 0.3), 'p-ordinaire': E('ORDINAIRE', CLAIR, (24, 24, 26), 'baton', 0.2, 0.34, filet=(60, 190, 186)), 'p-fils': E('Fils et Fuseaux', (34, 62, 48), CREME, 'plume'),
    'p-croisee': E('CROISÉE VILLE', (28, 128, 70), BLANC, 'baton', 0.22, 0.24), 'p-diamantine': E('HÔTEL DIAMANTINE', (26, 26, 28), OR, 'plume', esp=0.3), 'p-gazette': E('Bonne Gazette', ECRU, (30, 78, 92), 'baton', 0.18, 0.16, part=0.7),
    'p-adieux': E('LE QUAI DES ADIEUX', (124, 30, 32), OR, 'plume'),
    # côté sud
    'p-optique2': E('OPTIQUE', (70, 48, 34), BLANC, 'plume', esp=0.34), 'p-etabli': E("L'ÉTABLI DU TAILLEUR", (26, 34, 66), BLANC, 'baton', 0.16, 0.3), 'p-assurance2': E('ASSURANCE', CLAIR, BLEU, 'baton', 0.2, 0.3),
    'p-allure': E('ALLURE', (22, 22, 24), BLANC, 'baton', 0.17, 0.4), 'p-tbmer': E('TB MER', (26, 40, 88), BLANC, 'baton', 0.22, 0.3), 'p-consulat': E('CONSULAT', (206, 196, 174), (64, 58, 50), 'plume', esp=0.34),
    'p-embruns': E('HÔTEL LES EMBRUNS', (40, 76, 140), BLANC, 'plume'), 'p-oeilneuf': E('OEIL NEUF', CLAIR, (24, 24, 26), 'baton', 0.18, 0.34), 'p-fleurs': E('Fleurs de la Gare', (34, 84, 54), CREME, 'main', 0.18, 0.16, 0.2),
    'p-medical': E('CENTRE MÉDICAL', CLAIR, BLEU, 'baton', 0.18, 0.3), 'p-optique3': E('OPTIQUE', (120, 122, 124), BLANC, 'baton', 0.24, 0.3), 'p-poste': E('POSTE', (250, 206, 40), (24, 36, 110), 'baton', 0.24, 0.34),
    'p-laser': E('SOINS LASER', CLAIR, (110, 112, 116), 'baton', 0.17, 0.34), 'p-parvis': E('LE PARVIS DE ROME', (124, 30, 32), OR, 'plume'),
    # rue de Rome
    'p-banque3': E('BANQUE', (24, 34, 84), (250, 210, 50), 'baton', 0.2, 0.3), 'p-balancier': E("L'Atelier du Balancier", (60, 40, 30), OR, 'plume'), 'p-copie': E('COPIE-COMÈTE', ROUGE, BLANC, 'baton', 0.2, emb=comete),
    'p-finsbridge': E('FINSBRIDGE', (22, 60, 44), OR, 'plume', esp=0.3), 'p-audition': E('AUDITION', CLAIR, ROUGE, 'baton', 0.2, 0.3), 'p-troubadour': E('LE TROUBADOUR', SAPIN, OR, 'plume'),
    'p-malice': E('Mademoiselle Malice', (214, 40, 130), BLANC, 'main', 0.18, 0.16, 0.25), 'p-tourier': E('Chocolats du Tourier', (74, 46, 30), OR, 'plume'), 'p-cabinet': E('CABINET MÉDICAL', (206, 196, 174), (64, 58, 50), 'plume'),
    'p-interim1': E('INTÉRIM', CLAIR, (24, 24, 26), 'baton', 0.22, 0.3), 'p-interim2': E('INTÉRIM', (240, 120, 30), BLANC, 'baton', 0.22, 0.3), 'p-interim3': E('INTÉRIM', CLAIR, BLEU, 'baton', 0.22, 0.3),
    'p-kaou': E('KAOU', CLAIR, (24, 24, 26), 'baton', 0.22, 0.4, filet=(150, 200, 120)), 'p-lointaine': E('VIA LOINTAINE', (22, 22, 24), BLANC, 'baton', 0.17, 0.3), 'p-cape': E('La Cape de Laine', (52, 82, 60), CREME, 'plume'),
    'p-rinaldo': E('Petit Rinaldo', (190, 96, 60), CREME, 'main', 0.18, 0.16, 0.2), 'p-sentiment': E('Le Doux Sentiment', BORDEAUX, OR, 'plume'), 'p-banque4': E('BANQUE', CLAIR, BLEU, 'baton', 0.2, 0.3),
    'p-burons': E('Coutellerie des Burons', (120, 84, 54), CREME, 'plume'), 'p-chai': E('CHAI DU MONDE', (22, 22, 24), (196, 124, 74), 'baton', 0.18, 0.3),
    # rue de l'Arcade
    'p-conseil': E('CENTRE CONSEIL', CLAIR, BLEU, 'baton', 0.18, 0.3), 'p-joseph': E('COIFFURE JOSEPH', (22, 22, 24), BLANC, 'baton', 0.17, 0.3), 'p-comptoirvins': E('Le Comptoir des Vins', (110, 112, 116), BLANC, 'plume'),
    'p-voutes': E('Le Café des Voûtes', SAPIN, OR, 'plume')})

DEPOLI = dict(fond='f-blanc', pieces=(), bas=0.9)                                    # soin : verre dépoli, rien en vitrine
BO.BOUTIQUES.update({
    'p-pousse': B('restaurant', 'E', (176, 140, 98), 'p-pousse', store=ECRU), 'p-midoria': B('comptoir-japonais', 'T', (146, 198, 178), 'p-midoria', 1, porte=0.85), 'p-blague': B('cafe', 'E', (96, 28, 34), 'p-blague', store=BORDEAUX, dr='dr-carotte', pieces=('comptoir', 'table1')),
    'p-dentaire': B('vide', 'T', (236, 238, 240), 'p-dentaire', cadre=BLEU, porte=0.2, **DEPOLI), 'p-cendre': B('savon', 'T', NOIR, 'p-cendre', porte=0.85), 'p-valmarin': B('homme', 'T', (30, 38, 78), 'p-valmarin', 2, store=(34, 44, 96), fond='f-plis', pieces=('chemise1', 'chemise3', 'chemise2')),
    'p-hanabi': B('comptoir-japonais', 'E', NOIR, 'p-hanabi', cadre=(60, 20, 22)), 'p-optique1': B('optique', 'T', (58, 60, 64), 'p-optique1', dr='dr-besicles'), 'p-opale': B('beaute', 'T', (236, 200, 206), 'p-opale', store=(238, 196, 204), porte=0.15),
    'p-partronde': B('tables', 'E', (196, 48, 36), 'p-partronde', store=(200, 44, 34), pieces=('comptoir', 'table2')), 'p-partronde2': B('tables', 'T', (196, 48, 36), 'p-partronde', 1, cadre=(236, 226, 204), porte=0.85),
    'p-centrale': B('optique', 'E', (238, 238, 236), 'p-centrale', 1, cadre=ROUGE, bas=0.3), 'p-bellevue': B('brasserie', 'E', (100, 30, 36), 'p-bellevue', store=BORDEAUX, terrasse=(0.75, 2.05)), 'p-assurance1': B('banque', 'T', (238, 238, 234), 'p-assurance1', cadre=(30, 140, 80), bas=0.6, porte=0.2),
    'p-ordinaire': B('bazar', 'P', (236, 238, 236), 'p-ordinaire', cadre=(60, 190, 186), bas=0.25, porte=0.3), 'p-fils': B('rideaux', 'E', (34, 62, 48), 'p-fils', cadre=(214, 190, 130)), 'p-croisee': B('bio', 'P', (238, 240, 236), 'p-croisee', cadre=(40, 150, 80), bas=0.3, porte=0.7),
    'p-diamantine': B('hotel', 'E', (200, 190, 168), 'p-diamantine', pierre=True, store=(26, 26, 28)), 'p-gazette': B('cafe', 'T', (30, 78, 92), 'p-gazette', 1, store=ECRU, pieces=('comptoir', 'fauteuil')), 'p-adieux': B('brasserie', 'E', (110, 28, 30), 'p-adieux', 1, store=(124, 30, 32), terrasse=(0.75,)),
    'p-optique2': B('optique', 'T', (70, 48, 34), 'p-optique2', 2, cadre=(196, 156, 88)), 'p-etabli': B('homme', 'E', (26, 34, 66), 'p-etabli', 1, dr='dr-cintre'), 'p-renaudot': B('auto', 'E', (20, 20, 20), 'renaudot', cadre=(250, 212, 40), bas=0.55, porte=0.9),
    'p-assurance2': B('banque', 'T', (238, 238, 234), 'p-assurance2', 1, cadre=BLEU, bas=0.6, porte=0.8), 'p-allure': B('mode', 'E', NOIR, 'p-allure', 1, bas=0.2, fond='f-blanc'), 'p-tbmer': B('bottines', 'E', (24, 36, 78), 'p-tbmer', store=(26, 40, 88)),
    'p-plaque': B('vide', 'T', (60, 52, 44), None, fond='f-rideau', pieces=(), bas=0.9), 'p-consulat': B('vide', 'T', (52, 60, 56), 'p-consulat', pierre=True, fond='f-rideau', pieces=(), bas=0.9), 'p-embruns': B('hotel', 'E', (40, 70, 120), 'p-embruns', 1, store=(40, 76, 140)),
    'p-oeilneuf': B('optique', 'T', (238, 238, 236), 'p-oeilneuf', 3, cadre=(40, 40, 44), porte=0.85), 'p-fleurs': B('vide', 'T', SAPIN, 'p-fleurs', store=(34, 84, 54), fond='f-feuilles', pieces=(), bas=0.3), 'p-medical': B('vide', 'T', (236, 238, 240), 'p-medical', cadre=BLEU, porte=0.8, **DEPOLI),
    'p-optique3': B('optique', 'T', (120, 122, 124), 'p-optique3', 4, porte=0.2), 'p-poste': B('envois', 'E', (250, 206, 40), 'p-poste', cadre=(28, 40, 96), bas=0.5), 'p-laser': B('beaute', 'T', (238, 238, 236), 'p-laser', 1, fond='f-blanc', bas=0.8, porte=0.2),
    'p-parvis': B('cafe', 'E', (110, 28, 30), 'p-parvis', 2, store=(124, 30, 32), terrasse=(0.75, 2.05)), 'p-banque3': B('banque', 'T', (24, 34, 84), 'p-banque3', cadre=(250, 206, 40), porte=0.86, bas=0.3), 'p-balancier': B('horlogerie', 'E', (60, 40, 30), 'p-balancier', dr='dr-cadran', bas=0.7),
    'p-copie': B('ecran', 'T', (238, 238, 236), 'p-copie', cadre=ROUGE, porte=0.2), 'p-finsbridge': B('chaussures', 'E', (22, 60, 44), 'p-finsbridge', cadre=(196, 160, 90), dr='dr-soulier'), 'p-audition': B('vide', 'T', (238, 238, 236), 'p-audition', cadre=ROUGE, porte=0.5, **DEPOLI),
    'p-clarkelin': B('chaussures', 'E', (176, 140, 98), 'clarkelin', 2, bas=0.3), 'p-nicodeme': B('cavistes', 'E', (112, 24, 34), 'nicodeme', dr='dr-grappe'), 'p-troubadour': B('brasserie', 'E', (30, 60, 44), 'p-troubadour', 2, store=SAPIN, terrasse=(0.75,)),
    'p-malice': B('mode', 'E', (214, 40, 130), 'p-malice', 2, bas=0.2), 'p-tourier': B('chocolat', 'E', (70, 44, 30), 'p-tourier', store=(74, 46, 30)), 'p-cabinet': B('vide', 'T', (60, 52, 44), 'p-cabinet', pierre=True, cadre=(70, 62, 54), **DEPOLI),
    'p-interim1': B('banque', 'T', (238, 238, 236), 'p-interim1', 2, bas=0.5), 'p-interim2': B('banque', 'T', (240, 120, 30), 'p-interim2', 3, cadre=(250, 236, 220), bas=0.5, porte=0.15), 'p-interim3': B('banque', 'T', (238, 238, 236), 'p-interim3', 4, cadre=BLEU, bas=0.5, porte=0.85),
    'p-kaou': B('huiles', 'T', (236, 240, 232), 'p-kaou', cadre=(150, 200, 120)), 'p-lointaine': B('chaussures', 'T', NOIR, 'p-lointaine', 1, fond='f-noir', bas=0.35), 'p-cape': B('maille', 'E', (52, 82, 60), 'p-cape', cadre=(214, 190, 130)),
    'p-rinaldo': B('restaurant', 'E', (180, 92, 60), 'p-rinaldo', 1, store=(190, 96, 60), terrasse=(0.75,)), 'p-sentiment': B('restaurant', 'E', (100, 30, 36), 'p-sentiment', 2, store=BORDEAUX, terrasse=(0.75,)), 'p-banque4': B('banque', 'T', (236, 236, 232), 'p-banque4', 1, cadre=BLEU, bas=0.7, porte=0.2),
    'p-burons': B('couteaux', 'E', (120, 84, 54), 'p-burons', dr='dr-couteau', bas=0.6), 'p-chai': B('cave', 'E', NOIR, 'p-chai', cadre=(184, 116, 70)), 'p-conseil': B('banque', 'T', (238, 238, 236), 'p-conseil', 5, cadre=BLEU, bas=0.5),
    'p-joseph': B('coiffure', 'E', NOIR, 'p-joseph', cadre=(70, 70, 74)), 'p-comptoirvins': B('cavistes', 'E', (96, 100, 104), 'p-comptoirvins', 1, store=(110, 112, 116)), 'p-voutes': B('cafe', 'E', (30, 60, 44), 'p-voutes', 3, store=SAPIN, terrasse=(0.75, 2.05))})
