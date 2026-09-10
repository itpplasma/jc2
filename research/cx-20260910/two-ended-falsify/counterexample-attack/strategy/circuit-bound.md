# Four-term gradient pruning by a torus circuit

AUTHOR DERIVATION; independent review pending. This gives exact safe
pruning and coefficient-family obstructions before searching for Q.
It does not assert that every four-term polynomial has a critical point.

Let

    P=x+x^A*y^B+c*x^r*y^s+d*x^u*y^v,

with distinct source monomials and c,d nonzero complex numbers. The target
case is A=32,B=40 and lower exponents in its rectangle, excluding constant,
x and the top monomial. A torus critical point excludes every polynomial
Keller mate at every degree, not just a bounded mate rectangle.

## 1. Separate the gradient line from the monomial image

On (C*)^2 put

    U=x^(A-1)*y^B,
    V=c*x^(r-1)*y^s,
    T=d*x^(u-1)*y^v.

Direct differentiation gives

    P_x=1+A U+r V+u T,
    (y/x)P_y=B U+s V+v T.

Thus criticality requires the affine linear system

    G (U,V,T)^tr=(-1,0)^tr,
    G=[[A,r,u],[B,s,v]].                                  (1)

The gradient matrix G is not the exponent matrix

    E=[[A-1,r-1,u-1],[B,s,v]].                             (2)

Keeping these matrices distinct is essential. The monomial map, including
its possible negative x exponents when r=0 or u=0, is defined on the torus.

Assume first that both matrices have rank two. Let

    q_raw=(det(E1,E2), det(E2,E0), det(E0,E1)),
    q=q_raw/gcd(abs(q_raw_i)),
    kappa=c^q1*d^q2.

The vector q is primitive and generates the integer kernel of E. Its
sign may be chosen either way, consistently. The image of the monomial
map is exactly

    U^q0*V^q1*T^q2=kappa,    U V T nonzero.                 (3)

To see sufficiency, remove the coefficients c,d. The image torus has
integer character relations ker_Z(E)=Zq. Smith normal form reduces the
map onto that torus to nonzero power maps on C*, which are surjective.
There is no extra restriction from a finite lattice index over C.
Using the unreduced q_raw would instead introduce extraneous cosets and
would be unsafe for pruning.

Solve (1) as a rational affine line

    (U,V,T)=(ell_0(t),ell_1(t),ell_2(t)).

All ell_i have rational coefficients depending only on the exponents,
not on c,d. If any ell_i is identically zero, this line has no torus
point and this test supplies no critical point. Otherwise remove its
at most three coordinate-zero parameter values.

## 2. Exact one-polynomial test

With q_i^+=max(q_i,0), q_i^-=max(-q_i,0), set

    F_kappa(t)=product ell_i(t)^q_i^+
                    -kappa*product ell_i(t)^q_i^-,
    Z(t)=ell_0(t)*ell_1(t)*ell_2(t).

If F_kappa is identically zero, every unpunctured parameter is a critical
point image and a torus critical point exists. Otherwise remove from
F_kappa every factor supported on Z=0. Equivalently, for D=deg F_kappa,
compute

    F_sat=F_kappa/gcd(F_kappa,Z^D),                         (4)

up to a nonzero constant. Then

    a torus critical point exists iff deg F_sat>0.         (5)

The degree-zero case includes nonzero constants. Equation (5) follows
from the fundamental theorem of algebra and the exact image statement
(3); thus denominator clearing has introduced no spurious critical point.
One may implement (4) by repeated division at each of at most three
rational coordinate-zero parameters instead of constructing Z^D.

The exact valid-root multiplicity is

    deg F_kappa - sum_(rho:Z(rho)=0) ord_rho(F_kappa).

All coefficient cancellations must be retained. Replacing actual degree
by the maximum formal degree without checking leading cancellation is
not a valid implementation.

## 3. Usually no polynomial expansion is needed

The circuit ratio on the line is the rational function

    R(t)=product ell_i(t)^q_i.

For each distinct root rho of a nonconstant ell_i, combine its charges:

    m_rho=sum_(i:ell_i(rho)=0) q_i.

Absorb slopes and nonzero constant coordinates into C in Q*. Then

    R(t)=C*product_(rho) (t-rho)^m_rho.                    (6)

This representation is obtained by rational arithmetic on at most three
linear factors, even when the exponents are large.

If every m_rho is zero, R is constant C. There is a torus critical point
exactly when kappa=C. If kappa differs from C, report no torus critical
point; that is not a proof that a Keller mate exists.

Suppose R is nonconstant. The only possible exceptional nonzero values
of kappa are the following finite set S:

- R(rho) at a removed coordinate root with m_rho=0, evaluated using the
  reduced product (6);
- R(infinity)=C if sum m_rho=0.

All these candidate values are explicit nonzero rational numbers. If
kappa is not in S, a critical point exists for every choice of nonzero
c,d yielding that kappa. No polynomial expansion or mate equation solve
is needed.

Proof: A nonconstant rational function on P1 takes every value. A fiber
over a nonzero finite value can be lost from the allowed parameter line
only at a removed coordinate root or infinity. A root with nonzero charge
maps to zero or infinity, not to such a value. Formula (6) gives exactly
the remaining possible images. This proves the safe implication.

Moreover S has at most TWO elements. There are at most three distinct
coordinate roots. If exactly one has nonzero charge, there are at most
two zero-charge holes and infinity does not have a nonzero finite image.
If at least two have nonzero charge, there is at most one zero-charge
hole, plus the possible value at infinity. Repeated values only shrink S.

Membership in S is not an obstruction by itself. At each candidate value,
use the exact saturation test (4), preferably on the reduced numerator
minus kappa times reduced denominator from (6). A finite allowed root
may still remain. Thus this classifies the entire coefficient dependence
by at most two residual calculations in the nonconstant case.

In particular, fixed exponent support needs to be analyzed only once:
all coefficients enter through the single invariant kappa=c^q1*d^q2.
For the +/-1 alphabet, kappa is just +1 or -1 and is evaluated exactly.

## 4. A simple uniform degree criterion

Suppose s,v>0, every q_i is nonzero, and no coordinate ell_i is identically
zero. Two coordinates cannot vanish at the same point of (1): the remaining
one would have to satisfy both a nonzero horizontal right side and the
zero second equation with strictly positive second-row coefficient.
Thus coordinate roots are distinct and there are no zero-charge holes.

Let

    D_plus=sum_(i:ell_i nonconstant) q_i^+,
    D_minus=sum_(i:ell_i nonconstant) q_i^-.

If D_plus differs from D_minus, infinity maps to zero or infinity as
well. There are no exceptional nonzero coefficient values at all:
EVERY c,d nonzero gives a torus critical point. This is a uniform family
exclusion at every mate degree.

For example, take (r,s)=(3,5),(u,v)=(7,9) with A=32,B=40. Direct minors give

    q=(-4,-13,25),
    U=-t/5-1/8,  V=1-t/5,  T=t,
    kappa=c^-13*d^25.

The coordinate roots -5/8,5,0 are distinct. The circuit equation is

    t^25-kappa*(-t/5-1/8)^4*(1-t/5)^13=0.

It has degree 25, and none of its roots is a coordinate-zero parameter.
Thus x+x^32*y^40+c*x^3*y^5+d*x^7*y^9 has no polynomial Keller mate for
EVERY pair of nonzero complex coefficients. No Q rectangle is used.

## 5. Rank and coordinate degeneracies

If G has rank one, (1) is inconsistent when B is nonzero: the row ratio
forced by its first column makes (-1,0) impossible. There is no torus
critical point from this test. In the actual A=32,B=40 rectangle this
means all source exponents are multiples of (4,5), so P=x+F(x^4*y^5).
The separate diagonal theorem then excludes every polynomial mate.

If E has rank one, write its columns as k_i*e for a primitive integer
vector e. The monomial image can be parametrized by

    U=z^k0, V=c*z^k1, T=d*z^k2, z in C*.

Substitute into the two gradient equations. Clearing negative powers
gives two one-variable polynomials. Their gcd, with all powers of z
removed, has positive degree exactly when a common nonzero root exists.
If both equations are identically zero, every z works; if one is zero,
use the other equation. This gives a safe exact rank-one test as well.
Rank zero is impossible here because the first exponent column is nonzero.

In the actual A=32,B=40 rectangle, E rank one cannot occur with an allowed
lower monomial: (31,40) is primitive, so an integer vector (r-1,s) on its
line must be an integer multiple. The rectangle permits only multiples
zero and one, corresponding to the excluded x and top monomials.

For a gradient line with an identically zero coordinate, the torus test
must stop without an exclusion. Axis critical points can be tested
separately. In particular, if s=v=0 and r,u>=2 are distinct, y=0 gives
P_y=0 and P_x=1+c*r*x^(r-1)+d*u*x^(u-1). This nonconstant polynomial
has a nonzero complex root, so all such coefficients are excluded.

## 6. Safe search use and scope

An implementation should record the exponent matrices and their ranks,
primitive q, rational line, combined root charges, kappa, candidate set S,
and any residual saturated polynomial. These small objects are independent
certificates of the critical-point pruning. They can be checked without
trusting a large mate-equation elimination.

Return one of: certified critical point exists; certified no torus
critical point; or unresolved because exact coefficient arithmetic was
not performed. Only the first result justifies excluding all polynomial
mates by this test. The diagonal and axis exclusions are separate proofs.
Never turn absence of a torus critical point into a Keller conclusion.

The method permits arbitrary nonzero complex coefficients mathematically.
For computation, coefficients must have exact representations, or the
record must retain symbolic equations for their invariant kappa. Floating
point comparison with an exceptional rational value is not a certificate.

This is an elementary toric/one-variable reduction independently derived
for the four-term gradient. It does not assert historical novelty, a
complete four-term exclusion, or a JC2 result.
