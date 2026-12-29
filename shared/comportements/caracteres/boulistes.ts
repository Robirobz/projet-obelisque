// Les deux boulistes (`c.qui` : TIREUR ou POINTEUR) : T859a écrit leur conduite ici. En attendant, ils regardent le cochonnet.
import type { Conduite } from './etat';
import { geste } from './etat';
import { G } from './textes';

export const conduiteBouliste: Conduite = (_s, c) => { geste(c, G.REPOS); };
