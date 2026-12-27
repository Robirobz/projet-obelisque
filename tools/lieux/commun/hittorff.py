"""Hôtels des Maréchaux de la place de l'Étoile (T627, d'après Hittorff, de mémoire : `docs/details-arc.md`) : façades montées avec les
pièces de l'atlas des façades (`facade_gare.Dessin` : pierre appareillée, refends, croisées à petits bois, porte-fenêtre à imposte,
pilastre cannelé, denticules, balustres, zinc), sans texture ni matière de plus. Sur un front proche du joueur, la porte-fenêtre du
rez-de-chaussée est percée (renfoncement de `CREUX`, tableaux de pierre) et les pilastres saillent ; toute autre baie est la pièce de
l'atlas posée 5 cm devant le mur : le budget de triangles du lieu ne paie pas plus (`docs/lieux/etoile.md`). T632 : le mur des étages
ne s'ouvre jamais, la porte-fenêtre est une croisée sombre sous l'imposte, la face de la corniche est en pierre de l'atlas. T683, d'après
les photos de l'anneau (docs/details-etoile-photos.md §3) : pierre gris-beige, plus de balustrade, un haut comble d'ardoise à lucarnes
et à souches (un quart de la hauteur)."""
import math

import facade_gare as FG
import zones_royale_facades as A
from repere import Repere
from zones_outils import VERS_SOLEIL

# T683 : le ton le moins jaune de l'atlas (221, 214, 199), celui des pièces de `facade_gare` (pilastres, refends) ; avant, le crème
# (214, 203, 180). Les tons 3 et 4 ne sont pas libres ici : leurs bandes de l'atlas portent ces pièces (`facade_gare.Z0`).
TON = 1
RDC, BANDEAU, ETAGE, CORNICHE = 5.1, 0.35, 14.3, 0.7
# T683, le comble : brisis d'ardoise du dessus de la corniche (15 m) à `BRISIS`, en retrait de `RECUL` ; terrasson de zinc jusqu'au faîte
# (5 m sur 20 : un quart) ; une lucarne peinte tous les `LUCARNE` mètres (la travée de l'atlas fait 3,83 m) ; souche : demi-largeur,
# épaisseur, hauteur au-dessus du faîte, teinte
BRISIS, RECUL, FAITE, LUCARNE, SOUCHE = 18.9, 1.1, 20.0, 4.1, (0.9, 0.8, 1.5, (182, 170, 156))
PAS = {'f': 4.3, 'c': 5.6}                                 # travée du front, d'un flanc
CREUX, DEVANT, DEMI = 0.3, -0.05, 0.8                      # renfoncement d'une baie percée ; avancée d'une pièce posée ; demi-largeur d'une baie
PORTE, IMPOSTE, EVENTAIL = 4.2, 2.9, (1.5, 3.0)            # haut d'une porte-fenêtre ; où son imposte commence ; la part de la pièce `BAIE` qui la peint (le haut, sans verre), en mètres d'atlas
SAILLIE = 0.5                                              # saillie de la corniche
SOMBRES = (6, 15, 12, 8)                                   # les croisées de l'atlas au verre le plus sombre (un tiers de clair, mesuré), pour les portes-fenêtres : à hauteur d'œil, un rideau clair renvoie le ciel


def facade(FA, a, b, face, pres, graine):
    """Une façade de `a` à `b`, le dehors à droite. `face` : 'f' le front sur la place (pilastres, dés), 'c' un flanc, 'd' le dos (mur nu).
    `pres(x, y)` dit si une baie du front est de celles qu'on perce. Rend (baies percées, baies posées)."""
    L = math.dist(a, b); R = Repere(FA.P, *a, math.atan2(b[1] - a[1], b[0] - a[0])); D = FG.Dessin(FA, R, TON); C = FG.CLAIR; haut = RDC + BANDEAU
    if face == 'd': D.pan(0, L, 0.016, ETAGE + CORNICHE, rang=5.4); return 0, 0
    n = max(2, round(L / PAS[face])); pas = L / n; N = [face == 'f' and bool(pres(*R.p(pas * (i + 0.5), 0))) for i in range(n)]; x = 0.0

    # T632 : seul le rez-de-chaussée s'ouvre devant une baie percée. Le mur des étages est d'un seul tenant : coupé lui aussi à chaque baie
    # percée, il laissait le ciel sous et entre les croisées (76 baies, trois trous chacune). Au rez-de-chaussée, les trumeaux montent
    # jusqu'au haut des portes et un bandeau de refends d'un seul tenant passe au-dessus : les assises s'y suivent, et celles d'un flanc
    # (deux rangs pleins, `MI`) tombent en face au coin. Moins de triangles qu'avant : 2 par baie percée au lieu de 6 au-dessus des portes.
    r0, r1 = D.refend; MI = (0.016 + RDC) / 2; rm = r0 + (r1 - r0) * (PORTE - MI) / (RDC - MI); perce = any(N)
    def bas(x0, x1): D.pan(x0, x1, 0.016, MI, D.refend); D.pan(x0, x1, MI, PORTE if perce else RDC, (r0, rm if perce else r1))
    D.pan(0, L, haut, ETAGE, rang=4.4)
    if perce: D.pan(0, L, PORTE, RDC, (rm, r1))
    for i in range(n):
        m = pas * (i + 0.5); q, v = FG.croisee((i * 5 + graine) % 17); q2, v2 = FG.croisee((i * 7 + graine + 3) % 17); q0, v0 = FG.croisee(SOMBRES[(i * 3 + graine) % len(SOMBRES)])
        if N[i]: bas(x, m - DEMI); x = m + DEMI; D.baie(m, 2 * DEMI, 0.016, PORTE, None, CREUX, False, z0=0.016, z1=PORTE, mur=D.refend, cadre=0)      # percée : le mur s'ouvre, la porte-fenêtre recule
        # T632 : la porte-fenêtre est une croisée de l'atlas (vitres sombres, comme aux étages et chez les voisins) sous l'imposte en éventail,
        # peinte et mate, de la pièce `BAIE`. Les carreaux du bas de cette pièce, clairs et brillants, renvoyaient le ciel en bleu vif.
        d = CREUX if N[i] else DEVANT; D.piece(m - DEMI, m + DEMI, 0.016, IMPOSTE, q0, d, v0); D.piece(m - DEMI, m + DEMI, IMPOSTE, PORTE, FG.BAIE, d, EVENTAIL)
        D.piece(m - DEMI, m + DEMI, 6.3, 10.0, q, DEVANT, v)
        D.piece(m - 0.7, m + 0.7, 11.5, 13.3, q2, DEVANT, v2)
        if face == 'f': R.plan([(m - 1.15, -0.14, 10.42), (m + 1.15, -0.14, 10.42), (m, -0.14, 11.1)], C, (0, -1, 0))      # fronton de l'étage noble, sur la place seulement
    bas(x, L)
    # bandeau et corniche : sous-face et face, croisées aux angles avec celles des façades voisines ; l'ombre peinte sous le bandeau, les
    # denticules sous la corniche. T632 : la face de la corniche est en pierre de l'atlas (une assise, sans joint de lit). En aplat, haute
    # de plus de 8 m et à moins d'un mètre d'une façade, `pignons.degager` la prenait pour un pignon nu et la taillait : il n'en restait
    # que 50 cm à chaque bout, et l'on voyait le ciel et les toits voisins entre les denticules et la balustrade, sur les 42 façades.
    R.bloc(-0.22, -0.22, L + 0.22, 0.05, RDC, RDC + BANDEAU, C, 'bs')
    R.bloc(-SAILLIE, -SAILLIE, L + SAILLIE, 0.05, ETAGE, ETAGE + CORNICHE, C, 'b'); D.pan(-SAILLIE, L + SAILLIE, ETAGE, ETAGE + CORNICHE, (D.mur[0], D.mur[0] + 0.27), -SAILLIE)
    D.pan(0, L, RDC - 0.35, RDC, D.sombre, -0.03)
    D.suite(0, L, ETAGE - 0.8, ETAGE, FG.DENTS, -0.12, (1.2, 2.0))
    for i in range(n + 1) if face == 'f' else ():          # pilastres cannelés sur deux étages
        x = min(max(pas * i, 0.34), L - 0.34); e = 0.22
        if N[min(i, n - 1)] or N[max(i - 1, 0)]:
            D.piece(x - 0.32, x + 0.32, haut + 0.35, ETAGE - 0.5, FG.CANNELE, -e)
            for s, sg in ((x - 0.32, -1), (x + 0.32, 1)): R.plan([(s, -e, haut), (s, 0, haut), (s, 0, ETAGE), (s, -e, ETAGE)], FG.PIERRE, (sg, 0, 0))
            R.bloc(x - 0.42, -e - 0.09, x + 0.42, 0, ETAGE - 0.5, ETAGE, C, 's')
        else: D.piece(x - 0.32, x + 0.32, haut, ETAGE, FG.CANNELE, DEVANT)
    return sum(N), n - sum(N)


def rentre(K, d):
    """Le polygone convexe `K` rentré de `d` : chaque sommet glisse le long de sa bissectrice."""
    n = len(K); c = (sum(p[0] for p in K) / n, sum(p[1] for p in K) / n); r = []

    def vers_centre(u, w):
        t = (w[0] - u[0], w[1] - u[1]); l = math.hypot(*t); m = (-t[1] / l, t[0] / l)
        return m if m[0] * (c[0] - u[0]) + m[1] * (c[1] - u[1]) > 0 else (-m[0], -m[1])
    for i in range(n):
        p = K[i]; n1, n2 = vers_centre(K[i - 1], p), vers_centre(p, K[(i + 1) % n]); k = d / (1 + n1[0] * n2[0] + n1[1] * n2[1]); r.append((p[0] + (n1[0] + n2[0]) * k, p[1] + (n1[1] + n2[1]) * k))
    return r


def comble(FA, K):
    """T683 : le haut comble d'ardoise. Par côté : le brisis sur la bande d'ardoise de l'atlas (ses lucarnes de pierre peintes, par morceaux
    de six travées, la largeur de la bande), le terrasson de zinc ; sur les flancs, deux souches de cheminée qui passent le faîte."""
    n = len(K); bas, haut, faite = rentre(K, 0.12), rentre(K, 0.12 + RECUL), rentre(K, 5.5); z0, zu, zz = ETAGE + CORNICHE, A.Z_ARDOISE, A.Z_ZINC
    for i in range(n):
        a, b, a2, b2, a3, b3 = bas[i], bas[(i + 1) % n], haut[i], haut[(i + 1) % n], faite[i], faite[(i + 1) % n]; l, l2, l3 = math.dist(a, b), math.dist(a2, b2), math.dist(a3, b3); t = ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
        m = FA.soleil if t[1] * VERS_SOLEIL[0] - t[0] * VERS_SOLEIL[1] > 0.02 else FA.dos; s2 = [(q[0] - a[0]) * t[0] + (q[1] - a[1]) * t[1] for q in (a2, b2)]; nl = max(2, round(l / LUCARNE)); k = A.TRAVEE * nl / l
        pb = lambda s: (a[0] + t[0] * s, a[1] + t[1] * s); ph = lambda s: tuple(a2[c] + (b2[c] - a2[c]) * (s - s2[0]) / (s2[1] - s2[0]) for c in (0, 1))
        for j in range(0, nl, 6):
            u0, u1 = l * j / nl, l * min(nl, j + 6) / nl; w0, w1 = s2[0] if j == 0 else u0, s2[1] if j + 6 >= nl else u1
            m.face([(*pb(u0), z0), (*pb(u1), z0), (*ph(w1), BRISIS), (*ph(w0), BRISIS)], (t[1] * 0.96, -t[0] * 0.96, 0.27), uv=[((s - u0) * k / A.AL, w / A.AH) for s, w in ((u0, zu + 0.03), (u1, zu + 0.03), (w1, zu + A.H_ARDOISE - 0.03), (w0, zu + A.H_ARDOISE - 0.03))])
        m.face([(*a2, BRISIS), (*b2, BRISIS), (*b3, FAITE), (*a3, FAITE)], (t[1] * 0.24, -t[0] * 0.24, 0.97), uv=[(u / A.AL, w / A.AH) for u, w in ((0, zz + 0.03), (l2, zz + 0.03), ((l2 + l3) / 2, zz + A.H_ZINC - 0.03), ((l2 - l3) / 2, zz + A.H_ZINC - 0.03))])
        if i % 2 == 0: continue
        R = Repere(FA.P, *a2, math.atan2(t[1], t[0])); w, e, h, c = SOUCHE
        for x in (l2 * 0.3, l2 * 0.7): R.bloc(x - w, 0.25, x + w, 0.25 + e, BRISIS - 1.3, FAITE + h, c, 'snoe')
