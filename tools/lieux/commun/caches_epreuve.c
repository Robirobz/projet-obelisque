/* T663 : contre-épreuve de caches.c. Dessine le décor depuis des caméras libres (x, y, z, cap, site), à la finesse d'un téléphone, et note chaque triangle
   qui gagne au moins un pixel.   caches_epreuve <triangles f32x9> <cameras f32x5> <part> <parts> <sortie i32 par triangle> ; lancé par caches.py. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define L 1688
#define H 780
#define F 720.0f
#define PRES 0.25f
static void *lire(const char *nom, int *n, int taille) { FILE *f = fopen(nom, "rb"); if (!f || fread(n, 4, 1, f) != 1) exit(1); void *v = malloc((size_t)*n * taille); if (fread(v, taille, *n, f) != (size_t)*n) exit(1); fclose(f); return v; }
int main(int c, char **v) {
  if (c < 6) return 2;
  int n, m, part = atoi(v[3]), parts = atoi(v[4]); float *T = lire(v[1], &n, 36), *E = lire(v[2], &m, 20);
  float *Z = malloc(L * H * 4); int *Q = malloc(L * H * 4), *vu = calloc(n, 4);
  for (int e = part; e < m; e += parts) {
    float *o = E + 5 * e, cy = cosf(o[3]), sy = sinf(o[3]), cp = cosf(o[4]), sp = sinf(o[4]);
    float f[3] = {cp * cy, cp * sy, sp}, r[3] = {sy, -cy, 0}, u[3] = {-sp * cy, -sp * sy, cp};
    memset(Z, 0, L * H * 4); memset(Q, 255, L * H * 4);
    for (int i = 0; i < n; i++) {
      float *t = T + 9 * i, C[3][3], P[8][3], a[3], b[3], N[3]; int np = 0;
      for (int j = 0; j < 3; j++) { a[j] = t[3 + j] - t[j]; b[j] = t[6 + j] - t[j]; }
      N[0] = a[1] * b[2] - a[2] * b[1]; N[1] = a[2] * b[0] - a[0] * b[2]; N[2] = a[0] * b[1] - a[1] * b[0];
      if (N[0] * (o[0] - t[0]) + N[1] * (o[1] - t[1]) + N[2] * (o[2] - t[2]) <= 0) continue;
      for (int j = 0; j < 3; j++) { float d[3] = {t[3 * j] - o[0], t[3 * j + 1] - o[1], t[3 * j + 2] - o[2]}; C[j][0] = d[0] * r[0] + d[1] * r[1]; C[j][1] = d[0] * u[0] + d[1] * u[1] + d[2] * u[2]; C[j][2] = d[0] * f[0] + d[1] * f[1] + d[2] * f[2]; }
      if (C[0][2] < PRES && C[1][2] < PRES && C[2][2] < PRES) continue;
      for (int j = 0; j < 3; j++) { float *p = C[j], *q = C[(j + 1) % 3]; if (p[2] >= PRES) memcpy(P[np++], p, 12); if ((p[2] >= PRES) != (q[2] >= PRES)) { float s = (PRES - p[2]) / (q[2] - p[2]); for (int g = 0; g < 3; g++) P[np][g] = p[g] + s * (q[g] - p[g]); np++; } }
      for (int j = 1; j + 1 < np; j++) {
        float X[3], Y[3], W[3], *p[3] = {P[0], P[j], P[j + 1]};
        for (int g = 0; g < 3; g++) { W[g] = 1 / p[g][2]; X[g] = L / 2 + F * p[g][0] * W[g]; Y[g] = H / 2 - F * p[g][1] * W[g]; }
        float A = (Y[1] - Y[2]) * (X[0] - X[2]) + (X[2] - X[1]) * (Y[0] - Y[2]); if (fabsf(A) < 1e-7f) continue;
        float x0 = fminf(X[0], fminf(X[1], X[2])), x1 = fmaxf(X[0], fmaxf(X[1], X[2])), y0 = fminf(Y[0], fminf(Y[1], Y[2])), y1 = fmaxf(Y[0], fmaxf(Y[1], Y[2]));
        if (x1 < 0 || x0 >= L || y1 < 0 || y0 >= H) continue;
        int a0 = x0 < 0 ? 0 : (int)x0, a1 = x1 >= L ? L - 1 : (int)x1, b0 = y0 < 0 ? 0 : (int)y0, b1 = y1 >= H ? H - 1 : (int)y1;
        for (int y = b0; y <= b1; y++) for (int x = a0; x <= a1; x++) {
          float px = x + 0.5f, py = y + 0.5f, k = ((Y[1] - Y[2]) * (px - X[2]) + (X[2] - X[1]) * (py - Y[2])) / A, w = ((Y[2] - Y[0]) * (px - X[2]) + (X[0] - X[2]) * (py - Y[2])) / A, z = 1 - k - w;
          if (k < 0 || w < 0 || z < 0) continue;
          float D = k * W[0] + w * W[1] + z * W[2]; int I = y * L + x; if (D > Z[I]) { Z[I] = D; Q[I] = i; }
        }
      }
    }
    for (int i = 0; i < L * H; i++) if (Q[i] >= 0) vu[Q[i]] = 1;
  }
  FILE *g = fopen(v[5], "wb"); fwrite(vu, 4, n, g); return fclose(g);
}
