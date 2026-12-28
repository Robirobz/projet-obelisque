// B874 : la couronne d'un arbre qui passe entre la caméra et le joueur s'ouvre, comme son tronc (`efface.ts`). Elle rentre dans
// sa cime, dans le vertex shader : vue du sol, ce qu'il en reste sort par le haut de l'image au lieu de flotter sans tronc.
// Aucun pixel rejeté (la coque et la voûte restent opaques, le tri par la profondeur garde son avance), aucun programme ni appel
// de plus, et une couronne ouverte ne coûte plus un pixel. La part ne dépend que de la caméra, du joueur et de l'arbre : elle est
// continue dans l'espace, donc sans saut tant que ces trois-là bougent sans saut.
import { CORPS, EFFACE, SUJET } from './efface';

/** Réglages, en mètres (repère de l'arbre pour les trois premiers). La couronne est un ellipsoïde de `rayon` m de demi-largeur,
 *  de `bas` à `haut` (ceux de `feuillage.ts`, qui lit ce fichier : un essai compare). Le couloir va de la caméra au joueur (visé
 *  à `vise` m au-dessus de ses pieds) : `bord` m de rayon contre la caméra, `corps` + la demi-largeur du joueur près de lui ; il s'arrête `pres` m avant lui : ce qui est à côté ou derrière reste.
 *  `jeu` : écart entre la couronne et le couloir sous lequel elle est ouverte, et au-delà duquel elle est entière, quand le tronc
 *  (de rayon `tronc`) est effacé : une couronne basse sans tronc flotterait en haut de l'image. Tant que le tronc est là (joueur
 *  à son pied, arbre au bord du chemin), ces deux écarts sont plus courts de `tient` m : elle ne s'ouvre que si elle le cache,
 *  sinon une cime rétrécie se détacherait de ses branches. Le passage de l'un à l'autre suit donc le tronc, à son rythme. */
export const OUVRE = { rayon: 4.3, bas: 4.5, haut: 11.5, vise: 1, bord: 0.1, corps: 0.25, pres: 0.3, jeu: [0.5, 1.1], tient: 0.75, tronc: 0.3 } as const;
const CENTRE = (OUVRE.bas + OUVRE.haut) / 2, DEMI = (OUVRE.haut - OUVRE.bas) / 2;

const lisse = (a: number, b: number, v: number) => { const k = Math.max(0, Math.min(1, (v - a) / (b - a))); return k * k * (3 - 2 * k); };
type P3 = { x: number; y: number; z: number };
/** Jumeau du calcul du shader : part gardée (0 ouverte, 1 entière) de la couronne plantée en (x, z), pied de feuillage à `y`, de
 *  largeur `large` et d'échelle `haut`. `corps` : demi-largeur et demi-longueur du joueur ou de sa voiture. */
export function partCouronne(cam: P3, sujet: P3, corps: readonly [number, number], arbre: P3, large: number, haut: number): number {
  const ax = cam.x - arbre.x, ay = cam.y - arbre.y - CENTRE * haut, az = cam.z - arbre.z, rx = 1 / (OUVRE.rayon * large), ry = 1 / (DEMI * haut);
  let bx = sujet.x - cam.x, by = sujet.y + OUVRE.vise - cam.y, bz = sujet.z - cam.z;
  const c = Math.max(0, 1 - (corps[1] + OUVRE.pres) / Math.max(Math.hypot(bx, by, bz), 0.5)); bx *= c; by *= c; bz *= c;
  const dd = (bx * bx + bz * bz) * rx * rx + by * by * ry * ry, t = Math.max(0, Math.min(1, -((ax * bx + az * bz) * rx * rx + ay * by * ry * ry) / Math.max(dd, 1e-4)));
  const qx = ax + bx * t, qy = ay + by * t, qz = az + bz * t, n = Math.max(Math.hypot(qx * rx, qy * ry, qz * rx), 0.01);
  // part effacée du tronc : la règle de `efface.ts`, sans la hauteur
  const hx = sujet.x - cam.x, hz = sujet.z - cam.z, l = Math.max(Math.hypot(hx, hz), 0.5), s = -(ax * hx + az * hz) / l, d = Math.abs(ax * hz - az * hx) / l;
  const e = Math.max(0, Math.min(1, s / l)), w = 1 - lisse(EFFACE.cam[0], EFFACE.cam[1], s), r = OUVRE.tronc + EFFACE.bord + corps[0] * e + EFFACE.bordCam * w;
  const parti = (1 - lisse(r, r + EFFACE.rampe + EFFACE.rampeLoin * e + EFFACE.rampeCam * w, d)) * lisse(corps[1] + EFFACE.pres, corps[1] + EFFACE.fin, l - s);
  const g = Math.hypot(qx, qy, qz) * (1 - 1 / n) - OUVRE.bord - (OUVRE.corps + corps[0]) * t, tenue = lisse(OUVRE.jeu[0] - OUVRE.tient, OUVRE.jeu[1] - OUVRE.tient, g);
  return tenue + (lisse(OUVRE.jeu[0], OUVRE.jeu[1], g) - tenue) * parti;
}

const f = (v: number) => v.toFixed(3);
/** Le même calcul, appliqué à un point `w` de la couronne. `m` : matrice de l'instance dans le monde ; `r` : largeur et échelle
 *  de l'arbre. */
export const GLSL_OUVRE = `
uniform vec4 uEffaceS; uniform vec2 uEffaceC;
vec3 hOuvre( vec3 w, mat4 m, vec2 r ) {
	vec3 e = 1.0 / vec3( ${f(OUVRE.rayon)} * r.x, ${f(DEMI)} * r.y, ${f(OUVRE.rayon)} * r.x );
	vec3 a = cameraPosition - m[3].xyz - vec3( 0.0, ${f(CENTRE)} * r.y, 0.0 ), b = uEffaceS.xyz + vec3( 0.0, ${f(OUVRE.vise)}, 0.0 ) - cameraPosition;
	b *= max( 0.0, 1.0 - ( uEffaceC.y + ${f(OUVRE.pres)} ) / max( length( b ), 0.5 ) );
	vec3 d = b * e; float t = clamp( - dot( a * e, d ) / max( dot( d, d ), 0.0001 ), 0.0, 1.0 );
	vec3 q = a + b * t; float g = length( q ) * ( 1.0 - 1.0 / max( length( q * e ), 0.01 ) ) - ${f(OUVRE.bord)} - ( ${f(OUVRE.corps)} + uEffaceC.x ) * t;
	vec2 h = uEffaceS.xz - cameraPosition.xz; float l = max( length( h ), 0.5 ); h /= l;
	float s = - dot( a.xz, h ), u = clamp( s / l, 0.0, 1.0 ), v = 1.0 - smoothstep( ${f(EFFACE.cam[0])}, ${f(EFFACE.cam[1])}, s );
	float o = ${f(OUVRE.tronc + EFFACE.bord)} + uEffaceC.x * u + ${f(EFFACE.bordCam)} * v;
	float p = ( 1.0 - smoothstep( o, o + ${f(EFFACE.rampe)} + ${f(EFFACE.rampeLoin)} * u + ${f(EFFACE.rampeCam)} * v, abs( a.x * h.y - a.z * h.x ) ) )
		* smoothstep( uEffaceC.y + ${f(EFFACE.pres)}, uEffaceC.y + ${f(EFFACE.fin)}, l - s );
	vec2 k = smoothstep( vec2( ${f(OUVRE.jeu[0] - OUVRE.tient)}, ${f(OUVRE.jeu[0])} ), vec2( ${f(OUVRE.jeu[1] - OUVRE.tient)}, ${f(OUVRE.jeu[1])} ), vec2( g ) );
	return mix( m[3].xyz + vec3( 0.0, ${f(OUVRE.haut)} * r.y, 0.0 ), w, mix( 1.0, mix( k.x, k.y, p ), uEffaceS.w ) );
}`;
/** Ce que la fonction lit : le joueur de l'image, posé par `viserSujet` (les mêmes uniformes que l'effacement des troncs). */
export function ouvrir(uniforms: Record<string, unknown>): void { uniforms.uEffaceS = SUJET; uniforms.uEffaceC = CORPS; }
