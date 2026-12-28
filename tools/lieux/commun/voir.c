/* T717 : la boucle de voisin.py `_voir` : le tampon de profondeur d'une image d'essai de l x h, en double précision et dans l'ordre exact du calcul Python qu'elle remplace.
   X, Y, d : sommets projetés et profondeurs [n, 3] ; qui[k] : les triangles à dessiner ; vus[i] += pixels du triangle i. */
#include <math.h>
#include <stdlib.h>
int voir(const double *X, const double *Y, const double *d, const long *qui, long nb, int l, int h, long *vus) {
  double *Z = calloc((size_t)l * h, sizeof *Z); long *Q = malloc((size_t)l * h * sizeof *Q); if (!Z || !Q) return 1;
  for (long k = 0; k < (long)l * h; k++) Q[k] = -1;
  for (long k = 0; k < nb; k++) {
    long i = qui[k]; const double *x = X + 3 * i, *y = Y + 3 * i, w0 = 1 / d[3 * i], w1 = 1 / d[3 * i + 1], w2 = 1 / d[3 * i + 2];
    int a = (int)(fmin(x[0], fmin(x[1], x[2])) - 0.5), b = (int)(fmax(x[0], fmax(x[1], x[2])) + 0.5), c = (int)(fmin(y[0], fmin(y[1], y[2])) - 0.5), e = (int)(fmax(y[0], fmax(y[1], y[2])) + 0.5);
    if (a < 0) a = 0; if (b > l - 1) b = l - 1; if (c < 0) c = 0; if (e > h - 1) e = h - 1;
    double ux = y[1] - y[2], uy = x[2] - x[1], vx = y[2] - y[0], vy = x[0] - x[2], q = ux * (x[0] - x[2]) + uy * (y[0] - y[2]);
    if (fabs(q) < 1e-9 || b < a || e < c) continue;
    for (int r = c; r <= e; r++) {
      double py = r + 0.5 - y[2], uu = uy * py, vv = vy * py, *z0 = Z + (long)r * l; long *q0 = Q + (long)r * l;
      for (int s = a; s <= b; s++) {
        double px = s + 0.5 - x[2], u = (ux * px + uu) / q, v = (vx * px + vv) / q, t = 1 - u - v, z = u * w0 + v * w1 + t * w2;
        int ici = (u >= -1e-6) & (v >= -1e-6) & (t >= -1e-6) & (z > z0[s]);
        z0[s] = ici ? z : z0[s]; q0[s] = ici ? i : q0[s];
      }
    }
  }
  for (long k = 0; k < (long)l * h; k++) if (Q[k] >= 0) vus[Q[k]]++;
  free(Z); free(Q); return 0;
}
