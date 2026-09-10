# The rational target repair is impossible for this exact source blowup

AUTHOR PROOF, independent review pending. This excludes a construction
mechanism for a specific exact control. It is not an exclusion of JC2
counterexamples generally.

Write y for the new source coordinate Y, and set

    H=2y+xy^2,
    P=H^2+1+xy,
    Q=H^3+(3/2)(1+xy)H+(3/8)x.

These are the polynomials obtained from the rational constant-Jacobian
control by substituting the old source coordinate 1+xy. Direct calculation
gives [P,Q]=-3x/8. For target coordinates U,V define

    D(U,V)=4V^2-(U-1)(2U+1)^2.

The exact pullback factorization is

    D(P,Q)=x^2 E(x,y)/16,
    E(x,y)=8xy^3+24y^2+9.                                  (1)

The polynomial D is irreducible: over C(U) its quadratic equation in V
would split only if U-1 were a square, which it is not. The polynomial E
is irreducible in C[x,y]: it is primitive and linear in x, and y^3 is
coprime to 24y^2+9.

## No rational target map can correct the Jacobian

Let R(U,V),S(U,V) be arbitrary rational functions. If their compositions
R(P,Q),S(P,Q) are polynomials, they cannot have a nonzero constant Jacobian.

Proof. The line x=0 maps dominantly to D=0, since there

    P=4y^2+1,       Q=8y^3+3y.

Its image is dense in D: P is nonconstant and D is irreducible. Equivalently,
the rational inverse parameter is 2y=2V/(2U+1) at the generic point. Thus a
target polynomial not divisible by D has nonzero restriction at the generic
point of x=0. By (1) the vanishing order of D(P,Q) at that line is exactly 2.
Factoring numerators and denominators now proves, for every nonzero rational
target function h,

    ord_(x=0) h(P,Q)=2 ord_D h.                             (2)

Take h=R_U S_V-R_V S_U. If h=0, the composed Jacobian is zero. Otherwise the
chain rule and (2) give

    ord_(x=0)[R(P,Q),S(P,Q)]=1+2 ord_D h.

This is odd, so it cannot equal the order zero of a nonzero constant. The
argument covers all rational target modifications simultaneously; it does
not depend on a selected ansatz for R,S.

## The extra preimage is a second pole obstruction

The other divisor E=0 lies generically in x!=0, where [P,Q] is nonzero.
It also maps dominantly to D=0. Indeed substituting
x=-(24y^2+9)/(8y^3) gives

    P=(64y^4+16y^2+9)/(64y^2),
    Q=-(8y^2-3)(8y^2+3)^2/(512y^3),

and P is nonconstant. Since D(P,Q) has multiplicity one on E,

    ord_E h(P,Q)=ord_D h.

A target determinant with a pole on D therefore produces a Jacobian pole
along E, where the source Jacobian has no zero available to cancel it.
This independently exposes the extra-preimage difficulty in a proposed
division by the image-curve equation.

The first obstruction is already the parity in (2): compensation would
require ord_D h=-1/2, impossible for a rational target function. Adjoining
a square root of D changes the target field and introduces an auxiliary
surface; it is not a rational target modification of the original plane.
No candidate obtained by such an extension is asserted here. A different
source construction would require a fresh analysis.

The checker differentiates the original polynomials directly, verifies (1),
and verifies the two parametrizations and their nonconstant image coordinates.
These exact checks support the authored valuation proof, not independent
review or an unrestricted inverse/counterexample certificate.
