# bn1: full-solution-space CAS oracle for ratio-3/2 tops, row-8c chart 2k/3k

- **Claim.** For S=x^k the pair A_top=S^2, B_top=S^3, J(A,B)=c*x (c!=0)
  is solvable for every k=2..5 (explicit pair given, independently
  verified by plain sympy). For the other six requested shapes
  (S=y^k, y^(k-1)(y-x), y(y-x)^(k-1), x*y^(k-1), (y-x)^k, and
  y^3(y-x)^(k-3) for k>=4) **no reliable yes/no verdict was obtained**:
  the independent layer-cascade oracle built for this task has an
  internal bug, caught by its own sanity check, before any of these
  verdicts could be trusted.
- **Evidence status.** EXACT-COMPUTATION-SCOPED for S=x^k (k=2..5,
  positive control, AUTHOR-VERIFIED by direct sympy expansion). OPEN /
  NO VERDICT for all other requested shapes.
- **Base commit.** origin/main 18ce45e3 (repo HEAD at task start).
- **Cell.** Row 8c, G44 shape-search adjacent chart: (2k,3k) u-degree
  pairs with prescribed perfect-power tops and J=c*x. Consumer for
  `bn1-chart-2k3k-uniform-lemma` (parallel opus task).
- **Mechanism.** Grade A = S^2 + sum_{l=1}^{2k} A_l, B = S^3 +
  sum_{l=1}^{3k} B_l by homogeneous layers (A_l, B_l degree 2k-l,
  3k-l). In J(A,B) the degree-(5k-2-l) graded piece is linear in the
  *new* layer-l unknowns (they only multiply the FIXED top forms
  S^2, S^3), so each layer is a linear system; nullspace vectors
  become new symbolic free parameters, never specialized. Equations
  that are already pure in earlier free parameters are collected
  separately ("extra_constraints") for a final small Groebner /
  Rabinowitsch (adjoin t, c*t=1) test of c!=0 solvability.
  Independent of `research/coord-20260922/cas-2k3k-cascade/cascade.py`
  (different code, and that packet took only the canonical/zero
  particular solution at each layer; this one keeps every free
  parameter symbolic throughout).
- **Depends-on.** None (self-contained CAS check); intended to inform
  `bn1-chart-2k3k-uniform-lemma`.
- **Controls.**
  - **Positive control S=x^k.** PASSES for k=2,3,4,5: explicit
    `A=(x^k+y)^2+2x`, `B=(x^k+y)^3+3x(x^k+y)`, `J(A,B)=6x`, verified by
    an independent plain-sympy expansion in `verify_positive_control.py`
    (top-degree parts match S^2, S^3 exactly, not merely up to an
    unaccounted overall scalar). This differs by an overall factor 3
    on the cubic terms from the family quoted in the task prompt
    (`w=y+bx^m, A=w^2+2ax, B=w^3/3+axw, J=2a^2x`), whose B_top is
    S^3/3, not S^3 on the nose; rescaling B by 3 fixes that and keeps
    `c=6a^2 != 0` for a=1.
  - **Negative control c=0.** Not separately re-run; c=0 is trivially
    consistent for every shape (take A=S^2, B=S^3 with all correction
    coefficients 0; J(S^2,S^3)=6S^3(S_xS_y-S_yS_x)... this vanishes
    identically for the special case S homogeneous of any single
    degree, since the two factors S^2,S^3 are functionally dependent).
    This line always FAILS to give c!=0 (by construction) and is not
    informative for the c!=0 question; noted here only as sanity that
    the trivial branch is not accidentally excluded by the equation
    setup.
  - **Automorphism control ("genuine plane automorphism composed with
    (x^2/2,y)").** Found: `(x,y) -> (x^2/2, y+q(x))` for any polynomial
    q with `deg q = 3` gives `J = x` identically (triangular
    composition, Jacobian preserved), `A_top = x^2/2` (S proportional
    to x, k=1), `B_top` has a genuine x^3 term (k=1, ratio 3/2 exactly
    at the smallest degree). This lands exactly on the stated exception
    "S proportional to x^k, or k=1" in the uniform-lemma conjecture; it
    is NOT a counterexample to it, and does not reach k>=2.
  - **3D control** (`docs/control-normalization.md`): not exercised;
    this note's method is degree-graded elimination specific to the
    2-variable Jacobian bracket and was not adapted to 3 variables in
    the time budget. First place it would need adaptation: the grading
    fact "each layer is linear in the new unknowns" (Method section
    above) generalizes verbatim to n variables since it only uses that
    S^2 (S^3) is FIXED at the top; nothing here is dimension-two-
    specific, so this tool gives no evidence either way on the 3D
    control and should not be read as doing so.
  - **RK maps, fold cusp, Danielewski, Briancon**: not exercised
    (out of scope for this chart; no time).
- **First gap.** The layer-cascade oracle produces an internal
  CONTRADICTION (an unsolvable linear system, "EmptySet") at layer 2
  for shape S=(y-x)^k, k=2, but produces NO contradiction at the same
  layer for the shape S=y^k, k=2 -- despite the two problems being
  related by the unimodular linear change of coordinates
  `x'=x, y'=y-x` (which fixes x up to scale and preserves total
  degree, so J(A,B) and the whole layered system must transform
  identically). This is a **caught bug**, not a mathematical result:
  see `research/coord-20260922/bn1-chart-2k3k-fullspace-cas/README.md`
  section "Bug found by the affine-invariance sanity check" for the
  exact discrepancy and the isolated failing system. Root cause not
  found in the time budget (suspect an ordering/substitution error in
  how `A_layers[l]`/`B_layers[l]` are folded forward between layers,
  possibly interacting with how sympy's `linsolve` picks a particular
  solution among several algebraically-equal-looking free-parameter
  choices — not yet isolated). Because this discrepancy proves the
  tool is unsound on at least one of these two mathematically-linked
  inputs, **no shape besides the independently-verified S=x^k control
  is reported with a trusted yes/no** in this packet.

## Checkpoint reached

k=2, shape S=x^k: YES, explicit solution given and independently
verified (see above). All other k=2 shapes: **no trusted verdict**
(oracle found internally inconsistent, so its raw outputs for those
shapes -- some of which look like clean "REFUTED" or "solvable with N
free parameters" verdicts -- are not reported as findings; see README
for the raw, untrusted numbers if useful as a starting point for a
repaired oracle).

## What would fix this

1. Isolate the (y-x)^k vs y^k discrepancy by literally substituting
   y -> y'+x, x -> x' symbolically into the y^k run's layer-2 system
   and checking term-by-term against the (y-x)^k run's layer-2 system;
   the first differing coefficient pinpoints the bug.
2. Once fixed, re-run all 6 remaining shapes at k=2 (fast, seconds
   each per the timing already observed) and only then attempt k=3.
3. k=4,5 (and the G44-shape S=y^3(y-x)^(k-3)) were never reached; the
   method scales roughly as O(k^2) unknowns and its Groebner tail is
   already the bottleneck at k=2 (the raw 32-unknown ideal did not
   finish in 115s; the layer-reduced ~13-parameter residual ideal also
   did not finish in 115s) -- a further reduction (using the gauge
   substitutions named in the task: triangular/affine maps preserving
   x up to scale and S's shape, and B -> B+lam*A+mu, A -> A+nu) is
   needed before k=4,5 are computationally reachable at all.

Scripts: `cascade_layers.py` (layer-by-layer linear elimination, the
core independent method), `monomial_forcing.py` (safe, branch-free
single-variable forcing on the residual constraints),
`solve_constraints.py` (Singular Groebner + Rabinowitsch c!=0 test on
the residual system, two-engine cross-check point, TIMED OUT at 115s
for xk k=2's residual system), `verify_positive_control.py` (the
trusted, independent positive-control check), `build_ideal.py` /
`singular_solve.py` (earlier brute-force full-ideal attempt, also
timed out, kept for reference / for whoever repairs this).
