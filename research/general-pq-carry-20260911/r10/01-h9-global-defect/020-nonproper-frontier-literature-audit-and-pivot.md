# Nonproper-value literature audit after compactification refutation

Status: SOURCE AUDIT / ROUTE PIVOT. No theorem is promoted here.
Decision: PIVOT back to the complete marked incidence. Note 018 is REFUTED and
is not retained as a necessary consequence.

## 1. Primary-source comparison

Checked against Nguyen Van Chau, *Note on the Jacobian condition and the
non-proper value set*, Ann. Polon. Math. 84 (2004), 203--210,
DOI 10.4064/ap84-3-2, arXiv:math/0305088, Theorem 1 and Corollaries 1--2.
At the theorem's stated normalization

    deg P=K*d, deg Q=K*e, gcd(d,e)=1,

with both components made monic in a generic source y-coordinate, every
irreducible component of the nonproper value set of a nonsingular polynomial
map has a polynomial parametrization whose leading coordinate degrees have
ratio d:e. The whole nonproper value set, if nonempty, has one point at
infinity. The paper also identifies it by the leading coefficient of the
source resultant and records the common leading binomial direction.

The second checked source, Nguyen Van Chau, *Two remarks on non-zero constant
Jacobian polynomial maps of C^2*, Ann. Polon. Math. 82 (2003), 39--44,
DOI 10.4064/ap82-1-4, relates exceptional coordinate values to tangencies of
local branches of the exceptional set. It does not provide the missing
positive-contact exclusion.

## 2. Why this lane is not currently load-bearing

Hostile review of notes 016--018 found that a surjective nonproper étale curve
map may have compactification ramification at removed finite points while a
companion unramified sheet still hits the same branch value. The exact control

    A^1\{1,-1} -> A^1,   z |-> z^3-3z

is étale and surjective. Therefore terminal radial valuations do NOT by
themselves produce a finite nonproper target value.

Even if such a nonproper cusp point were produced by an additional argument,
the cited literature permits nonproper branches with the same m:n asymptotic
direction as the global defect cusp. Nonproperness alone would still not be a
contradiction.

The following shortcuts are blacklisted:

- finite compactification branch point => branch value omitted by affine map;
- componentwise missing point => target value globally omitted;
- nonproper set nonempty => contradiction;
- selected cusp must be a component of the nonproper set;
- same point/direction at infinity forbids finite intersections;
- geometric degree divides the degree gcd.

## 3. What remains valid from normalization fallback

Only:

1. the complete global defect curve has normalization
   `Spec C[x,y,s]/(P-s^m,Q-mu*s^n)` and this normalization is étale over
   `A^1_s` (corrected note 016);
2. a terminal B-root gives an original boundary valuation with s polar and y
   vanishing after the exact radial-cover ramification quotient (note 017);
3. the divisor of y requires compensating poles elsewhere, with all companion
   points over their s-values retained.

These are global controls, not an emptiness theorem.

## Next action

Return to the finite marked-defect criterion of note 013 and the complete
source/Poisson incidence. Search for a coefficient-ring obstruction using the
opposite endpoint and literal inverse source marks. The normalization theorem
is kept only as a consistency test against any proposed all-fibre argument.
