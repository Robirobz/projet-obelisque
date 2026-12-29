// Bandeau HUD en haut au centre de l'écran quand le joueur se balade dans la rame voie 2 (PR 2).
// Affiche en direct le compte à rebours avant le départ vers Pont-Cardinet, l'alerte de fermeture des portes
// et l'imminence du départ, sans aucun bouton d'embarquement (montée 100 % à pied).
import { action } from '../actions';
import { t } from '../langue';
import { etatTrain, pasTrain } from '../train';

const st = document.createElement('style');
st.textContent =
  '#trainHud{position:fixed;top:calc(14px + var(--st,0px));left:50%;transform:translate(-50%,-10px);z-index:8;pointer-events:none;' +
  'display:flex;align-items:center;gap:10px;padding:8px 16px;border-radius:999px;background:rgba(16,22,34,.84);color:#f4f7fb;' +
  'border:1px solid rgba(255,255,255,.18);box-shadow:0 8px 24px rgba(0,0,0,.35);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);' +
  'font:600 13px/1.2 system-ui,-apple-system,sans-serif;letter-spacing:.02em;white-space:nowrap;opacity:0;transition:opacity .22s ease,transform .22s ease}' +
  '#trainHud.on{opacity:1;transform:translate(-50%,0)}' +
  '#trainHud .dot{width:9px;height:9px;border-radius:50%;background:#3ee880;box-shadow:0 0 8px #3ee880;flex:0 0 auto}' +
  '#trainHud[data-phase="alerte"] .dot{background:#ffa826;box-shadow:0 0 10px #ffa826;animation:trainBlink .5s infinite alternate}' +
  '#trainHud[data-phase="ferme"] .dot{background:#e84038;box-shadow:0 0 10px #e84038}' +
  '@keyframes trainBlink{from{opacity:.35}to{opacity:1}}';
document.head?.append(st);

const hud = document.createElement('div');
hud.id = 'trainHud';
hud.setAttribute('role', 'status');
hud.setAttribute('aria-live', 'polite');
hud.innerHTML = '<span class="dot" aria-hidden="true"></span><span class="txt"></span>';
document.body?.append(hud);
const txtEl = hud.querySelector('.txt') as HTMLElement;

let dernierTexte = '';
let dernierOn = false;
let dernierePhase = '';

function majHud(): void {
  const { montree, dedans, cycle } = etatTrain();
  const on = montree && dedans;
  if (on !== dernierOn) {
    dernierOn = on;
    hud.classList.toggle('on', on);
  }
  if (!on) return;
  if (cycle.phase !== dernierePhase) {
    dernierePhase = cycle.phase;
    hud.dataset.phase = cycle.phase;
  }
  const texte =
    cycle.phase === 'embarquement'
      ? t('trainDepartDans', { s: cycle.secondes })
      : cycle.phase === 'alerte'
        ? t('trainFermeture')
        : t('trainDepartImminent');
  if (texte !== dernierTexte) {
    dernierTexte = texte;
    txtEl.textContent = texte;
  }
}

action({
  pas: () => {
    pasTrain();
    majHud();
  },
  crochets: { train: etatTrain },
});
