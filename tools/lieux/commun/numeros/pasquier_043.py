"""43, rue Pasquier, à l'angle de la rue Saint-Lazare (lieux `havre` et `pepiniere`, T776). `qui_est_la.py` : « dessiner » (OpenStreetMap du 23 juin 2025,
photo du 1er juillet 2025). Allure : photos Panoramax du 23 juillet 2025 et de 2024, regardées seulement.

starbrick (le jeu dit « Starbocks », marque de `commerces.md`)
  police : capitales grasses sans empattement, noires, serrées, seules sur la pierre crème entre la marquise et le premier étage, un peu à droite du milieu (environ 27 % du front)
  couleurs : pierre crème claire ; lettres, fers et menuiseries noirs ; verrière pâle entre les fers ; vitres sombres
  forme en gros : une marquise de verre en pente sur toute la largeur, rayée par ses fers (une travée par mètre) ; dessous une vitrine basse continue à montants noirs, la porte à gauche
  enseigne sur la rue : aucune potence ; le médaillon de la fenêtre du premier n'est PAS reproduit (logo), et les fenêtres du premier sont celles de la maison
  signes distinctifs : la marquise rayée, le nom noir sur la pierre, deux affiches de boissons sur la glace

Deux lieux, un seul mur : le front de `pepiniere` (4 m) est la tranche 8,2 à 12,2 m de celui de `havre` (15,2 m) ; la même fonction peint la tranche, au même endroit."""
import boutiques as BO
from devantures_outils import Panneau, aplat, uni

LIEU = {'havre': ('starbrick',), 'pepiniere': ('starbrick',)}

PIERRE, NOIR, VERRE, FER = (230, 216, 188), (24, 24, 24), (204, 208, 200), (34, 34, 34)
LARGE, TRANCHE = 15.2, 8.2                                                         # le front de `havre`, et où y commence celui de `pepiniere`
NOM_A, NOM_L, NOM_H, CAP = 8.3, 3.8, 0.5, 0.42                                     # la plaque du nom, au mètre : jamais étirée
ZV, ZM, ZN = 2.3, 2.84, 2.95                                                       # haut des glaces, pied au mur de la marquise, pied de la bande du nom
SAILLIE = 0.9
TRAVEES = 15


def images():
    r = {'pasquier043-' + n: uni(c) for n, c in (('pierre', PIERRE), ('noir', NOIR))}
    t = Panneau(NOM_L, NOM_H, 56, PIERRE); t.baton(0.1, NOM_L - 0.1, (NOM_H - CAP) / 2, CAP, 'STARBOCKS', NOIR, e=0.25, esp=0.2); r['pasquier043-nom'] = t.fini()
    t = Panneau(LARGE, 0.5, 17, VERRE)                                             # la verrière : ses fers, la rive du haut, le reflet du bas
    t.rect(0, 0.02, LARGE, 0.15, (222, 224, 214))
    for k in range(TRAVEES + 1): x = LARGE * k / TRAVEES; t.rect(x - 0.08, 0, x + 0.08, 0.5, FER)
    t.rect(0, 0.44, LARGE, 0.5, FER); r['pasquier043-verriere'] = t.fini()
    t = Panneau(0.6, 0.9, 26, (236, 228, 206)); t.rect(0.05, 0.05, 0.55, 0.85, (62, 40, 30))   # une affiche : un gobelet et sa paille
    t.d.polygon([t.P(0.17, 0.55), t.P(0.43, 0.55), t.P(0.38, 0.12), t.P(0.22, 0.12)], fill=(214, 164, 108)); t.rect(0.15, 0.55, 0.45, 0.62, (242, 236, 222)); t.rect(0.32, 0.6, 0.36, 0.78, (242, 236, 222)); r['pasquier043-affiche'] = t.fini()
    return r


def starbrick(F, s0, s1, H):
    q = BO.BOUTIQUES['starbrick']; fond, sol, mur, P = BO.garnir(q); prof = BO.PROF[q['rang']]
    d = TRANCHE if s1 - s0 < 8 else 0.0; L = s1 - s0

    def bande(a, b, z0, z1, e, nom):
        """De `a` à `b` mètres du front de `havre`, coupé à celui qu'on dessine."""
        a, b = max(a, d), min(b, d + L)
        if b - a > 0.02: aplat(F, s0 + a - d, s0 + b - d, z0, z1, e, 'pasquier043-' + nom)

    bande(0, NOM_A, ZN - 0.12, H, 0.06, 'pierre'); bande(NOM_A + NOM_L, LARGE, ZN - 0.12, H, 0.06, 'pierre')
    bande(NOM_A, NOM_A + NOM_L, ZN - 0.12, ZN, 0.06, 'pierre'); bande(NOM_A, NOM_A + NOM_L, ZN + NOM_H, H, 0.06, 'pierre')
    x = s0 + NOM_A - d; F.mur(x, x + NOM_L, ZN, ZN + NOM_H, 0.06, 'pasquier043-nom')
    # --- la vitrine : la salle d'avant, la glace, les fers noirs, la porte à gauche
    F.boite(s0, s1, 0.24, ZV, prof, fond, sol, mur); F.verre(s0, s1, 0.24, ZV, 0.0, True, prof); F.etaler(s0, s1, 0.24, prof, P, q['rang'], 0)
    bande(0, LARGE, 0.0, 0.3, 0.05, 'noir'); bande(0, LARGE, ZV - 0.32, ZM, 0.04, 'noir')
    for m in (0.0, 2.4, 4.2, 6.0, 7.8, 9.6, 11.4, 13.2, LARGE - 0.3):
        bande(m, m + (0.3 if m in (0.0, LARGE - 0.3) else 0.18), 0.0, ZV, 0.05, 'pierre' if m in (0.0, LARGE - 0.3) else 'noir')
    for m in (0.62, 1.45, 2.3): bande(m, m + 0.14, 0.0, ZV, 0.045, 'noir')
    for m in (3.0, 3.75, 8.6):
        if d <= m: F.mur(s0 + m - d, s0 + m - d + 0.6, 0.75, 1.65, 0.03, 'pasquier043-affiche')
    # --- la marquise de verre, sur toute la largeur : sa pente, sa rive noire
    u0, u1, v0, v1 = F.R.uv('pasquier043-verriere', d / LARGE, (d + L) / LARGE, 0, 1); haut, bas = ZM, ZM - 0.42
    F.E._verser(F.E.rasant, [F.q(s0, SAILLIE, bas), F.q(s1, SAILLIE, bas), F.q(s1, 0.07, haut), F.q(s0, 0.07, haut)], (*F.jour, 0), None, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
    bande(0, LARGE, bas - 0.1, bas, SAILLIE, 'noir')


FACADES = {'starbrick': starbrick}
LOIN = {'starbrick': ()}
