# Counterexample anatomy: scoped intake and corrected uses

10 September 2026. Mathematical reading and independent exact recalculation;
not an independent audit of the complete external projects. No external code,
proof prose, tests, or documentation is copied or ported. The original map,
its formulas and published results are attributed below. Public accessibility
is not assumed to be a reuse licence. All local proof text and implementation
are newly written. No historical novelty claim is made.

## Sources actually inspected

1. Shuhong Gao, arXiv:2608.00222v1, submitted 31 July 2026,
   *Counterexamples to the Jacobian conjecture in dimensions greater than two*.
   Read the HTML, particularly Section 3.4, Theorem 3.4, and Appendix A.1:
   https://arxiv.org/html/2608.00222v1 . The original example, tangent-sweep
   explanation, fiber stratification and missing curve are public material,
   not discoveries of this repository. The source attributes the original
   announcement to Alpoge on 19 July 2026, Gallagher's family to 20 July,
   and Speyer's explanation to 23 July.
2. `jonburchel/jacobian-anatomy`, `NOTE.md`, content blob
   `ce1ed03c87b03e8e764694fbf7c08eea455ed07f`, especially Sections 4--5:
   https://github.com/jonburchel/jacobian-anatomy/blob/main/NOTE.md .
   The inspected note already gives a cubic fiber equation, S3 monodromy,
   special sheets and a missing curve. Its larger conjectural consequences
   and whole implementation were NOT adopted. Its 20 July announcement date
   differs from Gao; use the primary-source chronology above.
3. `dasjoms/jacobian-conjecture-counterexample-exploration`, commit
   `0c1e285c9ea8c433629c6ab31011c6ed9fecec3f`, README and
   `jacobian_missing_braid.md`, Section 2:
   https://github.com/dasjoms/jacobian-conjecture-counterexample-exploration .
   Read for the weighted one-channel obstruction and its scope. The README
   separates later releases from retained early exploratory notes. The
   advertised arbitrary-family surjectivity results have NOT been audited or
   used here; they are not needed for the bridge test.
4. D. Fong & Fable, *The State of the Jacobian Conjectures*, public HTML
   marked 23 July 2026 v2:
   https://jacobianconjectures.com/jacobian/note/ .
   The page says its PDF is canonical. The PDF fetch failed in this run;
   the criticism below is of the inspected HTML, not a claim about an
   inaccessible PDF. No theorem from the whole note is assumed as input.

Internal sources read at main `31fe322258ba3a2e2609c421e3757886eb019e30`:
`docs/control-normalization.md`, `docs/obstructions.md`, the signed-weight
packet, the scalar-tail packet and the current PLAN. The concurrent commit
31fe322 already corrected the counterexample's branch divisor and the simple
Euler/budget proposals. This packet preserves that work rather than claiming
its rediscovery as a breakthrough.

## The useful public anatomy, rechecked at the exact scope needed

For the published map F=(a,b,c), set t=y+1/x in the source function field.
The existing internal normalization calculation gives

    g(t)=c*t^3-2*t^2+b*t-2*a=0, g'(t)=2/x,
    Delta=4*b^2-4*c*b^3-64*a+72*a*b*c-108*a^2*c^2.

The new checker recalculates these identities and det DF=-2 from the original
three polynomials. Its discriminant checks give

    disc_t(g)=Delta,
    disc_a(Delta)=-64*(3*b*c-4)^3.

Over C(b,c), the latter is not a square. The quadratic Delta is primitive
as a polynomial in a over C[b,c], hence irreducible. The cubic g is
irreducible over C(a,b,c), by its primitive linear dependence on a. Therefore
its splitting-field group is S3, not a cyclic group. This is a verification
of public/internal mathematics, not a new group computation claimed for JC2.

The published scaling action is also rechecked:

    F(lambda^(-1)x,lambda*y,lambda^2*z)
       =(lambda^2*a,lambda*b,lambda^(-1)*c).

It CHANGES the generic target. Equivariance is not a fixed-target deck action.
This is precisely the distinction needed in the coefficient-cover attack.

The source identity

    (-Delta/4)*x^3+(4-3*b*c)*x-2*c=0

immediately excludes the target curve

    (a,b,c)=(4/(27*c^2),4/(3*c),c), c!=0:

it would give -2*c=0. The missing curve is already in Gao and the external
anatomy work. A genuine finite-target escape is, for b->0,

    (x,y,z)=(2/b,-b/2,5*b^2/4-b^3/8),
    F(x,y,z)=(0,b,1).

This supplies an actual source valuation with finite target, unlike an
unmarked coefficient pole.

## Two external claims that must not be imported literally

**Cyclic complement/monodromy.** The inspected Fong HTML Section 4 asserts
that the known nonproperness set lies in a hyperplane and the target
complement has cyclic fundamental group. That cannot describe this map.
Its actual branch divisor is the irreducible non-linear hypersurface Delta=0
(as in internal control-normalization and the concurrent CX computation),
and the connected generic cover has S3 monodromy. A cyclic fundamental group
cannot have the noncyclic S3 monodromy quotient. The explicit scaling action
above does not repair this assertion, because it moves the target.

**Unqualified one-channel corollary.** For

    F=(A(xy)/x^m,B(xy)/x^n)

direct chain rule gives

    det DF=x^(-m-n)*(n*A'*B-m*A*B').

A nonzero constant is impossible when m+n!=0. With m=-1,n=1,A=1,B(w)=w,
the same form is the identity (x,y), with determinant one. Thus an
unqualified claim for all m,n is false. The weighted-recipe application
m=2,n=1 survives. This is consistent with the correction flagged in the
external README; it is not a refutation of the correctly scoped result.

For the actual residual plane pair, Ahat and Bhat depend on x as well as w.
The additional term x(Ahat_x Bhat_w-Ahat_w Bhat_x) is present in the full
Jacobian equation. The single-channel obstruction does not delete it.

## An eliminant discriminant is not automatically the branch divisor

The external y-coordinate cubic is

    m(Y)=2Y^3-3bY^2+18aY+27a^2c-18ab+b^3.

Its discriminant is 729*a^2*Delta. The extra a^2 is not an extra branch
divisor. At (a,b,c)=(0,1,0), Delta=4 yet m has a double root Y=1.
There are three distinct original source points above this target:

    (0,1,-4), (-2,1,2), (2,-1/2,5/4).

The first two merely have the same y-coordinate. All three images are
rechecked. One must pass to the actual finite normalization, not mistake a
bad primitive-coordinate presentation for geometric ramification. This
warning applies equally to attempts to read Keller monodromy off a
coefficient resultant without an explicit comparison.

The retained input is therefore the verified finite-normalization/fiber
anatomy. Broad novelty, affiliation, automated-verification, and priority
claims from exploratory sites are not mathematical premises of this packet.
