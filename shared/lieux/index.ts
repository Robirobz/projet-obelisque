// Fichier généré par `python3 tools/lieux/lieu.py` depuis les fiches de tools/lieux/ : ne pas modifier à la main.
import type { ZoneCat } from '../zones';
import { lieu as amsterdam } from './amsterdam';
import { lieu as augustin } from './augustin';
import { lieu as carree } from './carree';
import { lieu as carrousel } from './carrousel';
import { lieu as champs } from './champs';
import { lieu as clichy } from './clichy';
import { lieu as elysees } from './elysees';
import { lieu as etoile } from './etoile';
import { lieu as galerie } from './galerie';
import { lieu as garnier } from './garnier';
import { lieu as georgev } from './georgev';
import { lieu as haussmann } from './haussmann';
import { lieu as havre } from './havre';
import { lieu as lazare } from './lazare';
import { lieu as louvre } from './louvre';
import { lieu as madeleine } from './madeleine';
import { lieu as malesherbes } from './malesherbes';
import { lieu as mathurins } from './mathurins';
import { lieu as opera } from './opera';
import { lieu as pepiniere } from './pepiniere';
import { lieu as quai } from './quai';
import { lieu as rivoli } from './rivoli';
import { lieu as rohan } from './rohan';
import { lieu as rondpoint } from './rondpoint';
import { lieu as royale } from './royale';
import { lieu as tronchet } from './tronchet';
import { lieu as tuileries } from './tuileries';
import { lieu as vendome } from './vendome';
import { lieu as vignon } from './vignon';

export const LIEUX: ZoneCat[] = [
  amsterdam,
  augustin,
  carree,
  carrousel,
  champs,
  clichy,
  elysees,
  etoile,
  galerie,
  garnier,
  georgev,
  haussmann,
  havre,
  lazare,
  louvre,
  madeleine,
  malesherbes,
  opera,
  pepiniere,
  quai,
  rivoli,
  rohan,
  rondpoint,
  royale,
  tronchet,
  tuileries,
  vendome,
].sort((a, b) => a.rang - b.rang).map(l => l.zone);

export const HORS_JEU: ZoneCat[] = [
  mathurins,
  vignon,
].sort((a, b) => a.rang - b.rang).map(l => l.zone);
