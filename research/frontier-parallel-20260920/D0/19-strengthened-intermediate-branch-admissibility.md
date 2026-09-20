# D0-19: strengthened affine branch admissibility for any intermediate constructor

2026-09-20. **AUTHOR-PROOF adapter using classical published Keller
nonproperness theorems; fresh Luna applicability review required.**

This packet strengthens the branch-curve filter of D0/15. It does not claim
historical novelty for the imported theorems and does not close JC2.

## 1. Classical inputs

For a polynomial Keller map F=(P,Q):A2->A2 over C, the nonproperness set
S_F, if nonempty, is an algebraic curve. Classical results of Jelonek and
Nguyen Van Chau give, after the standard generic source-coordinate choice
making P,Q monic in y:

1. every irreducible component of S_F is polynomially parametrized;
2. every such component has one place/point at infinity;
3. if deg P=K d and deg Q=K e with gcd(d,e)=1, a component has a
   polynomial parametrization
       xi -> (A xi^(m d)+lower, B xi^(m e)+lower);
4. no irreducible component is a smooth embedded affine line A1 for a
   noninvertible Keller map.

Primary references to verify before promotion:
- Z. Jelonek, *The set of points at which a polynomial map is not proper*,
  Ann. Polon. Math. 58 (1993), 259--266.
- Nguyen Van Chau, *Note on the Jacobian condition and the non-proper value
  set*, Ann. Polon. Math. 84 (2004), 203--210, especially Theorem 1 and its
  consequence for the unique point at infinity.
The degree-ratio statement is also recorded in Chau's earlier work cited
there. This packet imports only these stated consequences.

## 2. Intermediate branch theorem with the stronger conclusion

Let

    K=C(P,Q) subset E subset L=C(x,y)

be a finite intermediate field of an actual polynomial Keller map. Let Z_E
be the normalization of A2_target in E, and let B be an irreducible finite
target branch divisor of Z_E->A2.

D0/15 proves B is contained in S_F: over A2\S_F the original map is finite
etale, hence its normalization in L is unramified, and ramification indices
multiply down the tower L/E/K.

Since S_F is a curve and B is a closed irreducible curve, B is an irreducible
component of S_F. Therefore B must satisfy ALL four classical conditions in
section 1, not merely polynomial parametrizability.

**Theorem SBA.** Every finite affine branch curve produced by an intermediate
field of a hypothetical noninvertible plane Keller map must simultaneously:

- admit a nonconstant polynomial parametrization;
- have exactly one point at infinity on its projective normalization/image
  in the stated Keller coordinates;
- obey the exact parametrization degree ratio d:e of the Keller coordinates;
- be singular as an affine plane curve.

A candidate violating any one condition cannot embed as that intermediate
field in a polynomial Keller source.

This is a necessary condition only. Singular polynomial curves such as cusps
can satisfy every item.

## 3. Exact controls

### Smooth-line rejection

Any constructor whose actual intermediate branch image is a line

    alpha p + beta q + gamma=0

is impossible for a noninvertible Keller source. Polynomial parametrizability
alone would not reject it; the smooth-A1 condition does.

### Cusp survival

The D0/17 outer map

    v=p(t^3-3pt)

has nontrivial branch image

    (p,v)=(t^2,-2t^5),  v^2=4p^5.

This curve is singular, polynomially parametrized and has one point at
infinity. Thus SBA deliberately does NOT reject it on those three geometric
grounds. D0/17 instead excludes the constructor by the literal P-divisor
valuation when the pole depth is not divisible by three; D0/18 describes the
remaining unit-power condition when it is divisible.

This is a mandatory control against treating SBA as sufficient.

### Degree-ratio screen

If a proposed intermediate branch has primitive polynomial parametrization
(alpha(t),beta(t)) with degrees (r,s), then in fixed Keller target coordinates
it can occur only if

    r:s = deg P:deg Q

after reduction by their common gcd in the theorem's normalization.

A target automorphism changes both the coordinate degrees and the displayed
branch parametrization, so the comparison must be made in the SAME target
coordinates. It is invalid to normalize one side without transporting the
other.

## 4. Constructor protocol

Before developing any new D0 finite-intermediate-field ansatz:

1. compute the actual finite field E/K and its affine branch divisor;
2. prove the critical/ramification curve maps with the claimed degree to the
   target branch image;
3. reject immediately if the branch image has positive genus, a nonconstant
   unit, more than one point at infinity, smooth A1 type, or the wrong Keller
   degree ratio;
4. only then spend effort solving the full constant-bracket/Jacobian equation.

This strictly strengthens D0/15's early admissibility screen and prevents
repeated work on geometrically impossible outer maps.

## 5. Boundary and next live constructor

SBA does not exclude singular one-place polynomial curves with the correct
degree ratio. The cusp family is an explicit survivor of the geometric screen,
and D0/17--18 show why source-divisor arithmetic must then be checked.

The remaining materially different construction target is therefore an
intermediate cover whose branch curves pass SBA AND whose source-divisor
Newton polygon has integral balanced pole depths without forcing a constant
unit-power contradiction. No such full Keller pair is supplied here.

## 6. Fresh-Luna obligations

1. Recheck D0/15's inclusion B subset S_F and why a closed irreducible curve
   subset of S_F is a component.
2. Verify the exact hypotheses and coordinate normalization of the Nguyen
   degree-ratio and one-point-at-infinity theorem from the primary paper.
3. Verify the smooth-A1 exclusion and distinguish it from mere rationality.
4. Replay the cusp control and confirm that it passes the geometric screen.
5. Keep target-coordinate changes synchronized on both degree ratios and branch
   parametrizations.

Executed: live literature lookup, exact adapter reasoning, and GitHub
synchronization. Not executed: CAS, Lean, repository gate, or independent
review.
