// Le voiturier du palace : T860a écrit sa conduite ici. En attendant, il se tient droit.
import type { Conduite } from './etat';
import { geste } from './etat';
import { G } from './textes';

export const conduiteVoiturier: Conduite = (_s, c) => { geste(c, G.DROIT); };
