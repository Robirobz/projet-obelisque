// La petite carte du pseudo (T706) : demandée au premier temps qui entre au tableau (ou quand le nôtre est pris), reprise par code, code à noter.
// En haut de l'écran, au-dessus du clavier d'iOS ; le jeu continue derrière.
import { cleanName, nameFault, PSEUDO_MAX, PSEUDO_MIN, suggestName } from '@shared/names';

const STYLE = `#fiche{position:fixed;left:50%;top:calc(6px + env(safe-area-inset-top));transform:translateX(-50%);z-index:30;display:none;box-sizing:border-box;width:min(430px,calc(100vw - 24px));max-height:calc(100% - 12px);overflow:auto;padding:10px 14px;border-radius:18px;background:rgba(10,24,58,.86);color:#fff;text-align:center;font-size:14px;font-weight:600}
#fiche.on{display:block}#fiche p{margin:0 0 7px}#fiche b.code{display:block;font-size:25px;letter-spacing:3px;margin:4px 0;-webkit-user-select:text;user-select:text}#fiche .l{display:flex;gap:8px;justify-content:center}
#fiche input{flex:1;min-width:0;height:44px;box-sizing:border-box;border-radius:12px;border:0;padding:0 10px;font:600 18px inherit;text-align:center;-webkit-user-select:text;user-select:text}
#fiche button{min-height:44px;padding:0 14px;border-radius:12px;border:1px solid rgba(255,255,255,.45);background:rgba(255,255,255,.14);color:#fff;font:700 14px inherit;touch-action:manipulation}#fiche .m{min-height:18px;margin:5px 0 0;color:#ffd23a;font-size:13px}`;
const FAUTE = { court: `Il faut au moins ${PSEUDO_MIN} caractères.`, long: `Trop long : ${PSEUDO_MAX} caractères au plus.`, signes: 'Seulement des lettres, chiffres, espaces, tirets et apostrophes.' };
export interface Actions {
  nommer(nom: string): void;
  reprendre(nom: string, code: string): Promise<'ok' | 'code' | 'essais' | 'panne'>;
}
const REFUS = { code: 'Ce n’est pas le bon code.', essais: 'Trop d’essais : réessaie plus tard.', panne: 'Le serveur ne répond pas. Réessaie.' };

let boite: HTMLElement | null = null;
function ouvrir(html: string): HTMLElement {
  if (!boite) {
    const st = document.createElement('style'); st.textContent = STYLE; document.head.append(st);
    boite = document.createElement('div'); boite.id = 'fiche'; document.body.append(boite);
  }
  boite.innerHTML = html; boite.classList.add('on'); return boite;
}
export const fermerFiche = (): void => { boite?.classList.remove('on'); (document.activeElement as HTMLElement | null)?.blur?.(); };
const q = <E extends HTMLElement = HTMLElement>(b: HTMLElement, s: string) => b.querySelector(s) as E;

/** « Choisis ton pseudo » ; `pris` : celui qui est réservé ailleurs. */
export function demanderPseudo(a: Actions, pris: string | null): void {
  const b = ouvrir(`<p></p><form class="l" novalidate><input type="text" maxlength="40" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="done"><button>VALIDER</button></form><p class="m"></p><div class="l"><button type="button" data-a="code">J’ai un code</button><button type="button" data-a="non">Plus tard</button></div>`);
  // jamais de texte venu d'ailleurs dans le HTML
  q(b, 'p').textContent = pris ? `« ${pris} » est réservé par un autre téléphone : choisis un autre pseudo.` : 'Ton temps entre au tableau ! Sous quel pseudo ?';
  const champ = q<HTMLInputElement>(b, 'input'), mot = q(b, '.m'), idee = suggestName(Math.random, pris ?? '');
  champ.placeholder = idee;
  q<HTMLFormElement>(b, 'form').onsubmit = ev => {
    ev.preventDefault(); const tape = champ.value.trim() === '' ? idee : champ.value, faute = nameFault(tape), nom = cleanName(tape);
    if (faute !== null || nom === null) { mot.textContent = FAUTE[faute ?? 'signes']; return; }
    fermerFiche(); a.nommer(nom);
  };
  q(b, '[data-a=code]').onclick = () => demanderCode(a, pris ?? cleanName(champ.value) ?? '', () => demanderPseudo(a, pris));
  q(b, '[data-a=non]').onclick = fermerFiche;
}
/** Reprendre un pseudo avec le code noté à sa réservation. */
export function demanderCode(a: Actions, nom: string, retour: () => void, fait: () => void = () => {}): void {
  const b = ouvrir(`<p>Le pseudo et son code</p><form class="l" novalidate><input type="text" maxlength="40" placeholder="Pseudo" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false"><input type="text" maxlength="12" placeholder="Code" autocomplete="off" autocorrect="off" autocapitalize="characters" spellcheck="false"><button>OK</button></form><p class="m"></p><button type="button" data-a="non">Retour</button>`);
  const l = b.querySelectorAll('input'), champ = l[0], code = l[1], mot = q(b, '.m');
  champ.value = nom;
  q<HTMLFormElement>(b, 'form').onsubmit = ev => {
    ev.preventDefault(); const n = cleanName(champ.value);
    if (!n || !code.value.trim()) { mot.textContent = 'Il faut le pseudo et le code.'; return; }
    mot.textContent = 'Un instant…';
    void a.reprendre(n, code.value.trim()).then(r => { if (r === 'ok') { fermerFiche(); fait(); } else mot.textContent = REFUS[r]; });
  };
  q(b, '[data-a=non]').onclick = retour;
}
/** Le code, montré à la réservation. */
export function montrerCode(nom: string, code: string): void {
  const b = ouvrir(`<p></p><b class="code"></b><p>Note ce code : il rend ton pseudo sur un autre téléphone, ou si Safari efface ses données.</p><button type="button">C’est noté</button>`);
  q(b, 'p').textContent = `« ${nom} » est réservé à ce téléphone.`; q(b, '.code').textContent = code;
  q(b, 'button').onclick = fermerFiche;
}
