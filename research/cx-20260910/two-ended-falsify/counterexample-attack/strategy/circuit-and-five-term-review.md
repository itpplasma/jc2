# Independent circuit and minimal five-term applicability review

**Verdict: PASS for the mathematical statements reviewed below.** This is
not a review of a subsequently written search implementation, of its timeout
handling, or of unexamined solver certificates. No historical novelty or
JC2 result is asserted.

Controller-supplied base: 0b3f3cddc3ff7d817f3b9d1aaeefa709d30351db.
Exact reviewed circuit-bound.md SHA-256:
78f00cdf83ab8fbf946be2f7c66faf8fd90b5c13bfbd887c742db4c13e5b4293.
The controller must retain its corresponding worktree patch digest at
integration. This worker used no git operations.

## Circuit proof audit

1. The two matrices serve different purposes. Direct differentiation gives
   the displayed affine equations with columns (A,B),(r,s),(u,v), whereas
   the monomial image uses (A-1,B),(r-1,s),(u-1,v). Both formulas check.

2. With exponent rank two, the signed minors give an integer kernel vector;
   division by their gcd is necessary. The resulting primitive relation
   defines the image torus exactly over C. Finite-index power maps of C*
   are surjective, so there is no additional lattice-index exclusion.
   Conversely, the unreduced relation alone allows extra translated tori
   and cannot safely certify a source critical point.

3. The saturation formula is correct. A root at a coordinate-zero parameter
   has multiplicity at most deg F, so gcd(F,Z^(deg F)) removes it completely.
   Identically zero F, nonzero constant F, and identically zero coordinate
   functions must be treated separately as the note specifies. Actual
   cancellation in the leading coefficient must precede degree counting.

4. The exceptional-value argument is correct for nonconstant R. A finite
   nonzero fiber can be lost only at a deleted finite parameter of zero
   combined charge, or at infinity when the total charge is zero. At most
   three finite coordinate roots exist. Counting charged versus uncharged
   roots gives at most two possible exceptional values. These are values
   of kappa=c^(q1)d^(q2), not at most two coefficient pairs (c,d). An
   exceptional kappa still needs the residual saturation check. The
   constant-R case is separate and is handled correctly.

5. The worked example checks exactly: the minor vector is (-12,-39,75),
   its primitive reduction is (-4,-13,25), and the supplied line solves
   both gradient equations. Its coordinate roots are -5/8,5,0. The circuit
   polynomial has degree 25, with nonzero values at all three deleted
   parameters for every nonzero kappa. Thus this entire example family has
   a torus critical point, independent of any mate degree bound.

6. The rank degeneracies check. Gradient rank one is inconsistent with the
   specified right side when B!=0. In the target rectangle its source
   exponents are on the primitive (4,5) ray, so the independent diagonal
   exclusion applies. Exponent rank one reduces to a one-variable Laurent
   monomial map, with the stated nonzero-root gcd criterion. The target
   rectangle forbids this rank-one case because (31,40) is primitive and
   only the excluded x and top columns are possible. An identically zero
   gradient-line coordinate gives no torus critical point and must not
   trigger a false exclusion.

As a separate behavioral check, six allowed small-support examples were
compared with direct Groebner calculations of the original ideal
(P_x,P_y,zxy-1). Five rank-two examples have torus critical points; the
allowed example P=x+x^4y^5+x^2+x^3 has none, agreeing with its identically
zero U coordinate. These checks support the reduction independently of
the abstract torus argument; they do not exhaust exponent supports.

## Minimal five-term family

Retain exactly three distinct lower support points in [0,31] x [0,39],
excluding the constant and fixed x, with nonzero coefficients, in addition
to the fixed terms x+x^32y^40. The rectangle includes axes; calling all of
these points strictly interior in the geometric sense would be misleading.

The previously checked line theorem implies that a counterexample must
have a pure-x term of degree at least two and a pure-y term of degree at
least two. With three lower terms, name these c x^r and d y^s, r,s>=2.
If the third term has y exponent other than one, then P_y(x,0)=0. The
polynomial P_x(x,0) is nonconstant: c r x^(r-1) remains, and an additional
distinct pure-x term cannot cancel that monomial. Its constant term is
one, so it has a nonzero complex root. That point on y=0 is a critical
point of P, excluding every mate.

Therefore the only cases not already excluded by these arguments are

    P=x+x^32 y^40+c x^r+d y^s+e x^u y,
    2<=r<=31, 2<=s<=39, 0<=u<=31,
    c,d,e in {-1,1}.

The three roles distinguish the lower monomials uniquely, even when u=0;
the y-linear term then differs from the pure-y term of degree s>=2.
There is no permutation divisor in the count:

    30*38*32*8=291,840 cases.

## Axis gradients for the surviving family

On y=0 the derivatives are

    P_x=1+c r x^(r-1),       P_y=e x^u.

If u=0 the second derivative is nonzero everywhere. If u>0 it vanishes
only at x=0, where the first derivative equals one. Thus no point on
this axis is critical.

On x=0, for u=0 or u>=2 the first derivative is identically one. For
u=1 the two derivatives are

    P_x=1+e y,              P_y=d s y^(s-1).

Their zero sets are disjoint: the second vanishes only at y=0, where the
first is one. Hence every one of the 291,840 cases passes both axis-gradient
checks. This remains true for arbitrary nonzero complex c,d,e.

The 256-case pilot r=s=2, u=0,...,31, and all eight sign choices is a
well-defined subset of this genuinely unexcluded-by-these-gates family.
It is not evidence that any case has no torus critical point or admits a
Keller mate. Absence of a critical point is only a necessary condition;
the polynomial mate equations and any inverse-degree test remain separate.
Timeouts must remain unresolved, and no finite mate rectangle may silently
be promoted to an all-degree exclusion.
