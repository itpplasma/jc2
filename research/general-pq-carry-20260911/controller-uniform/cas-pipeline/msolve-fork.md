# msolve fork: 64-bit input term index (`msolve-int64`)

Mechanical note, 15 September 2026 (T9 helper, lane t9ms). No new
mathematics, no status change. Sibling of `cas-pipeline-howto.md`, whose
digest is frozen; the sentence on the input limit that belongs in its
section 2 lives here instead.

msolve 0.10.1 (the release used by the whole pipeline, `cluster-howto.md`)
reads an input file into one dense `int32_t` exponent array of
`nterms x nvars` entries but indexes it with `int32_t`
(`data_gens_ff_t` in `src/msolve/msolve-data.h`, the term offset
`pos * gens->nvars` in `src/msolve/iofiles.c`, and the `uint32` product
`nv * idx` of `set_exponent_vector` in `src/neogb/io.c`). Every input with
terms x nvars > 2^31 therefore dies with a segmentation fault at parse
time (measured boundary and the (R4.10) corner exports it stops:
`../../t9-h10-exceptional-systems-20260915.md` section 5.1).

The fix is the branch `int64-exponent-index` of the fork
<https://github.com/itpplasma/msolve> (commit `726aa95`, off the tag
`v0.10.1`), stored here as `msolve-int64-exponent-index.patch` (unified
diff against `v0.10.1`; 4 files, +53/-37: `src/msolve/msolve-data.h`,
`src/msolve/iofiles.c`, `src/msolve/msolve.c`, `src/neogb/io.c`). It
makes every index into the exponent array `int64_t`/`size_t`
consistently (the `nterms` field, the parser offsets, the loop counters
of the variable-order and coefficient-reduction helpers, the neogb import
offsets) and checks the large allocations for NULL; the per-entry storage
(`int32_t`), the neogb API (`const int32_t *exps`) and everything else are
untouched, so the memory need is unchanged: 4 bytes per entry, i.e.
4 x terms x nvars bytes for the exponent array alone (50 GB at
`25_corner`, 220 GB at `27_corner`, 650 GB at `37_corner`, 21 GB at
`27_edge`, 60 GB at `37_edge`), before the hash table.

Tests (local, `make -j` of the branch against the system flint/gmp):
(a) a synthetic input of 2200 variables and 1010293 terms
(1.035 x 2^31 entries; two quadrics with coprime leading monomials, so F4
has no pair to reduce; generator `make_synth_boundary.py`, sha256
`105b69c5...5ff803` mod 32003, `7aaf63be...c09fea` char 0, kept with the
logs under `~/data/jc2-scratch/cluster/msolve-int64/`): stock 0.10.1
segfaults after 68 s (8.4 GB RSS); the patched build finishes in 83 s
(16.6 GB RSS) with `[1, 2200, -1, []]:` in both characteristics, and its
reduced Groebner basis (`-g 2`, mod 32003) reproduces the input
generators term for term (`check_synth_gb.py`, which rejects a basis with
one exponent changed). (b) `collapsed_m3n4_fp.ms` gives `[-1]:` and the
msolve sample systems `cyclic5-31`, `cyclic5-qq`, `eco6-qq`, `eco10-31`,
`elim-qq` give byte-identical output files with stock and patched binary.
(c) `h10c_25_corner_p32003.ms` (12.5e9 entries) parses with the patched
build; see the note's section "Runs with msolve-int64" for the local
10-minute run and the cluster jobs.

Cluster install (done 15 Sep 2026 on both clusters, `cluster_build.sh`
kept with the test artifacts under `~/data/jc2-scratch/cluster/msolve-int64/`):
the source is `git archive` of the fork branch (`msolve-int64-src.tar.gz`,
sha256 `12b1293b...c27011`), scp'd to `~/src/` (the clusters have no github
access) and built in the `cas` env as `cluster-howto.md` builds the stock
binary, with full native optimization and static linking of msolve's own
`libneogb`/`libmsolve` so that the stock `msolve` and the shared libraries
it loads from `$CONDA_PREFIX/lib` stay untouched:

```
micromamba activate cas
cd ~/src && tar xzf msolve-int64-src.tar.gz && cd msolve-int64 && ./autogen.sh
CFLAGS="-O3 -march=native -mtune=native -I$CONDA_PREFIX/include" \
LDFLAGS="-L$CONDA_PREFIX/lib -Wl,-rpath,$CONDA_PREFIX/lib" \
  ./configure --prefix=$HOME/src/msolve-int64/inst --disable-shared --enable-static
make -j16 && make install
cp inst/bin/msolve $CONDA_PREFIX/bin/msolve-int64
```

`-march=native` on the login node is valid for the compute nodes: acluster
login EPYC 7282 / compute EPYC 7452 (both Zen 2, identical vector ISA
flags), scluster login EPYC 9355P / compute EPYC 9455 (both Zen 5,
identical flags; checked with a 2-minute `lscpu` job, acluster 21750763,
scluster 2755801). gcc 15.3.0 (conda-forge) on both. Installed binaries:
acluster `$CONDA_PREFIX/bin/msolve-int64` sha256 `db10de3b...42f53b`,
scluster `a3ceb99e...c23dc7` (linked against the env's `libflint.so.21`,
`libgmp.so.10`). Login-node verification with the synthetic boundary
input, `msolve-int64 -t 4 -g 2`: acluster 126 s, 15.7 GB RSS, exit 0,
`check_synth_gb.py` PASS; scluster 58 s, exit 0, PASS (its login node has
no `/usr/bin/time`; the compute nodes do).

`slurm/submit_msolve.sh` runs whatever the environment variable
`MSOLVE_BIN` names (default `msolve`, unchanged); `MSOLVE_BIN=msolve-int64`
selects the patched binary, and the job log records the binary and its
`-h` banner line.
