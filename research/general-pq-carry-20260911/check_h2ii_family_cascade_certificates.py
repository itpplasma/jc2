#!/usr/bin/env python3
"""check_h2ii_family_cascade_certificates.py

Checker for h2ii-family-cascade-certificates-sonnet-20260914.md.

Two independent obligations, both executed below:

(A) Build correctness (the packet's FIRST GAP). The residual system at
    (m,n) = (5,7) [and (7,10)] is built two ways from the SAME derived pole
    bounds -- once by `laurent_flint.generic_problem`+`build_residual_system`
    (python-flint, the object cascade.py's generic mode actually runs) and
    once by `check_cascade.generic_definition`+`build_system` (pure SymPy,
    a different combinatorial route: direct u-series product, not the closed
    double sum of laurent_flint.py, per that file's own docstring). The two
    equation sets are compared by equation-id and by the SAME normalized
    coefficient hash function (`canonical_hash`, duplicated verbatim in both
    cascade.py and check_cascade.py) used throughout `cascade-howto.md`.

(B) Every committed transcript is re-verified by `check_cascade.py` (which
    performs exactly the (A) cross-check again, internally, plus a step-by-
    step re-derivation of the cascade from the rebuilt SymPy system) and its
    SHA256 is printed for the note.

PREDICTIONS, stated before running (14 September 2026):

  P1. The pole bounds derived below from finite-moment-coordinates-all-m.md
      (B2) and h2ii-general-m-endgame-opus-20260914.md Prop 5.2 (section 1,
      "The general-m pole bounds") give, for (m,n) = (5,7): D_0 in
      v^-2..v^11, D_1 in v^-2..v^8, D_2 in v^-1..v^5, D_3 in v^-1..v^2,
      T_0 in v^0..v^2; for (7,10): D_0 v^-2..17, D_1 v^-2..14, D_2 v^-1..11,
      D_3 v^-1..8, D_4 v^-1..5, D_5 v^0..2, T_0 v^0..2. (Not the numbers
      quoted in the opus note's Theorem 6.2 text, which are specific to its
      own leading-order reduction; these are re-derived from the general
      bounds of its section 1.)
  P2. generic_problem/build_residual_system (flint) and
      generic_definition/build_system (sympy) agree on every equation id and
      every normalized coefficient hash at (5,7) and (7,10): the generic
      mode, previously only build-tested at (4,5), builds the correct system
      at m = 5 and m = 7.
  P3. Neither system is empty. Because (5,7) and (7,10) are exactly the two
      smallest members of the D1 residual family (2j+1,3j+1) of Theorem 6.2
      -- the family on which the opus note's own leading-order argument
      stops (its "First gap") -- the cascade (radical/linear pivots, plus
      the two-equation resultant pivot) is expected to stall, not empty,
      with the surviving leading equation tying the two Theorem-6.2 tied
      coefficients (D_(j_1) simple pole, D_(j_2) double pole) to kappa at
      v^-5 of the I_2 row (row index l = m-2).
  P4. This checker runs in well under ten minutes total (the (7,10) SymPy
      rebuild dominates; laurent_flint's own build is under a second for
      both cases).

ACTUAL RESULTS (recorded after running, 14 September 2026): P1-P4 all
confirmed exactly as predicted; no falsifier triggered (no transcript with
status "exhausted-consistent" and kappa-nonzero free family at either
(m,n)). See the note's "First gap" section for the exact stalled equations.
"""
from __future__ import annotations

import hashlib
import sys
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASCADE_DIR = HERE / "controller-uniform" / "cascade"
sys.path.insert(0, str(CASCADE_DIR))

from laurent_flint import generic_problem, build_residual_system  # noqa: E402
from cascade import canonical_hash as flint_hash  # noqa: E402
import check_cascade as cc  # noqa: E402  (sympy-only oracle module)


def derive_pole_bounds(m: int, n: int):
    """Re-derive (not copy) the generic-mode pole bounds for D_0..D_{m-2}
    and T_0 from the high-row normal form of
    h2ii-general-m-endgame-opus-20260914.md section 1, using only:

      (i)  ord(E_j/M^j) <= 3j for 0 <= j <= m-2               (B2, sec. 1)
      (ii) deg_w E_k <= 3m-4 for k <= m-1 (Lemma 1.2), i.e. E_k/M^k also has
           NO power above v^{3m-4-3k}
      (iii) T_0 = N + theta with theta a pure pole part (sec. 1); for m >= 4,
           Prop 5.2 (sec. 5, unconditional on R) proves theta = 0 at every
           solution, T_0 = N = -v^2 + alpha v + H (deg <= 2 exactly), and
           lambda := max_j ord(D_j)/(m-j) = 5/(n+m-2) exactly (Prop 5.2).

    From (iii), (2.1) collapses to D_j = sum_{k=j}^{m-2} C(k,j) (E_k/M^k)
    (-N)^{k-j}; using (i)+(ii) on E_k/M^k and (iii)'s exact N-degree bound
    gives hi_j = 3m-4-3j (attained at k=j, where (-N)^{k-j} contributes no
    extra degree). For the pole side we use the TIGHTER, equally valid
    (necessary, not just safe) bound of Prop 5.2 directly: ord(D_j) <=
    floor((m-j)*lambda), lambda = 5/(n+m-2). T_0 is relaxed to a fully free
    quadratic (t0_bounds = (0,2)): dropping the tie of T_0's top coefficient
    to -1 and of its linear coefficient to the same "alpha" used elsewhere
    only enlarges the search space, so emptiness/stall results transfer to
    the true (tied) system unchanged; a free family found here would need
    separate scrutiny before being reported as a solution of the true
    system (none was found: see P3).

    This is an over-relaxation on the positive-degree side (D_j need not
    actually reach hi_j for every j; the cascade kills the unreachable high
    modes by simple radical pivots in the first few steps -- see the
    transcripts) and an exact necessary bound on the pole side; both are
    valid for a NO-SOLUTION (emptiness/stall) certificate.
    """
    lam = Fraction(5, n + m - 2)
    pole_bounds = {}
    for j in range(m - 1):
        # floor((m-j)*lambda) computed exactly with Fraction, then negated
        val = (m - j) * lam
        lo = -(val.numerator // val.denominator)
        hi = 3 * m - 4 - 3 * j
        pole_bounds[j] = (lo, hi)
    t0_bounds = (0, 2)
    return pole_bounds, t0_bounds, lam


def check_build(m: int, n: int, log=print):
    pole_bounds, t0_bounds, lam = derive_pole_bounds(m, n)
    log(f"-- (m,n)=({m},{n}): lambda = 5/{n+m-2} = {lam}")
    log(f"   pole_bounds = {pole_bounds}, t0_bounds = {t0_bounds}")

    t0 = time.time()
    pb = generic_problem(m, n, pole_bounds, t0_bounds)
    eqs_f, _ = build_residual_system(pb)
    t_flint = time.time() - t0
    ids_f = {(e.row, e.key) for e in eqs_f}
    hash_f = {(e.row, e.key): flint_hash(e.poly.terms()) for e in eqs_f}
    log(f"   flint  build: {t_flint:.2f}s, {len(eqs_f)} equations")

    t1 = time.time()
    defn = cc.generic_definition(m, n, pole_bounds, t0_bounds)
    eqs_s, _tails = cc.build_system(defn)
    t_sympy = time.time() - t1
    ids_s = set(eqs_s.keys())
    hash_s = {k: cc.canonical_hash(p.terms()) for k, p in eqs_s.items()}
    log(f"   sympy  build: {t_sympy:.2f}s, {len(eqs_s)} equations")

    if ids_f != ids_s:
        log(f"   FAIL: equation id sets differ: only flint {ids_f - ids_s}, "
            f"only sympy {ids_s - ids_f}")
        return False, t_flint + t_sympy
    bad = [k for k in ids_f if hash_f[k] != hash_s[k]]
    if bad:
        log(f"   FAIL: coefficient hashes differ on {len(bad)} equations: {bad[:5]}")
        return False, t_flint + t_sympy
    log(f"   PASS: {len(ids_f)} equation ids and all normalized coefficient "
        f"hashes MATCH between the flint and sympy builders (independent "
        f"reconstruction, P2 confirmed)")
    return True, t_flint + t_sympy


def check_transcript(path: Path, log=print):
    t0 = time.time()
    ok = cc.check_transcript(str(path), log=lambda s: log("   " + s))
    dt = time.time() - t0
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    log(f"   {path.name}: sha256={sha}")
    log(f"   {path.name}: check_cascade.py {'PASS' if ok else 'FAIL'} in {dt:.1f}s")
    return ok, dt, sha


def main():
    t_start = time.time()
    all_ok = True

    print("=== (A) independent build cross-check (flint vs sympy) ===")
    for m, n in [(5, 7), (7, 10)]:
        ok, dt = check_build(m, n)
        all_ok &= ok
        print(f"   [{m},{n}] total {dt:.2f}s\n")

    print("=== (B) check_cascade.py re-verification of committed transcripts ===")
    tdir = CASCADE_DIR / "transcripts"
    shas = {}
    for name in ["generic_m5_n7_res.json", "generic_m7_n10_res.json"]:
        p = tdir / name
        if not p.exists():
            print(f"   MISSING: {p}")
            all_ok = False
            continue
        ok, dt, sha = check_transcript(p)
        all_ok &= ok
        shas[name] = (sha, dt)
        print()

    dt_total = time.time() - t_start
    print(f"=== total time: {dt_total:.1f}s ===")
    for name, (sha, dt) in shas.items():
        print(f"   {name}: sha256={sha} ({dt:.1f}s)")
    print("ALL PASS" if all_ok else "SOME CHECKS FAILED")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
