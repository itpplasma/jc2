/* rhoenum: exhaustive enumeration of transitive permutation representations
   rho: G -> S_MU of a finitely presented group, one per conjugacy class
   (= one per conjugacy class of index-MU subgroups), by Sims-style standardized
   coset tables with Felsch deductions over all cyclic conjugates of the
   relators, lexicographic-minimum canonicity (optionally pruned on partial
   tables), and an optional meridian budget prune:
       sum over components K of rank(rho(meridian_K)) <= MU-1,
   rank(g) = MU - #cycles(g), all generators of one component being conjugate.
   Parallel split: the i-th successful node at depth SPLIT (DFS order) belongs to
   task i mod NTASK. Checkpoint lines "C i" are written after each finished
   subtree; with -r the task skips subtrees i <= last "C" in the output file.

   usage: rhoenum pres.txt MU NTASK TASK SPLIT [-b] [-c] [-k] [-r] [-o out]
     -b budget prune (rank), -s budget prune with support instead of rank
     (budget (B)/K3 core: sum_K supp(meridian_K) <= MU-1), -c partial canonical prune, -k require each component
     nontrivial (K0), -n prune by the K1 node condition (no point moved by both local
     meridians of a LOC node; optional "nloc K" / "loc type len w.. len w.." lines), -r resume from out file, -o output file (default stdout).
   pres.txt: "ngens N" / "nrels R" / R lines "rel len l_1 .. l_len" (l=+-generator,
     1-based) / "norig M" / M lines "orig comp len letters": the original generators
     (meridians) as words in the enumeration generators; comp = component id (-1 none).
     Output lines give the images of the M original generators (0-based points). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXN 40
#define MAXG 8
#define MAXC (2 * MAXG)
#define MAXROT 4096
#define MAXLEN 512

typedef struct { signed char t[MAXN][MAXC]; int n; } Tab;

static int NG, NC, MU, NT, TASK, SPLIT, BUD, SUPP, CAN, K0, NODE, NCOMP;
static int NL; static int ltype[64]; static int *lw[64][2]; static int llen[64][2];
static int NM; static int mcomp[64]; static int *mword[64]; static int mlen[64];
static int *rot[MAXC][MAXROT]; static int rotlen[MAXC][MAXROT], nrot[MAXC];
static long long cnt_split, resume_upto = -1;
static long long nodes, leaves, ncanon, nbud, nout;
static FILE *out;
static long long cur_sub = -1;
static int SLACK = 0; /* testing only: env RHO_SLACK relaxes the budget bound */

static int stk_r[MAXN * MAXC], stk_c[MAXN * MAXC], sp;

static int scan(Tab *T, const int *w, int L, int p) {
    int f = p, i = 0;
    while (i < L) { int x = T->t[f][w[i]]; if (x < 0) break; f = x; i++; }
    if (i == L) return f == p;
    int b = p, j = L - 1;
    while (j > i) { int x = T->t[b][w[j] ^ 1]; if (x < 0) break; b = x; j--; }
    if (j == i) {
        if (T->t[b][w[i] ^ 1] >= 0) return 0;
        T->t[f][w[i]] = (signed char)b; T->t[b][w[i] ^ 1] = (signed char)f;
        stk_r[sp] = f; stk_c[sp] = w[i]; sp++;
    }
    return 1;
}

static int define(Tab *T, int r, int c, int s) {
    T->t[r][c] = (signed char)s; T->t[s][c ^ 1] = (signed char)r;
    sp = 0; stk_r[sp] = r; stk_c[sp] = c; sp++;
    while (sp > 0) {
        sp--; int rr = stk_r[sp], cc = stk_c[sp], ss = T->t[rr][cc];
        for (int k = 0; k < nrot[cc]; k++) if (!scan(T, rot[cc][k], rotlen[cc][k], rr)) return 0;
        for (int k = 0; k < nrot[cc ^ 1]; k++)
            if (!scan(T, rot[cc ^ 1][k], rotlen[cc ^ 1][k], ss)) return 0;
    }
    return 1;
}

/* 1 if no base point b gives a lexicographically smaller relabelling on the
   determined prefix (complete tables: exact minimality test). */
static int canon_ok(const Tab *T) {
    int lab[MAXN], ord[MAXN];
    for (int b = 1; b < T->n; b++) {
        for (int i = 0; i < T->n; i++) lab[i] = -1;
        lab[b] = 0; ord[0] = b; int k = 1, stop = 0;
        for (int q = 0; q < k && !stop; q++)
            for (int c = 0; c < NC; c++) {
                int x = T->t[ord[q]][c];
                if (x < 0) { stop = 1; break; }
                if (lab[x] < 0) { lab[x] = k; ord[k++] = x; }
                int rv = lab[x], ov = T->t[q][c];
                if (ov < 0) { stop = 1; break; }
                if (rv < ov) return 0;
                if (rv > ov) { stop = 1; break; }
            }
    }
    return 1;
}

static void wimg(const Tab *T, int m, int *img) {
    for (int p = 0; p < T->n; p++) {
        int f = p;
        for (int i = 0; i < mlen[m] && f >= 0; i++) f = T->t[f][mword[m][i]];
        img[p] = f;
    }
}
static int rank_lb(const Tab *T, int m) {
    char vis[MAXN]; memset(vis, 0, sizeof vis);
    int img[MAXN]; wimg(T, m, img);
    int E = 0, closed = 0;
    for (int p = 0; p < T->n; p++) { int x = img[p]; if (x >= 0 && x != p) E++; }
    for (int p = 0; p < T->n; p++) {
        if (vis[p]) continue;
        int x0 = img[p]; if (x0 < 0 || x0 == p) continue;
        vis[p] = 1; int cur = p;
        for (;;) {
            int x = img[cur];
            if (x < 0) break;
            if (x == p) { closed++; break; }
            if (vis[x]) break;
            vis[x] = 1; cur = x;
        }
    }
    return E - closed;
}

static void wimg2(const Tab *T, const int *w, int L, int *img) {
    for (int p = 0; p < T->n; p++) {
        int f = p;
        for (int i = 0; i < L && f >= 0; i++) f = T->t[f][w[i]];
        img[p] = f;
    }
}
/* K1 necessary condition at LOC nodes (type 2): no point moved by both local meridians. */
static int nodes_ok(const Tab *T) {
    int g[MAXN], h[MAXN];
    for (int l = 0; l < NL; l++) {
        if (ltype[l] != 2) continue;
        wimg2(T, lw[l][0], llen[l][0], g); wimg2(T, lw[l][1], llen[l][1], h);
        for (int p = 0; p < T->n; p++)
            if (g[p] >= 0 && g[p] != p && h[p] >= 0 && h[p] != p) return 0;
    }
    return 1;
}
static int supp_lb(const Tab *T, int m) {
    char mv[MAXN]; memset(mv, 0, sizeof mv);
    int img[MAXN]; wimg(T, m, img); int s = 0;
    for (int p = 0; p < T->n; p++) { int x = img[p];
        if (x >= 0 && x != p) { if (!mv[p]) { mv[p] = 1; s++; } if (!mv[x]) { mv[x] = 1; s++; } } }
    return s;
}
static int budget_sum(const Tab *T) {
    int lb[MAXG]; for (int k = 0; k < NCOMP; k++) lb[k] = 0;
    for (int m = 0; m < NM; m++) if (mcomp[m] >= 0) {
        int r = SUPP ? supp_lb(T, m) : rank_lb(T, m); if (r > lb[mcomp[m]]) lb[mcomp[m]] = r; }
    int s = 0; for (int k = 0; k < NCOMP; k++) s += lb[k];
    return s;
}

static void leaf(const Tab *T) {
    leaves++;
    if (!canon_ok(T)) return;
    ncanon++;
    int lb[MAXG]; for (int k = 0; k < NCOMP; k++) lb[k] = 0;
    for (int m = 0; m < NM; m++) if (mcomp[m] >= 0) {
        int r = SUPP ? supp_lb(T, m) : rank_lb(T, m); if (r > lb[mcomp[m]]) lb[mcomp[m]] = r; }
    int s = 0, z = 0; for (int k = 0; k < NCOMP; k++) { s += lb[k]; if (lb[k] == 0) z = 1; }
    if (BUD && s > MU - 1 + SLACK) return;
    if (K0 && z) return;
    if (NODE && !nodes_ok(T)) return;
    nbud++;
    fprintf(out, "L %lld ", cur_sub);
    int img[MAXN];
    for (int m = 0; m < NM; m++) {
        wimg(T, m, img);
        for (int p = 0; p < MU; p++) fprintf(out, "%d%s", img[p], p < MU - 1 ? "," : "");
        fputc(m < NM - 1 ? '|' : '\n', out);
    }
    nout++;
}

static void rec(Tab *T, int depth) {
    nodes++;
    if (BUD && budget_sum(T) > MU - 1 + SLACK) return;
    if (NODE && !nodes_ok(T)) return;
    if (CAN && !canon_ok(T)) return;
    int a = -1, g = -1;
    for (int p = 0; p < T->n && a < 0; p++)
        for (int c = 0; c < NC; c++) if (T->t[p][c] < 0) { a = p; g = c; break; }
    if (a < 0) {
        if (T->n != MU) return;
        if (depth < SPLIT && TASK != 0) return;
        leaf(T); return;
    }
    for (int b = 0; b <= T->n && b < MU; b++) {
        if (b < T->n && T->t[b][g ^ 1] >= 0) continue;
        Tab U = *T;
        if (b == U.n) { memset(U.t[b], -1, sizeof U.t[b]); U.n++; }
        if (!define(&U, a, g, b)) continue;
        if (depth + 1 == SPLIT) {
            long long idx = cnt_split++;
            if (idx % NT != TASK) continue;
            if (idx <= resume_upto) continue;
            cur_sub = idx;
            rec(&U, depth + 1);
            fprintf(out, "C %lld %lld\n", idx, nodes); fflush(out);
        } else rec(&U, depth + 1);
    }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: rhoenum pres MU NTASK TASK SPLIT [-b -c -k -r -o f]\n"); return 2; }
    const char *pf = argv[1]; MU = atoi(argv[2]); NT = atoi(argv[3]); TASK = atoi(argv[4]); SPLIT = atoi(argv[5]);
    const char *of = NULL; int RES = 0;
    for (int i = 6; i < argc; i++) {
        if (!strcmp(argv[i], "-b")) BUD = 1; else if (!strcmp(argv[i], "-c")) CAN = 1;
        else if (!strcmp(argv[i], "-k")) K0 = 1; else if (!strcmp(argv[i], "-n")) NODE = 1;
        else if (!strcmp(argv[i], "-s")) { BUD = 1; SUPP = 1; } else if (!strcmp(argv[i], "-r")) RES = 1;
        else if (!strcmp(argv[i], "-o") && i + 1 < argc) of = argv[++i];
    }
    if (MU > MAXN) { fprintf(stderr, "MU too large\n"); return 2; }
    FILE *fp = fopen(pf, "r"); if (!fp) { perror(pf); return 2; }
    char key[64]; int nr;
    if (fscanf(fp, "%63s %d", key, &NG) != 2 || strcmp(key, "ngens") || NG > MAXG) return 3;
    NC = 2 * NG;
    if (fscanf(fp, "%63s %d", key, &nr) != 2 || strcmp(key, "nrels")) return 3;
    static int w[MAXLEN], v[MAXLEN];
    for (int r = 0; r < nr; r++) {
        int L; if (fscanf(fp, "%63s %d", key, &L) != 2 || L > MAXLEN) return 3;
        for (int i = 0; i < L; i++) { int l; if (fscanf(fp, "%d", &l) != 1) return 3;
            w[i] = l > 0 ? 2 * (l - 1) : 2 * (-l - 1) + 1; }
        int s = 0, e = L; /* free + cyclic reduction */
        int m = 0; for (int i = 0; i < L; i++) { if (m > 0 && v[m - 1] == (w[i] ^ 1)) m--; else v[m++] = w[i]; }
        while (e - s > 1 && m > 1 && v[s] == (v[m - 1] ^ 1)) { s++; m--; }
        L = m - s; if (L <= 0) continue;
        for (int inv = 0; inv < 2; inv++) for (int k = 0; k < L; k++) {
            int *rw = malloc(sizeof(int) * L);
            for (int i = 0; i < L; i++)
                rw[i] = inv ? (v[s + ((k - i) % L + L) % L] ^ 1) : v[s + (k + i) % L];
            int c = rw[0]; if (nrot[c] >= MAXROT) return 4;
            rot[c][nrot[c]] = rw; rotlen[c][nrot[c]] = L; nrot[c]++;
        }
    }
    if (fscanf(fp, "%63s %d", key, &NM) != 2 || strcmp(key, "norig") || NM > 64) return 3;
    NCOMP = 0;
    for (int m = 0; m < NM; m++) {
        int L; if (fscanf(fp, "%63s %d %d", key, &mcomp[m], &L) != 3) return 3;
        if (mcomp[m] + 1 > NCOMP) NCOMP = mcomp[m] + 1;
        mword[m] = malloc(sizeof(int) * (L + 1)); mlen[m] = L;
        for (int i = 0; i < L; i++) { int l; if (fscanf(fp, "%d", &l) != 1) return 3;
            mword[m][i] = l > 0 ? 2 * (l - 1) : 2 * (-l - 1) + 1; }
    }
    NL = 0;
    if (fscanf(fp, "%63s %d", key, &NL) == 2 && !strcmp(key, "nloc")) {
        if (NL > 64) return 3;
        for (int l = 0; l < NL; l++) {
            if (fscanf(fp, "%63s %d", key, &ltype[l]) != 2) return 3;
            for (int k = 0; k < 2; k++) {
                int L; if (fscanf(fp, "%d", &L) != 1) return 3;
                lw[l][k] = malloc(sizeof(int) * (L + 1)); llen[l][k] = L;
                for (int i = 0; i < L; i++) { int q; if (fscanf(fp, "%d", &q) != 1) return 3;
                    lw[l][k][i] = q > 0 ? 2 * (q - 1) : 2 * (-q - 1) + 1; }
            }
        }
    } else NL = 0;
    fclose(fp);
    if (RES && of) {
        FILE *rf = fopen(of, "r");
        if (rf) { char line[1 << 16]; while (fgets(line, sizeof line, rf)) {
            long long i2, nn; if (line[0] == 'C' && sscanf(line + 1, "%lld %lld", &i2, &nn) == 2) resume_upto = i2;
            if (!strncmp(line, "DONE", 4)) { fclose(rf); fprintf(stderr, "already done\n"); return 0; } }
            fclose(rf); }
    }
    out = of ? fopen(of, RES ? "a" : "w") : stdout; if (!out) { perror(of); return 2; }
    if (getenv("RHO_SLACK")) SLACK = atoi(getenv("RHO_SLACK"));
    time_t t0 = time(NULL);
    Tab T; memset(&T, -1, sizeof T); T.n = 1;
    if (SPLIT <= 0) { SPLIT = 1 << 30; }
    rec(&T, 0);
    fprintf(out, "DONE mu=%d task=%d/%d split=%d nodes=%lld leaves=%lld canon=%lld pass=%lld out=%lld nsplit=%lld resumed_from=%lld secs=%ld\n",
            MU, TASK, NT, SPLIT, nodes, leaves, ncanon, nbud, nout, cnt_split, resume_upto, (long)(time(NULL) - t0));
    if (out != stdout) fclose(out);
    return 0;
}
