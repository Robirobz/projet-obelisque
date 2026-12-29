// Rame banlieue visitable à pied sur la voie 2 de la gare Saint-Lazare (PR 2).
// Géométrie locale, solides fixes et mobiles (portes coulissantes), aire marchable et cycle horaire déterministe partagé.
import type { BoxShape, SolidShape } from './world';

/** Repère local de `lazare` : origine au nu extérieur de la travée 7 (Cour de Rome), axe +y vers les voies (cap 126,54°). */
export const LAZARE_O = {
  x: -229.74,
  y: 1189.756,
  ca: 0.803441,
  sa: 0.595384,
  deg: 36.54,
} as const;

/** Coordonnées locales de `lazare` → coordonnées monde. */
export function lazareMonde(lx: number, ly: number): { x: number; y: number } {
  return {
    x: LAZARE_O.x + lx * LAZARE_O.ca - ly * LAZARE_O.sa,
    y: LAZARE_O.y + lx * LAZARE_O.sa + ly * LAZARE_O.ca,
  };
}

/** Coordonnées monde → coordonnées locales de `lazare`. */
export function mondeLazare(wx: number, wy: number): { lx: number; ly: number } {
  const dx = wx - LAZARE_O.x;
  const dy = wy - LAZARE_O.y;
  return {
    lx: dx * LAZARE_O.ca + dy * LAZARE_O.sa,
    ly: dy * LAZARE_O.ca - dx * LAZARE_O.sa,
  };
}

/** Dimensions de la rame banlieue voie 2 (3 voitures « boa » sur Z_HAUT = 3,70 m). */
export const RAME_V2 = {
  /** Axe de la voie 2 dans le repère local de `lazare`. */
  xVoie: -9.6,
  /** Bord sud (nez vers le quai transversal) et longueur totale (m). */
  y0: 48.4,
  longueur: 56.0,
  /** Demi-largeur extérieure de la caisse (bord ouest à -11,08 m, à 12 cm du quai 1-2). */
  hw: 1.48,
  /** Épaisseur de paroi latérale (m). */
  epParoi: 0.14,
  /** Altitude du plancher intérieur (aligné au quai à +4 cm) et du toit (m). */
  zPlancher: 3.74,
  zToit: 6.56,
  /** Altitude des rails sous les bogies (m). */
  zRail: 2.92,
  /** Nombre de voitures articulées et intercirculation. */
  voitures: 3,
  soufflet: 0.8,
  /** Demi-ouverture libre de chaque double porte coulissante côté quai (ouverture totale 2,10 m). */
  porteDemi: 1.05,
  /** Course de chaque vantail lors de l'ouverture (m). */
  courseVantail: 0.96,
} as const;

const L_VOIT = (RAME_V2.longueur - RAME_V2.soufflet * (RAME_V2.voitures - 1)) / RAME_V2.voitures;

/** Centres locaux `y` des 3 doubles portes côté quai 1-2 (une au milieu de chaque voiture). */
export const PORTES_Y: readonly number[] = Array.from(
  { length: RAME_V2.voitures },
  (_, k) => RAME_V2.y0 + k * (L_VOIT + RAME_V2.soufflet) + L_VOIT / 2,
);

/** Limites locales de l'intérieur marchable de la rame voie 2. */
export const INTERIEUR_V2 = {
  xMin: RAME_V2.xVoie - RAME_V2.hw + 0.05,
  xMax: RAME_V2.xVoie + RAME_V2.hw - 0.12,
  yMin: RAME_V2.y0 + 1.4,
  yMax: RAME_V2.y0 + RAME_V2.longueur - 1.4,
  zMin: 2.8,
} as const;

/** Vrai si le point monde `(wx, wy, z)` se trouve à l'intérieur de la rame voie 2. */
export function dansRame(wx: number, wy: number, z: number = RAME_V2.zPlancher): boolean {
  if (z < INTERIEUR_V2.zMin) return false;
  const { lx, ly } = mondeLazare(wx, wy);
  return lx >= INTERIEUR_V2.xMin && lx <= INTERIEUR_V2.xMax && ly >= INTERIEUR_V2.yMin && ly <= INTERIEUR_V2.yMax;
}

/** Vrai si le joueur est tout près de la rame voie 2 (quai 1-2 ou intérieur, pour le son et les animations). */
export function presRame(wx: number, wy: number): boolean {
  const { lx, ly } = mondeLazare(wx, wy);
  return lx >= -18.0 && lx <= -4.0 && ly >= 42.0 && ly <= 112.0;
}

/** Phase du cycle horaire cadencé de la navette Pont-Cardinet (PR 2 : cycle à quai, prêt pour le trajet PR 3). */
export type PhaseTrain = 'embarquement' | 'alerte' | 'ferme';

export interface EtatCycleTrain {
  phase: PhaseTrain;
  /** Ouverture des portes : 1 = grandes ouvertes, 0 = fermées. */
  ouverture: number;
  /** Vrai tant que les portes laissent passer le joueur à pied. */
  passable: boolean;
  /** Secondes restantes avant la fermeture / le départ (entier arrondi vers le haut, ≥ 0). */
  secondes: number;
  /** Temps dans le cycle courant (s). */
  dansCycle: number;
}

/** Durées du cycle à quai (s) : 34 s embarquement, 4 s alerte/fermeture, 6 s portes fermées (avant réouverture en PR 2). */
export const CYCLE_TRAIN = {
  embarquement: 34,
  alerte: 4,
  ferme: 6,
  total: 44,
} as const;

/** État déterministe du train à l'instant `tSec` (horloge commune en secondes). */
export function cycleTrain(tSec: number): EtatCycleTrain {
  const T = CYCLE_TRAIN.total;
  const u = ((tSec % T) + T) % T;
  const tAlerte = CYCLE_TRAIN.embarquement;
  const tFerme = tAlerte + CYCLE_TRAIN.alerte;
  if (u < tAlerte) {
    // 1,2 s d'ouverture douce au début du cycle
    const ouv = Math.min(1, u / 1.2);
    return {
      phase: 'embarquement',
      ouverture: ouv,
      passable: true,
      secondes: Math.ceil(tFerme - u),
      dansCycle: u,
    };
  }
  if (u < tFerme) {
    // 2 s de bip d'alerte puis 2 s de coulissement des vantaux
    const tGlisse = (u - (tAlerte + 1.8)) / (CYCLE_TRAIN.alerte - 1.8);
    const ouv = tGlisse <= 0 ? 1 : Math.max(0, 1 - tGlisse);
    return {
      phase: 'alerte',
      ouverture: ouv,
      passable: ouv > 0.45,
      secondes: Math.ceil(tFerme - u),
      dansCycle: u,
    };
  }
  return {
    phase: 'ferme',
    ouverture: 0,
    passable: false,
    secondes: 0,
    dansCycle: u,
  };
}

/** Boîte solide dans le repère monde à partir d'un rectangle local `[x0, y0]..[x1, y1]` de `lazare`. */
function boiteLocale(x0: number, y0: number, x1: number, y1: number, z: number, tag: string): SolidShape {
  const { x, y } = lazareMonde((x0 + x1) / 2, (y0 + y1) / 2);
  return {
    kind: 'box',
    x: Math.round(x * 100) / 100,
    y: Math.round(y * 100) / 100,
    hw: Math.round(((x1 - x0) / 2) * 100) / 100,
    hh: Math.round(((y1 - y0) / 2) * 100) / 100,
    ca: LAZARE_O.ca,
    sa: LAZARE_O.sa,
    tag,
    z,
  };
}

/** Solides de la rame voie 2 (fixes + 3 portes amovibles) et aire marchable intérieure. */
export function solidesRame(): { fixes: SolidShape[]; portes: SolidShape[]; aire: BoxShape } {
  const { xVoie, y0, longueur, hw, epParoi, zToit, porteDemi } = RAME_V2;
  const y1 = y0 + longueur;
  const xO = xVoie - hw;
  const xE = xVoie + hw;
  const zH = zToit + 0.3;

  const fixes: SolidShape[] = [
    // Paroi est pleine (côté voie 3)
    boiteLocale(xE - epParoi, y0, xE + 0.04, y1, zH, 'zone-train'),
    // Cabine sud (nez face au quai transversal)
    boiteLocale(xO, y0, xE, y0 + 1.35, zH, 'zone-train'),
    // Cloison nord (bout de rame)
    boiteLocale(xO, y1 - 1.35, xE, y1, zH, 'zone-train'),
  ];

  // Paroi ouest (côté quai 1-2) découpée autour des 3 ouvertures de portes
  let curY = y0 + 1.35;
  const portes: SolidShape[] = [];
  for (const py of PORTES_Y) {
    const pA = py - porteDemi;
    const pB = py + porteDemi;
    if (pA > curY + 0.05) fixes.push(boiteLocale(xO - 0.04, curY, xO + epParoi, pA, zH, 'zone-train'));
    portes.push(boiteLocale(xO - 0.04, pA, xO + epParoi, pB, zH, 'zone-train-porte'));
    curY = pB;
  }
  if (y1 - 1.35 > curY + 0.05) fixes.push(boiteLocale(xO - 0.04, curY, xO + epParoi, y1 - 1.35, zH, 'zone-train'));

  // Aire marchable couvrant le seuil quai 1-2 ↔ intérieur de la rame (x = -11,35..-8,05)
  const { x, y } = lazareMonde(xVoie - 0.1, (y0 + y1) / 2);
  const aire: BoxShape = {
    kind: 'box',
    x: Math.round(x * 100) / 100,
    y: Math.round(y * 100) / 100,
    hw: 1.65,
    hh: Math.round((longueur / 2) * 100) / 100,
    ca: LAZARE_O.ca,
    sa: LAZARE_O.sa,
    tag: 'zone-aire',
  };

  return { fixes, portes, aire };
}
