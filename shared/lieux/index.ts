// Fichier généré par `python3 tools/lieux/lieu.py` depuis les fiches de tools/lieux/ : ne pas modifier à la main.
import type { ZoneCat } from '../zones';
import { lieu as amsterdam } from './amsterdam';
import { lieu as augustin } from './augustin';
import { lieu as carree } from './carree';
import { lieu as carrousel } from './carrousel';
import { lieu as champs } from './champs';
import { lieu as clichy } from './clichy';
import { lieu as galerie } from './galerie';
import { lieu as garnier } from './garnier';
import { lieu as haussmann } from './haussmann';
import { lieu as havre } from './havre';
import { lieu as lazare } from './lazare';
import { lieu as louvre } from './louvre';
import { lieu as madeleine } from './madeleine';
import { lieu as opera } from './opera';
import { lieu as quai } from './quai';
import { lieu as rivoli } from './rivoli';
import { lieu as rohan } from './rohan';
import { lieu as royale } from './royale';
import { lieu as tronchet } from './tronchet';
import { lieu as tuileries } from './tuileries';

export const LIEUX: ZoneCat[] = [
  amsterdam,
  augustin,
  carree,
  carrousel,
  champs,
  clichy,
  galerie,
  garnier,
  haussmann,
  havre,
  lazare,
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
