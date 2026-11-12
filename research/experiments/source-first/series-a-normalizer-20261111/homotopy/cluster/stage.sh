#!/usr/bin/env bash
# Stage the sources for a cluster run: the fortnum files that fortnum_homotopy
# needs, at the commit pinned in ../fpm.toml, plus this package's sources.
# usage: stage.sh FORTNUM_CHECKOUT OUTDIR
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
fortnum=$1
out=$2
rev=$(sed -n 's/.*fortnum.*rev = "\([0-9a-f]*\)".*/\1/p' "$here/../fpm.toml")
[ -n "$rev" ] || { echo "no fortnum rev in fpm.toml" >&2; exit 1; }
mkdir -p "$out/fortnum" "$out/src" "$out/app" "$out/analysis"
files="src/fortnum_kinds.f90 src/fortnum_ad_backend.f90
src/generated/fortad/fortnum_det2_jvp_fortad.f90 src/generated/fortad/fortnum_det2_vjp_fortad.f90
src/generated/fortad/fortnum_det3_jvp_fortad.f90 src/generated/fortad/fortnum_det3_vjp_fortad.f90
src/generated/fortad/fortnum_inv2_jvp_fortad.f90
src/generated/fortnum_det2_jvp_kernel.f90 src/generated/fortnum_det2_vjp_kernel.f90
src/generated/fortnum_det3_jvp_kernel.f90 src/generated/fortnum_det3_vjp_kernel.f90
src/generated/fortnum_inv2_jvp_kernel.f90 src/generated/fortnum_inv2_vjp_kernel.f90
src/generated/fortnum_inv3_jvp_kernel.f90 src/generated/fortnum_inv3_vjp_kernel.f90
src/linalg/fortnum_linalg.f90 src/fortnum_status.f90 src/roots/fortnum_multiroot.f90
src/rng/fortnum_rng.f90 src/roots/fortnum_homotopy.f90"
i=0
for f in $files; do
    i=$((i + 1))
    git -C "$fortnum" show "$rev:$f" > "$out/fortnum/$(printf '%02d' $i)_$(basename "$f")"
done
cp "$here/../src/generated/series_a_terms.f90" "$out/src/"
cp "$here/../app/series_a_solve.f90" "$out/app/"
cp "$here/../analysis/summarize.py" "$out/analysis/"
cp "$here/run.sbatch" "$out/"
guard="$here/../../../../../coord-20260922/hpc-algebra"
mkdir -p "$out/lib"
cp "$guard/resource_limits.sh" "$out/"
cp "$guard/lib/memory_guard.py" "$out/lib/"
echo "$rev" > "$out/FORTNUM_REV"
