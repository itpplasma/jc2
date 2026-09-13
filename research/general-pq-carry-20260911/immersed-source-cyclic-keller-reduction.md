# Cyclic Keller reduction from an immersed source curve

13 September 2026. PROVED HERE at the stated scope; independently audited.
The immersion hypothesis below is explicit. Unrestricted JC2 remains OPEN.

## Claim and working packet

Let beta>=3 and p,q>=2 be integers, and let P,Q in C[x,y] satisfy
J_xy(P,Q)=kappa!=0. Assume their x-degrees are p,q, their leading
x-coefficients are y^(beta*p), y^(beta*q), and their y-degrees are at
most beta*p, beta*q. Thus their ordinary degrees are (beta+1)*p and
(beta+1)*q. Fix B in C[y] with deg B<=beta-1 and put

    r=x*y^beta+B(y), w=1/y,
    x=w^beta*(r-B(1/w)), y=1/w, d=beta-1.

Assume the literal transforms F,G of P,Q belong to C[r,w]. This is a
polynomiality hypothesis, not a conclusion from a function-field change.
Write f(r)=F(r,0), g(r)=G(r,0). Suppose

    gcd(f',g')=1 in C[r].

Then an explicit polynomial E(w), with no exponent divisible by d, gives

    F=F0(r+E(w),w^d), G=G0(r+E(w),w^d),
    F0,G0 in C[u,h], J_uh(F0,G0)=-kappa/d.

The new pair has no polynomial inverse, and both ordinary degrees strictly
decrease. More precisely,

    beta=3:   deg F0<=3p, deg G0<=3q;
    beta>=4:  deg F0<=2p+floor(p/d), deg G0<=2q+floor(q/d).

For beta=3, if E has no cubic term, the stronger bounds are
floor(5p/2), floor(5q/2). Thus any globally degree-sum-minimal Keller
counterexample satisfying the source hypotheses has a common zero of
f',g'. Immersion of the parametrization allows self-intersections of its
image; it is not the stronger condition that the image curve be smooth.

    TERMINAL CLAIM: construct a genuine smaller polynomial Keller
    counterexample under the displayed source and immersion hypotheses.
    ESTABLISHED: the original polynomials, rectangle, literal chart
    polynomiality, determinant and immersion stated above.
    FIRST GAP: construct full cyclic invariance, then control its source
    poles and ordinary degree, without assuming a common factor.
    FALSIFIER: a non-d-divisible row after depression, or a source-owned
    invariant with an excessively high noninvariant translation.
    FORBIDDEN INFERENCES: parity of a truncation; immersion from generic
    target coordinates; a polynomial plane from a root cover; degree loss
    from a projection; invariance instead of an initial eigencharacter.
    CHECK: complete polynomial proof, independent audit and exact hostile
    controls. Finite controls do not supply the universal statement.

## 1. Construct the full cyclic factor

The specified leading x-coefficients make F,G monic in r of degrees p,q.
The coordinate determinant gives

    J_rw(F,G)=-kappa*w^(d-1).

Put a(w)=[r^(p-1)]F and eta=a/p. Depress the first component:

    Fhat(u,w)=F(u-eta(w),w),
    Ghat(u,w)=G(u-eta(w),w).

This polynomial coordinate change has determinant one. Fhat has no
u^(p-1) term, so every positive w row has u-degree at most p-2. Also,
comparison of r^(p+q-2) in the original determinant gives

    p*([r^(q-1)]G)'-q*a'=0.

Thus Ghat's u^(q-1) coefficient is constant, not necessarily zero. The
zero rows f0,g0 are translates of f,g and have coprime derivatives.

Suppose n is the smallest positive exponent not divisible by d whose
row pair (A(u),C(u)) is nonzero. In the coefficient of w^(n-1) of the
Jacobian, every pair of strictly earlier rows has indices summing to n.
At least one of those indices is not divisible by d, so that contribution
vanishes. The whole coefficient is therefore

    n*(f0'*C-g0'*A).

The prescribed determinant has zero coefficient here, because n!=d.
Coprimality gives A=f0'*L and C=g0'*L for L in C[u]. But
deg A<=p-2<deg f0'=p-1, forcing L=0. This contradicts the choice of n.
Every row not divisible by d vanishes in the complete polynomials.

Let E be the sum of the terms of eta whose exponents are not divisible
by d. The remaining part is a polynomial in w^d and is absorbed by a
polynomial translation on the quotient plane. Consequently the full pair
belongs to

    C[u,h]=C[r+E(w),w^d].

This is a polynomial ring in algebraically independent variables. For
each d-th root of unity zeta, the constructed action is

    (r,w) -> (r+E(w)-E(zeta*w), zeta*w).

Its invariant ring is exactly the displayed ring. Neither its existence
nor full-element invariance was assumed.

## 2. Original polynomiality bounds the translation

Suppose E is nonzero, with highest exponent k and coefficient e_k!=0.
By definition d does not divide k. Set M=beta+k and choose a primitive
d-th root zeta. In the original field the action sends y to zeta^(-1)*y.
For the rescaled variable X=y^M*x its leading action as y tends to zero is

    X -> T(X)=zeta^(-k)*(X+e_k)-e_k.

To verify this, substitute r=y^beta*x+B(y) into the action and then use
x'=zeta*w^beta*(r+E(w)-E(zeta*w)-B(zeta^(-1)*y)). The terms from B have
pole order at most beta<M. Lower terms of E also have smaller pole order.
After multiplication by the new y^M they all have positive y order.

Let s=d/gcd(d,k)>=2. The affine map T has order s, and the orbit of zero
consists of the s distinct points e_k*(zeta^(-j*k)-1), 0<=j<s.
For the actual original polynomial P define

    D=max{M*i-j : [x^i*y^j]P!=0}.

Its corner gives D>=(M-beta)*p=k*p>0. Its nonzero initial polynomial H
is defined by

    P(y^(-M)*X,y)=y^(-D)*H(X)+higher y orders.

Original polynomiality j>=0 implies X^ceil(D/M) divides H, while
deg H<=p. Full invariance gives the exact eigencharacter identity

    H(T(X))=zeta^(-D)*H(X).

It need not have trivial character. It propagates the zero multiplicity
at zero to all s distinct orbit points. Hence

    s*ceil(D/M)<=p,
    k*p<=D<=M*p/s,
    (s-1)*k<=beta.                                    (1)

In particular deg E<=beta. For beta>=4, k=beta is impossible: then
gcd(d,k)=1 and s=d>=3, contrary to (1). Also k=beta-1 is excluded by
definition. Thus

    beta>=4 => deg E<=beta-2<d.

For beta=3, E is odd and has degree at most three. Zero coefficients,
repeated roots of H, arbitrary B, composite d and E=0 are all retained.

## 3. Polynomiality and strict ordinary degree decrease

The ring construction already supplies F0,G0 as actual polynomials, and
J_rw(u,h)=d*w^(d-1). The chain rule, cancellation in the polynomial domain
and injectivity of C[u,h] into C[r,w] give

    J_uh(F0,G0)=-kappa/d

as an identity everywhere on the quotient plane, including h=0.

First give a bound valid for every beta>=3. Assign r,w weights beta,1.
In x=w^beta*(r-B(1/w)), every term has weight at most 2*beta. Thus every
expanded source monomial x^i*y^j has weight at most 2*beta*i-j. Since
i<=p and j>=0 for P, all its surviving chart terms have weight at most
2*beta*p. Cancellation of negative w powers introduces no new terms.
The substitution r=u-E(w) preserves this bound because deg E<=beta.
Thus every quotient monomial u^a*h^b satisfies

    beta*a+d*b<=2*beta*p,
    deg F0<=floor(2*beta*p/d).

For beta=3 this gives 3p. For beta>=4 use the stronger bound deg E<d and
weights r=1, w=1/d. The coordinate x has weight at most 1+beta/d, and
substitution of E again cannot increase weight. On C[u,h] these are the
ordinary weights 1,1. Consequently

    deg F0<=floor((1+beta/d)*p)=2p+floor(p/d).

The same proof gives the asserted bounds for G0. For beta=3 and E of
degree at most one the latter weight argument instead gives floor(5p/2)
and floor(5q/2). Each bound is strictly smaller than the respective
original degree (beta+1)*p or (beta+1)*q.

## 4. The smaller Keller pair is itself noninvertible

If F0,G0 had a polynomial inverse, its h component would give a polynomial
H0 with H0(F0(u,h),G0(u,h))=h. Pulling this identity back to the actual
original field gives

    H0(P(x,y),Q(x,y))=1/y^d.

The left side belongs to C[x,y], and the right side does not. Multiplying
by y^d and setting y=0 gives a contradiction. Thus the constructed pair
is genuinely noninvertible. One necessary inverse identity suffices to
refute an inverse satisfying all four identities in docs/target.md.

Global minimality is used only now: a smaller noninvertible Keller pair
contradicts minimum ordinary degree sum among ALL polynomial plane Keller
counterexamples. Minimality only within this source model would not do;
the quotient is not claimed to retain the source normalization.

## 5. Transfer to the actual triple-root cubic

The established actual model is R=x*C(y)-c*y+d0, c!=0. In its triple-root
stratum, depression gives C=y^3. For A_P=[x^p]P and a=A_P^(1/p), the
horizontal scalar equation of `horizontal-cubic-double-root-exclusion.md`
has H=tau*y^3-y/2 and H'-(a'/a)*H=1. For every tau, including zero,
(H'-1)/H=3/y. Thus a'/a=3/y and the chosen monic root is a=y^3, giving
A_P=y^(3p). For A_Q=[x^q]Q, the highest x coefficient of the original
Jacobian gives p*A_P*A_Q'-q*A_P'*A_Q=0. Hence A_Q'/A_Q=3q/y, and its
monic corner gives A_Q=y^(3q). No vanishing of tau or exclusion of zero
residues is used.

The proved source integrality P,Q over C[x,R] gives polynomiality of the
literal transform in r=R-d0, w=1/y. It is initially in C[r,w,w^-1]; at
w=0, x=w^2*(c+r*w) and R=r+d0 are regular, so integrality excludes a
pole. This supplies the chart hypothesis without assuming a proper factor
over C(R). The source rectangles supply all remaining hypotheses except
immersion. Hence the theorem constructs a genuine smaller Keller pair for
every immersed actual triple-root cubic model, uniformly in p,q.

The squarefree cubic, whose leading r-coefficients need not be constant,
is treated separately in `nonmonic-immersed-squarefree-keller-reduction.md`.
Neither theorem establishes immersion for the remaining cuspidal models.
Generic target automorphisms cannot remove a common derivative zero:
their invertible Jacobian matrix preserves that zero locus.

## Review and controls

The general theorem and sharper degree bound were independently
reconstructed from the controller's frozen candidate at base
`2f39f140feed49f0b3aec3dab5315b50f1dd47bd`. That review has SHA256
`f245215a2ccbf480e7923911348d33e6837e1ba3e08ab59eb260b1bf3d91fa22`.
A second independent review checked this integrated theorem and its cubic
source transfer at base `6e089adfc72b1ff18b26aead50de36660cafd9b3`, candidate
SHA256 `441b2c41b5aaf8c6e2a67a31d82aa4cb89ebc12115e22a6a0238204900956b29`.
Its review SHA256 is
`156447ce69b64fa4a4fae5e5cbe8a41618285ec997f07f89d4f3c20671733f2f`.
The displayed elementary Q-edge transfer makes its requested dependency
clarification explicit.

Run `python check_immersed_source_cyclic_reduction.py` from this directory.
Its independent controls include composite orbit orders, nontrivial
characters, repeated roots, arbitrary invariant centering, the sharp cubic
pole boundary, a nonimmersed Jac=w pair, and a rational Keller pair that
fails precisely original polynomiality. The proofs above, not finite
examples, supply the arbitrary-parameter conclusions. This is a source-model
family theorem, not a complete reduction of unrestricted JC2 or a claim of
historical priority over every result on monomial-Jacobian polynomial maps.
