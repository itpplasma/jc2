# Cross-model independent review — R24_GLOBAL_POLYNOMIAL_APPROXIMATE_ROOT

19 September 2026. Model: **Claude Sonnet 5**. Cross-model independent review
by Claude Sonnet; the Luna Max review is recorded separately in the node's
`review:` field. Repository policy (2026-09-19): reviews target the live
dependency set; this is a working review, not the final publication-gate
review. Does not touch `status`.

FULL-SCOPE GOAL: unconditional `JC2Challenge.Unrestricted` (out of reach
here). Local goal: check global Laurent-polynomiality of the root
coefficients `d_j` (`j<2*delta`), the sharp native support interval, and
explicit polynomial membership of `H_+` in `C[x,y]`.

ESTABLISHED FACTS USED: `R24_HOSTILE_REVIEW_SIMPLE_CLUSTER` and
`R24_HOSTILE_REVIEW_PREPARAMETER` (both already INDEPENDENT-PASS; consumed,
not re-reviewed here per the task's live-dependency-set scope).

FIRST OPEN STEP (unchanged): `H_+` is not proved to lie in `C[P,Q]`;
subtracting `H_+^r` is not a legal Keller descent; at `j=delta+2` a
negative native `y`-power can first occur.

FAILURE CRITERION: a concrete instance in the stated sector where some
`d_j` (`j<2*delta`) has an actual pole at a nonzero root of `f`, or where
`H_+` fails to land in `C[x,y]`, or where the native support interval (4)
is violated.

KNOWN INVALID INFERENCES: none newly retired here.

VERIFICATION: checker replay (660/660) plus an independent from-scratch
instance at parameters and a face root outside the checker's own test grid.

## Frozen inputs

Base: research worktree commit `487014800e3b27c5afc04bff05a3b4a8efaeba83`.

```text
sha256                                                             file
64c351aa8b245feac6bf38e5e731d507a479d1b45f1c590658adb19fe045cd4  research/r24-common-prefix/01-global-polynomial-prefix.md
c2ecc972cd19d0954402b45896e1b68253bdd2c89c62139e36705595c3715fd  research/r24-common-prefix/check_global_prefix.py
```

## 1. Existing-review search

`grep -ril global-polynomial-prefix` under `research/` and `docs/` found
`research/r24-common-prefix/02-terminal-newton-and-controls.md`,
`21-q3-normalization-bridge-luna-review.md`, an unrelated Sonnet audit
(`audit-20260919-sonnet-polar-budget.md`, node `R27_Q3_SMALLEST_POLAR_
BUDGET`, not this node), and structural references only. No prior review
of this node.

## 2. Checker replay

`timeout 300 python3 research/r24-common-prefix/check_global_prefix.py` —
**exit 0, `PASS: 660/660 exact checks`**, covering: toric-geometry
identities, the row-4 symbolic common-root cancellation, native-support
interval enumeration (own independent monomial enumeration, `u in
{2,4,6,8}`, `v` two choices each, `r in {2,3,4}`), three globalization
models (`(u,v,r) in {(2,3,2),(2,4,3),(4,5,2)}`) cross-checked against an
independent Fraction-convolution root oracle, and the regularity-boundary
control showing the first genuine pole at `j=2*delta`.

## 3. Independent derivation

The checker's own `globalization_models()` only exercises `(u,v,r) in
{(2,3,2),(2,4,3),(4,5,2)}`, all with face polynomial `f` having root at
`z=1` (via `f=prod(z-k for k in range(1,d+1))`, which for `d=1` gives
`f=z-1`). I built a **fresh instance outside this grid**: `(u,v,r)=(2,5,2)`
(`delta=8`, twice the checker's largest tested `delta=4`) with face
polynomial `f=z-2` — a **different simple nonzero root**, not the
checker's `z=1`. Own, independently written recursion (not calling
`check_global_prefix.py`'s `root_symbolic`), same defining formula as note
section 1 eq. (1):

```text
E_j = [t^j](F - (sum_{k<j} d_k t^k)^r),   d_j = E_j/(r*C^(r-1)),   C=z^(d-v)*f
```

Script: `review_20260919_sonnet_global_polynomial_prefix.py` (same
folder). Verified directly:

1. `F = t^(r*delta)*P(tz,t^-2/z)`, own substitution, is a genuine
   polynomial in `t` (own `Poly(...).monoms()` check for negative
   exponents) — confirms the note's basic claim that the toric
   substitution produces no residual `t`-poles, on a fresh instance.
2. Every `d_j` for `j < 2*delta = 16` is a Laurent polynomial in `z`
   (own check: no factor of `(z-2)` — the face root — survives in the
   denominator after `sympy.cancel`), and its `z`-exponent range lies
   inside the predicted interval `[a+ceil(j/2), b+floor(j/2)]`,
   `a=d-v=-4`, `b=u-v=-3` (own exponent-range extraction, not reusing the
   checker's `interval()` helper).
3. `H_+` (built through `j=delta+1=9`, own native pullback via
   `t^(j-delta) z^e -> x^(2e+delta-j) y^(e+delta-j)`, eq. 5) is confirmed
   an **actual polynomial** in `C[x,y]` (`is_polynomial(x,y)` True — this
   is the "explicit membership" the workflow rules require, not a
   fraction-field or formal-series argument), with all exponent pairs
   inside `[0,u]x[0,v]`, the corner `(u,v)=(2,5)` present, and `d_1=0`
   confirmed exactly.

Run: exit 0, all assertions pass. This is a genuinely independent
instance — different `(u,v,r)`, different face root, own recursion
implementation, own support-interval and polynomiality checks — and it
reproduces every qualitative claim of section 1-3 of the note.

## 4. Statement fidelity

The note's stated result matches `docs/proof-graph.yaml` verbatim: Laurent
polynomiality for `j<2*delta`, sharp native support (eq. 4), and an actual
polynomial `H_+` through `j=delta+1`. The boundary line (`H_+` not proved
in `C[P,Q]`; subtraction not a legal descent; negative native `y`-power
first possible at `j=delta+2`) is reproduced verbatim in the note's
section 3-4 and is not softened or overclaimed anywhere in the note's own
prose.

## 5. Hunt for gaps

- **Omitted strata**: the note explicitly restricts to "every root of `f`
  simple" (maximal-span squarefree, even-`u` sector) and does not silently
  extend to repeated roots; my fresh instance also uses a simple root
  (`z=2` is the unique, simple root of `f=z-1` shifted... i.e. `f=z-2` has
  the single simple root `z=2`), so this review does not probe the
  repeated-root case either — consistent with the node's own stated scope,
  not a gap introduced by this review.
- **Illegal divisions**: division by `r*C^(r-1)` in the recursion is
  formally singular at roots of `C` (hence of `f`); the note's Theorem in
  section 1 proves this division is nonetheless well-defined (removable
  singularity, "exact pole removal, not interpolation") via the local
  Weierstrass-factor argument, not asserted for free. My independent
  recursion, run in exact symbolic arithmetic with `sympy.cancel`,
  reproduces this removable-singularity behavior mechanically at `z=2`
  without needing to invoke the local factorization argument directly —
  consistent corroboration, not an independent proof of the removability
  claim itself (that remains the note's own Theorem, resting on
  `R24_HOSTILE_REVIEW_PREPARAMETER`'s nonsplitting result).
- **Legality classification**: the note is explicit ("Legality
  classification: A for polynomial approximate-root membership... This is
  not yet a legal descent of a Keller pair") — matches the node's
  `boundary:` field exactly; no unproved covariance or descent step is
  hidden.
- **Section 4 negative control**: the note's own `H=y^2(x^2y-1)` example
  (showing `J(P,Q)` is not constant despite the common prefix persisting)
  is honestly presented as neither a counterexample nor a falsifier;
  correctly labeled.

No omitted stratum, illegal division, quantifier drift, or scope overreach
found beyond what the note itself already discloses.

## Verdict: PASS

Global Laurent-polynomiality, the sharp support interval, and explicit
polynomial membership of `H_+` all hold on a fresh instance with different
parameters and a different face root, confirming these are not artifacts
of the checker's three hard-coded test cases. No Lean module is named for
this node in this task.

## Exact scope

PASS is for: Laurent-polynomiality of `d_j` (`j<2*delta`), the native
support interval (4), and explicit polynomial membership of `H_+` through
`j=delta+1`, all in the primitive `(1,2)`, maximal-span squarefree,
even-`u`, simple-face-root sector. Not covered: repeated face roots,
membership of `H_+` in `C[P,Q]`, or any legal Keller descent (all
explicitly left open by the node's own `boundary:`).
