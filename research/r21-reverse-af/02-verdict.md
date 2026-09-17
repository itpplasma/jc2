# Verdict: reverse-A_f reconstruction, first layer obstructed at one RNS corner

17 September 2026. Status: **OPEN, EXACT-COMPUTATION-SCOPED for every
numbered claim below**. Checker: `check_reverse.py`, 28/28 independent
checks PASS (`verification.json`). This lane is, and remains, a BOUNDED
counterexample-search lane, never a proof route: nothing here proves or
disproves JC2, and nothing here should be read as excluding the
`(72,108)` shape in general.

## 1. What is established

For the shape `(deg P, deg Q)=(72,108)`, i.e. `(g,r,s)=(36,2,3)`
(`00-shape-selection.md`), with the simplest nontrivial Chau normal form
`R_0(p,q) = C(A^3p^3-B^2q^2) + c_20p^2+c_11pq+c_10p+c_01q+c_00` at `M=1`
(`01-first-layer.md` section 1):

1. The leading-order match between the RNS ansatz's shared monomial `H`
   and CHAU04-LEAD's `P_top^s = const * Q_top^r` relation is automatic --
   not a real constraint, verified in general (no computation needed
   beyond total-degree counting on the RNS rectangle).
2. At the tractable RNS corner `H=x^35y^1` (`a=35,b=1,g=36`), EXACTLY
   computed, exact arithmetic throughout:
   - the pure pair `(H^2,\beta H^3)` gives `J=0` identically and
     `Res_y(P-p,Q-q)=(q^2-\beta^2p^3)x^210` -- the `M=1` leading form with
     `c_ij=0`, confirming section 1's normal form concretely, but flagged
     explicitly as NOT a candidate (mandatory control, section 4);
   - confining `U,V` to the top y-slice (needed to keep `R_0` in this
     shape -- verified for a genuine 5-parameter family, not one monomial)
     forces `y^2 | P`, `y^3 | Q`, hence `J(P,Q)\equiv 0` along the whole
     line `y=0` -- a clean, degree-independent argument, true for any
     `a,b` and any `r,s>=2`, not just this corner;
   - every one of 5 representative RNS-allowed monomials breaking that
     confinement (needed to have any chance at `J=const`) pushes the
     resultant's x-degree above 210 and collapses the new leading term to
     a monomial in `p` alone, `q` alone, or neither -- never the required
     mixed `(p^3,q^2)` pair.

So **at this one corner of the RNS family, and against these specific
tested perturbation directions, the first nontrivial compatibility layer
is obstructed**: no tested move keeps `R_0` in Chau's shape while also
allowing `J=const`.

## 2. What is NOT established (scope, read literally)

- **Only one point of the `(a,b)` family was computed exactly**
  (`a=35,b=1`), chosen because it is the only corner where the resultant
  is tractable at the real target degree without a giant elimination. The
  divisibility argument (item 2, second bullet) is general in `a,b`; the
  "5 monomials all degenerate" finding (third bullet) is **not** shown for
  other `(a,b)` splits of `g=36`, nor for combinations of several
  simultaneous perturbations, nor for perturbations that mix a top-slice
  term with a non-top-slice term at tuned relative coefficients (only two
  such combinations were tried, both still degenerate -- not exhaustive).
- Nothing here rules out that some *other* corner of the RNS family, or a
  shape outside the RNS ansatz altogether (Chau's theorem constrains `A_f`,
  not `(P,Q)` directly -- RNS is this repo's own standing search ansatz,
  not a consequence of the imported literature), reconstructs `R_0` with
  `M=1` and genuine `J=const`.
- The Jelonek-bound check (`01-first-layer.md` section 1) is conditional on
  `mu`, which is not computed or bounded independently anywhere in this
  note; it is reported as a plausibility check only.
- `g=18,(r,s)=(2,7)` and `g=25,(r,s)=(2,5)` (the two runner-up shapes) were
  not attempted at all.

## 3. Honest accounting

One exact full reconstruction (an actual `(P,Q)` with verified `J=const`
and `A_f` matching a prescribed nonempty `R_0`) would be terminal for JC2
and is not what this note produces or attempts. What this note produces is
a **failed system at the first layer, at one point of the search space**:
a real obstruction, cheaply and exactly verified, that narrows where a
successful reconstruction (if one exists) would have to live -- namely
away from top-slice-confined RNS perturbations and away from the 5 tested
single-monomial escapes. Ten more failed systems at other `(a,b)` corners
would be exactly that: ten more failed systems, not a theorem. No claim is
made that the RNS ansatz itself is exhausted, or that `(72,108)` is
excluded.

## 4. Discipline check (task-mandated)

- Identity map: `J=1`, `A_f` empty -- verified (checks A1-A2).
- A degree-4 composed shear automorphism: `J=1`, `A_f` empty -- verified
  (checks A3-A4).
- The one near-candidate this note actually touches (the pure monomial
  pair `H^2,\beta H^3`) was checked for `J=0` by direct differentiation
  *before* any claim was made about its resultant shape (check B1, then
  B2-B4) -- and is explicitly reported as not a candidate, per instructions.
- No configuration in this note claims `J(P,Q)` = nonzero constant AND a
  matching nonempty `A_f` simultaneously; none was found to satisfy both.
