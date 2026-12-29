// Gestes des personnages à caractère (T856b) : la posture peinte par leur fichier (caracteres/) pour le geste en cours, posée sur la marche.
// Chaque nombre de la posture rejoint sa consigne à vitesse bornée, donc changer de geste, en être coupé ou le reprendre ne saute jamais.
// Un câlin, un coup, une prise ou une chute l'efface, comme le téléphone (telephone.ts) ; les jambes restent à la marche.
import * as THREE from 'three';
import { META } from '../humans-data';
import { B, eul, tourner } from './squelette';
import { ORDRE, type FabriqueCouche } from './couche';
import { BRAS, BUSTE, POSTURE_N, RECUL, TETE } from './caracteres/allure';
import { ALLURES } from './caracteres/registre';
import { chevilleVers, JAMBES } from './jambe-tenue';

/** Poids de l'ensemble (1/s) : venir, s'effacer devant ce qui le prend, devant un coup (main à sa place 0,2 s après). */
const VIENT = 3, COUPE = 3.5, FRAPPE = 6.5;
/** Fondu d'un geste à l'autre : part rattrapée (1/s) et plafonds, poids d'un bras (1/s), poignet (m/s), angles (rad/s), bassin (m/s). */
const TAUX = 9, V_POIDS = 3.5, V_MAIN = 1.7, V_ANGLE = 3.2, V_RECUL = 0.6;
const plafond = (q: number): number => q === RECUL ? V_RECUL : q >= BUSTE ? V_ANGLE : q % BRAS === 0 ? V_POIDS : q % BRAS <= 3 ? V_MAIN : V_ANGLE;
const CHAINE = (() => { const l: number[] = []; for (let b = B.upperarm_r; b > 0; b = META.parent[b]) l.unshift(b); return l; })();
const CHAINE_G = (() => { const l: number[] = []; for (let b = B.upperarm_l; b > 0; b = META.parent[b]) l.unshift(b); return l; })();

export const caractere: FabriqueCouche = k => {
  const { n, rest, Q, P } = k, w = new Float32Array(n), post = new Float32Array(n * POSTURE_N), voulu = new Float32Array(POSTURE_N);
  const qa = new THREE.Quaternion(), qu = new THREE.Quaternion(), qf = new THREE.Quaternion(), S = new THREE.Vector3(), v = new THREE.Vector3(), D = new THREE.Vector3(), N = new THREE.Vector3(), E = new THREE.Vector3(), T = new THREE.Vector3(), L = new THREE.Vector3();
  /** Le bras, de l'épaule là où le buste penché l'a mise jusqu'au poignet voulu, au poids p. */
  const brasVers = (R: THREE.Vector3[], o: number, i0: number, p: number, ech: number): void => {
    const droit = o === 0, a = droit ? B.upperarm_r : B.upperarm_l, b = droit ? B.lowerarm_r : B.lowerarm_l, h = droit ? B.hand_r : B.hand_l, ch = droit ? CHAINE : CHAINE_G;
    const s = Math.sign(R[a].z) || (droit ? 1 : -1), coude = post[i0 + o + 4];
    S.copy(R[0]); for (let q = 0, par = 0; q < ch.length; q++) { v.copy(R[ch[q]]).sub(R[par]).applyQuaternion(Q[par]); S.add(v); par = ch[q]; }
    const l1 = R[a].distanceTo(R[b]), l2 = R[b].distanceTo(R[h]);
    D.set(post[i0 + o + 1], post[i0 + o + 2], post[i0 + o + 3] * s).multiplyScalar(ech).sub(S);
    const d = Math.max(Math.abs(l1 - l2) + 0.03, Math.min(l1 + l2 - 0.012, D.length())); D.normalize();
    const c = (l1 * l1 - l2 * l2 + d * d) / (2 * d), t = Math.sqrt(Math.max(0, l1 * l1 - c * c));
    N.set(-0.55, -1, s * (0.35 + 0.9 * coude)); N.addScaledVector(D, -N.dot(D)).normalize();
    E.copy(S).addScaledVector(D, c).addScaledVector(N, t); T.copy(S).addScaledVector(D, d);
    qu.setFromUnitVectors(v.copy(R[b]).sub(R[a]).normalize(), E.sub(S).normalize());
    E.multiplyScalar(l1).add(S); L.copy(T).sub(E).normalize();
    qf.setFromUnitVectors(v.copy(R[h]).sub(R[b]).normalize(), L);
    Q[a].slerp(qu, p); Q[b].slerp(qf, p);
    // la main : dans le prolongement, puis vrillée autour de l'avant-bras et pliée au poignet
    qa.setFromAxisAngle(L, post[i0 + o + 5] * s); qf.premultiply(qa);
    N.set(0, 0, 1).applyQuaternion(qf); qa.setFromAxisAngle(N, post[i0 + o + 6]); qf.premultiply(qa);
    Q[h].slerp(qf, p);
  };
  const cib = [new THREE.Vector3(), new THREE.Vector3()];
  return {
    etat: [w, post],
    etapes: [
      { ordre: ORDRE.LISSAGE, run(c) {
        const { i, q } = c, A = q.carac === undefined ? undefined : ALLURES[q.carac];
        const pris = c.duo || q.grimpe || q.act !== undefined || (q.tilt ?? 0) > 0 || (q.hang ?? 0) > 0 || q.selfie || q.huddle || q.hold || q.batte || q.hug || q.lull || q.loop !== undefined;
        const cible = A && !pris ? 1 : 0, bas = q.act !== undefined ? FRAPPE : COUPE;
        w[i] = c.fresh ? cible : w[i] + Math.max(-bas * c.dt, Math.min(VIENT * c.dt, cible - w[i]));
        if (!A) return;
        const o = i * POSTURE_N, r = c.fresh || w[i] === 0 ? 1 : 1 - Math.exp(-TAUX * c.dt);
        voulu.fill(0); (A.gestes[q.geste ?? 0] ?? A.gestes[0])?.(voulu, q.gesteT ?? 0, c.t, c.rh);
        for (let z = 0; z < POSTURE_N; z++) {
          const m = z < BUSTE ? z - z % BRAS : -1;
          // un bras que le geste ne tient pas garde sa place pendant qu'il s'efface ; celui qui revient part de la place voulue
          if (m >= 0 && z > m && voulu[m] === 0) continue;
          const saute = r === 1 || (m >= 0 && z > m && post[o + m] < 0.02), pas = plafond(z) * c.dt, e = (voulu[z] - post[o + z]) * (saute ? 1 : r);
          post[o + z] += saute ? e : Math.max(-pas, Math.min(pas, e));
        }
      } },
      { ordre: ORDRE.TENUE, run(c) {
        const { i, pf } = c, p0 = w[i] * (1 - c.calin); if (p0 < 0.002) return;
        const p = p0 * p0 * (3 - 2 * p0), o = i * POSTURE_N, R = rest[pf], ech = R[B.head].y / 1.6;
        for (let q = 0; q < 3; q++) { eul(qa, post[o + BUSTE + 2] * p / 3, post[o + BUSTE + 1] * p / 3, -post[o + BUSTE] * p / 3); tourner(Q, q === 0 ? B.spine_01 : q === 1 ? B.spine_02 : B.spine_03, qa); }
        eul(qa, post[o + TETE + 2] * p * 0.4, post[o + TETE + 1] * p * 0.4, -post[o + TETE] * p * 0.4); tourner(Q, B.neck_01, qa);
        eul(qa, post[o + TETE + 2] * p * 0.6, post[o + TETE + 1] * p * 0.6, -post[o + TETE] * p * 0.6); tourner(Q, B.head, qa);
        for (const b of [0, BRAS]) { const u = post[o + b]; if (u > 0.002) brasVers(R, b, o, p * u * u * (3 - 2 * u), ech); }
      } },
      // le bassin recule, les chevilles restent (pieds.ts les tient ensuite comme celles de la marche) ; il descend de ce qui manque aux jambes
      { ordre: ORDRE.APLOMB + 0.6, run(c) {
        const { i, R } = c, m = post[i * POSTURE_N + RECUL] * w[i] * (1 - c.calin) * (1 - c.move) * R[B.head].y / 1.6; if (m < 0.002) return;
        let bas = 0;
        for (let j = 0; j < 2; j++) {
          const [th, ca, ft] = JAMBES[j], l = (P[ca].distanceTo(P[th]) + P[ft].distanceTo(P[ca])) * 0.995, f = cib[j].copy(P[ft]), x = f.x - P[th].x + m, z = f.z - P[th].z;
          bas = Math.max(bas, P[th].y - f.y - Math.sqrt(Math.max(1e-4, l * l - x * x - z * z)));
        }
        for (let b = 1; b < P.length; b++) { P[b].x -= m; P[b].y -= bas; }
        for (let j = 0; j < 2; j++) chevilleVers(R, P, Q, JAMBES[j], cib[j]);
      } },
    ],
  };
};
