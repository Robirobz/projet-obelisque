// Fichier généré par `python3 tools/lieux/lieu.py` depuis les fiches de tools/lieux/ : ne pas modifier à la main.
import type { ZoneCat } from '../zones';
import { lieu as augustin } from './augustin';
import { lieu as carree } from './carree';
import { lieu as carrousel } from './carrousel';
import { lieu as champs } from './champs';
import { lieu as fayette } from './fayette';
import { lieu as galerie } from './galerie';
import { lieu as haussmann } from './haussmann';
import { lieu as havre } from './havre';
import { lieu as louvre } from './louvre';
import { lieu as madeleine } from './madeleine';
import { lieu as maubeuge1 } from './maubeuge1';
import { lieu as maubeuge2 } from './maubeuge2';
import { lieu as maubeuge3 } from './maubeuge3';
import { lieu as maubeuge4 } from './maubeuge4';
import { lieu as opera } from './opera';
import { lieu as peletier } from './peletier';
import { lieu as quai } from './quai';
import { lieu as rivoli } from './rivoli';
import { lieu as rohan } from './rohan';
import { lieu as royale } from './royale';
import { lieu as tronchet } from './tronchet';
import { lieu as tuileries } from './tuileries';

export const LIEUX: ZoneCat[] = [
  augustin,
  carree,
  carrousel,
  champs,
  galerie,
  haussmann,
  havre,
  louvre,
  madeleine,
  opera,
  quai,
  rivoli,
  rohan,
  royale,
  tronchet,
  tuileries,
].sort((a, b) => a.rang - b.rang).map(l => l.zone);

export const HORS_JEU: ZoneCat[] = [
  fayette,
  maubeuge1,
  maubeuge2,
  maubeuge3,
  maubeuge4,
  peletier,
].sort((a, b) => a.rang - b.rang).map(l => l.zone);
