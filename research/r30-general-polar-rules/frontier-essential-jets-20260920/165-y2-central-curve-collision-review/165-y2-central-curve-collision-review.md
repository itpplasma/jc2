# Y2 central-curve collision and horizontal-specialization review

20 September 2026. **PASS WITH SCOPE.** This is a fresh Luna Max audit of
central-curve-collisions-and-horizontal-specialization.md. It checks the
exceptional horizontal-degree calculation, the source-branch collision
argument, and the specialization bookkeeping. It does not review or
promote the root-normalizer/source-chart adapter inherited from note 02.

## Frozen inputs

Observed checkout: main@9b3ed3380140fe2a10e8de64225b71eb356ed5ca.

| input | SHA-256 |
|---|---|
| central-curve-collisions-and-horizontal-specialization.md | 4638753aa0422ac815e243e93380161542b06c43ed2591b41a86cd5e44ac677e |
| 03-horizontal-degree-and-common-source-survivor.md | de6c50fd932f775450e88a03a153e0cd33332c2ab4d3dabab05e388436f8dfd6 |
| 02-polynomialization-kummer-and-boundary-points.md | 35a6bedd959df8f87eb7643da05574b7ad1b98b06d3bdcf2264c2f23160908f3 |

No checker is supplied. The result below is an independent algebraic and
local-analytic reconstruction; no PLAN, proof graph, route ledger, or frozen
registry was edited.

## Verdict and theorem-level results

The note's new collision theorem is correct at the explicit chart scope:

For fixed s and a root of unity zeta with zeta^m=zeta^(n_s)=1, if the
source difference
Delta(z)=phi_s(z)-phi_s(zeta z) is nonzero, then it is a single Laurent
monomial. Equivalently, at most one supported exponent is nondivisible by
the order of zeta.

The horizontal specialization statements also pass:

- every slice has a nonconstant polynomial image normalization
  h_s=a_s z^(n_s)+b_s with 1<=n_s<=e;
- g_s divides n_s;
- for s=0, h=gcd(m,n_0)>g implies exactly one exceptional support
  exponent, with gcd(h,r_0)=g;
- in the displayed m=2,e=4,phi=z^(-3)+z example, every n_s is odd and
  n_s in {1,3};
- the coefficient-gcd formula for n_s and finiteness of exceptional s
  are valid for a supplied polynomial G.

These are filters on an already supplied same-source chart. They do not
exclude the surviving n_s=1 class or establish an endpoint contradiction.

## 1. Slice normalization

For fixed s, G_s(z)=G(z,s) is polynomial in z. It cannot be constant:
if both z-derivatives vanished identically, the specialization of
J(G_1,G_2)=-m z^(e-1) would vanish. The one-variable image normalization
therefore has a polynomial generator h_s, since the two coordinate
polynomials have only z=infinity as a pole. Writing

    C(G_1(z,s),G_2(z,s))=C(h_s(z))

and differentiating gives h_s' dividing the specialized Jacobian. Hence

    h_s'=c z^(n_s-1),     h_s=a_s z^(n_s)+b_s,
    1<=n_s<=e.

This does not assume that n_s equals the generic horizontal degree.

The reduced source curve has function field C(z^(g_s)), where
g_s=gcd(m,support(phi_s)). The reason is stronger than just comparing
automorphism groups: the first coordinate z^(-m) makes the generic fiber
a subset of the finite mu_m-orbit zeta z; its generic stabilizer is exactly
mu_(g_s). Thus the map z -> (z^m,phi_s(z)) has degree g_s, and the
inclusion C(z^(g_s)) in C(z^m,phi_s) is an equality by degree. This also
justifies g_s|n_s. The two ends are missing because x has a pole at zero
and phi_s has a positive highest exponent at infinity. Adjoining z^(-1)
using x and then the highest positive term of phi_s shows the map from C*
to the reduced curve is finite.

## 2. Collision theorem

Suppose Delta is nonzero and has a root a in C*. Then

    gamma_s(a)=gamma_s(zeta*a)

is an equality of points in the original polynomial source A2. Since zeta
is not in the stabilizer mu_(g_s), the two parameters represent distinct
points of the normalization of the reduced source curve, hence distinct
source branches at that point.

On the other hand h_s(zeta*a)=h_s(a), because zeta^(n_s)=1. Since a is
nonzero, h_s' is nonzero at both parameters. The two source branches are
therefore sent by the same normalized target parametrization
(A_s(h_s),B_s(h_s)) to the same target curve germ. This conflicts with
the fact that F is a local analytic isomorphism at every finite source
point (J(P,Q)=1): a local isomorphism preserves the distinct-branch
decomposition of a reduced curve germ.

Thus Delta has no root in C*. Multiplying by a power of z gives a
polynomial with nonzero constant term. A nonconstant such polynomial over
C has a nonzero root, so Delta is a monomial. The argument does not assume
global injectivity and does not confuse target-branch collisions with the
source equality, which is explicitly supplied by Delta(a)=0.

## 3. Arithmetic consequences

For s=0 and h=gcd(m,n_0), use a primitive h-th root in the collision
theorem. Every supported exponent not divisible by h contributes a
nonzero term to Delta. Therefore there is at most one such exponent. If
h>g, at least one exists by the definition of g, so there is exactly one.
All other exponents are divisible by h, and hence

    gcd(h,r_0)=g.

If every candidate h>g has at least two nondivisible support exponents,
then h cannot exceed g and therefore gcd(m/g,n_0/g)=1. This is correctly
stated only as a conditional support consequence; one-term jets are not
covered by it.

For s nonzero, the support includes M=m+e. If g=1 and
h_s^*=gcd(m,n_s)>1 failed to divide e, then h_s^* would fail to divide M
and at least one exponent of phi (otherwise gcd(m,support(phi)) would be
at least h_s^*). This gives at least two exceptions to the primitive
h_s^*-root collision test, a contradiction. Hence h_s^*|e. The remaining
one-exception statement follows in the same way. This is a statement about
h_s^*, not an unsupported assertion that every special n_s divides e.

## 4. Explicit m=2 control

For phi=z^(-3)+z and M=6,

    x=z^(-2), y=z^(-3)+z,      x y^2=(x^2+1)^2.

The roots z^4=-1 give the two pairs z,-z mapping to the distinct source
points (x,y)=(i,0) and (-i,0). The parameter derivatives are nonzero, and
the two tangent vectors at each paired point are distinct, so these are
distinct reduced source branches.

For every s, the M-term is even and

    phi_s(z)-phi_s(-z)=2(z^(-3)+z).

The same source double points persist with their y-coordinate shifted by
s z^6. If n_s were even, h_s would identify z and -z, forcing the two
distinct source branches to have one target branch, prohibited by local
invertibility. Since n_s<=4, n_s is 1 or 3. This is a valid nonmonic
survivor filter, not an exclusion of the example.

## 5. Coefficient specialization test

If G_i(z,w)=sum_j a_(i,j)(w)z^j, the primitive image-field condition gives

    n_s=gcd{j>0 : a_(1,j)(s) or a_(2,j)(s) is nonzero}.

Indeed, Lemma 1 makes all exponents divisible by n_s. If their common
multiple were d*n_s with d>1, both coordinates would lie in
C[z^(d*n_s)], contradicting the definition of the field degree n_s.
The generic n divides each n_s because specialization can only remove
nonzero exponent coefficients. For any possible larger gcd, at least one
coefficient that is nonzero generically is a nonzero polynomial in s;
requiring all such coefficients to vanish gives a finite zero set. The
Jacobian prevents the exceptional case in which all positive coefficients
vanish on a slice.

This is an executable finite test once a concrete G is supplied. It is not
a finite search over unknown Keller sources.

## First unsupported bridge

The first unsupported implication for global JC2 use remains the source
adapter inherited from note 02:

    every actual missing divisor supplies the stated Laurent chart,
    with G in C[z,w]^2, d=1, and e equal to the actual divisorial
    ramification index.

Without that adapter the collision theorem is only a conditional
polynomial-chart statement. Even with it, the note leaves n_s=1, one-term
jets, and the positive primitive source class. It does not identify the
central curve with the retained divisor or show that the collision filter
intersects the actual retained-prime equations.

## Nonclaims and reopening condition

No source-uniform contradiction, endpoint-to-growth theorem, filling
quotient, or JC2 conclusion is established. The note does not forbid
different target branches meeting when the source points are not equal; it
only handles the explicit source collision supplied by Delta(a)=0.

Reopen for promotion after an independent review of note 02's
polynomialization/source-chart theorem and a same-source application that
feeds the actual retained ideal into the finite specialization test.
