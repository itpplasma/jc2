# bn1-chart-2k3k-fullspace-cas

## Card

- **Claim:** existence oracle for A_top=S^2 (deg 2k), B_top=S^3 (deg
  3k), J(A,B)=c*x (c!=0), for the 7 requested shapes of S, k=2 first.
- **Status:** EXACT-COMPUTATION-SCOPED, but only for shape S=x^k
  (k=2..5, positive control, independently verified). All other shapes
  are **NO VERDICT** -- the independent oracle built for this task
  failed its own affine-invariance sanity check (see below) before
  producing a trustworthy answer for them.
- **Base:** origin/main 18ce45e3.
- **Engines:** sympy 1.14 (layer-by-layer linear elimination, this
  packet's own code) + Singular (Groebner + Rabinowitsch c!=0 test,
  intended as the second engine) -- Singular timed out at 115s on
  every system tried (the raw 32-unknown ideal and the ~13-parameter
  layer-reduced residual ideal for xk, k=2), so the two-engine
  cross-check was never actually completed for any shape.
- **Scope:** k=2 only was attempted with any completeness; k=3,4,5
  and the G44 shape (needs k>=4) were not reached in the time budget.
- **Non-claims:** this packet does NOT claim any shape other than x^k
  is solvable or excluded. It does NOT claim x^k is excluded for other
  shapes as a class (that is `bn1-chart-2k3k-uniform-lemma`'s job, a
  separate task). It found a genuine bug in its own independent method,
  which is itself the useful output of this run.

## Method (independent of cascade.py)

See `proof.md` "Mechanism". In short: grade A, B into homogeneous
layers by total degree, solve each layer's introduced unknowns
linearly (they only multiply the fixed top forms S^2, S^3), track ALL
nullspace freedom as symbolic parameters (never specialize), and defer
constraints that are pure in earlier free parameters to a final small
ideal, tested for c!=0 solvability by Groebner + Rabinowitsch.

## Bug found by the affine-invariance sanity check

`x'=x, y'=y-x` is a unimodular linear change of coordinates that fixes
x exactly and preserves total degree. Under it, S=(y-x)^k becomes
S=y'^k. J(A,B) and the target c*x are both invariant (Jacobian
determinant of the coordinate change is 1; x'=x). So the shapes
`ymxk` (S=(y-x)^k) and `yk` (S=y^k) MUST give identical solvability
verdicts at every k. They do not in this implementation:

```
shape=yk   k=2: layer 2 solves cleanly (8 unknowns, 7 mixed eqs, has a
           solution with free parameters; no contradiction)
shape=ymxk k=2: layer 2's mixed system (8 unknowns, 7 equations,
           listed in full in the debug trace below) returns EmptySet
           from sympy's linsolve -- a genuine, reproducible
           inconsistency in THIS packet's code, not a mathematical
           exclusion (since yk at the same layer has no such issue).
```

Reproduce: `python3 -c "from cascade_layers import run; run('yk',2)"`
vs `python3 -c "from cascade_layers import run; run('ymxk',2)"` --
the latter reports `REFUTED`-looking output (an ideal-1 constraint)
purely from this layer-2 EmptySet, before monomial_forcing even runs.

Not isolated further in the time budget. Likely candidates: an
ordering/substitution slip in how `A_layers[l]`, `B_layers[l]` are
folded forward (built once from `subs_final` at the end of each layer,
then re-used inside `D(...)` calls for later layers -- if a stale
un-substituted copy is used anywhere the two shapes would diverge
exactly like this, since yk's S has a single term and ymxk's S has
three cross terms that would expose an ordering bug that a
single-term S cannot). NOT confirmed; flagged for the next attempt.

## Table

| shape | k | solvable? | dim of solution variety | first constraining layer / explicit solution |
|---|---|---|---|---|
| S=x^k (positive control) | 2,3,4,5 | **YES** | not computed (>=1: the family has 2 free scalars a,b before fixing a=1,b=1) | explicit: A=(x^k+y)^2+2x, B=(x^k+y)^3+3x(x^k+y), J=6x |
| S=y^k | 2 | NO VERDICT | -- | raw run: 2 unknowns forced 0 at layer1, 11 constraints survive at layer2+ (not contradictory as far as checked, not solved either) -- untrusted pending the bug fix above |
| S=y^(k-1)(y-x) | 2 | NO VERDICT | -- | raw run: reaches an internal EmptySet (looks REFUTED) -- untrusted, same class of bug suspected (S has 2 terms) |
| S=y(y-x)^(k-1) | 2 | NO VERDICT | -- | identical to the row above at k=2 (same S=y(y-x)); untrusted |
| S=x*y^(k-1) | 2 | NO VERDICT | -- | raw run: 2 unknowns forced 0, 9 constraints survive, none obviously contradictory yet -- untrusted |
| S=(y-x)^k | 2 | NO VERDICT (bug exhibit) | -- | raw run: internal EmptySet at layer 2, DISPROVEN by the yk affine-invariance argument above; this is the caught bug, not a result |
| S=y^3(y-x)^(k-3) | k>=4 | NOT REACHED | -- | needs k>=4, not attempted |

k=3,4,5 for any non-control shape: NOT REACHED.

## Automorphism control result

`(x,y) -> (x^2/2, y+q(x))`, deg q = 3, any coefficients: gives J=x
identically (triangular map, Jacobian-preserving), A_top proportional
to x^2 (S proportional to x, i.e. k=1), B_top has a genuine cubic term
in x (ratio exactly 3/2 at k=1). This realizes the conjecture's stated
"or k=1" exception exactly, and is not a counterexample to
`bn1-chart-2k3k-uniform-lemma`'s conjecture that S is proportional to
x^k for k>=2.

## Scripts

- `cascade_layers.py` -- the core independent layer-by-layer linear
  elimination oracle (contains the bug above).
- `monomial_forcing.py` -- safe, branch-free simplification (forces a
  free parameter to 0 only when it appears as a single-variable
  monomial equation, which is an unconditional deduction, not a
  branch pick).
- `solve_constraints.py` -- Singular Groebner + Rabinowitsch c!=0 test
  on the layer-residual ideal (timed out every time it was tried;
  never completed).
- `verify_positive_control.py` -- the trusted, independent plain-sympy
  check for S=x^k, k=2..5 (this is the only checked, reportable
  result in this packet).
- `build_ideal.py`, `singular_solve.py` -- earlier brute-force
  (unreduced, all ~32 coefficients at once) Groebner attempt for
  comparison; also timed out at 115s for xk, k=2. Kept for reference.

## Time budget

~30 minutes as instructed. Spent mostly on (a) discovering that a
direct brute-force Groebner over all raw coefficients is too slow even
at k=2, (b) designing and debugging the layer-cascade method down to
the point of finding (but not yet fixing) the affine-invariance bug
above, and (c) securing one trustworthy result (the x^k control) with
an independent plain-sympy check. Stopping here per the task's
checkpoint/time-budget instruction; the bug report above is the
substantive, honest deliverable for the non-control shapes.
