/* C port of lowindex.py (same Sims-style algorithm, own code). Prints each
   complete standardized coset table of index <= NMAX: "n row0 row1 ..." */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include WORDS
#define MAXN 12
static int NMAX;
typedef struct { int t[MAXN][NC]; int n; } tab;
static long nodes = 0;
static int deduce(tab *T) {
  int changed = 1;
  while (changed) {
    changed = 0;
    for (int r = 0; r < NROT; r++) {
      const int *w = RW[r]; int L = RL[r];
      for (int c = 0; c < T->n; c++) {
        int f = c, i = 0;
        while (i < L && T->t[f][w[i]] >= 0) { f = T->t[f][w[i]]; i++; }
        int b = c, j = L - 1;
        while (j >= i && T->t[b][w[j] ^ 1] >= 0) { b = T->t[b][w[j] ^ 1]; j--; }
        if (j < i) { if (b != f) return 0; }
        else if (j == i) { T->t[f][w[i]] = b; T->t[b][w[i] ^ 1] = f; changed = 1; }
      }
    }
  }
  return 1;
}
static int PART=0,NPART=1,DSPLIT=5; static long ctr=0;
static void search(tab *T, int depth) {
  if (depth == DSPLIT && (ctr++ % NPART) != PART) return;
  nodes++;
  for (int c = 0; c < T->n; c++)
    for (int col = 0; col < NC; col++)
      if (T->t[c][col] < 0) {
        for (int d = 0; d <= T->n; d++) {
          if (d == T->n && T->n >= NMAX) break;
          if (d < T->n && T->t[d][col ^ 1] >= 0) continue;
          tab T2 = *T;
          if (d == T->n) { for (int k = 0; k < NC; k++) T2.t[d][k] = -1; T2.n++; }
          T2.t[c][col] = d; T2.t[d][col ^ 1] = c;
          if (deduce(&T2)) search(&T2, depth + 1);
        }
        return;
      }
  printf("%d", T->n);
  for (int c = 0; c < T->n; c++) for (int col = 0; col < NC; col++) printf(" %d", T->t[c][col]);
  printf("\n");
}
int main(int argc, char **argv) {
  NMAX = atoi(argv[1]);
  tab T; T.n = 1; for (int k = 0; k < NC; k++) T.t[0][k] = -1;
  if (argc > 3) { PART = atoi(argv[2]); NPART = atoi(argv[3]); }
  search(&T, 0);
  fprintf(stderr, "nodes %ld\n", nodes);
  return 0;
}
