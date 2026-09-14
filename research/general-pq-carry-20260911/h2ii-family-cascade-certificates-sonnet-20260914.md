# H2(ii) family: fixed-case cascade certificates on the residual set R (computational)

14 September 2026 (Sonnet, packet h2ii-family-cascade-certificates). Inputs
cherry-picked into this worktree: `3737539` (H2(ii) Sonnet, exact depression
identity and tied-coefficient nonvanishing, unmodified) and `d6e0136` (H2(ii)
Opus, `h2ii-general-m-endgame-opus-20260914.md`, unmodified) `git cherry-pick
3737539 d6e0136`, both applied cleanly, files unmodified.

**Status: OPEN, computational. No universal or fixed-(m,n) emptiness claim.**
Reviewed 14 September (GPT Luna, max effort; log
`controller-uniform/reviews/h2ii-family-certs-sonnet.md`): CONDITIONAL-PASS
as an exact cascade on the explicitly relaxed finite coefficient SUPERSYSTEM
(T_0 quadratic and free, all D_j coefficients independent, the D-E
triangular relation, F_0 polynomiality, the shared top-coefficient ties and
descent not imposed), under r-collapse and Proposition 5.2 of the Opus
endgame note (reviewed and integrated on `main` after this worktree was
cut); every "EXACT" below is to be read as "exact for that supersystem":
a stall is evidence about the true constrained system, never emptiness or
non-emptiness; "the k=j term alone reaches hi_j" is an upper bound
deg D_j <= hi_j, not an attainment proof. Scope corrections applied at
integration.
This note extends the tool of `controller-uniform/cascade/cascade-howto.md`
(T9, on `main`) from the audited m=3 collapsed family to the general-m
"generic mode" for the first time on a real target: (m,n) = (5,7) and
(7,10), the two smallest live members of the D1 residual family
`(2j+1,3j+1)` of `h2ii-general-m-endgame-opus-20260914.md` Theorem 6.2 (the
family on which that note's own leading-order argument stops -- its "First
gap"). Both fixed-(m,n) systems are built two independent ways (python-flint
and pure SymPy) and shown identical coefficient-by-coefficient; both cascade
to a **stall**, not an emptiness certificate, at the exact row and pole
order the opus note's leading-order argument predicts as its own stopping
point. (9,13) was attempted but did not finish inside the local time box
(build 63.7s on the cluster, cascade step still running); it is in flight on
`acluster` (job 21750519), not waited on.

## Working packet

```
TERMINAL CLAIM (computational, fixed cases, no universal claim): exact
  emptiness certificates for the residual systems under r-collapse at
  (m,n) = (5,7), (7,10), (9,13) if it finishes; or, where the cascade
  stalls, the exact stall recorded with an msolve mod-p probe on two primes
  as evidence only, cluster job ids recorded.
ESTABLISHED: the cascade tool and check_cascade.py (main, T9, audited for
  m=3); the residual system definition I_1'=b, I_2'=a, I_j'=0 (finite-
  moment-coordinates-all-m.md, audited, sec. 2); the general-m pole bounds
  and the residual set R (h2ii-general-m-endgame-opus-20260914.md, AUTHOR
  PROOF unreviewed, sec. 1-6), used here only for: (B2) ord(E_j/M^j) <= 3j,
  Lemma 1.2 deg E_k <= 3m-4, and Prop 5.2 (theta=0, lambda=5/(n+m-2) exactly,
  m >= 4, unconditional on R-membership).
FIRST GAP (of this note): whether the generic mode with pole bounds derived
  (not copied) from the above builds the correct system at m=5, m=7 --
  RESOLVED here (P2 below, hash match); the remaining, still-open gap is
  the opus note's OWN first gap (the equality-order endgame at row I_2 on
  R), which this note reaches computationally, as an exact single equation
  per (m,n), but does not close.
FALSIFIER: a transcript with status exhausted-consistent and a free family
  with kappa != 0 -- NOT triggered (both (5,7) and (7,10) status: stalled).
FORBIDDEN INFERENCES: reading a stall as emptiness; reading the msolve
  probe (in flight, not returned inside this note's time box) as a proof;
  reading (5,7)/(7,10) computational results as anything beyond these two
  fixed pairs.
CHECK: check_h2ii_family_cascade_certificates.py -- (A) rebuilds the (5,7)
  and (7,10) systems independently (python-flint vs pure SymPy) and
  compares every equation id and normalized coefficient hash; (B) runs
  check_cascade.py on every committed transcript. 88.2s total, PASS.
```

## 1. What is computed and why these two pairs

`h2ii-general-m-endgame-opus-20260914.md` proves (AUTHOR PROOF, unreviewed,
conditional on r-collapse), for every m >= 4 and n > m coprime, that the
residual system (3.1) has no solution with kappa != 0 *at leading order*
unless (m,n) lies in the residual set R = (S1) u (S2) u (D1) u (D2)
(section 6). (D1) is `(2j+1,3j+1), j >= 2`, containing (5,7) (j=2) and
(7,10) (j=3): exactly the family on which GGV's own gcd=16 theorem also
lands (that note's Remark, section 6). On R, the note's leading-order
argument is exhausted (its "First gap", section 9): it does not decide
these (m,n) either way. This packet's job is orthogonal to that argument:
build the EXACT (not leading-order-truncated) fixed-(m,n) residual system
for the two smallest live members of (D1) and run the audited elimination
cascade on it, to see how far pure algebra gets without any further
analytic input.

## 2. Deriving the pole bounds (not copying them)

The generic-mode builder (`laurent_flint.generic_problem`) needs an
explicit v-power range `[lo_j, hi_j]` for each `D_j`, `j = 0..m-2`, and for
`T_0`. The opus note's Theorem 6.2 states, for solutions restricted to R,
"every D_j of pole order at most two" -- but that is the OUTPUT of its own
leading-order argument (lambda exactly 5/(n+m-2), tied set analysis); using
it verbatim here would presuppose the very endgame this computation is
meant to probe independently. Instead:

- **Positive-degree part** (`hi_j`). Lemma 1.2 of the opus note gives
  `deg_w E_k <= 3m-4` for every `k <= m-1`, unconditionally (r-collapse and
  the triple root only, no leading-order/lambda argument). With `theta = 0`
  (justified next), (2.1) collapses to `D_j = sum_{k=j}^{m-2} C(k,j)
  (E_k/M^k) (-N)^{k-j}`, `N` a fixed degree-2 polynomial in v. The `k=j`
  term alone reaches `hi_j = 3m-4-3j` (its own degree bound; every other
  term `k > j` has *strictly smaller* top degree since raising the
  `k = j` bound by `2(k-j)` from `N^{k-j}` never overtakes lowering it by
  `k-j` from `E_k`'s own shrinking bound `3m-4-3k` -- checked directly for
  m=5,7 below). This is a safe (not necessarily minimal) upper bound: it
  cannot exclude a genuine solution.
- **theta = 0**. `h2ii-general-m-endgame-opus-20260914.md` Prop 5.2 proves,
  for every m >= 4 (unconditional on R-membership: it is the case split of
  section 5, not the R-derivation of section 6), that any solution of the
  residual system has `theta = 0` and `T_0 = N` exactly. Using this loses
  no solution. `T_0` is nonetheless left FULLY FREE over `v^0..v^2`
  (`t0_bounds = (0,2)`) rather than tied to `N`'s exact form `-v^2+alpha
  v+H`: this drops the constraint that its `v^2` coefficient is exactly
  `-1` and its `v^1` coefficient equals the same `alpha` used in the source
  `b`, which only ENLARGES the admissible set (a valid relaxation for a
  no-solution/stall argument; see the caveat in section 5 below).
- **Pole part** (`lo_j`). Rather than the crude bound implied by the same
  (2.1) expansion with theta's own pole range (`ord(theta) <= 3m-3`, which
  would give the same very wide `lo_j = -3(m-2)` for every j and roughly
  triple the unknown count), the TIGHTER and equally valid choice is Prop
  5.2's own exact value `lambda = 5/(n+m-2)`: any solution satisfies
  `ord(D_j) <= floor((m-j) lambda)` by lambda's definition (section 4 of
  the opus note, Lemma 4.2, valid for every m >= 4 solution, not only those
  in R). This is a NECESSARY condition, not an over-approximation, and
  gives the narrowest defensible bound.

`check_h2ii_family_cascade_certificates.py::derive_pole_bounds(m,n)`
implements exactly this (Fraction arithmetic, floor taken exactly):

| (m,n) | lambda | D_0 | D_1 | D_2 | D_3 | D_4 | D_5 | T_0 |
|---|---|---|---|---|---|---|---|---|
| (5,7) | 1/2 | v^-2..11 | v^-2..8 | v^-1..5 | v^-1..2 | -- | -- | v^0..2 |
| (7,10) | 1/3 | v^-2..17 | v^-2..14 | v^-1..11 | v^-1..8 | v^-1..5 | v^0..2 | v^0..2 |

The tied pair the opus note predicts for (D1) (`j_2=1` double pole,
`j_1=(m+1)/2` simple pole) sits exactly at the boundary of these ranges:
(5,7) `j_1=3` (lo=-1, simple), `j_2=1` (lo=-2, double); (7,10) `j_1=4`
(lo=-1), `j_2=1` (lo=-2) -- confirming the derived bounds are not
accidentally too narrow to see the theorem's own tied set.

## 3. First gap check: does the generic mode build the correct system?

`check_h2ii_family_cascade_certificates.py` part (A) builds the (5,7) and
(7,10) systems two ways: `laurent_flint.generic_problem` +
`build_residual_system` (python-flint, the closed double-sum route of
`cascade-howto.md` sec. 1) and `check_cascade.generic_definition` +
`build_system` (pure SymPy, the direct u-series-product route; that
module's own docstring: "not by the closed double sum used in
laurent_flint.py"). Both are independent implementations of (3)+(5) of
`finite-moment-coordinates-all-m.md`.

**Prediction (before running):** the two builders agree on every equation
id and, using the SAME normalized-coefficient hash `canonical_hash`
(duplicated verbatim in `cascade.py` and `check_cascade.py` for this exact
purpose), on every equation.

**Result:** confirmed exactly.

| (m,n) | flint build | sympy build | equations | ids match | hashes match |
|---|---|---|---|---|---|
| (5,7) | 0.02 s | 0.92 s | 101 | yes | yes, all 101 |
| (7,10) | 0.89 s | 28.0 s | 219 | yes | yes, all 219 |

This resolves the packet's stated first gap: the generic mode, previously
build-tested only at (4,5) as a smoke test (`cascade-howto.md` sec. 5,
arbitrary bounds, "not expected to be empty"), builds the audited residual
system correctly at m=5 and m=7 with bounds derived from the theory, not
guessed.

## 4. The cascade runs

`cascade.py --m 5 --n 7 --pole-bounds "0:-2..11,1:-2..8,2:-1..5,3:-1..2"
--t0-bounds 0..2 --resultant` and the m=7,n=10 analogue, units `{kappa}`,
upward scan (not `--strict-lowest`), resultant pivot enabled (never
triggered: at no point did two live equations share the same non-unit
support). All timings on the local workstation (python-flint 0.9.0, python
3.14).

| (m,n) | unknowns | build | cascade | steps | status | residual left |
|---|---|---|---|---|---|---|
| (5,7) | 50 | 0.02 s | 0.30 s | 20 | **stalled** | 52 equations |
| (7,10) | 89 | 0.89 s | 4.6 s | 16 | **stalled** | 183 equations |

**Prediction (before running):** since (5,7) and (7,10) are exactly where
the opus note's own leading-order argument is exhausted (its "First gap"),
the cascade does NOT reach `empty`; it stalls with the leading equation
tying the two Theorem-6.2 tied coefficients (`D_(j_1)` simple pole,
`D_(j_2)` double pole) to kappa, at v^-5 of the row `l = m-2` (the I_2 row,
`ord(I_2) = 5` per opus note sec. 3).

**Result:** confirmed exactly. Steps 1-10ish are harmless linear pivots
eliminating `T_0`'s three coefficients, `alpha`, and the six/four
integration constants `a_l` (all at non-negative v-powers, unrelated to the
endgame); the remaining steps are radical pivots killing the "extra"
high-degree coefficients of `D_0, D_1, D_2` that the safe-but-wide `hi_j`
bound of section 2 admits but that turn out to be forced to zero anyway
(e.g. `d0_11 = 0` at (5,7), `d0_17 = 0` at (7,10)) -- i.e. the relaxation of
section 2 costs nothing: the cascade itself discovers these coefficients
are not free. The scan then reaches the lowest live power, v^-5, with
exactly ONE equation there (not a pair -- the resultant pivot is
inapplicable) and stops:

- (5,7), row 3 (l=3, j=m-l=2, the I_2 row): `-112/15625 d3_m1^5 +
  7/125 d1_m2 d3_m1^3 - 14/125 d1_m2^2 d3_m1 + 1/25 kappa = 0`
  (`d3_m1 = delta_{j_1=3}`, `d1_m2 = delta_{j_2=1}`).
- (7,10), row 5 (l=5, j=2): `-88/16807 d4_m1^5 + 100/2401 d1_m2 d4_m1^3 -
  30/343 d1_m2^2 d4_m1 + 1/35 kappa = 0` (`d4_m1 = delta_{j_1=4}`,
  `d1_m2 = delta_{j_2=1}`).

Both are the SAME shape (quintic in the simple-pole delta, one term
linear in the double-pole delta squared, one term mixed, one kappa term),
generalizing between the two smallest (D1) members exactly as the opus
note's uniform-in-j derivation of section 6 predicts. This is a genuine,
if modest, confirmation: the FULL exact system (not merely its
leading-order truncation) offers no additional obstruction before this
point -- 52 (resp. 183) further equations at higher v-powers remain
unexamined and unused, and are exactly the content of the still-open
"equality-order endgame" (opus note sec. 9), now given a fully explicit,
machine-checked form for two concrete (m,n) for the first time.

### Control: kappa = 0

`--set kappa=0 --resultant` at (5,7): status **stalled** (not empty, as
required for a hostile control -- AGENTS.md forbids reading "leading
coefficient forced" without kappa), but here BOTH tied coefficients are
forced to zero by the mechanism itself: a resultant pivot at v^-5/v^-4
between rows 3 and 1 gives `d1_m2 = 0` (`Res_{d3_m1}` is a pure 10th power
of `d1_m2`), then `d3_m1 = 0` by radical pivot. This is the expected
behaviour of the trivial `J=0` family (no tied nontrivial local
polynomial without kappa) and confirms the elimination order does not
smuggle in `kappa != 0` anywhere before v^-5: 22 steps, 38 equations
remain, transcript `generic_m5_n7_kappa0_res.json`.

## 5. Caveats on scope (read before citing this note)

- The relaxation of `T_0`'s tie to `N` (section 2) and the safe-but-wide
  `hi_j` bound mean the built system is a (valid) SUPERSET of the true
  constrained one. A stall or an empty result transfers to the true system
  unchanged (fewer solutions, not more). An `exhausted-consistent` result
  with kappa != 0 would NOT automatically transfer -- it would need to be
  checked for physical realizability (does the free family actually arise
  from some `E_k`, `alpha`, `H`?) before being reported as a solution of
  the true problem. This did not arise (no falsifier triggered).
- The msolve probes below are mod-p evidence on the STALLED 52/183-equation
  residuals, not on the single displayed equation; a probe result (either
  parity) is not a proof either way (AGENTS.md, FORBIDDEN).
- (9,13) is not certified here; see section 7.

## 6. msolve probes (evidence only) and cluster jobs

The (5,7) residual (52 equations, 0.09 MB) already exceeds the local 60 s
probe budget (attempted once, mod 32003, `-g 2`, timed out at 60 s -- not
reused as evidence, but it establishes locally that the probe needs more
than the allowed local time). The (7,10) residual (183 equations, 7.06 MB)
exceeds the 1 MB local-probe size limit outright (AGENTS.md FORBIDDEN
list). Both were therefore submitted to the cluster
(`controller-uniform/cas-pipeline/slurm/`), two primes each, `msolve -t N
-g 2`, per `submit_msolve.sh`; job ids recorded, not waited on beyond this
note's time box:

| system | prime | cluster | threads | time/mem | job id | state at commit |
|---|---|---|---|---|---|---|
| (5,7) residual | 32003 | acluster | 4 | 30 min / 8 GB | 21750517 | RUNNING |
| (5,7) residual | 1073741789 | acluster | 4 | 30 min / 8 GB | 21750518 | RUNNING |
| (7,10) residual | 32003 | scluster | 8 | 1 h / 32 GB | 2712064 | RUNNING |
| (7,10) residual | 1073741789 | scluster | 8 | 1 h / 32 GB | 2712065 | RUNNING |

Fetch with `./fetch.sh acluster 21750517` etc., interpret with
`./check_msolve_result.py`. Not integrated into any claim in this note.

## 7. (9,13): attempted, not finished

Same derivation (lambda = 5/20 = 1/4; tied pair `j_1=5` simple, `j_2=1`
double) gives pole_bounds `{0:(-2,23),1:(-2,20),2:(-1,17),3:(-1,14),
4:(-1,11),5:(-1,8),6:(0,5),7:(0,2)}`, `t0_bounds=(0,2)`, 139 unknowns. A
first local attempt exceeded the 60 s/170 s local box (packet: "cluster
pipeline for anything over 60 s locally") and was moved to `acluster`: code
and the two source files (`laurent_flint.py`, `cascade.py`) copied to
`~/jc2-scratch/cascade913/`, submitted as **job 21750519** (`cas` env, 2 h /
32 GB, 4 cpus). Progress at commit time: build finished in 63.7 s (385
equations), cascade step still running after 6+ minutes elapsed (unlike
(5,7)/(7,10), no sign yet of completion). Not waited on further; fetch with
`./fetch.sh acluster 21750519` when it finishes. No claim of any kind is
made for (9,13) here.

## 8. Controls

- **Abhyankar (1,0)**, `C = x^2 y (y+1)^3, D = x y (y+1)`: not directly
  applicable to this note's mechanism (a fixed-(m,n) linear-algebra
  cascade, no "leading coefficient is a perfect power" step is taken at
  all here); it remains load-bearing for the ANALYTIC argument this note
  probes (opus note sec. 10), which this note does not repeat or replace.
- **kappa = 0**: run directly (section 4); stalls without contradiction, as
  required, and additionally kills both tied deltas via a genuine
  resultant pivot, confirming the mechanism is not implicitly assuming
  `kappa != 0` before v^-5.
- **Scope control**: this note claims nothing for any `(m,n) != (5,7),
  (7,10)`, and nothing for the family theorem; a stall is recorded as a
  stall (AGENTS.md: "a stall as emptiness" is a forbidden inference,
  respected throughout sections 4, 5).

## First gap

The single equation displayed in section 4 for each of (5,7) and (7,10),
together with the 52 (resp. 183) further equations at higher v-powers not
yet used, remains open: this is exactly
`h2ii-general-m-endgame-opus-20260914.md`'s own "equality-order endgame at
row I_2 on R" (its section 9), now given a fully explicit, hash-verified,
machine-checkable form for two concrete members of the family for the
first time, but not resolved. Resolving it would need either (a) the
pending msolve evidence (section 6, not proof), (b) a uniform-in-j
symbolic argument on the displayed quintic-in-`delta_{j_1}` equation
together with the next few orders (the genuine mathematical content still
missing), or (c) the invariant/Bezout-type argument the audited m=3 note
used at (3,4) (opus note sec. 9), generalized -- none attempted here.

## Provenance

Cherry-picked, unmodified: `3737539` (H2(ii) Sonnet), `d6e0136` (H2(ii)
Opus). Read: `finite-moment-coordinates-all-m.md` sec. 2-3 (audited);
`cascade-howto.md` (audited tool, `main`); AGENTS.md hostile controls and
evidence discipline.
