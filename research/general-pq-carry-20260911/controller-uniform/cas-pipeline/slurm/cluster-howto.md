# CAS pipeline on acluster / scluster (packet: cluster-cas-tools)

User-level (no sudo, no system packages) computer-algebra tools and a Slurm
submission pipeline for msolve mod-p runs, on both `acluster` and `scluster`
(SSH config: `ProxyJump faepmac1`, both reachable non-interactively). Never
touch hosts named `faepop*` or `faepcr*`. Do not run heavy computation on the
login nodes; only installs and short tests run there, everything else goes
through `sbatch`.

## The `cas` environment

A micromamba environment named `cas`, identical on both clusters:

```
micromamba create -y -n cas -c conda-forge \
    python=3.11 libflint gmp mpfr singular python-flint sympy numpy \
    autoconf automake libtool pkg-config make c-compiler cxx-compiler
```

`msolve` is **not** on conda-forge (searched: no match) and is built from
source into the same environment prefix, matching the toolchain the local
workstation build already uses (`flint`, `gmp`, `mpfr`, an OpenMP-capable
C compiler; the Arch package's declared deps are exactly `flint glibc gmp
libgcc libgomp`):

```
curl -sL https://github.com/algebraic-solving/msolve/archive/refs/tags/v0.10.1.tar.gz \
    -o ~/src/msolve-0.10.1.tar.gz
cd ~/src && tar xzf msolve-0.10.1.tar.gz && cd msolve-0.10.1
micromamba activate cas
./autogen.sh
CFLAGS="-O2 -I$CONDA_PREFIX/include" \
LDFLAGS="-L$CONDA_PREFIX/lib -Wl,-rpath,$CONDA_PREFIX/lib" \
  ./configure --prefix=$CONDA_PREFIX
make -j$(nproc)
make install
```

This installs `msolve` into `$CONDA_PREFIX/bin`, on `PATH` whenever the `cas`
env is active.

`macaulay2` is **not** on conda-forge either (searched: no match; also not
findable under any `M2`/`macaulay2` spelling) and was not built from source
(no conda-forge recipe or maintained from-source build was in scope for the
60-minute packet budget) — reported here as required by the packet rather
than silently dropped. If macaulay2 becomes a hard requirement later, build
it from source the same way as msolve, or check for a newer conda-forge
feedstock.

### Verify (run once per cluster, in the `cas` env)

```
micromamba activate cas
msolve -h                 # -> "msolve ... version 0.10.1"
Singular -q -c 'quit;'    # -> no output, exit 0
python -c 'import flint, sympy, numpy'
```

### Versions installed (both clusters — identical)

| Tool         | Version | Source                                    |
|--------------|---------|--------------------------------------------|
| python       | 3.11.16 | conda-forge                                |
| msolve       | 0.10.1  | built from source (github v0.10.1 tag)     |
| Singular     | 4.4.1   | conda-forge                                |
| macaulay2    | —       | not on conda-forge; not built (see above)  |
| python-flint | 0.8.0   | conda-forge                                |
| sympy        | 1.14.0  | conda-forge                                |
| numpy        | 2.4.6   | conda-forge                                |
| libflint     | 3.x     | conda-forge (dependency of msolve build)   |

acluster: micromamba root `/home/ert/.local/share/mamba` (env: `.../envs/cas`).
scluster: same. `~/.local/bin/micromamba` pre-existed on scluster (unlike
what the packet assumed) and was reused rather than reinstalled.

**Caveat found and worked around:** on `scluster`, `~/.bashrc` returns early
for non-interactive shells (`case $- in *i*) ;; *) return;; esac` guard)
before it reaches the line that puts `~/.local/bin` on `PATH`, so a plain
`ssh scluster 'source ~/.bashrc; micromamba ...'` silently fails to find
`micromamba` (exit 127). `submit_msolve.sh`'s sbatch template does not rely
on `~/.bashrc` for this reason — it prepends `~/.local/bin` to `PATH` and
calls `~/.local/bin/micromamba` by full path.

## How to submit a job

```
./submit_msolve.sh CLUSTER INPUT.ms THREADS [TIME=12:00:00] [MEM=200G] [EXTRA_MSOLVE_FLAGS]
```

- `CLUSTER`: `acluster` or `scluster`.
- `INPUT.ms`: local path to an msolve input file; it is scp'd to
  `~/jc2-scratch/inputs/<basename>` on the cluster.
- `THREADS`: passed to msolve `-t` and requested as `--cpus-per-task`.
- `TIME` / `MEM`: sbatch `--time` / `--mem`. **Every job needs both.** If
  omitted, `submit_msolve.sh` defaults to `12:00:00` and `200G`.
- `EXTRA_MSOLVE_FLAGS`: appended verbatim to the msolve command line, e.g.
  `"-g 2"` to also print the reduced Groebner basis. Quote as one argument.

The job is named `jc2-<input stem>` (job-name-prefix convention: every job
submitted through this pipeline is `jc2-*`). It runs in the `cas` env,
writes its msolve result to `~/jc2-scratch/jobs/<jobid>.out` and its Slurm
stdout/stderr (including `/usr/bin/time -v` resource stats) to
`~/jc2-scratch/jobs/<jobid>.slurm.log`. The script prints `JOBID=<id>` on its
last line.

Example (the test run, see below):

```
./submit_msolve.sh acluster /home/ert/data/jc2-scratch/m3/collapsed_m3n4_fp.ms 4 00:10:00 8G
```

Check progress at any time with `sacct -j <jobid> --format=JobID,State,Elapsed,MaxRSS,ExitCode -P`
(run over ssh, or via `fetch.sh` below, which prints it automatically).

## How to fetch results

```
./fetch.sh CLUSTER JOBID
```

Prints `sacct` state/elapsed/MaxRSS/exit-code, then copies
`~/jc2-scratch/jobs/<jobid>.out` and `~/jc2-scratch/jobs/<jobid>.slurm.log`
from the cluster into `~/data/jc2-scratch/cluster/<jobid>/` on this machine.
A warning (not a hard failure) is printed if the job hasn't produced a file
yet (e.g. still running).

## How to interpret a result

```
./check_msolve_result.py ~/data/jc2-scratch/cluster/<jobid>/<jobid>.out
```

Reads the leading `[dim, ...]` flag of msolve's output file per `msolve -h`:
`-1` -> `EMPTY` (variety empty), `0` -> `FINITE` (zero-dimensional, finitely
many solutions), `1` -> `INFINITE` (positive-dimensional). An empty or
unparseable file is reported as `ERROR` (exit status 1); a missing file or
bad usage is exit status 2.

## Limits

- Every job must specify `--time` and `--mem` explicitly; `submit_msolve.sh`
  falls back to the default **12 h / 200 GB** if you don't pass them.
- Job names always carry the **`jc2-`** prefix.
- Only installs and short interactive tests run on the login node; all
  msolve computation goes through `sbatch`.

## Test run (step 2 of the packet)

Ran on **both** clusters with `collapsed_m3n4_fp.ms` (the smallest collapsed
(3,4) system), 4 threads, 10 min / 8 GB:

| Cluster  | Job ID   | State     | Elapsed | Result  |
|----------|----------|-----------|---------|---------|
| acluster | 21750497 | COMPLETED | 00:00:09| `[-1]:` (EMPTY) |
| scluster | 2711795  | COMPLETED | 00:00:05| `[-1]:` (EMPTY) |

Both match the expected local result (`collapsed_m3n4_fp.out` on the
workstation also reads `[-1]:`), confirming the pipeline end to end on both
clusters. (Two earlier attempts, job IDs 21750496 on acluster and 2711793/
2711794 on scluster, failed during pipeline debugging — see "Bugs found and
fixed" below — and are superseded by the runs in this table.)

## Bugs found and fixed while building this pipeline

- `#SBATCH -o $HOME/...` is a literal Slurm directive, not shell-expanded;
  Slurm took it as a directory literally named `$HOME` and the job failed
  with `JobLaunchFailure` before running (acluster job 21750496). Fixed by
  using a path relative to the submission `WorkDir` (`jc2-scratch/jobs/%j.slurm.log`),
  which is `$HOME` for jobs submitted here.
- `scp host:$HOME/path` does not expand `$HOME` either (scp/sftp is not run
  through a shell); every `scp` destination/source in `submit_msolve.sh` and
  `fetch.sh` uses a path relative to the remote home directory instead.
- `~/.bashrc` returns early for non-interactive shells on scluster (see
  above); the sbatch template no longer sources it for `PATH`/micromamba.

## Runs in flight

Submitted on **acluster** (not waited on; check with `sacct` / `fetch.sh`):

- **(a)** full (3,4) system, `full_m3n4_fp.ms` (168 polynomials, 62
  variables, char 32003), `msolve -t 60 -g 2`, 24 h / 800 GB.
  **Job ID: 21750498.** This workstation run of the same system ran out of
  memory twice before (see `t9-full/run.log`); this cluster run is a
  computational confirmation only — no status changes follow from it either
  way.
- **(b)** collapsed (3,7) system, `collapsed_m3n7_fp.ms`, `msolve -t 32`,
  12 h / 300 GB. **Job ID: 21750499.**

Fetch when done:

```
./fetch.sh acluster 21750498
./fetch.sh acluster 21750499
./check_msolve_result.py ~/data/jc2-scratch/cluster/21750498/21750498.out
./check_msolve_result.py ~/data/jc2-scratch/cluster/21750499/21750499.out
```
