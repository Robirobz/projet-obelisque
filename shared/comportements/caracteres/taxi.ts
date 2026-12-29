// Le taxi qui râle : T858a écrit sa conduite ici. En attendant, il est adossé à sa portière.
import type { Conduite } from './etat';
import { geste } from './etat';
import { G } from './textes';

export const conduiteTaxi: Conduite = (_s, c) => { geste(c, G.ADOSSE); };
