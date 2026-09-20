# D0-14: a nonlinear mixed-character repair has a uniform critical certificate

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, user-assigned D0 continuation.
Novelty: NOVELTY-UNRESOLVED; no historical priority claim.
No polynomial Keller counterexample or unrestricted JC2 proof.

Pre-write main: `9539a1dd04f00502edefbff430c40e3f8311f8b9`.
The comparison from `d98ef466c83b52e9cf5dd1ef390681ccaf93be5e` added
A0/C0/E packets only. The concurrent D0 cyclic-field/first-normal-jet
packet was read and incorporated in the control below. Neither its imported
one-line theorem nor any other-lane theorem is a premise of this proof.
Repository integration is performed in the present handoff; the exact remote
commit SHA is recorded in the integration note. No independent review is claimed.

## 0. A changed constructor that survives the preceding local screens

Work in the actual ring

    R_n=C[u,q,r]/(q^n-u-u^2r), n>=2,
    {u,q}=u^2, {u,r}=nq^(n-1), {q,r}=1+2ur.

Take arbitrary integers and nonzero complex parameters

    n>=2, m>=2, s>=1, lambda*mu!=0,

and construct the literal polynomial

    F=(1+lambda u^s q)r^m+mu q.                       (1)

Its r-leading coefficient is not scalar in q. Its highest-q coefficient
lambda u^s vanishes at zero, so the old monic theorem and D0/08's a(0)!=0
hypothesis do not cover it. It is not in the joint transverse-affine ansatz.
The whole range s,m is retained; this is not a degree/support-cap increase.

The full-support leading-root test of the companion D0-13 also does not
exclude (1): here M=m,e=1,N=nm+1, a=lambda u^s. Its R is a monomial with
multiplicity 2N-2m+s>N, so its root differential is exact. The failure below
therefore comes from the FULL polynomial, not the selected leading datum.

Along the actual boundary L={u=q=0}, the first normal jet is

    f_0(r)=r^m, f_1(r)=mu.

It has nonlinear f_0, nonzero f_1, and gcd(f_0',f_1)=1, so the newly added
D0 first-normal-jet exclusions do not reject it. Section 6 gives an exact
boundary mate passing all the displayed pencil conditions.

THEOREM MC. Every polynomial (1) has an actual critical point on the smooth
chart u q r!=0 of X_n=Spec R_n. It therefore has no regular Poisson mate,
and F(phi_n)/n has no arbitrary original polynomial Jacobian mate.

The theorem is uniform in all three integer parameters and both nonzero
complex coefficients. It does not exclude rational mates with poles at
the critical point, nor does it cover arbitrary nonlinear coordinates.

## 1. Reduce the full critical equations without losing the source

Use source coordinates u,q on u!=0, with

    r=(q^n-u)/u^2,
    r_q=nq^(n-1)/u^2,
    r_u=-(1+2ur)/u^2.

Introduce only auxiliary FUNCTIONS, not a new polynomial source:

    z=ur, tau=lambda u^s q.

We will construct a point with u,q,r nonzero, z!=-1, tau!=-1 and
1+2z!=0. On this open chart, multiplying F_u=0 by u^2 and dividing by
r^(m-1) gives exactly

    s tau z=m(1+tau)(1+2z).                           (2)

Define the polynomials

    D(z)=(s-2m)z-m,
    C(z)=(ns+1)+(ns+2)z.

Where D!=0, equation (2) is solved by

    tau=m(1+2z)/D(z),
    1+tau=s z/D(z).                                   (3)

The surface equation q^n=u(1+z) now requires

    u^(ns+1)=lambda^(-n) A0(z),
    A0(z)=m^n(1+2z)^n/[D(z)^n(1+z)].                  (4)

The OTHER critical equation is not omitted. Direct differentiation gives

    u^2 F_q=mu u^2+lambda u^(s+2)r^m
                   +nm q^(n-1)r^(m-1)(1+tau).

Multiply by u^(m-1), substitute q^(n-1)=lambda u^(s+1)(1+z)/tau,
and then use (2). This reduces it exactly to

    u^(m-s)=(lambda/mu) B0(z),
    B0(z)=-z^m C(z)/(1+2z).                           (5)

Equations (3)--(5), with the named factors nonzero, are sufficient for
both source partial derivatives to vanish. No presumed mate or partial
Jacobian condition entered this derivation.

## 2. Exact compatibility of the two powers, including negative exponents

Set

    a=ns+1>0, h=m-s,
    g=gcd(a,|h|), with g=a when h=0,
    l=a/g>0, j=h/g (possibly negative or zero).

Then gcd(l,j)=1 and

    l+n j=(nm+1)/g>0.

Let

    Rcal(z)=B0(z)^l/A0(z)^j,
    c=mu^l lambda^(-(nm+1)/g) != 0.                  (6)

The compatibility equation for (4)--(5) is precisely

    Rcal(z)=c.

Expanded as a rational function,

    Rcal(z)=(-1)^l m^(-n j)
       z^(m l) C(z)^l D(z)^(n j)(1+z)^j
                       /(1+2z)^(l+n j).             (7)

Negative exponents in (7) are honest rational expressions, used only away
from their listed zeros. They are not asserted to be source polynomials.
The proof next shows that a solution exists away from EVERY forbidden factor.

## 3. Every forbidden value is controlled, not silently saturated away

Call z forbidden if it is 0, -1, -1/2, a root of C or D, or infinity.
When s=2m, D=-m is constant and has no root.

Suppose first h!=0. Then all finite listed points are distinct, except
there is no D-root in the constant-D case. Here are the actual checks:

- D(-1/2)=-s/2!=0 and C(-1/2)=ns/2!=0.
- D(-1)=m-s=h!=0 and C(-1)=-1.
- A common zero of C and D would force s[n(s-m)+1]=0, impossible for
  the stated positive integers with n>=2.
- Neither C nor D vanishes at zero.

From (7), Rcal is zero at z=0 and at the C-root, and has a pole at -1/2
of order l+n j=(nm+1)/g. At a D-root its valuation is n j, and at -1
its valuation is j; these are nonzero because h!=0. Therefore the values
at those points are either zero or infinity, never c in C*.

Infinity is also a pole. If D is linear, its pole order is

    m l+j=[s(nm-1)+2m]/g>0.

If s=2m, D is constant, j<0, and the order is m l-(n-1)j>0.
These degree calculations are products of nonzero leading factors, so
there is no hidden leading-coefficient cancellation.

The rational map Rcal:P1->P1 is nonconstant (already zero at 0 and polar
at -1/2), hence it takes the value c. Every preimage of c is finite and
non-forbidden by the checks above. This gives a legal z when h!=0.

Now let h=0, so s=m. Then g=a,l=1,j=0 and Rcal=B0. The only possible
forbidden preimage of c is z=-1, because the D-root is also -1. It cannot
be the whole preimage. Indeed the equation B0=c is

    z^m[(nm+1)+(nm+2)z]+c(1+2z)=0.                   (8)

This polynomial has degree m+1, nonzero constant coefficient c, and
linear coefficient 2c. If every root were -1, it would equal
(nm+2)(z+1)^(m+1). Comparing constant and linear coefficients would force
c=nm+2 and 2=m+1, contradicting m>=2. Thus (8) also has a non-forbidden
root. This retains the entire s=m stratum, including all parameter values
for which z=-1 really is a root.

## 4. Reconstruct an actual surface point from every legal projected root

For a legal z obtained in section 3, define

    A=lambda^(-n)A0(z), B=(lambda/mu)B0(z).

All quantities are nonzero. Equation (6) says B^l=A^j. Choose integers
v,w with v l+w j=1 and set

    U=A^v B^w.

Then U^l=A and U^j=B, including j=0. Choose any nonzero algebraic u with
u^g=U and define

    tau=m(1+2z)/D(z),
    q=tau/(lambda u^s), r=z/u.                        (9)

Every denominator has already been proved nonzero. Equations (4)--(5)
hold, and q^n=u(1+z), hence q^n=u+u^2r. Formula (3) gives tau!=-1.
Substitution in the independently derived equations in section 1 gives
F_u=F_q=0 at this actual source point.

Since u!=0, these are coordinates on the smooth surface and the Poisson
tensor is nondegenerate. Therefore {F,G}=0 there for EVERY regular G,
which excludes a nonzero constant bracket. This proves Theorem MC.

Over exact rational or algebraic lambda,mu, all of this is an exact
algebraic certificate: a root of the explicitly given polynomial, a Bezout
identity for two integers, and a g-th root. No numerical root or generic
parameter specialization is substituted for an exact witness.

## 5. A small exact univariate certificate and its native lift

Take n=2,m=2,s=3,lambda=mu=1. Then l=7,j=-1 and (6) becomes the explicit
polynomial equation

    E(z)=4 z^14(7+8z)^7
               +(z+2)^2(1+z)(1+2z)^5=0.             (10)

It has degree 21 and constant term 4. Its values at
0,-1,-1/2,-2,-7/8 are all nonzero by direct substitution of the two terms;
these are exactly the finite forbidden values. Thus every complex root
of E is legal. Set

    u=-(1+2z)/[z^2(7+8z)],
    tau=-2(1+2z)/(z+2),
    q=tau/u^3, r=z/u.                                (11)

These satisfy q^2=u+u^2r and make F=(1+u^3q)r^2+q critical. Equations
(10)--(11), not approximated roots, are the witness certificate.

For the original plane and arbitrary n in the theorem, choose x with
x^n=u and set

    D=q/x, y=(D-1)/u.

Then the literal polynomial decoder gives exactly the point (u,q,r):
D^n=q^n/u=1+ur and (D^n-1)/u=r. The native minor J_xy(u,q)=n u^2 is
nonzero, so d(F(phi_n)/n)=0 at every such lift. Consequently the Jacobian
with ANY original polynomial Q vanishes there. A descended-mate assumption
or polynomial trace is not used.

For (10), the attempted first coordinate is explicitly

    D=1+x^2y, R=2y+x^2y^2,
    P(x,y)=[(1+x^7D)R^2+xD]/2.                       (12)

It is an original rational-coefficient polynomial, but cannot have a
polynomial Keller mate. It is not itself a two-component counterexample.

## 5b. A member that also survives the later leading-divisor descent

Added after pre-write main `ca84cd0aa0225c1e4ce393f0b46733ab253516e3`.
That comparison changed only E-SPECIAL/10. The companion local file
15-leading-divisor-and-legal-target-descent.md gives an additional arithmetic
screen; this example is deliberately outside its gcd-one exclusion.

Take n=2,m=2,s=4,lambda=mu=1. Here

    F=(1+u^4 q)r^2+q, N=5,
    A(u)=1 as the coefficient of q^5 in C(u)[q].

Its leading-divisor gcd is 5, and the leading-root time form is du/u^2,
which is exact. The normal jet is (r^2,1). Thus the monic-r, regular-at-zero
top-coefficient, first-normal-jet, leading-root-exactness and gcd-one
screens do not reject it. The full critical-point mechanism does.

Now D(z)=-2, C(z)=9+10z, l=9, j=-2. The complete compatibility equation is

    E_27(z)=z^18(9+10z)^9+(1+2z)^5(1+z)^2=0.         (10b)

It has degree 27 and constant term one. None of 0,-1,-1/2,-9/10 is a
root: at the first value the second summand is one; at the next two the
first summand is nonzero; at -9/10 the second is nonzero. D has no root.
Thus every root gives a legal critical point. One exact reconstruction is

    u=z^8(9+10z)^4/[(1+z)(1+2z)^2],
    tau=-(1+2z), q=tau/u^4, r=z/u.                   (10c)

It is the Bezout choice 9*1+(-2)*4=1 in section 4, so it satisfies both
u^9=A0 and u^(-2)=B0, not just their eliminant. All denominators are nonzero.
The resulting original polynomial, with D=1+x^2y and R=2y+x^2y^2, is

    P=[(1+x^9 D)R^2+xD]/2.                           (10d)

Choosing x^2=u and y=(q/x-1)/u gives an exact algebraic native critical
point. Hence (10d) has no polynomial mate of any degree. This is a genuine
complement to, not a duplicate of, the gcd-one or leading-exactness filters.

## 6. Exact boundary mate: the defect is genuinely beyond the first jet

For every m>=2 and mu!=0, define boundary data in a variable t by

    f_0=t^m, f_1=mu,
    g_0=t^(m+1)+t/mu,
    g_1=mu(m+1)t/m.

Then, exactly,

    f_1 g_0'-f_0' g_1=1.                              (13)

Every nonzero constant combination of f_0,g_0 has degree m or m+1.
The transverse coefficients f_1,g_1 are linearly independent, and the
constant determinant in (13) supplies the derivative/transverse gcd
condition for every nonzero pencil member.

The boundary map has an exact m-fold collision: all m distinct roots
of t^m=-1/mu map to (-1/mu,0). Their tangent directions are distinct,
because g_0'=-m/mu there while f_0'=m t^(m-1) differs at distinct roots.
Thus the boundary is immersed and noninjective, as the concurrent D0
first-jet packet requires.

These data can be realized as first jets by the literal polynomial G_seed
=g_0(r)+q g_1(r), together with (1). The extra term lambda u^s q r^m
has zero first normal jet at u=q=0. Nothing asserts that their full bracket
is constant; Theorem MC proves that no correction can make a regular mate
of this fixed F. This is a whole-source critical obstruction, not a new
claim that compatible boundary jets are impossible.

## 7. Scope, remaining construction, and finite Luna obligations

The complete three-integer/two-parameter family (1) is excluded. Its
arbitrary mate degree is not bounded. This does not classify every
mixed-character F with a(0)=0, and no universal source reduction to (1)
is proved. General u-dependent leading coefficients, multiple independent
nonlinear q/r rows, and general R_n bracket-one pairs remain open.

Degenerate controls: mu=0 yields the obvious repeated r^m factor and a
critical divisor. lambda=0 is the earlier monic family and is not within
this certificate's divisions. The m=1 and s=0 strata were NOT used in
section 3 and must not be silently inferred from it. The s=m and s=2m
strata ARE included, with their separate arguments above.

Finite Luna obligations:
1. Derive both critical equations directly in the source coordinates u,q.
2. Verify every forbidden-value calculation, including the C/D coincidence
   test and both infinity degree cases; handle j<0 and j=0 explicitly.
3. Check the reconstruction (9) for positive, negative, and zero m-s;
   retain all g-th roots and prove their denominators nonzero.
4. Verify (10)--(12) by exact polynomial reduction, not numerical root
   sampling, and check the native source minor independently.
5. Replay (13) and its m-fold collision as a boundary-only control; do not
   label it a full Keller pair. Verify the leading-root screen really passes.
6. Review the quantified conclusion and source adapter before promotion.

Actually performed: written algebra, live GitHub synchronization, and
repository integration through the authorized GitHub connector. Mathematical
CAS, gate, Lean, and independent review were NOT run. New results remain
AUTHOR-PROOF.
