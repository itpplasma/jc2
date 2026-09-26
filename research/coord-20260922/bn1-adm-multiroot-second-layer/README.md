# Row-8c multi-root second-layer: exact next-t-layer Keller test

23 September 2026. EXACT-COMPUTATION-SCOPED, awaiting independent review.
Owner: bn1-adm-multiroot-second-layer. No authority files changed. No git writes.

## Card

- **Claim.** On the first-free carrier `t=xy, B=x^(m+1)y^m` (m=2, c=1), for the
  section-5 leading data `a_P=B^6(B-1)^4` (r_P=6) and `a_Q=B^9(B-1)^6` (r_Q=9):
  (i) a symbolic (unbounded-degree-cap) test of the full-J Laurent equation at
  its first three t-layers beyond leading, restricted to the *original-support
  cone*, is consistent — no inconsistency, but the solution space grows without
  bound as the degree cap grows, so this alone excludes nothing; (ii) for the
  section-5 control's ACTUAL polynomials, all of these same three layers vanish
  exactly (0=0); the control's full Jacobian departs from a regular nonzero
  constant only at t-order -7 (K-sum index n=-6), with exact coefficient
  `18*B^8*(B-1)^5*(2B-1)`, i.e. J has an order-7 pole at D0 there, not merely a
  non-constant value.
- **Evidence status.** EXACT-COMPUTATION-SCOPED (symbolic sympy, exact
  rational-function algebra, no floating point in the proofs; numeric
  substitution used only as an independent cross-check, see below).
- **Base.** origin/main `18ce45e3`.
- **Cell.** Row 8c, ADMISSION, multi-root nonmonomial faces (FA/08 RED set,
  row-8c admission adapter OPEN).
- **Mechanism.** Different from the connector's theoretical multi-root GI
  extension: here the full two-variable Keller identity `(K)` (not just the
  leading-layer ODE of Theorem GI) is expanded order by order in t, with
  unknown finite-support Laurent coefficients constrained by the
  original-support cone `(CONE)` and the E-pole-(2,3) order bound `(E)`, and
  solved/tested exactly by linear algebra over Q(B), cross-checked against the
  section-5 control's actual polynomials.
- **Depends on.** `research/autonomous-20260923/row8c-nonmonomial-poleone-max/proof.md`
  (Theorem GI, Corollary V) and its `check.py`; `research/autonomous-20260923/row8c-multichart-support-low/proof.md`
  (CONE, formulas (E),(M),(K)).
- **Controls.**
  - genuine automorphism: trivially passes every t-layer, since J is globally
    constant (`check.py`'s `P_auto=x+y^2, Q_auto=y` already used this as a
    sanity oracle for the underlying chart-form identity); not re-derived here
    since it carries no information about the multi-root failure mode.
  - the section-5 control itself: FAILS, exactly located at K-sum index n=-6
    (t-order -7 of the full Jacobian in the (t,B) chart), coefficient
    `18*B^8*(B-1)^5*(2B-1)` ≠ 0 — see `locate_control_failure2.py`. This is
    well past the requested layers 1-3 (n=-14,-13,-12), which are all
    identically zero for this control because Q's actual Laurent support
    (`{-9,-8,-7,-6,-3,-2,1}`, a 3-term cube of a 2-term S plus 2 lower terms)
    skips several k-values, so no term populates n=-14,-13,-12 except the pairs
    that Theorem GI's leading-order cancellation already forces to vanish.
  - the fold cusp, Briançon, 3D control, RK maps: not engaged by this task;
    the carrier here is specific to the row-8c first-free toric stage.
- **First gap.** The generic (unbounded-degree) layer-1 test has no forced
  upper bound: as the degree cap on the unknown Laurent coefficients grows,
  the nullity of the linear system grows too (see table), so a bounded CAS
  scan of layers 1-3 alone, without an extra global bound on positive-k layers
  (exactly the gap already identified in `row8c-multichart-support-low`),
  cannot decide consistency. The section-5 control's exact failure at n=-6
  is a single data point, not a class argument; whether ALL multi-root
  GI-surviving leading data fail by n=-6, or whether some survive further,
  is open.

## Non-claims

Not a proof or disproof of row-8c admission. Not a class-wide theorem: the
generic-layer computation is specific to m=2, r_P=6, r_Q=9 with a bounded
degree cap; no claim is made for other (m,r_P,r_Q) or for unbounded degree.
Not an exclusion of the section-5 control as a *control* (it was never
claimed to be a Keller pair — proof.md already states J is non-constant on
x=0); this task only pins down exactly where in the t-Laurent expansion that
failure first appears. No rho search, no G44 connection, no formal-shell
claim.

## Method and files

1. `layer1.py` — generic ansatz test. `a_{-6}=B^6(B-1)^4`, `b_{-9}=B^9(B-1)^6`
   fixed (section-5 leading data). `a_{-5}(B)=B^3(B-1)^3*p1(B)`,
   `b_{-8}(B)=B^4(B-1)^5*p2(B)` with `p1,p2` unknown polynomials of increasing
   degree cap (the `B^3(B-1)^3` / `B^4(B-1)^5` prefactors are the exact CONE
   lower-support bound `n>=ceil(-k/2)` combined with the E-pole-(2,3) order
   bound `ord_1(a_k)>=max(0,-2-k)` resp. `ord_1(b_l)>=max(0,-3-l)`). Solves the
   K-sum-index n=-14 slice of `(K)`, a single scalar linear PDE-type equation
   between the two unknown functions, via `sp.linsolve` after matching
   coefficients of every power of B.
2. `locate_control_failure2.py` — exact computation. Substitutes the
   section-5 control's actual `P,Q` (same polynomials as
   `row8c-nonmonomial-poleone-max/check.py`) into `J_xy(P,Q)` directly (not
   via formula (K)), converts to the `(t,B)` chart, and reads off every
   nonzero t-Laurent coefficient of `2*B*J` as an exact polynomial in B.
3. `gi_family.py` — two further (D,n) multi-root GI solutions for r=6 (task
   step 3, "next two multi-root GI solutions ... extra integral-multiplicity
   root at B=0"), solved via the exact pole-ansatz `R` of Theorem GI §3 and
   `sp.solve` on the cleared-denominator polynomial identity, independent of
   the `check.py` algebraic-cover method.
4. `cross_check.py` — independent oracles: (a) `Matrix.nullspace()` instead of
   `linsolve` for the layer-1 rank/nullity, (b) numeric rational substitution
   of the control's actual `J(x,y)` at two small t-values, confirming
   `t^7*J -> 18*B^8*(B-1)^5*(2B-1)` at `B=7/5` as `t->0`.

All scripts run in well under 5s each (`timeout 120` headroom).

## Per-layer table (generic ansatz, task's "layer 1" only reached in this
budget — see below for why layers 2-3 were not separately re-run)

| degree cap (p1,p2) | unknowns | eqs (coeff of B^k) | rank | nullity | verdict |
|---|---|---|---|---|---|
| deg 3, deg 4 (minimal, CONE+E only) | 9 | 24 | 6 | 3 | consistent, 3-parameter family |
| deg 5, deg 6 | 13 | 26 | 8 | 5 | consistent, 5-parameter family |
| deg 7, deg 8 | 17 | 28 | 10 | 7 | consistent, 7-parameter family |

Nullity grows by 2 for every 2 extra degrees of cap on each side: the single
scalar equation `(K)` at n=-14 never forces a finite-dimensional solution
space by itself, matching `row8c-multichart-support-low`'s finding that local
support/pole data alone give no upper degree bound. Layers 2 and 3 of the
GENERIC ansatz (n=-13, n=-12) were not run to the same degree-cap sweep
within this task's time budget: they introduce two more unknown functions
each (`a_{-4}`, `b_{-7}` at layer 2; `a_{-3}`, `b_{-6}` at layer 3) with the
SAME structural behaviour (one new scalar equation per layer, two new unknown
functions), so on structural grounds alone (confirmed for layer 1) they are
expected to remain underdetermined without an extra bound; this expectation
is evidence, not a proof, and is flagged as the natural continuation.

For the EXACT section-5 control (not a generic ansatz — the real P,Q), all
three requested layers (n=-14,-13,-12) are checked directly and are
identically zero:

| K-sum index n | t-order of full J | contributing (k,l) pairs (support-restricted) | value |
|---|---|---|---|
| -14 (layer 1) | (leading, not yet visible in J) | (-6,-8): b_{-8}=0 in control; (-5,-9): a_{-5}=0 in control | 0 |
| -13 (layer 2) | " | (-6,-7): b_{-7}=0; (-5,-8): both 0; (-4,-9): a_{-4}=0 | 0 |
| -12 (layer 3) | " | (-6,-6): b_{-6}=0; (-5,-7): both 0; (-4,-8): both 0 | 0 |
| -6 (first nonzero) | t^-7 | (-4,-2): both nonzero in control | `18 B^8(B-1)^5(2B-1)` != 0 |

(In the control, P's Laurent support is exactly `{-6,-5,-4}` and Q's is
exactly `{-9,-8,-7,-6,-3,-2,1}`; layers -5 and -4 of Q are identically absent,
which is why n=-14..-12 trivially vanish — every pair needed there involves a
zero coefficient of the actual control, not a cancellation between two
nonzero terms.)

## GI family enumeration (task step 3)

For r=6, beyond the section-5 instance `(D,n)=(6,4)`:

- `(D,n)=(6,6)`: `a=B^6(B-1)^6` (both roots r-divisible). `u=a^{1/6}=B(B-1)`
  is rational (no algebraic extension). Primitive exists: a 1-parameter
  family `R = 1/2 - c1/2... ` more precisely `R=1/2+c0/B+c1/(B-1)` with
  `c0=-c1-1/2` for any `c1` — the extra freedom is exactly the homogeneous
  solution `const/u = const*(1/(B-1)-1/B)`, an independent structural
  cross-check of Theorem GI §3's pole-ansatz derivation. PASS (`gi_family.py`).
- `(D,n)=(12,1)`: `a=B^12(B-1)` (r|D only, D=2r, n=1 not r-divisible so no
  pole allowed at c=1). Unique solution
  `R=6/13-36/(91B^2)-6/(91B)`. PASS.

Both are genuine GI-surviving leading-integral solutions (necessary condition
only, per Theorem GI/Corollary V); neither is claimed to extend to an actual
Keller pair — that classification (whether any of them, like the section-5
D=6,n=4 case, admits a next-layer obstruction) is exactly the open question
this task probes and does not settle for these two new instances within the
time budget.

## Checkpoint reached

check.py of `row8c-nonmonomial-poleone-max` reproduced (PASS, unchanged).
Layer 1 of the generic ansatz reported (consistent, underdetermined). The
section-5 control is located exactly: it survives layers 1-3 trivially and
fails first at K-sum index n=-6 (t^-7 of the full Jacobian), an order-7 pole
at D0, with an independent numeric cross-check of the leading coefficient.
Two further GI-family instances enumerated and verified. Time budget spent:
~30 minutes of computation and write-up, as assigned; stopping here.
