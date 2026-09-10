# Two scoped additions to the route audit

PROVED HERE means the author argument below, not independent mathematical
review. These statements are necessary accounting or verification tools;
neither is a JC2 exclusion. No historical novelty is claimed.

## A. The exact finite-source critical contribution

Let original polynomials P,Q have [P,Q]=c!=0. Put

    A=x^a P(x,(w-kappa)/x), B=x^b Q(x,(w-kappa)/x),

with a,b>=1, A,B polynomial and A monic of w-degree n. Assume
P_y(0,y) is nonzero, and set r=deg_y P(0,y)-1. Let the derivative resultant
be gamma*x^N. Then the critical factor whose ORIGINAL y coordinates stay
finite at x=0 contributes exactly

    N_finite=(b-1)r.                                      (A1)

This counts multiplicities and does not require the critical algebra to be
reduced. It is a determinant contribution, NOT r individual Smith factors
all equal to b-1.

Proof. Over C[[x]], Weierstrass/Hensel factorization of P_y at all its finite
special-fiber roots gives a monic factor g(x,y) of degree r. Its complementary
factor is a unit at each of those roots. All finite roots and their
multiplicities are retained. In F=C[[x]][y]/(g), the original identity gives
P_x Q_y=c, so Q_y and P_x are units. Consequently the determinant of
multiplication by x^(b-1) Q_y on F has valuation (b-1)r.

The associated monic w-factor is
G(x,w)=x^r g(x,(w-kappa)/x). It divides A_w over C((x))[w]. Its coefficients
and those of the monic complementary factor belong to C[[x]]; equivalently
all selected w roots are integral and the original derivative is monic.
Over C((x)), substituting w=kappa+xy identifies the two critical factors.
The derivative B_w becomes x^(b-1)Q_y. A determinant is independent of the
chosen full lattice/basis in this generic algebra, proving (A1). Distinct
finite/escaping root groups are coprime generically, even if their reductions
at w=kappa overlap. No integral direct-product splitting of those two groups
has been asserted. Multiplicities inside g do not affect the unit argument.

Under the additional hypotheses of module-attack/hensel-split.md, let s be
the number of distinct roots of A(0,w), and H=a+b. The known off-root block
contributes H(s-1). The finite-source factor belongs to the root block since
A(0,kappa)=0. The remaining root factor has rank n-s-r. Therefore

    N=H(s-1)+(b-1)r+N_remaining,
    n-s-r <= N_remaining <= (H-1)(n-s-r).                  (A2)

The bounds follow by passing the identities B_w in x E_root and
V B_w=c x^H, with V in x E_root, to the remaining monic factor. All these
statements are about the actual critical algebra; none identifies it with
the finite normalization of the inverse-sheet extension. The finite-source
norm formula applies symmetrically using Q_y. The lower Smith bound in
(A2) does NOT transfer automatically: A0' divides B0', but the reverse
divisibility is unavailable. The later correction and exact common-cokernel
calculation are in ../../../positive-continuation/critical/joint-critical.md.

What this adds: the earlier Hensel result distinguished roots of A0 from
nonroots. (A1) removes a rigorously identified FINITE ORIGINAL SOURCE part
from the still ambiguous root block. The remaining roots may have infinite
target coordinates; finite-target inequalities and source escape must still
be checked separately. A contradiction requires a new constraint on that
remainder, not another interpretation of its name.

### Falsification of the stronger Smith claim

Take H0=x+y^2, P=H0^2+y, Q=H0+P^2. These form an exact plane automorphism,
with Jacobian -1. Choose a=4,b=8,kappa=0. Then

    A_w/4=w^3+x^3 w+x^3/4,
    B_w modulo A_w =2x^6 w.

In basis (1,w,w^2), multiplication by B_w is

    [[0,0,-x^9/2],[2x^6,0,-2x^9],[0,2x^6,0]].

Its Smith valuations are (6,6,9), whereas b-1=7. Its determinant has valuation
21=7*3, exactly (A1). Also V B_w=-x^12 in the critical algebra, and A0=w^4,
B0=w^8 are common proper powers. Thus even an actual plane Keller control
with that multiplication identity does not make the individual Smith
exponents equal to the finite-source average. This is a dividing-degree,
nonresidual control; it refutes the unrestricted unit-to-Smith inference,
not a theorem using new residual hypotheses.

The three-variable smooth/free control does not refute (A1): this lemma uses
the plane identity on the ORIGINAL critical algebra and makes no no-pole or
degree-one conclusion from smoothness, freeness, trace, or normalization.

## B. Finite simultaneous specialization with fixed Magnus constants

In the actual signed strip let deg_x U_j<=j, X=x^L, n=beta*p, m=beta*q.
Retain every permitted nu_(beta*h) and eta. The scaled tail polynomials are

    G_l=sum_h nu_(beta*h) x^(Lh) H_(beta*h,l)(U(x))
          -delta_(l,n-1) eta x^(L(p+q)).

Each H has U-weight m-beta*h+l. Therefore

    deg_x[x^(Lh) H] <= m+l-alpha*h <= m+l,
    deg_x G_l <= m+l <= m+n-1.                            (B1)

The eta term obeys the same bound because L(p+q)<m+n-1 in the admissible
p,q>=2, alpha>=1 sector. Negative coefficient indices contribute zero.
Hence, for FIXED U_j and ONE common vector (nu,eta), vanishing of all G_l at
m+n distinct nonzero x-values is equivalent to vanishing identically.
Indeed a polynomial of degree at most m+n-1 with m+n distinct zeros is zero.

For fixed U_j these equations are affine linear in the shared Magnus
parameters and eta. Stack the sample matrices incrementally and stop at an
exact inconsistency certificate. If every sample is consistent with a common
solution and eta can be nonzero, (B1) certifies the FULL tail identities.
Q descent is still a separate finite coefficient check; the original plane
Jacobian must then be differentiated directly. This is a degree-dependent
completion test, not a degree-independent finite-jet theorem and not a
construction of U_j.

An even smaller exact sample count may use each row's actual coefficient
support. The uniform m+n count is the proven safe bound, not an assertion
of optimality or novelty over standard polynomial interpolation.

### Aggressive control: separate fibers do not share constants

Let A=D^6+f(x), with D monic of t-degree beta>=3 and f(x)=x. At every fixed
x=x0 the choice S=A^(3/2)-(3/8)x0^2 A^(-1/2) has all high tails through
T_(6beta-2) zero: the first negative D coefficient, at D^-3, cancels, and
the next starts at D^-9. This uses a DIFFERENT nu_(12beta) at each point.
For fixed constants, the necessary D^-3 equation is

    (3/8)x^2+(1/2)nu_(6beta)x+nu_(12beta)=0.

It cannot hold at three distinct x-values. The earlier D^-1,D^-2 equations
cannot repair this. Thus independent pointwise solvability, even for full
high tails, is not common-parameter solvability. The scalar eta is zero in
these pointwise controls; they are falsifiers of the parameter-gluing shortcut,
not candidate full nonzero scalar branches.

The arbitrary-jet family does not defeat (B1), because its degree grows with
its jet order and its full polynomial residual is nonzero. The Laurent
quartic/sextic control violates the admissible strip degree bound, so the
specific m+n bound must not be applied to its rescaled U_j without replacing
(B1) by its actual degree bound. These hypotheses are load-bearing.
