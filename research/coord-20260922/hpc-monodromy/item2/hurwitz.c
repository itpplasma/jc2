/* hurwitz: exhaustive census of transitive r-tuples (g_1..g_r) in S_MU, every g_i of one
   cycle type sigma, up to simultaneous conjugation (R7(v) sole-active fibre meridians; no
   product relation), their Hurwitz (braid) orbits, and per-orbit data for the filters of
   bm3-r7v-sole-active-r3-mu8-4cycle (template hurwitz_b.py):
     product P = g_1 g_2 ... g_r cycle type (apply g_1 first), c_inf = #cycles(P);
     adjacent pairs (g_j, g_j+1) over the whole orbit: 'D' disjoint supports (collision),
       else U = |supp g_j u supp g_j+1|, o = ord(g_j g_j+1) and the odd n = 2k+1 >= 3,
       taken mod 2o, with (xy)^k x = y (xy)^k (T(2,n) cusp relation R_n);
     rot = s_1 s_2 ... s_{r-1}: exact period of rot on the tuple, per class (class function).
   Classes: Sims-style standardized coset tables of the free group F_r with cycle-type
   pruning, kept iff lexicographically minimal over base points (one per conjugacy class).
   Braid moves (both directions): (.., a, b, ..) -> (.., b, b^-1 a b, ..), (.., a b a^-1, a, ..).
   usage: hurwitz MU R TYPE OUT      TYPE = nontrivial cycle lengths, e.g. 4 or 3,2
   OUT gets one line per braid orbit (see header line) and a final "DONE" line. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define MAXN 20
#define MAXR 5
#define MAXC (2 * MAXR)
typedef unsigned char u8;
typedef struct { signed char t[MAXN][MAXC]; int n; } Tab;
static int MU, R, NC, KEY, S_SUPP, NCYC; static int tlen[MAXN], ntl;
static u8 *keys; static long long nkeys, capkeys; static long long nodes;

static int type_ok(const Tab *T, int g, int complete) {
    /* partial check of the permutation in column 2g against the cycle type */
    int cnt[MAXN + 1] = {0}, need[MAXN + 1] = {0}, fixed = 0, moved = 0, maxl = 0;
    char vis[MAXN] = {0};
    for (int i = 0; i < ntl; i++) { need[tlen[i]]++; if (tlen[i] > maxl) maxl = tlen[i]; }
    for (int p = 0; p < T->n; p++) {
        if (vis[p]) continue;
        int x = T->t[p][2 * g];
        if (x < 0) continue;
        if (x == p) { vis[p] = 1; fixed++; continue; }
        /* walk forward from p */
        int L = 1, cur = x, closed = 0; vis[p] = 1;
        while (1) { if (cur == p) { closed = 1; break; } vis[cur] = 1; int y = T->t[cur][2 * g];
            if (y < 0) break; L++; cur = y; if (L > MU) return 0; }
        if (closed) { if (L > MAXN || ++cnt[L] > need[L]) return 0; moved += L; }
        else { /* open path through p: find its true start to count its length */
            int st = p, back = T->t[p][2 * g + 1], n2 = 0;
            while (back >= 0 && back != p && n2 <= MU) { st = back; back = T->t[st][2 * g + 1]; n2++; }
            int len = 1; cur = st;
            while (T->t[cur][2 * g] >= 0) { vis[cur] = 1; cur = T->t[cur][2 * g]; len++; if (len > MU) return 0; }
            vis[cur] = 1;
            if (len > maxl) return 0;
            moved += len;
        }
    }
    if (fixed > MU - S_SUPP) return 0;
    if (moved > S_SUPP) return 0;
    if (complete) { for (int l = 2; l <= MU; l++) if (cnt[l] != need[l]) return 0; if (fixed != MU - S_SUPP) return 0; }
    return 1;
}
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
static void store(const Tab *T) {
    if (nkeys == capkeys) { capkeys = capkeys ? 2 * capkeys : 1 << 16; keys = realloc(keys, capkeys * KEY);
        if (!keys) { fprintf(stderr, "out of memory\n"); exit(3); } }
    u8 *k = keys + nkeys * KEY;
    for (int g = 0; g < R; g++) for (int p = 0; p < MU; p++) k[g * MU + p] = (u8)T->t[p][2 * g];
    nkeys++;
}
static void rec(Tab *T) {
    nodes++;
    for (int g = 0; g < R; g++) if (!type_ok(T, g, 0)) return;
    if (!canon_ok(T)) return;
    int a = -1, gc = -1;
    for (int p = 0; p < T->n && a < 0; p++) for (int c = 0; c < NC; c++) if (T->t[p][c] < 0) { a = p; gc = c; break; }
    if (a < 0) {
        if (T->n != MU) return;
        for (int g = 0; g < R; g++) if (!type_ok(T, g, 1)) return;
        store(T); return;
    }
    for (int b = 0; b <= T->n && b < MU; b++) {
        if (b < T->n && T->t[b][gc ^ 1] >= 0) continue;
        Tab U = *T;
        if (b == U.n) { memset(U.t[b], -1, sizeof U.t[b]); U.n++; }
        U.t[a][gc] = (signed char)b; U.t[b][gc ^ 1] = (signed char)a;
        rec(&U);
    }
}
/* permutations as u8 arrays; comp(p,q) = apply p first */
static void comp(const u8 *p, const u8 *q, u8 *r) { for (int i = 0; i < MU; i++) r[i] = q[p[i]]; }
static void inv(const u8 *p, u8 *r) { for (int i = 0; i < MU; i++) r[p[i]] = (u8)i; }
static void pconj(const u8 *x, const u8 *h, u8 *r) { u8 hi[MAXN], t[MAXN]; inv(h, hi); comp(hi, x, t); comp(t, h, r); }
static void canon_key(u8 g[][MAXN], u8 *out) {
    /* min over base points of the standardized (BFS, row-major over all 2R columns) table,
       the same order as the DFS canonicity test; the key keeps the generator columns */
    u8 gi[MAXR][MAXN]; for (int j = 0; j < R; j++) inv(g[j], gi[j]);
    u8 best[MAXN * MAXC], cur[MAXN * MAXC]; int have = 0, W = MU * NC;
    for (int b = 0; b < MU; b++) {
        int lab[MAXN], ord[MAXN], k = 1; for (int i = 0; i < MU; i++) lab[i] = -1;
        lab[b] = 0; ord[0] = b;
        for (int q = 0; q < k; q++) for (int c = 0; c < NC; c++) {
            int x = (c & 1) ? gi[c >> 1][ord[q]] : g[c >> 1][ord[q]];
            if (lab[x] < 0) { lab[x] = k; ord[k++] = x; }
            cur[q * NC + c] = (u8)lab[x]; }
        if (!have || memcmp(cur, best, W) < 0) { memcpy(best, cur, W); have = 1; }
    }
    for (int j = 0; j < R; j++) for (int q = 0; q < MU; q++) out[j * MU + q] = best[q * NC + 2 * j];
}
static int kcmp(const void *a, const void *b) { return memcmp(a, b, KEY); }
static long long find_key(const u8 *k) {
    long long lo = 0, hi = nkeys - 1;
    while (lo <= hi) { long long m = (lo + hi) / 2; int c = memcmp(keys + m * KEY, k, KEY);
        if (!c) return m; if (c < 0) lo = m + 1; else hi = m - 1; }
    return -1;
}
static long long *par;
static long long fnd(long long x) { while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; } return x; }
static void load(long long i, u8 g[][MAXN]) { for (int j = 0; j < R; j++) memcpy(g[j], keys + i * KEY + j * MU, MU); }
static int ncycles(const u8 *p) { char v[MAXN] = {0}; int c = 0;
    for (int i = 0; i < MU; i++) if (!v[i]) { c++; int j = i; while (!v[j]) { v[j] = 1; j = p[j]; } } return c; }
static void ctype(const u8 *p, char *s) { char v[MAXN] = {0}; int L[MAXN], n = 0;
    for (int i = 0; i < MU; i++) if (!v[i]) { int l = 0, j = i; while (!v[j]) { v[j] = 1; j = p[j]; l++; } L[n++] = l; }
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (L[j] > L[i]) { int t = L[i]; L[i] = L[j]; L[j] = t; }
    s[0] = 0; for (int i = 0; i < n; i++) sprintf(s + strlen(s), "%s%d", i ? "." : "", L[i]); }
static int porder(const u8 *p) { char v[MAXN] = {0}; long o = 1;
    for (int i = 0; i < MU; i++) if (!v[i]) { int l = 0, j = i; while (!v[j]) { v[j] = 1; j = p[j]; l++; }
        long a = o, b = l; while (b) { long t = a % b; a = b; b = t; } o = o / a * l; } return (int)o; }
/* pair code: 0 = disjoint; else U*1000000 + o*1000 + (smallest odd n>=3 with R_n, 0 if none) */
static long pairinfo(const u8 *x, const u8 *y) {
    int U = 0, inter = 0;
    for (int i = 0; i < MU; i++) { int mx = x[i] != i, my = y[i] != i; if (mx || my) U++; if (mx && my) inter = 1; }
    if (!inter) return 0;
    u8 xy[MAXN], L[MAXN], Rr[MAXN], t[MAXN]; comp(x, y, xy); int o = porder(xy);
    u8 pw[MAXN]; for (int i = 0; i < MU; i++) pw[i] = (u8)i;  /* (xy)^k */
    int nmin = 0;
    for (int k = 1; k <= 2 * o && !nmin; k++) {
        comp(pw, xy, t); memcpy(pw, t, MU);
        comp(pw, x, L); comp(y, pw, Rr);
        if (!memcmp(L, Rr, MU)) nmin = 2 * k + 1;
    }
    return (long)U * 1000000 + o * 1000 + nmin;
}
static void braid(u8 g[][MAXN], int j, int dir) {  /* dir 0: (a,b)->(b, b^-1 a b); 1: (a,b)->(a b a^-1, a) */
    u8 a[MAXN], b[MAXN], t[MAXN], ai[MAXN]; memcpy(a, g[j], MU); memcpy(b, g[j + 1], MU);
    if (dir == 0) { pconj(a, b, t); memcpy(g[j], b, MU); memcpy(g[j + 1], t, MU); }
    else { inv(a, ai); pconj(b, ai, t); memcpy(g[j], t, MU); memcpy(g[j + 1], a, MU); }
}
static long period(u8 g0[][MAXN]) {
    u8 g[MAXR][MAXN]; memcpy(g, g0, sizeof(u8) * MAXR * MAXN);
    for (long it = 1; it <= 2000000; it++) {
        for (int j = 0; j < R - 1; j++) braid(g, j, 0);
        int same = 1; for (int j = 0; j < R && same; j++) if (memcmp(g[j], g0[j], MU)) same = 0;
        if (same) return it;
    }
    return -1;
}
int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: hurwitz MU R TYPE OUT\n"); return 2; }
    MU = atoi(argv[1]); R = atoi(argv[2]); NC = 2 * R; KEY = R * MU;
    char tb[256]; strncpy(tb, argv[3], 255); tb[255] = 0;
    for (char *s = strtok(tb, ","); s; s = strtok(NULL, ",")) tlen[ntl++] = atoi(s);
    for (int i = 0; i < ntl; i++) S_SUPP += tlen[i];
    NCYC = MU - S_SUPP + ntl;
    if (MU > MAXN || R > MAXR || R < 2) return 2;
    time_t t0 = time(NULL);
    Tab T; memset(&T, -1, sizeof T); T.n = 1; rec(&T);
    qsort(keys, nkeys, KEY, kcmp);
    par = malloc(sizeof(long long) * (nkeys ? nkeys : 1));
    for (long long i = 0; i < nkeys; i++) par[i] = i;
    u8 g[MAXR][MAXN], h[MAXR][MAXN], k2[MAXR * MAXN]; long long miss = 0;
    for (long long i = 0; i < nkeys; i++) {
        load(i, g);
        for (int j = 0; j < R - 1; j++) for (int d = 0; d < 2; d++) {
            memcpy(h, g, sizeof h); braid(h, j, d); canon_key(h, k2);
            long long m = find_key(k2); if (m < 0) { miss++; continue; }
            long long a = fnd(i), b = fnd(m); if (a != b) par[a] = b;
        }
    }
    /* per-orbit aggregation (orbits are few; collect by root) */
    FILE *out = fopen(argv[4], "w"); if (!out) return 2;
    fprintf(out, "# MU=%d R=%d TYPE=%s classes=%lld; per orbit: root size Ptype cinf pairs[U.o.nmin|D] periods_mod3ok minperiod rep\n", MU, R, argv[3], nkeys);
    long long norb = 0;
    long long *ordr = malloc(sizeof(long long) * (nkeys ? nkeys : 1));
    for (long long i = 0; i < nkeys; i++) { ordr[i] = i; par[i] = fnd(i); }
    /* counting sort by root */
    long long *cntr = calloc(nkeys + 1, sizeof(long long));
    for (long long i = 0; i < nkeys; i++) cntr[par[i] + 1]++;
    for (long long i = 0; i < nkeys; i++) cntr[i + 1] += cntr[i];
    for (long long i = 0; i < nkeys; i++) ordr[cntr[par[i]]++] = i;
    for (long long s0 = 0; s0 < nkeys; ) {
        long long r0 = par[ordr[s0]], e0 = s0; while (e0 < nkeys && par[ordr[e0]] == r0) e0++;
        long long sz = e0 - s0; long pc[4096]; int npc = 0; int ok3 = 0; long minper = -1;
        char pt[256]; int cinf = 0;
        for (long long z0 = s0; z0 < e0; z0++) {
            long long q = ordr[z0]; load(q, g);
            if (z0 == s0) { u8 P[MAXN], t2[MAXN]; memcpy(P, g[0], MU);
                for (int j = 1; j < R; j++) { comp(P, g[j], t2); memcpy(P, t2, MU); } ctype(P, pt); cinf = ncycles(P); }
            for (int j = 0; j < R - 1; j++) { long c = pairinfo(g[j], g[j + 1]); int f = 0;
                for (int z = 0; z < npc; z++) if (pc[z] == c) { f = 1; break; } if (!f && npc < 4096) pc[npc++] = c; }
            long per = period(g); if (per > 0 && per % 3) ok3 = 1; if (per > 0 && (minper < 0 || per < minper)) minper = per;
        }
        norb++;
        fprintf(out, "O %lld %lld %s %d ", r0, sz, pt, cinf);
        for (int z = 0; z < npc; z++) { if (pc[z] == 0) fprintf(out, "D"); else fprintf(out, "%ld.%ld.%ld", pc[z] / 1000000, (pc[z] / 1000) % 1000, pc[z] % 1000);
            fputc(z < npc - 1 ? ',' : ' ', out); }
        fprintf(out, "%d %ld ", ok3, minper);
        load(ordr[s0], g);
        for (int j = 0; j < R; j++) { for (int p = 0; p < MU; p++) fprintf(out, "%d%s", g[j][p], p < MU - 1 ? "," : ""); fputc(j < R - 1 ? '|' : '\n', out); }
        s0 = e0;
    }
    fprintf(out, "DONE classes=%lld orbits=%lld nodes=%lld missing_moves=%lld secs=%ld\n", nkeys, norb, nodes, miss, (long)(time(NULL) - t0));
    fclose(out);
    return miss ? 1 : 0;
}
