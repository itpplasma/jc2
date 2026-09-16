# Native polynomial producer through a smooth non-plane intermediate surface

Status: AUTHOR-PROOF construction family and sufficient producer equations;
constant-bracket producer OPEN. This is independent of the terminal corner
ansatz. The intermediate surface is explicitly NOT asserted to be A2. Only the
final composed pair on the original polynomial x,y-plane would meet the target.

## 1. A polynomial family retaining the collision

For any integer n>=2 define native polynomials

    D=1+x^n y,
    q=xD,
    w=D^n,
    r=(D^n-1)/x^n
      =sum_{j=1}^n binomial(n,j) x^(n*(j-1)) y^j.

Thus there is a polynomial morphism from A2 to the surface

    S_n=Spec C[q,w,r]/(q^n r-w(w-1)),
    phi_n(x,y)=(q,w,r).                             (9)

The surface is smooth: the three partial derivatives of its defining equation
can never vanish together on it. It is not A2: over q!=0 it is C* times A1;
over q=0 it is the disjoint union of the two affine r-lines w=0,1. Hence
chi_c(S_n)=2. This is NOT an illicit plane slice.

The map has function-field degree exactly n. Indeed C(x,y)=C(q,D),
x=q/D and y=(D-1)D^n/q^n, while C(S_n)=C(q,w)=C(q,D^n). The one-variable
extension D -> D^n has degree n.

For n=4, both (1,0) and (-1,-2) map to (q,w,r)=(1,1,0). These are exact QQ
points and every polynomial in q,w,r preserves that collision.

## 2. The precise Poisson structure

Define a bracket on B_n=C[q,w,r]/(q^n r-w(w-1)) by

    {q,w}=q^n, {q,r}=2w-1, {w,r}=n r q^(n-1).        (10)

The defining relation brackets to zero with each generator, so the bracket is
well-defined. It is the inverse of the nowhere-vanishing regular 2-form

    omega=dq wedge dw/q^n.

Near q=0 this equals dq wedge dr/(2w-1), which is regular and nonzero on each
of the w=0,1 components. The native identities are

    J_xy(q,w)=n q^n,
    J_xy(q,r)=n(2w-1),
    J_xy(w,r)=n^2 r q^(n-1).

Consequently, for ANY polynomials F,G in q,w,r,

    J_xy(F(phi_n),G(phi_n))=n {F,G}(phi_n).           (11)

This is a direct chain-rule identity. The intermediate volume form is not
being replaced by dx wedge dy without its explicit factor n.

## 3. A sufficient terminal construction, not a coverage assertion

Fix n=4. Produce F,G in B_4 with

    {F,G}=1.                                       (12)

Then the native polynomials

    P(x,y)=F(phi_4(x,y))/4,
    Q(x,y)=G(phi_4(x,y))

have J(P,Q)=1 and identify (1,0) and (-1,-2). This would be an ACTUAL plane
counterexample with an immutable exact collision. No claim that S_4 is A2 is
needed. Alternatively (11) and the field tower show degree at least four.
Every denominator from the rational construction has already disappeared from
phi_4; (12) is the sole unproduced input for this sufficient construction.
It is not known here whether such a pair exists. This is not claimed equivalent
to JC2 and no arbitrary plane counterexample is asserted to lie in this family.

## 4. Exact coefficient equations for X1, outside the corner sector

Use the unique normal form

    F=F0(q,r)+w F1(q,r), G=G0(q,r)+w G1(q,r),

obtained by the monic reduction w^2=w+q^n r. Before reduction, the bracket is

    (2w-1)(F_q G_r-F_r G_q)
      +q^n(F_q G_w-F_w G_q)
      +n r q^(n-1)(F_w G_r-F_r G_w).                 (13)

Expand (13)-1, reduce all powers of w, and set EVERY coefficient of both
normal-form parts to zero. This is a finite bilinear system for any prescribed
finite supports. No degree bound is imposed by the theorem. These are literal
polynomial equations over Q, not modular, Laurent or generic-stratum tests.
An arbitrary solution over C gives a counterexample by (11); rational solutions
admit the supplied validator directly, algebraic solutions need their exact
number field. X1 must NOT import H9/H10 exclusions as constraints here.

## 5. A tempting false shortcut and the next exact calculation

The unit already IS a sum of two brackets:

    1={q,r(2w-1)} - [6/(n-1)] {w,rq}.                (14)

This identity DOES NOT supply a single pair satisfying (12). Exactness of the
volume form, or generation of the unit ideal by brackets, must not be confused
with a single global polynomial Darboux pair. The distinction is visible in
(14), rather than hidden inside a finite-generation assumption.

The immediate bounded discovery test is to choose several explicit F (including
mixed q,r,w terms), and solve (12) for G in a finite normal-form support by
exact linear algebra, returning a dual nonmembership certificate whenever it
fails. Such a certificate excludes only its named F and support, never the
unbounded producer (12).
