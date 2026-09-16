# Frozen R12-04 predictions: finite algebraization is not rational descent

2026-09-16. AUTHOR DERIVATION / experiment predictions, independent review pending.
These predictions are frozen before the standalone regression checker is executed. Exploratory exact algebra has already selected the fixtures below; that selection is not described as a blind test.

## Universal prediction

In the terminal cover completion C(z)((tau)), tau=t^-1, let V=-(tau/D)partial_tau+N with N strictly raising tau order, V(r)=r, V(zeta)=0, r=R0 tau^-D(1+O(tau)), zeta=psi+O(tau), and psi nonconstant. Predict that residue identifies the ENTIRE completed V-constant field with C(z), that this constant field is finite algebraic over C(zeta), and that the uniquely normalized eigenfunction Yhat=tau^H+O(tau^(H+1)) is algebraic over the original source field. With g=gcd(H,D), H0=H/g, D0=D/g and M(S,T) the minimal polynomial of R0^H0 over C(psi), the explicit equation is

    M(zeta, r^H0 * Yhat^D0)=0.

This is a finite-algebraization theorem, NOT a rational-globalization theorem. Under Sol's closed-constant-field input L^V=C(zeta), predict that M stays irreducible over L, so its degree is an actual lower bound for the extension needed by the normalized eigenfunction.

## Control A: a small exact rational-mate control

Take m=2,n=3,E=D=H=1,R=6 and

    h=z^2+2, k=z^3+3z,
    3h'k-2hk'=-12,
    P=y^-2*h(x*y^6), Q=y^-3*k(x*y^6), kappa=12.

Q is polynomial but P has the forbidden monomial 2*y^-2. After P -> P-1, the lifted V is polynomial, its original source key is polynomial, and the normalized terminal eigenfunction is algebraic but not rational. Predict its exact polynomial equation

    ((P-1)^3-Q^2)*Y^6 - 3*(P-1)*Y^2 - 2 = 0.

At x=0 its normalized branch is

    Y=y*(1-y^2/2)^(-1/2),

which is not rational. This proves a failure of algebraicity/polynomial-Euler-field/termwise-polynomial-correction alone, not a counterexample to the COMPLETE polynomial Keller hypothesis.

## Control B: a degree-gcd-three source-envelope control

Take m=2,n=3,E=D=3,H=1,R=16 and

    h=z^6+z^4+(5/8)z^2+3/32,
    k=z^9+(3/2)z^7+(21/16)z^5+(35/64)z^3+(63/512)z.

Predict

    3h'k-2hk'=-189/8192,
    k^2-h^3=-27*(16z^4+13z^2+8)/262144,
    kappa=567/8192.

Set P=y^-6*h(x*y^16), Q=y^-9*k(x*y^16), then translate P -> P-1. The top rectangle data are U=3,V=45, gcd(U,V)=3. Q is polynomial; P violates polynomial descent in exactly one Laurent monomial, (3/32)y^-6. Upper rectangle bounds, pure top rows and a strict upper-successor inequality survive, but the actual H6 starting-corner and complete U1/source-incidence hypotheses are NOT claimed.

Predict J(P-1,Q)=kappa exactly. Since Q is polynomial, partial_P is polynomial, and

    V_1 = (16/3)x partial_x - (1/3)y partial_y - 2 partial_P

is polynomial even though the other frame derivation is not polynomial. Its key is K=6Q_x/kappa, a nonzero polynomial strictly below y at the terminal place.

[Sign to be checked independently: K=A/c-y with V_y=-A gives K=-6Q_x/kappa, because partial_P(y)=-Q_x/kappa and V_1(y)=-y/3+2Q_x/kappa. The checker must reject the positive sign in the preceding displayed prediction; retain this deliberately explicit sign audit rather than silently accepting a remembered formula.]

For L=6 and f_0=1, predict the normalized series Yhat=sum_j f_j(z)tau^(1+6j), with

    f_j = (9*k*f'_(j-1)+(1+6(j-1))*k'*f_(j-1))/(j*kappa).

Every term becomes an original source polynomial under z=x*y^16,tau=y, and deg_z f_j=8j. At z=0,

    Yhat=y*(1-(32/3)y^6)^(-1/6).

Predict its exact algebraic relation R((P-1)Y^6, ((P-1)^3-Q^2)Y^18)=0, where

    R(U,V)=2579890176 U^2+684913065984 U V-57316896 U
           -576460752303423488 V^3+415615395299328 V^2
           -37456183296 V+964467.

The relation follows by eliminating w from

    U=w^3+w^2+(5/8)w+3/32,
    V=27*(16w^2+13w+8)/262144.

## Standalone checker obligations

Independently differentiate original source P,Q; verify Wronskians, source constants, top/support inventory, potential/key signs, first formal rows, the algebraic equations, and the nonrational specialization. Check exact polynomial gcds for the passport rather than relying on numerical roots. Check source-polynomial membership of correction terms separately from membership of P itself. Include a genuine polynomial Keller automorphism control whose normalized negative eigenfunction is rational when the non-Galois terminal passport is absent.

A finite PASS validates these definitions and the accompanying written proofs at their stated scopes; it does not close H9, H10, rational globalization or JC2.
