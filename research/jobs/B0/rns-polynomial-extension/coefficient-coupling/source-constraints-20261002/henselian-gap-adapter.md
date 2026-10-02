# Henselian gap adapter at every ordinary-target extension

DISCOVER / REPAIR: uniform actual-source valuation adapter and exact pole
cases. No aggregate bound, extension uniqueness, or JC2 conclusion.
2 October 2026. Scratch only; controller owns review and integration.
Base HEAD: `065cb2dc10d97ac64b7f9104847d14a547de97df`.

## 1. One actual source and the new carrier

Keep S=C[x,y], R=C[P,Q], K=Frac(R), L=Frac(S), mu=[L:K].
Use the reviewed primitive 2:3 endpoint and the pending source-constraint
packet, retaining all its polynomial identities, not just their top rows:

    p>q>=2, gcd(p,q)=1, D=p+q, g=gcd(D,2),
    J(P,Q)=kappa, a*beta*kappa!=0,
    P_top=M^2, Q_top=beta*M^3, M=x^p*y^q,
    U=Q^2-beta^2*P^3-2*beta*a*P, deg U=D+2,
    U_top=eta*xy*M, eta=kappa*beta/(p-q),
    P=W^2+A, Q=beta*W^3+(3*beta/2)*W*A+B,
    Z3=W*B-(3*beta/8)*A^2-a,
    Z5=B^2+(9*beta/4)*A*Z3.

Let v=-deg on L, and w=v|K normalized by w=v/g. For ANY normalized
extension nu of w to L, let e=e(nu/w), c=e/g, H=D*c. Thus

    nu(P)=-2H, nu(Q)=-3H, nu(U)=-(D+2)*c.

The coefficient c need not be an integer, but H and all displayed
valuations of field elements are integers. Pass to the henselization
K_w^h and its canonical embedding into the henselization L_nu^h.
The following square root exists INSIDE K_w^h:

    V=Q^2/(beta^2*P^3)
     =1+2a/(beta*P^2)+U/(beta^2*P^3),
    s=the unique square root of V with residue 1,
    rho=Q/(beta*P*s).

Both corrections in V have positive w order, so Hensel's lemma applies.
Exactly rho^2=P and res(Q/(beta*rho^3))=1. The other root -rho has
the opposite leading Q sign; it is not silently identified with rho.
No assertion rho in K or L is made. This is a new valued-field carrier,
not evaluation of the original C[[1/x,1/y]] Laurent series at a corner.

For the actual Euler field E, EP=2*kappa*P implies, by unique extension
of the derivation to the separable algebraic root, E(rho)=kappa*rho.

## 2. The same gap has a uniform exact order

Define in K_w^h

    Delta=beta*rho^3+a/rho-Q.

Its exact norm identity is

    Delta*(beta*rho^3+a/rho+Q)=a^2/P-U.

The right side has nu order -(D+2)*c, since a^2/P has positive
order 2H. The second factor has order -3H, with nonzero leading
coefficient 2beta*rho^3. Consequently, at EVERY extension,

    nu(rho)=-H,
    nu(Delta)=(2D-2)*c>0.                         (1)

Every extension and all its residue degree and ramification remain
present. Equation (1) does not identify them with ordinary source
infinity, or bound their total sum in mu.

## 3. Exact remainder identities in this carrier

Put epsilon=rho-W. It is nonzero: epsilon=0 would make P=W^2 in
the actual source, impossible for a constant nonzero Jacobian mate.
Direct substitution of rho=W+epsilon gives

    A=2rho*epsilon-epsilon^2,
    B=(3beta/2)*rho*epsilon^2-(beta/2)*epsilon^3+a/rho-Delta,
    Z3=-(beta/2)*rho*epsilon^3+(beta/8)*epsilon^4
          -a*epsilon/rho-(rho-epsilon)*Delta.      (2)

The complete fifth remainder, keeping every forcing term, is

    Z5=(3beta^2/16)*rho*epsilon^5-(beta^2/32)*epsilon^6
       -(3beta*a/2)*epsilon^2+(5beta*a/4)*epsilon^3/rho+a^2/rho^2
       -(9beta/2)*rho^2*epsilon*Delta
       +(15beta/4)*rho*epsilon^2*Delta-(5beta/4)*epsilon^3*Delta
       -2a*Delta/rho+Delta^2.                     (3)

These are algebraic identities and transfer to each henselian extension.
The negative-coordinate support of the ORIGINAL formal epsilon does not
transfer. Here epsilon may be a pole, unit, or zero at nu.

Write pole(F)=-nu(F); a negative pole means F has a zero. Let r=pole(W).

## 4. All nonprincipal W cases

If r>H, then epsilon has leading term -W. Equations (2)-(3) give

    Z3_lead=(beta/8)*W^4, pole(Z3)=4r,
    Z5_lead=-(beta^2/32)*W^6, pole(Z5)=6r.        (4)

If r<H, INCLUDING W a unit or zero, then epsilon has leading term rho:

    Z3_lead=-(3beta/8)*rho^4, pole(Z3)=4H,
    Z5_lead=(5beta^2/32)*rho^6, pole(Z5)=6H.      (5)

If r=H, put z=res(W/rho) in the residue field of nu. The possible
leading terms at poles 4H and 6H are, respectively,

    (beta/8)*rho^4*(z-1)^3*(z+3),
    -(beta^2/32)*rho^6*(z-1)^5*(z+5).             (6)

For z!=1 they cannot both vanish. If z=-3, the first may cancel but
the second does not; if z=-5, the second may cancel but the first does
not. The opposite-root case z=-1 gives -2beta*rho^4 and 4beta^2*rho^6,
so is explicitly retained. Only z=1 is principal approximation to rho.

## 5. Principal approximation, including epsilon units and zeros

Suppose r=H and z=1. Set k=pole(epsilon)<H; k can have either sign
or be zero. All terms are retained. From (2), the only candidates for
largest pole are H+3k and -(D-2)*c. Therefore

    k>-(2D-2)*c/3: pole(Z3)=H+3k;
    k<-(2D-2)*c/3: pole(Z3)=-(D-2)*c.

At equality the two leading terms may cancel; only the upper bound
pole(Z3)<=-(D-2)*c is asserted. The remaining two terms in (2) have
strictly smaller pole than the indicated maximum.

From (3), the only largest-pole candidates are

    H+5k, k+2c, -2H.

Indeed the other poles are 6k,2k,3k-H,2k-(D-2)c,
3k-(2D-2)c,-(3D-2)c,-2(2D-2)c, all strictly smaller than that maximum
when k<H. Hence

    k>-(D-2)*c/4: pole(Z5)=H+5k;
    -2H-2c<k<-(D-2)*c/4: pole(Z5)=k+2c;
    k<-2H-2c: pole(Z5)=-2H.                     (7)

At either transition equality, the two largest terms can cancel, so
only the corresponding upper bound is asserted. In particular k=0
(epsilon a unit) gives poles H for BOTH Z3 and Z5. Positive-order
epsilon zeros are covered by k<0, rather than discarded as formal tails.

## 6. Exact scope and the first remaining tree gap

The new adapter justifies use of rho and Delta at EVERY extension while
keeping mixed source valuations, all W versus +/-rho possibilities, and
all gap forcing. It does not justify transporting original Laurent
coefficient support to those extensions, integrality of W over R, or
substituting one visible graded residue cover for the whole degree mu.

Mixed branches with principal W approximation survive (2)-(7). To bound
their aggregate contribution one still needs a uniform source theorem
on the cancellation tree, or complete pointwise boundary regularity of
an appropriate lifted derivation. Neither is proved here.

Bounded independent symbolic checks expanded (3) from the defining
polynomial Z5 and factored the two coefficients in (6); they confirmed
the displayed identities exactly. They are identity checks, not source
existence tests or a terminal characteristic-zero proof. Fresh independent
Luna review of the uniform adapter remains the controller's decision.
