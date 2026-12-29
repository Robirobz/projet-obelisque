"""T822, étape 5 : deux lieux d'un même quai (`galerie`, `arts`) qui se voient par-dessus leur porte, sans mur entre eux. Une ligne en travers du fleuve
les départage, au coin est du pont du Carrousel : chaque paquet garde sous son nom ce qui est de son côté et range le reste dans une vue de l'autre
(`loin-<enfant>*` chez le parent, `repli*` chez l'enfant), que le moteur cache quand l'autre est montré. Les triangles sont taillés à la ligne.

`style.partage` { `pre` : préfixe de la vue ; `cote` 1 : ce lieu est à l'est de la ligne, -1 : à l'ouest ; `ligne` [[x, y], [x, y]] (mètres du jeu, du nord au
sud) ; `lignes` { début de matériau : autre ligne } : l'eau se coupe sous le pont, où sa couture ne se voit pas, le sol dessiné là où finit celui du parent ;
`entiers` [débuts de matériau] : jamais coupés ;
`plat` { matériau : couleur, ou null si le maillage en porte } : versé dans les volumes de la vue, un appel de moins }. Les deux fiches disent les mêmes lignes."""
import math

from repere import RepereLieu
from voisin import joindre
from zones_outils import Maille, lin, trancher

# le suffixe de chaque matière dans la vue ; les autres prennent le nom de leur matériau
SUITE = {'z-rue': '', 'z-rue-dos': '-dos', 'z-rue-ombre': '-dos', 't111-quai': '-quais', 't38-seine': '-seine', 'vcFlat': '-volumes'}


def partager(l, mailles):
    """Les maillages (repère du jeu, avant l'arrondi), l'autre côté de la ligne rangé dans la vue, un maillage par matière."""
    def droite(mat):
        (xa, ya), (xb, yb) = next((q for k, q in l.get('lignes', {}).items() if mat.startswith(k)), l['ligne'])
        r = RepereLieu(xa, ya, math.degrees(math.atan2(ya - yb, xa - xb))); return r, RepereLieu(*r.lieu(0, 0), 90.0 - math.degrees(r.a))
    ici, vue = [], {}
    for e in mailles:
        if e.get('modele') or e['nom'].startswith(('porte', 'repli', 'loin-')) or e['mat'].startswith(tuple(l.get('entiers', ['-']))): ici.append(e); continue
        r, retour = droite(e['mat']); retour.maille(e['m']); ouest, est = trancher(e['m'], 'x', 0.0); r.maille(ouest); r.maille(est)
        moi, lui = (est, ouest) if l['cote'] > 0 else (ouest, est)
        if moi.tri(): ici.append(dict(e, m=moi))
        if not lui.tri(): continue
        if e['mat'] in l.get('plat', {}):
            c = l['plat'][e['mat']]; k = lui.n(); A = {'position': 3, 'normal': 3, 'color': 3}; q = Maille(A); q.idx = lui.idx
            q.a = {'position': lui.a['position'], 'normal': lui.a['normal'], 'color': [*lin(c)] * k if c else lui.a['color']}; lui, e = q, dict(e, mat='vcFlat')
        n = l['pre'] + SUITE.get(e['mat'], '-' + e['mat'][2:])
        if n in vue: joindre(vue[n]['m'], lui, e['mat'] == 'z-rue-ombre')
        else: vue[n] = {**{k: v for k, v in e.items() if k != 'portee'}, 'nom': n, 'mat': 'z-rue-dos' if e['mat'] == 'z-rue-ombre' else e['mat'], 'm': lui}
    print('partage, %s : %s' % (l['pre'], ', '.join('%s %d' % (e['nom'], e['m'].tri()) for e in vue.values())))
    return ici + list(vue.values())
