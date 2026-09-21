# Independent Luna Max audit: complex six-sheet exceptions

Date: 21 September 2026.  This is an independent proof audit of the frozen
author packet at `b7819242` for node
`C_20260921_SIX_SHEET_COMPLEX_EXCEPTIONS`.  It is not an authoritative status
change, an AB4 result, or a JC2 result.

## Freeze and scope

The candidate commit is
`b7819242ad3011f0029054f08c34200c0f9564c8`, with candidate tree
`820877222b75d3924155edd5b7c3c1e161e3004d`.  The reviewed candidate blobs
have SHA-256

```text
proof.md                  cc4460c177712235ed389280be9c673f404b4845c3708674e8c435933016efe9
check_complex_exceptions.py
                          4abd1a68a90a696d0e1d4d8cbddb08ef8554547689e7c3df9a932b44e62fe35c
README.md                 63fc79c5c7160ce14712e57ebad019d407893fcf0ee8fd96a017feca32663561
```

The candidate paths have empty path-limited diff against `b7819242`; the
shared checkout subsequently advanced to `d38542b0`, but these blobs and all
pinned mathematical dependencies were unchanged.  The worktree edits in
`scripts/` and the untracked common-prefix receipt are outside this review.
Pinned source hashes in the handoff were checked, including C/126,
C/201--202, C/287--288, C/291, C/299, and the BP21 missing-degree-one gate.

I reviewed Sections 1--4 and Sections 5--7 as mathematically distinct
claims, with a separate verdict for each.  The algebra checker is an exact
finite certificate only; topology and source applicability were reconstructed
below rather than inferred from its PASS label.

## Verdict A — Sections 1--4 (`mu=5` source-capacity reduction)

VERDICT: PASS (scoped to the frozen candidate and its stated actual-source
hypotheses).

REVIEWED SCOPE: the finite normalization/profile of the displayed
parametrization, the all-other-defect vanishing, the ordinary-cusp source
capacity inequality, the original-source ledger composition, the
`e>=2` gate, and the resulting exact degree-five residual including the
missing-prime/residue statement.  This is a reduction, not an exclusion.

FIRST BAD BRIDGE: none.

EVIDENCE:

* The map is finite because `s` is integral over the subring containing
  `P=s^4-s^6`.  The possible generic degree divides both `6` and `9`, so
  only `3` could occur.  The stated quadratic-after-cubic critical-point
  contradiction is valid: an order-four point forces an inner cubic of the
  form `h-h(0)=lambda*s^2*(s-r)`, whose other critical points are `r` and
  `2r/3`, incompatible with the actual pair `+sqrt(2/3),-sqrt(2/3)`.
  More directly, the later nonzero divided-difference resultant already
  certifies generic injectivity, so this compressed decomposition step is not
  a hidden geometric assumption; a polished version should mention the
  polynomial-Luroth/decomposition lemma or use the resultant at this point.

* Direct reconstruction gives
  `gcd(P',Q')=s^2-2/3`, the two mixed values
  `y_+=(4/27,Y)` and `y_-=(4/27,-Y)`, and the normalization fibres
  `{sqrt(2/3),i/sqrt(3)}` and its negative.  The determinant tests give an
  `A2` cusp of type `(2,3)` plus a transverse smooth branch at each mixed
  value.  The endpoint fibre factorization is exact, so no third branch is
  hidden there.

* The resultant factorization has the claimed special factors and the
  squarefree, disjoint `U,W` factors.  The direct characteristic-zero
  evaluations at `s=0,...,40`, together with the total-degree bound `40`,
  certify the polynomial identity.  The simple `U(s^2),W(s^2)` roots give
  exactly six ordinary nodes; a multiple partner, tangency, or triple target
  collision would increase the corresponding resultant multiplicity.  The
  real-interval argument excludes `U,W` roots for `0<x<4/27`, so the later
  corridor has no unlisted punctures or collisions.

* At every finite point other than the two mixed values, the distinguished
  branch is smooth.  The actual local filling quotient by the other branch
  meridians is the smooth-branch complement `Z`, and the cyclic extension
  `(u,v)->(u^k,v)` (including `k=1`) has no retained prime in that orbit.
  Thus the local retained defects vanish there.  At a mixed point only the
  cusp-owned orbits can contribute to `Delta`.

* For the cusp branch, filling the transverse smooth branch gives the full
  ordinary cusp complement, with the meridional presentation
  `B3=<a,b | aba=bab>`.  Put `c=aba^{-1}=b^{-1}ab`.  The three elements are
  positive conjugate meridians and each pair generates `B3` (`b=a^{-1}ca`
  and `a=bcb^{-1}`).  On a nontrivial transitive orbit, the fixed sets of
  each pair are disjoint.  If `r_z` retained sheets are fixed by the chosen
  cusp meridian and `|O_z|=a_z+r_z`, with
  `a_z=alpha_z*f_z` the full missing degree in that orbit, then
  `3*r_z <= |O_z|` and hence `2*r_z<=a_z`.  This uses `alpha_z*f_z`, not
  merely a normal index, and also covers a one-sheet missing orbit separately
  (`r_z=0`).

* The local orbit decomposition and the global source ledger give
  `Delta_+ <= e/2`, `Delta_- <= e/2`, and
  `e+Delta_++Delta_-=mu-1`.  Since each mixed point has two branches,
  `n_+=1-e+Delta_-` and `n_-=1-e+Delta_+`.  Nonnegativity gives
  `Delta_+,Delta_->=e-1`; the reviewed complete-irreducible actual-source
  gate gives `e>=2`.  Therefore exactly

  ```text
  e=2,  Delta_+=Delta_-=1,  mu=5,  d=3,  n_+=n_-=0.
  ```

* The generic meridian is nonidentity by normal generation of the complement
  of a complete irreducible affine curve.  Its support is at most two, hence
  it is a transposition; connected normal conjugates generate `S5`.  The
  generic missing degree two then forces one missing prime with normal index
  `2` and residue degree `1`; two unramified missing sheets would give the
  identity meridian.  C/126 supplies its affine normalization `A1`, and the
  degree-one map to the curve normalization makes every finite local
  residue degree one.  The mixed orbits are therefore exactly `3+2`, with
  cusp orbit data `(a_z,r_z)=(2,1)` and smooth orbit data `(2,0)`; at each
  ordinary node there are two degree-two missing orbits and one retained
  singleton.

REPLACEMENT ARGUMENT: none required.  The only presentational repair is to
  state the polynomial-Luroth lemma (or move the nonzero-resultant
  birationality argument before the decomposition sentence).  It does not
  alter the scope or conclusion.

CONDITIONAL SUFFIX THAT SURVIVES: all of the exact degree-five source state,
including the `S5` action and the one `(alpha,f)=(2,1)` missing prime,
survives even if the Section 6 corridor were rejected.  It is not itself a
contradiction and must not be promoted as one.

UNNECESSARY DEPENDENCIES: Sections 1--4 do not use the rectangle corridor,
endpoint isotopy, infinity filling slopes, or the second parameter.  They do
use the actual connected source cover, C/126 branch separation/local orbits,
the smooth-branch cyclic extension, the original-source Euler identity, and
the complete-irreducible `e>=2` gate.

NON-CLAIMS: no exclusion follows from `mu=5` alone; no converse source is
constructed; no arbitrary complex parameter, reducible support,
special-infinity divisor, AB4 statement, or unrestricted JC2 statement is
proved.

REOPENING CONDITION: reopen A if the displayed parametrization is not the
complete reduced irreducible divisor, if the actual cover is not connected,
if C/126's branch-separated orbit ledger or the smooth-branch extension is
retracted, if the source Euler identity or the complete-irreducible
`e>=2` gate loses its hypotheses, or if a finite resultant/profile
multiplicity is changed.

## Verdict B — Sections 5--7 (direct rectangle-corridor exclusion)

VERDICT: PASS (scoped to either displayed parameter as a complete reduced
irreducible divisor of an actual Keller map).

REVIEWED SCOPE: all interval inequalities, the genuine moving rectangle
bundle in the target complement, exact based permutation equality, the
convex overlap with the mixed local ball, C/126 support separation, the
normal-generation conclusion, and complex conjugation to the second
parameter.

FIRST BAD BRIDGE: none.

EVIDENCE:

* For `0<x<c`, the three real roots of `w^2(1-w)=x` lie in
  `(-1/3,0),(0,2/3),(2/3,1)`.  Writing `t=u/v` gives the stated formulas
  and a strictly positive `dx/dt`, so `t` traverses the whole interval.
  The two factorizations for `R_v-R_u` and `R_v+R_u` have positive factors;
  the only potentially dangerous quartic is
  `(t-1)^2(10t^2+12t+10)+31t^2`.  The `J` polynomial is positive on
  `(0,1)` because its `(1+w)^13` transform has all positive coefficients.
  Hence `R_v>|R_u|` and `R_v>rho>0` exactly, not numerically.

* The rectangle `D_x` has strict clearance from all six curve punctures:
  the four central punctures are inside, the two outer punctures are outside
  the vertical edges, and the horizontal edges lie above the central
  punctures.  Section 1 shows there are no other points in the fibre and no
  collisions for this real interval.  On any compact `[x0,x1]` inside the
  interval, the strict inequalities give uniform clearance.  Rescaling and
  rounding the rectangles, then applying the elementary isotopy-extension
  argument to the four distinct moving punctures, gives an actual disk
  bundle over the interval in the target complement after those punctures
  are removed.  This is a genuine configuration isotopy, not a label-based
  endpoint isotopy.

* For small `x0`, the whole rectangle lies in a ball around `(0,0)` where
  the image curve is one smooth branch.  Its local complement has group
  `Z`, so all four positive fibre meridians have one exact permutation image
  `g`.  Transporting one basepoint and all four free meridians along the
  same configuration isotopy conjugates all images simultaneously.  The
  transported central-disk image is cyclic generated by `g`; therefore any
  positive meridian with a stem in `D_x1`, including one obtained after a
  braid of the four punctures, has image exactly `g`, not just a conjugate
  class.

* For `x1` sufficiently close to `c`, choose a genuinely small Euclidean
  ball `B_+` at `y_+=(c,Y)`.  Its vertical slice `E_+` contains precisely
  `Q(u),Q(v),Q(ib)`, while the negative triple is outside.  The height of
  `D_x1` eventually exceeds the slice height, its left edge is outside the
  slice, and the right edge cuts it.  Thus `D_x1 intersect E_+` is a convex
  overlap containing `Q(u),Q(ib)` but excluding `Q(v)`.  Small positive
  meridians around `Q(u)` and `Q(ib)` can be based at one point with stems
  entirely in this overlap.  They are consequently the same *based loops*
  considered in the central disk and in the local complement of `B_+`.

* The two based loops are meridians of the two distinct analytic branches
  (the cusp and the smooth branch) at `y_+`.  C/126 gives disjoint moved
  supports for the images of their branch-normal subgroups in the actual
  sheet action.  Since both based permutations are literally the same
  element `g`, its support lies in the intersection of two disjoint supports,
  so `g=1`.  This is an equality of permutations after common basing, not an
  equality merely of conjugacy classes.  A positive smooth meridian normally
  generates the complement of the complete irreducible affine curve, and
  connectedness/transitivity of the actual degree-`mu` cover then forces
  `mu=1`, contradicting the assumed `mu>1`.

* Complex coefficient conjugation sends `P` to itself and `Q_delta+` to
  `Q_delta-`; conjugating an assumed holomorphic Keller map preserves its
  nonzero constant Jacobian, proper/nonproper locus, and completeness of the
  divisor.  Thus exclusion for one member transports explicitly to the
  other.

REPLACEMENT ARGUMENT: none required.  The only care needed in reuse is to
  retain the common basing and the actual local ball; an abstract equality
  of puncture labels or meridian conjugacy classes would not suffice.

CONDITIONAL SUFFIX THAT SURVIVES: if a later audit rejects the corridor,
Verdict A and the exact degree-five `S5` residual survive unchanged; no part
of A was used to manufacture the rectangle contradiction.  The exact
algebraic interval separation also survives independently of the topology.

UNNECESSARY DEPENDENCIES: B does not need the `e=2`, `mu=5`, or `S5` degree
reduction.  It needs the finite profile/interval algebra, complete
irreducibility, the actual connected source action, and C/126 support
separation.  It uses no infinity cap, filling slope, or arbitrary source
realization.

NON-CLAIMS: this excludes only the two displayed complete irreducible
members under the stated actual-source hypotheses.  It does not classify
the complement group, prove a universal complex-family statement, exclude
reducible supports or special-infinity divisors, establish AB4, or solve
JC2.

REOPENING CONDITION: reopen B if the real interval has an unaccounted
collision, if rectangle boundaries cannot be kept disjoint from the curve,
if the punctured-rectangle family cannot be trivialized with one transported
basepoint, if the endpoint overlap is not an actual convex subset of one
local ball, if the two loops are only conjugate rather than the same based
loops, if C/126's moved-support separation is unavailable, or if the curve
is not the complete irreducible nonproper divisor. Any of these failures
would leave the degree-five residual in Verdict A without an exclusion.

## Algebra and hostile-control replay

The frozen author checker was replayed from the repository root:

```text
python3 -B research/frontier-prompts-20260921/INFINITY-CORE/complex-exceptions-source-8bc51d49-astra/check_complex_exceptions.py
```

It returned

```text
PASS_EXACT_ALGEBRA_AND_BOUNDED_ACTION_CONTROLS
checks=730, direct_exact_resultants=41,
transitive_B3_pairs_through_degree_5=207,
finite_profile=six nodes; two A2-plus-transverse-smooth points,
source_degree_residual=[(2,1,1,5)]
```

I also independently rewrote the essential identities and finite controls
in an ephemeral no-write script.  It returned
`PASS_INDEPENDENT_HOSTILE_REPLAY`, 18 exact checks, and the same 207
transitive `B3` pairs.  It checked the mixed fibres, projection interval,
both outer-minus/plus factorizations, the positive-coefficient `J` transform,
the `B3` pair-generation/fixed-set argument, the non-braid two-generator
half-bound counterexample, the higher-cusp `2>3/2` negative control, the
unique ledger survivor, and coefficient conjugation.  These controls verify
algebra and finite permutation claims only; the two topological/source
bridges above are the independent review, not checker output.

No files outside this review directory were edited, and no commit or push was
made.
