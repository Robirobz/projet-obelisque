// Le touriste perdu : T857a écrit sa conduite ici. En attendant, il lit son plan à son poste.
import type { Conduite } from './etat';
import { geste } from './etat';
import { G } from './textes';

export const conduiteTouriste: Conduite = (_s, c) => { geste(c, G.PLAN); };
