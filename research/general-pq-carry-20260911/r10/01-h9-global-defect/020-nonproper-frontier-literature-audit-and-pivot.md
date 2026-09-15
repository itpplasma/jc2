# Normalization fallback reaches the classical nonproper-value frontier

Status: SOURCE AUDIT / ROUTE PIVOT. No theorem is promoted here.
Decision: PIVOT away from using nonproperness alone as the missing H9
contradiction; retain note 018 as a necessary global consequence.

## 1. Primary-source comparison

Checked against Nguyen Van Chau, *Note on the Jacobian condition and the
non-proper value set*, Ann. Polon. Math. 84 (2004), 203--210,
DOI 10.4064/ap84-3-2, arXiv:math/0305088, Theorem 1 and Corollaries 1--2.
At the theorem's stated normalization

    deg P=K*d, deg Q=K*e, gcd(d,e)=1,

with both components made monic in a generic source y-coordinate, every
irreducible component of the nonproper value set of a nonsingular polynomial
map has a polynomial parametrization whose two leading degrees have ratio
d:e. The whole nonproper value set, if nonempty, has one point at infinity.
The paper also identifies it by the leading coefficient R_0(u,v) of the
source resultant and records the common leading binomial direction of R_0.

For the H6/common-power situation the relevant degree ratio is m:n at the
scope where the actual global degrees are K*m,K*n. Thus the cusp direction
selected by the one global defect

    Q^m-Lambda*P^n

is the SAME exponent direction already permitted for nonproper components.
The scalar coefficient must be transported from the actual leading forms;
no OCR-level coefficient convention from the literature is imported.

The second checked source, Nguyen Van Chau, *Two remarks on non-zero constant
Jacobian polynomial maps of C^2*, Ann. Polon. Math. 82 (2003), 39--44,
DOI 10.4064/ap82-1-4, Theorem 1, relates exceptional values of a coordinate to
vertical/horizontal tangencies of local branches of the exceptional set. It
does not say that every finite intersection with the selected cusp is
forbidden.

## 2. Consequence for the present fallback

Corrected note 018 proves that a terminal contact yields a finite point of the
nonproper value set on the selected target cusp. The cited literature allows
nonproper branches with exactly the same m:n asymptotic direction. Therefore

    terminal contact => finite nonproper cusp point

does NOT contradict the known global geometry by itself.

In particular the following would be circular or false and are blacklisted:

- nonproper value => globally omitted target value;
- nonproper set nonempty => contradiction (this is essentially the open JC
  frontier);
- the selected cusp must equal an irreducible component of the nonproper set;
- sharing the unique point/direction at infinity forbids finite intersections;
- the geometric degree divides the degree gcd.

Target translations do not help alone: they preserve the terminal radial top
contact, but a fixed nonproper curve can meet every translate of a curve with
the same infinity direction without being equal to it.

## 3. What remains useful

The normalization route supplied two genuinely global inputs unavailable to a
contact-only proof:

1. the exact normalized defect curve is the étale cusp pullback (note 016);
2. every terminal contact forces a componentwise missing finite cusp parameter,
   hence a finite nonproper value (corrected note 018).

These can be reused only if the literal H6/U1 marks give an additional
restriction on the nonproper component, its punctures, or its monodromy.
No such restriction has yet been proved in this lane.

## Next action

Return to the exact finite marked-defect criterion of note 013 and search for
a coefficient-ring obstruction that uses the opposite endpoint/inverse source
marks, with the normalization facts as hostile/global controls rather than as
a substitute for the marked incidence equations.
