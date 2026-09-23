# G44 upper-root shear and polynomial inversion

23 September 2026. AUTHOR-PROOF, conditional on the separately frozen
G44 original-edge packet; fresh independent review required.
Owner: row8c_g44_original_frame_astra_low. No authority edits.

## Statement and exact scope

Retain every original common TD/T chart hypothesis of
`../row8c-g44-original-frame-low/proof.md`, and its proved original edges
as an explicit input. In its swapped polynomial coordinates (X,Y)=(V,U),
let beta be the nonzero upper-edge root and define Laurent automorphisms

    phi(X)=X, phi(Y)=Y+beta X^-2,
    psi(X)=x^-1, psi(Y)=x^3 y.

Then, for both outputs,

    v_(1,-3)(phi(P))=v_(1,-3)(phi(Q))=0.

Consequently A=psi(phi(P)), B=psi(phi(Q)) belong to C[x,y]. Their bracket
is a nonzero scalar times x, their total degrees are 22,33, and their
ordinary top forms are nonzero scalar multiples of

    A_top=y^6(y-alpha x)^16,
    B_top=y^9(y-alpha x)^24,

with the same nonzero alpha as the lower edge. This is a necessary
polynomial reduction, not an exclusion, a Keller pair on the new plane,
or an admission theorem for arbitrary sources. The retained divisor x=0
is new to this polynomial presentation and its bracket vanishes there.

## 1. The lower-edge certificate survives phi

Put eta=(-1,4). In the original swapped frame, the lower faces are

    R=X^2Y^6(YX^4-alpha)^16,
    S=X^3Y^9(YX^4-alpha)^24

up to constants, and their eta-values are 22,33. The common normalized
start is (33,11). The original-edge packet computes the polynomial
auxiliary F with start (9,3)=(3/11)(33,11), and checks its bracket
identity directly. That F is uniquely determined by its homogeneous
bracket equation among polynomial auxiliaries and is the auxiliary
supplied by GGV arXiv:1401.1784v3 Theorem2.6(1).

The shear term beta X^-2 has eta-weight2<4=weight(Y). Therefore phi
preserves the eta initial form of EVERY nonzero element of
C[X,X^-1,Y]. In particular it preserves R,S and the initial form of the
Theorem2.6 certificate G0 in C[P,Q]. It preserves the constant bracket.
The identity (2.7) expressing F in terms of ell(G0) and ell(P) thus
retains exactly the same auxiliary F for phi(P),phi(Q). This step uses
an actual certificate, not a claim that the transformed auxiliary is
polynomial merely because a Laurent solution exists.

The shear also preserves ordinary leading forms and Y-degrees, since
the substituted correction has ordinary degree -2<1. Hence the degree
and Y-degree ratios remain 2:3. Corollary7.4 therefore applies to the
transformed Laurent pair at eta, with p=3,q=11, and propagates powers
22 and 33 on its full positive-valuation interval. Its L(1) allows negative
X-exponents; it still requires nonnegative Y-exponents, which phi preserves.
This rechecks the theorem entrance after the shear.

## 2. The zero-valued boundary

Put H=phi(P). The proved upper face before phi is
c[X(X^2Y-beta)]^22. At direction nu=(1,-2), phi preserves weights
and turns this face into c X^66Y^22. All lower-weight terms remain lower
weight. Thus nu has the unique maximizing vertex T=(66,22), and H has
Y-degree22. Its eta initial form still has endpoint T, and its eta-value
is22. In particular, v_(1,-3)(H)>=66-3*22=0.

Suppose this value were strictly positive. Rotate the normal from nu
toward omega=(1,-3). The finite Laurent support then has a first edge
theta=(rho,sigma) strictly between nu and omega, separating T from a
point that wins at omega. Its valuation is positive, since at theta the
value at T is 22(3rho+sigma)>0. Every direction from eta to theta has
positive valuation at T: these directions lie in the cone with endpoints
eta and theta, both positive on T. Hence theta is in Corollary7.4's
positive interval as defined by Proposition7.3.

It follows that ell_theta(H)=K^22 for a homogeneous Laurent polynomial
K in C[X,X^-1,Y]. Its largest Y-degree is one, with endpoint (3,1).
Since rho is positive, each fixed Y-degree permits at most one X-exponent.
Because theta is a genuine edge, therefore

    K=a X^3Y+b X^k,  ab nonzero, k integral.

The equality of weights gives k=3+sigma/rho. But
-3<sigma/rho<-2, so 0<k<1, impossible. This contradiction proves
v_(1,-3)(H)=0. The same proof for Q uses vertex (99,33) and power33;
its root again has endpoint (3,1). It proves the second equality.
No positivity beyond theta, no source-axis monomial after phi, and no
injective-line assertion on the Laurent chart are used.

## 3. Polynomiality, bracket, and leading forms

Every monomial X^aY^b of phi(P) or phi(Q) has integer a, b>=0, and
section2 gives a-3b<=0. Under psi it becomes x^(3b-a)y^b. Both exponents
are nonnegative, proving polynomiality. The retained vertex maps to
(0,22), respectively (0,33), so equality rather than just inequality
in section2 is also visible in the resulting polynomials.

Direct differentiation gives J(psi(X),psi(Y))=-x. Since phi has
Jacobian one, the new bracket is -kappa x, where kappa is the original
constant bracket in the swapped frame. No nonzero-constant-Jacobian
claim is made on the new plane.

Total degree after psi is (3b-a)+b=4b-a, exactly eta-value before psi.
The monomial map is injective, so different exponents cannot cancel.
The eta values22,33 thus give the asserted ordinary degrees. Applying
psi directly to R gives

    x^16 y^6 (x^-1 y-alpha)^16=y^6(y-alpha x)^16,

and the cube expression gives y^9(y-alpha x)^24. This proves the claim.

## 4. Consumer scope and cheapest failed shortcut

GGHV arXiv:2204.14178v1 Theorem5.1, printed p14, is read at its exact
four-corner input. It requires P endpoints (6,16) and (6,18), and Q
endpoints (9,24) and (9,27), in the stated directions. Its resulting
leading root is x^3 C3 with C3=y^8(a0+a1 y), both a0,a1 nonzero.
The present reduction supplies neither that vertical segment nor that
two-term C3. If one formally shears the displayed ordinary top forms by
y->y+alpha x, their highest x coefficients are proportional to y^16 and
y^24, giving the monomial common root C3=y^8, not y^8(y+1).
Moreover these top-form computations alone do not bound x-degree of all
lower total-degree terms after that additional shear. We do not assert
that further normalization as a theorem.

Thus Theorem5.1 and Corollary5.7 are not verified consumers here. The
first actual missing implication is a polynomial exclusion for this
bracket-x pair with the derived source constraints, or a lawful further
reduction satisfying an existing exclusion's full hypotheses. The route
is left OPEN, not declared impossible. No full Newton polygon is inferred
from the original complete-chain table or these two edge computations.

The theorem uses a plane Newton-edge power and an explicit two-variable
Jacobian determinant. It makes no dimension-free claim and does not
exclude the three-dimensional normalization control.
