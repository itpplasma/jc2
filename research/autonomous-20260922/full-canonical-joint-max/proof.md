# The full logarithmic lattice for quadratic plane submersions

22 September 2026. Author: full_canonical_joint_max, Astra Max, after the
Low joint-space checkpoint. Base: 4325beeadd75a458bee6605cbf735f556a929868.
Status: AUTHOR-PROOF; fresh independent review required.

The reader is an independent mathematical reviewer. The question is whether
one nonsingular polynomial on the entire plane can have a rational Hamiltonian
slice and a positive-rank full mate-polar logarithmic lattice generating the
source unit ideal. This note excludes that conjunction for every polynomial
quadratic in one source coordinate, with arbitrary quadratic coefficients.
The unrestricted conjunction remains open.

## 1. Statement on the original plane

Let

    S=C[x,y],       u=a(x)y^2+b(x)y+c(x),       a != 0,
    B=C[u],         K=C(u),                   L=C(x,y).

Assume du is nowhere zero on Spec S and v in L satisfies Jac(u,v)=1.
Let C_K be the smooth complete generic curve, let D be the reduced divisor
of ALL poles of v, and put

    alpha=d_(L/K)v,
    V={s in L : s alpha belongs to H0(C_K,omega(D))},
    M=V intersect S.

**Theorem.** Either V=0, or the source ideal S M is proper. More precisely,
the construction below gives a complete B-basis of M. Whenever V is nonzero,
every member is divisible by the nonconstant squarefree polynomial

    p(x)=product_(a(lambda)=b(lambda)=0) (x-lambda).       (1)

Thus this class contains no full-space rational-slice control with source
unit ideal, in any positive rank. The conclusion is preserved by polynomial
automorphisms of the source: their Jacobians are nonzero constants, so the
coefficient module changes by that scalar and the induced ring isomorphism.

The original carrier is the unchanged C[x,y]. The new input beyond the
reviewed single-root hyperelliptic family is an arbitrary quadratic pencil,
with any number and multiplicities of its fixed roots. The decisive checkpoint
is full saturation, proved by source y-degree. The consumer is the relaxed
joint-space test in ../full-canonical-joint-low/checkpoint.md.

This is a full-lattice obstruction, not a new exclusion for actual Keller
sources. Each root in (1) gives an actual source affine line in a fibre.
Reviewed affine-line consumers already obstruct polynomial mates in their
scope. Here the mate is allowed to be rational, and the conclusion concerns
the full saturated ideal after that relaxation.

## 2. The squarefree generic curve

Use an indeterminate U to define

    W(x)=b(x)^2-4a(x)c(x),
    Delta(x,U)=4a(x)U+W(x),
    G=monic gcd(a,W)=monic gcd(a,b^2).

At a root lambda of G put d_lambda=ord_lambda G, and define the monic h by

    h^2=product_lambda (x-lambda)^(2 floor(d_lambda/2)),
    F(x,U)=Delta(x,U)/h(x)^2.

The polynomial F(x,u) is squarefree over K. To see this, divide Delta by
its x-content G. The remaining polynomial is primitive and linear in U,
hence irreducible in C[x,U]. If it depends on x, its image in K[x] is
irreducible and separable; otherwise it is a nonzero element of K. The
factors of G/h^2 have multiplicity one and are coprime to that primitive
factor: at any such root, at least one coefficient of the primitive linear
polynomial in U is nonzero.

One has h dividing both a and b. Therefore

    z=(2a y+b)/h belongs to S,
    z^2=F(x,u),           y=(h z-b)/(2a),
    L=K(x,z).                                             (2)

The generic degree N=deg_x F(x,u) is positive. Otherwise a/h^2=a0 and
W/h^2=w0 would be constants, with a0 nonzero, and z^2=4a0 u+w0. The
nonconstant polynomial z has a zero on the plane; at such a zero,
du=z dz/(2a0) vanishes, a contradiction.

Since F is squarefree of positive degree, it is not a square even after
extending constants to an algebraic closure of K. Thus (2) is geometrically
integral. Its complete double-cover curve has genus

    g=floor((N-1)/2),

by branching at the N finite roots and also at infinity exactly when N
is odd. From Jac(u,x)=-(2ay+b)=-hz one obtains

    alpha=-dx/(h z).                                      (3)

Pole calculations may be made over an algebraic closure of K. The bases
below are defined over K and their dimensions descend. Individual marked
points need not be K-rational.

## 3. Every mate-polar point

The roots of G are exactly the common roots of a and b. At such a root
lambda, u_y vanishes on the whole line x=lambda. Nonsingularity requires

    u_x(lambda,y)=a'(lambda)y^2+b'(lambda)y+c'(lambda)

to have no complex zero. It must therefore be a nonzero constant:

    ord_lambda a >= 2,       ord_lambda b >= 2,
    c'(lambda) != 0.                                    (4)

If b is zero its order is infinity. Thus
d_lambda=min(ord_lambda a,2 ord_lambda b)>=2. In particular h is nonconstant
exactly when the set in (1) is nonempty.

Write d_lambda=2s or 2s+1. In the even case there are two unramified points
over lambda, and (3) has a pole of order s at each. If s=1 their residues
are nonzero, which is impossible for a rational exact differential. Hence
exactness requires s>=2 at every even root. In the odd case there is one
ramified point, where the orders of x-lambda,z,dx,h are 2,1,1,2s. Thus
alpha has a pole of order 2s, with s>=1.

At all other finite points alpha is regular. At a moving simple root of F,
dx/z is regular; a root of a where b is nonzero gives no pole either.
Put H=deg h. The infinity orders are

    N=2g+2:  ord(alpha)=H+g-1 at each of two points;
    N=2g+1:  ord(alpha)=2H+2g-2 at the ramified point.

Indeed the orders of (x,z,dx) are (-1,-g-1,-2) in the first case and
(-2,-2g-1,-3) in the second. If H>=1, all these orders are nonnegative.

A pole of a rational function of order n gives a differential pole of
order n+1 in characteristic zero, while a regular function has regular
differential. Since alpha=dv, when H>=1 the complete divisor D consists
exactly of the finite points above the roots in (1). Any further punctures
of the affine generic source are unmarked.

If H=0 and N=1, the curve is rational and alpha has one pole of order two
at infinity, so D has one point and H0(omega(D))=0. If N=2, alpha has
nonzero simple-pole residues at the two infinity points, contradicting
exactness. If N>=3, alpha is nonzero and holomorphic, again contradicting
exactness: a primitive with a pole would give a pole of alpha, and a
primitive without poles on the complete curve would be constant. Thus
H=0 gives only V=0.

## 4. The entire logarithmic space

Assume H>=1. Let e and o count the roots in (1) where d_lambda is even
and odd, respectively, and put

    q(x)=product_(d_lambda even) (x-lambda),
    p(x)=product_(all lambda) (x-lambda).

Then deg D=k=2e+o. The involution z -> -z preserves D, so every logarithmic
differential splits into invariant and anti-invariant parts. They are
R(x)dx and T(x)dx/z, respectively.

For an invariant differential the finite pole conditions permit at most
one factor x-lambda in the denominator at each root of p, and no other
finite denominators. At an odd root dx/(x-lambda) has exactly an allowed
simple pole; at an unmarked branch point it is forbidden. Thus the part
is f(x)dx/p(x) with f polynomial. Regularity at infinity imposes
deg f<=e+o-2, including ramified infinity, since a downstairs pole remains
a pole on pullback.

For an anti-invariant differential, dx/z is regular at all finite branch
points. A denominator x-lambda at an odd root would produce a pole of
order two, which is forbidden. At an even root it gives a simple pole.
This part is consequently f(x)dx/(q(x)z), and regularity at infinity
in either parity gives deg f<=g+e-1.

Therefore the following is a full K-basis, with empty ranges omitted:

    x^i dx/(q z),    0<=i<g+e;
    x^i dx/p,        0<=i<e+o-1.                        (5)

There are g+2e+o-1=g+k-1 vectors, also agreeing with Riemann--Roch.
This argument identifies every section. Dividing (5) by (3) gives,
up to signs, the entire coefficient basis

    E_i=(h/q)x^i,                  0<=i<g+e;
    F_i=((2ay+b)/p)x^i,            0<=i<e+o-1.           (6)

These are polynomials in the original x,y, all divisible by p. For E_i
the exponent at an odd root is s>=1; at an even root it is s-1>=1,
using the exactness obstruction above. For F_i both numerator terms
have order at least two by (4), and division by p leaves order at
least one at each root.

## 5. Saturation over every source fibre

Let N_B be the B-span of (6). It is contained in S and has generic
localization V. We prove

    M=N_B.                                             (7)

For every scalar t the polynomials in (6) are C-linearly independent in
S/(u-t). A constant linear combination has y-degree at most one, and
is zero only when every coefficient is zero: its y-coefficient first
kills the F_i combination, then the remaining x-polynomial kills the
E_i combination. Every nonzero multiple of u-t, by contrast, has
y-degree at least two, with leading coefficient a(x) times a nonzero
polynomial. Thus a nonzero such combination cannot belong to (u-t).

If (u-t)s belongs to N_B for s in S, reducing its basis expansion
modulo u-t forces every B coefficient to be divisible by u-t. Divide
the coefficients and cancel u-t in S to get s in N_B. Factoring any
nonzero element of B into linear factors proves full B-saturation.
Every member of V intersect S has a nonzero B multiple in N_B, so
(7) follows. No component of a special fibre has been discarded.

The exact source ideal is

    S M = ( h/q if g+e>0,
            (2ay+b)/p if e+o-1>0 ),                    (8)

where absent blocks are omitted. Each block includes its index-zero
generator and all other members are x-multiples. Formula (8) is contained
in the proper ideal (p). Together with the H=0 case this proves the theorem.

## 6. The unrestricted gap

The proof removes the single-root and binomial assumptions of the earlier
hyperelliptic control. The quadratic involution produces a full coefficient
basis of y-degree below the degree of u; that is the new saturation
mechanism. No finite search supports the universal statement.

The unresolved case is an arbitrary nonsingular u outside this quadratic
class. Low's vertical-principal-part reduction remains useful: source
poles of v lie on components of u=c and have constant principal parts in
u-c. Those conclusions follow from the pole valuation of Jac(u,-) and
its nonzero induced derivation on each smooth fibre component. Matching
the principal parts permits a polynomial slice after a rational base
shift. Full source generation has not been proved to force that matching.

A geometric shortcut has a specific gap. The source map to the normalization
of A1_u x P1_v contracts a pole component to (c,infinity). Some vertical
components of that normalization can be absent from the source. Polynomial
coefficients on the source can therefore correspond to sections with poles
along missing vertical components. Identifying M with a preferred canonical
extension requires an additional extension theorem. The explicit saturation
argument here resolves that issue only in the quadratic class.

The plane-specific step is the complete double-cover curve calculation and
the degree-one source coefficient basis. Fibres in the three-dimensional
control are surfaces, and the argument gives no inverse claim for that control.

MODE / RESULT: DISCOVER; a full-lattice obstruction for all nonsingular
polynomials quadratic in one source coordinate.

FIRST GAP: full source generation versus mismatched vertical principal
parts for arbitrary nonsingular plane polynomials.

SURVIVING CONDITIONAL SUFFIX: a nowhere-vanishing member of the actual
full logarithmic lattice has constant coefficient and contradicts the
pole order of the polynomial mate. The unrestricted producer is open.

NON-CLAIMS: no full control, no unrestricted obstruction, no new actual
Keller-source class, no novelty assertion, and no inverse identities.

## 7. Frozen context

Exact predecessor proofs and independent reviews were read at their
unchanged scopes:

- ../full-canonical-joint-low/checkpoint.md and freeze.json;
- ../log-module-special-fibre-max/proof.md and review-astra/review.md;
- ../cas-rational-slice-full-space-low/proof.md and review-astra/review.md;
- ../unrestricted-producer-next/proof.md for the consumer;
- ../../../docs/control-normalization.md for dimensional calibration.

The theorem is proved directly above, without using the unreviewed Low
auxiliary reduction. No external literature premise, computation run, formal
verification, or independent review is claimed in this author document.
freeze.json records the base, patch digest, proof hash, and context hashes.
Only this assigned directory is written; no authority, index, commit, or
push changes are made.
