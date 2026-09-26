/*
 * Witness extractor for the frozen item-2 Hurwitz census.
 *
 * The included census engine enumerates labelled coset-table classes and
 * canonically quotients simultaneous conjugacy.  This wrapper leaves that
 * enumeration untouched and, after it builds the same orbit union, prints
 * one representative class for each nonzero adjacent T(2,n) pair code in a
 * requested orbit.  It is deliberately a consumer-side executable: no
 * authoritative census source is modified.
 *
 * usage: witness MU R TYPE ROOTS OUT [all]
 */
#define main census_main
#include "../hpc-monodromy/item2/hurwitz.c"
#undef main

static void print_perm(FILE *f, const u8 *p) {
    for (int i = 0; i < MU; i++) fprintf(f, "%d%s", (int)p[i], i + 1 == MU ? "" : ",");
}

int main(int argc, char **argv) {
    if (argc < 6 || argc > 7) {
        fprintf(stderr, "usage: witness MU R TYPE ROOTS OUT [all]\n");
        return 2;
    }
    char *args[6] = { (char *)"hurwitz", argv[1], argv[2], argv[3], argv[5], NULL };
    if (census_main(5, args) != 0) return 3;
    long long targets[64]; int ntarget = 0;
    char roots[512]; strncpy(roots, argv[4], sizeof(roots) - 1); roots[sizeof(roots) - 1] = 0;
    for (char *s = strtok(roots, ","); s && ntarget < 64; s = strtok(NULL, ","))
        targets[ntarget++] = atoll(s);
    FILE *out = fopen(argv[5], "w");
    if (!out) return 4;
    u8 g[MAXR][MAXN];
    int emit_all = argc == 7 && strcmp(argv[6], "all") == 0;
    long long seen_root[4096]; int seen_code[4096]; int nseen = 0;
    for (long long i = 0; i < nkeys; i++) {
        int wanted = 0;
        for (int q = 0; q < ntarget; q++) if (par[i] == targets[q]) wanted = 1;
        if (!wanted) continue;
        load(i, g);
        for (int j = 0; j < R - 1; j++) {
            long code = pairinfo(g[j], g[j + 1]);
            if (code <= 0 || code % 1000 == 0) continue;
            int duplicate = 0;
            for (int q = 0; q < nseen && q < 4096; q++)
                if (seen_root[q] == par[i] && seen_code[q] == code) duplicate = 1;
            if (!emit_all && (duplicate || nseen >= 4096)) continue;
            if (nseen < 4096) {
                seen_root[nseen] = par[i];
                seen_code[nseen] = (int)code;
            }
            nseen++;
            fprintf(out, "W root=%lld class=%lld slot=%d U=%ld o=%ld n=%ld A=",
                    par[i], i, j, code / 1000000, (code / 1000) % 1000, code % 1000);
            print_perm(out, g[j]); fputs(" B=", out); print_perm(out, g[j + 1]); fputc('\n', out);
        }
    }
    fclose(out);
    return 0;
}
