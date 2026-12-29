// Sons synthétisés de la rame banlieue (gare Saint-Lazare, PR 2) : bip de fermeture des portes, souffle pneumatique
// d'ouverture/fermeture et légère ventilation électrique à l'intérieur de la rame.
import { coupures, sonCommun as sons } from './audio';

let amb: { g: GainNode; f: BiquadFilterNode } | null = null;
let inscrit = false;
const couper = (): void => { if (amb) amb.g.gain.value = 0; };
function sonCommun(): ReturnType<typeof sons> {
  if (!inscrit) { inscrit = true; coupures.push(couper); }
  return sons();
}

/** Bip sonore d'avertissement avant la fermeture des portes (tonalité banlieue ~880 Hz). */
export function bipPortes(vol = 1): void {
  const c = sonCommun();
  if (!c || vol < 0.01) return;
  const { ctx } = c;
  const t = ctx.currentTime;
  for (const offset of [0, 0.24]) {
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.type = 'sine';
    o.frequency.setValueAtTime(880, t + offset);
    g.gain.setValueAtTime(0.0001, t + offset);
    g.gain.linearRampToValueAtTime(0.14 * vol, t + offset + 0.015);
    g.gain.setValueAtTime(0.14 * vol, t + offset + 0.14);
    g.gain.exponentialRampToValueAtTime(0.0008, t + offset + 0.18);
    o.connect(g).connect(ctx.destination);
    o.start(t + offset);
    o.stop(t + offset + 0.19);
  }
}

/** Souffle pneumatique et glissement des portes coulissantes (`ferme` : true à la fermeture, false à l'ouverture). */
export function glissePortes(ferme: boolean, vol = 1): void {
  const c = sonCommun();
  if (!c || vol < 0.01) return;
  const { ctx, bruit } = c;
  const t = ctx.currentTime;
  const s = ctx.createBufferSource();
  const f = ctx.createBiquadFilter();
  const g = ctx.createGain();
  s.buffer = bruit;
  s.loop = true;
  f.type = 'bandpass';
  f.Q.value = 1.6;
  f.frequency.setValueAtTime(ferme ? 1600 : 1200, t);
  f.frequency.exponentialRampToValueAtTime(ferme ? 520 : 1900, t + 0.85);
  g.gain.setValueAtTime(0.0001, t);
  g.gain.linearRampToValueAtTime(0.18 * vol, t + 0.08);
  g.gain.exponentialRampToValueAtTime(0.0008, t + 0.9);
  s.connect(f).connect(g).connect(ctx.destination);
  s.start(t, Math.random());
  s.stop(t + 0.92);

  // Petit claquement sourd en fin de fermeture
  if (ferme) {
    const o = ctx.createOscillator();
    const go = ctx.createGain();
    o.type = 'triangle';
    o.frequency.setValueAtTime(115, t + 0.82);
    o.frequency.exponentialRampToValueAtTime(52, t + 0.96);
    go.gain.setValueAtTime(0.0001, t + 0.82);
    go.gain.linearRampToValueAtTime(0.22 * vol, t + 0.84);
    go.gain.exponentialRampToValueAtTime(0.0008, t + 0.98);
    o.connect(go).connect(ctx.destination);
    o.start(t + 0.82);
    o.stop(t + 1.0);
  }
}

/** Ambiance douce de ventilation électrique quand le joueur est à l'intérieur de la rame (`vol` dans [0, 1]). */
export function ambianceRame(vol: number): void {
  const c = sonCommun();
  if (!c) return;
  const { ctx, bruit } = c;
  const t = ctx.currentTime;
  if (vol <= 0.005) {
    if (amb) amb.g.gain.setTargetAtTime(0, t, 0.25);
    return;
  }
  if (!amb) {
    const s = ctx.createBufferSource();
    const f = ctx.createBiquadFilter();
    const g = ctx.createGain();
    s.buffer = bruit;
    s.loop = true;
    f.type = 'lowpass';
    f.frequency.value = 185;
    g.gain.value = 0;
    s.connect(f).connect(g).connect(ctx.destination);
    s.start();
    amb = { g, f };
  }
  amb.g.gain.setTargetAtTime(0.055 * vol, t, 0.25);
}
