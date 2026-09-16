# Frozen R12-04 predictions: finite algebraization is not rational descent

2026-09-16. AUTHOR DERIVATION / experiment predictions, independent review pending.
Controls A/B and the universal prediction were committed before the first standalone regression execution. Their fixtures were selected by exploratory exact algebra, not a blind experiment. The first execution passed 188 assertions. The later Control C below is frozen before its additional checker execution.

## Universal prediction

In C(z)((tau)), let V=-(tau/D)partial_tau+N with N strictly raising tau order, V(r)=r, V(zeta)=0, r=R0*tau^-D*(1+O(tau)), and zeta=psi+O(tau), psi nonconstant. Predict that residue identifies the entire completed V-constant field with C(z), a finite algebraic extension of C(zeta). For g=gcd(H,D), H0=H/g, D0=D/g, and M(S,T) the minimal polynomial of R0^H0 over C(psi), the uniquely normalized eigenfunction obeys

    M(zeta, r^H0*Yhat^D0)=0.

This predicts finite algebraization, NOT rational descent. Under Sol's L^V=C(zeta), predict that M stays irreducible over L and gives a genuine extension-degree lower bound.

## Control A: exact rational-mate control

Take m=2,n=3,E=D=H=1,R=6,

    h=z^2+2, k=z^3+3z, 3h'k-2hk'=-12,
    P=y^-2*h(x*y^6), Q=y^-3*k(x*y^6), kappa=12.

Q is polynomial; P has exactly one forbidden Laurent monomial, 2*y^-2. After P -> P-1, V, the key, and every formal correction term are source polynomials, but Yhat is algebraic nonrational. Predict

    ((P-1)^3-Q^2)*Yhat^6-3*(P-1)*Yhat^2-2=0,
    Yhat(0,y)=y*(1-y^2/2)^(-1/2).

This is NOT a complete polynomial Keller counterexample. In addition to P's pole, Q has a nonreduced zero fibre and its gradient vanishes along y=0; the full source frame is not polynomial and unimodular.

## Control B: degree-gcd-three source envelope

Take m=2,n=3,E=D=3,H=1,R=16,

    h=z^6+z^4+(5/8)z^2+3/32,
    k=z^9+(3/2)z^7+(21/16)z^5+(35/64)z^3+(63/512)z.

Predict

    3h'k-2hk'=-189/8192,
    k^2-h^3=-27*(16z^4+13z^2+8)/262144,
    kappa=567/8192.

Set P=y^-6*h(x*y^16), Q=y^-9*k(x*y^16), then translate P -> P-1. The upper rectangle data are U=3,V=45, gcd(U,V)=3. The only forbidden Laurent monomial of P is (3/32)y^-6. Q is polynomial but its gradient has the common factor y^6. The actual H6 starting-corner and complete U1/source-incidence hypotheses are NOT claimed.

Predict

    J(P-1,Q)=kappa,
    V_1=(16/3)x*partial_x-(1/3)y*partial_y-2*partial_P,
    K=-6*Q_x/kappa.

Sign history: the first prediction commit displayed a positive key sign and immediately corrected it in brackets before checker execution. The negative sign above is the corrected prediction and is independently tested from K=A/c-y, V_y=-A.

For f_0=1, predict Yhat=sum_j f_j(z)tau^(1+6j), with

    f_j=(9*k*f'_(j-1)+(1+6(j-1))*k'*f_(j-1))/(j*kappa).

Every term is an original source polynomial under z=x*y^16,tau=y, and deg_z f_j=8j. Predict

    Yhat(0,y)=y*(1-(32/3)y^6)^(-1/6).

The exact algebraic equation is R((P-1)Yhat^6,((P-1)^3-Q^2)Yhat^18)=0, where

    R(U,V)=2579890176 U^2+684913065984 U V-57316896 U
           -576460752303423488 V^3+415615395299328 V^2
           -37456183296 V+964467.

Independent oracle: eliminate w from U=w^3+w^2+(5/8)w+3/32 and V=27*(16w^2+13w+8)/262144.

## Control C: exact degree-three nonrationality AFTER deck descent

Additional predictions, frozen after the first 188-assertion run but before testing this control. Use the same h,k as Control A and take D=1,H=2,R=7,kappa=6:

    P=x^2*y^6+2/y, Q=x^3*y^9+3*x*y^2.

Translate P -> P-1. Predict the full constant Jacobian 6, polynomial V, polynomial key K=-Q_x/6, and one forbidden P monomial 2/y. Again the Q gradient is degenerate on y=0, so this is not the complete marked system.

On x=z*t^7,y=t^-2, the deck involution is (z,tau)->(-z,-tau). Predict that the normalized formal eigenfunction Yhat=tau^2+lower is deck invariant, that EVERY correction is an original source polynomial, and that

    ((P-1)^3-Q^2)*Yhat^3-3*(P-1)*Yhat-2=0

is its irreducible cubic over C(x,y).

For f_0=1, the correction recurrence is

    f_j=(3*k*f'_(j-1)+(2+2(j-1))*k'*f_(j-1))/(12*j),
    Yhat=sum_j f_j(z)*tau^(2+2j), deg_z f_j=2j.

Independent irreducibility oracle: in the birational source coordinates Z=x*y^3,u=1/y, set p=Z^2+2u,q=Z^3+3Zu. The shifted inverse coordinate Zhat solves Zhat^3-3(p-1)Zhat+2q=0. With v=Zhat-Z this becomes

    v^3+3Z*v^2+(3-6u)*v+3Z=0.

Its coefficient of u is -6v, coprime to the constant-in-u term over C(Z)[v], giving irreducibility as a primitive linear polynomial in u. Also Yhat=2/(p-1-Zhat^2) and Zhat=q*Yhat/((p-1)*Yhat+1), so the two extensions have the same degree three.

Warning: Yhat(0,y)=y/(1-y/2) is rational in this control. A one-line specialization test would miss the cubic obstruction; use the irreducibility proof.

## Checker obligations and scope

Independently differentiate original source P,Q; check complete constant Jacobians, Wronskians, exact passport gcds, support inventories, both frame components, key signs, formal rows and eliminated algebraic equations. Check correction-term polynomiality separately from P polynomiality. Include a genuine polynomial Keller automorphism allowing a rational negative eigenfunction when the mixed terminal passport is absent, and a two-Laurent-end control retaining finite branching.

Finite PASS results validate these exact identities and the accompanying proofs at their stated scopes. They do not close H9, H10, rational globalization or JC2. No independent referee review or full repository gate is claimed.
