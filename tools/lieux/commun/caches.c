/* T570 : quels triangles voit-on d'au moins un des yeux ? Tampon de profondeur logiciel, quatre vues de 90 degrés par œil, faces avant seules comme dans le jeu.
   caches <triangles> <yeux> <part> <parts> <sortie> ; lancé par caches.py. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef R
#define R 400
#endif
/* T663 : FOC (demi-focale, en parts de R) et HORIZON règlent le champ ; POINTS garde aussi un triangle dont un point passe l'épreuve de profondeur sans couvrir de centre de pixel. */
#ifndef FOC
#define FOC 0.5f
#endif
#ifndef HORIZON
#define HORIZON 0.62f
#endif
#define PRES 0.25f
static void *lire(const char *nom, int *n, int taille) {
  FILE *f = fopen(nom, "rb"); if (!f || fread(n, 4, 1, f) != 1) exit(1);
  void *v = malloc((size_t)*n * taille); if (fread(v, taille, *n, f) != (size_t)*n) exit(1);
  fclose(f); return v;
}
int main(int c, char **v) {
  if (c < 6) return 2;
  int n, m, part = atoi(v[3]), parts = atoi(v[4]);
  float *T = lire(v[1], &n, 36), *E = lire(v[2], &m, 12), *Z = malloc(R * R * 4), *N = malloc((size_t)n * 16); int *Q = malloc(R * R * 4), *vu = calloc(n, 4);
  for (int i = 0; i < n; i++) {
    float *t = T + 9 * i, *q = N + 4 * i, a[3], b[3];
    for (int j = 0; j < 3; j++) { a[j] = t[3 + j] - t[j]; b[j] = t[6 + j] - t[j]; }
    q[0] = a[1] * b[2] - a[2] * b[1]; q[1] = a[2] * b[0] - a[0] * b[2]; q[2] = a[0] * b[1] - a[1] * b[0]; q[3] = q[0] * t[0] + q[1] * t[1] + q[2] * t[2];
  }
  for (int e = part; e < m; e += parts) for (int d = 0; d < 4; d++) {
    float *o = E + 3 * e, dx = d == 0 ? 1 : d == 2 ? -1 : 0, dy = d == 1 ? 1 : d == 3 ? -1 : 0;
    memset(Z, 0, R * R * 4); memset(Q, 255, R * R * 4);
    for (int i = 0; i < n; i++) {
      float *q = N + 4 * i, *t = T + 9 * i, C[3][3], P[8][3]; int np = 0;
      if (q[0] * o[0] + q[1] * o[1] + q[2] * o[2] <= q[3]) continue;
      for (int j = 0; j < 3; j++) { float x = t[3 * j] - o[0], y = t[3 * j + 1] - o[1]; C[j][2] = x * dx + y * dy; C[j][0] = x * dy - y * dx; C[j][1] = t[3 * j + 2] - o[2]; }
      if (C[0][2] < PRES && C[1][2] < PRES && C[2][2] < PRES) continue;
      for (int j = 0; j < 3; j++) {
        float *a = C[j], *b = C[(j + 1) % 3];
        if (a[2] >= PRES) memcpy(P[np++], a, 12);
        if ((a[2] >= PRES) != (b[2] >= PRES)) { float s = (PRES - a[2]) / (b[2] - a[2]); for (int g = 0; g < 3; g++) P[np][g] = a[g] + s * (b[g] - a[g]); np++; }
      }
      for (int j = 1; j + 1 < np; j++) {
        float X[3], Y[3], W[3], *p[3] = {P[0], P[j], P[j + 1]};
        for (int g = 0; g < 3; g++) { W[g] = 1 / p[g][2]; X[g] = R / 2 + R * FOC * p[g][0] * W[g]; Y[g] = R * HORIZON - R * FOC * p[g][1] * W[g]; }
        float A = (Y[1] - Y[2]) * (X[0] - X[2]) + (X[2] - X[1]) * (Y[0] - Y[2]); if (fabsf(A) < 1e-7f) continue;
        float x0 = fminf(X[0], fminf(X[1], X[2])), x1 = fmaxf(X[0], fmaxf(X[1], X[2])), y0 = fminf(Y[0], fminf(Y[1], Y[2])), y1 = fmaxf(Y[0], fmaxf(Y[1], Y[2]));
        if (x1 < 0 || x0 >= R || y1 < 0 || y0 >= R) continue;
        int a0 = x0 < 0 ? 0 : (int)x0, a1 = x1 >= R ? R - 1 : (int)x1, b0 = y0 < 0 ? 0 : (int)y0, b1 = y1 >= R ? R - 1 : (int)y1;
        for (int y = b0; y <= b1; y++) for (int x = a0; x <= a1; x++) {
          float px = x + 0.5f, py = y + 0.5f, u = ((Y[1] - Y[2]) * (px - X[2]) + (X[2] - X[1]) * (py - Y[2])) / A, w = ((Y[2] - Y[0]) * (px - X[2]) + (X[0] - X[2]) * (py - Y[2])) / A, z = 1 - u - w;
          if (u < 0 || w < 0 || z < 0) continue;
          float D = u * W[0] + w * W[1] + z * W[2]; int I = y * R + x; if (D > Z[I]) { Z[I] = D; Q[I] = i; }
        }
      }
    }
    for (int i = 0; i < R * R; i++) if (Q[i] >= 0) vu[Q[i]] = 1;
#ifdef POINTS
    for (int i = 0; i < n; i++) {
      float *q = N + 4 * i, *t = T + 9 * i, G[3] = {(t[0] + t[3] + t[6]) / 3, (t[1] + t[4] + t[7]) / 3, (t[2] + t[5] + t[8]) / 3};
      if (vu[i] || q[0] * o[0] + q[1] * o[1] + q[2] * o[2] <= q[3]) continue;
      for (int k = 0; k < 7 && !vu[i]; k++) {
        float M[3];
        for (int g = 0; g < 3; g++) { float m = k == 6 ? G[g] : k < 3 ? t[3 * k + g] : (t[3 * (k - 3) + g] + t[3 * ((k - 2) % 3) + g]) / 2; M[g] = m + 0.03f * (G[g] - m); }
        float x = M[0] - o[0], y = M[1] - o[1], z = x * dx + y * dy; if (z < PRES) continue;
        float W = 1 / z; int X = (int)floorf(R / 2 + R * FOC * (x * dy - y * dx) * W), Y = (int)floorf(R * HORIZON - R * FOC * (M[2] - o[2]) * W);
        if (X >= 0 && X < R && Y >= 0 && Y < R && W * 1.005f >= Z[Y * R + X]) vu[i] = 1;
      }
    }
#endif
  }
  FILE *f = fopen(v[5], "wb"); fwrite(vu, 4, n, f); return fclose(f);
}
