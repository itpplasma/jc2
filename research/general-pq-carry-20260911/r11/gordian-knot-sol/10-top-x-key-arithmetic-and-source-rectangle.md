# Top-x key arithmetic from the literal source rectangle

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH.

This note strengthens R11 note 01 using only the exact source rectangle/top monomial and the full Keller equation. It derives an arithmetic restriction on the x-degree and root divisor of every surviving terminal key potential.

## 1. Highest-x coefficients of a Keller pair are common powers

Work in the standard H6 source coordinates. The exact source rectangles are

    supp P subset [0,mU] x [0,mV],
    supp Q subset [0,nU] x [0,nV],                      (1)

with nonzero top monomials

    [x^(mU)y^(mV)]P !=0,
    [x^(nU)y^(nV)]Q !=0.                                (2)

Thus

    deg_x P=mU,
    deg_x Q=nU.                                         (3)

Write their highest-x coefficient polynomials

    P=p0(y)x^(mU)+lower_x,
    Q=q0(y)x^(nU)+lower_x.                              (4)

By (1)-(2),

    deg p0=mV,
    deg q0=nV.                                          (5)

The coefficient of x^((m+n)U-1) in `J(P,Q)=kappa` is zero and equals

    mU*p0*q0'-nU*p0'*q0.                                (6)

Hence

    m*p0*q0'-n*p0'*q0=0.                                (7)

Because gcd(m,n)=1, UFD factor multiplicities give a polynomial `H0(y)` and nonzero constants a0,b0 with

    p0=a0*H0^m,
    q0=b0*H0^n.                                         (8)

Equation (5) then gives

    deg H0=V.                                           (9)

This is a direct source-row theorem; no generic root or GGV quotient is needed.

## 2. Highest-x equation for the terminal key potential

Use the global conformally Hamiltonian potential S from R11 note 01:

    S_x=K,
    V=(m+n+c)x d/dx-cy d/dy+c X_S,                     (10)

with `K !=0`, `deg_x K>=1` at a hypothetical terminal contact.

Put

    s=deg_x S=deg_x K+1 >=2,
    S=s0(y)x^s+lower_x.                                 (11)

The x-degree `mU+s-1` part of `V(P)=mP` must vanish because its degree is strictly above deg_x P. Only the Hamiltonian term contributes, and its coefficient is

    c*(mU*s0'*p0-s*s0*p0')=0.                           (12)

Dividing the integer U yields

    mU*s0'*p0-s*s0*p0'=0.                               (13)

Substitute p0=a0 H0^m and cancel the nonzero common factor:

    U*s0'*H0-s*s0*H0'=0.                                (14)

The same equation follows independently from V(Q)=nQ.

## 3. Divisor and degree consequences

Equation (14) is a polynomial identity. For every root lambda of H0,
valuation comparison gives

    U*ord_lambda(s0)=s*ord_lambda(H0).                  (15)

There can be no root of s0 outside H0, by the same equation. Therefore as divisors on A1,

    U div(s0)=s div(H0).                                (16)

Taking degrees and using (9),

    U*deg(s0)=s*V.                                      (17)

Let

    d=gcd(U,V),
    U=d*alpha,
    V=d*beta,
    gcd(alpha,beta)=1.                                  (18)

Then (17) implies

    alpha | s.                                          (19)

Thus

    deg_x S == 0 mod alpha,
    deg_x K == -1 mod alpha.                            (20)

This is an exact arithmetic restriction on every surviving nonzero terminal key.

More precisely, let

    g=gcd(U,s).                                          (21)

UFD factor multiplicities in (16) give a polynomial R0(y) and units such that

    H0=unit*R0^(U/g),
    s0=unit*R0^(s/g).                                   (22)

So the top x coefficient of the key potential and the original top-x common root share exactly one primitive root divisor.

## 4. Strict terminal radial order forces a large zero

In the terminal radial chart

    x=A(t)+z*t^R,
    y=t^-H,                                              (23)

the surviving key satisfies

    maxdeg_t K(X,Y)<-H.                                 (24)

Its top x coefficient is

    K=s*s0(y)x^(s-1)+lower_x.                           (25)

The z^(s-1) coefficient of the pullback is exactly

    s*s0(t^-H)*t^((s-1)R).                              (26)

No lower x-degree source term contributes to this z power. Therefore EVERY monomial y^j occurring in s0 obeys

    (s-1)R-jH<-H.                                       (27)

Hence

    ord_(y=0) s0 >= floor((s-1)R/H)+2.                  (28)

In particular y=0 is a root of H0. If

    gamma=ord_0 H0,                                     (29)

then (15) gives the exact equality

    ord_0 s0=s*gamma/U.                                 (30)

Combining (28)-(30):

    s*gamma/U >= floor((s-1)R/H)+2.                    (31)

Since gamma<=deg H0=V,

    s*V/U >= floor((s-1)R/H)+2.                        (32)

The stronger form is (31), retaining the actual source root multiplicity gamma.

## 5. The original top monomial also constrains the final radial slope

The nonzero source monomial `x^(mU)y^(mV)` contributes to the pullback a unique z^(mU) term

    const*z^(mU)*t^(m(UR-VH)).                          (33)

No monomial of smaller x-degree can cancel this z^(mU) coefficient. Since the complete terminal F has no radial row above mD,

    UR-VH<=D.                                           (34)

Using

    R-H=(m+n)D,                                         (35)

this becomes

    [U(m+n)-1]D <= (V-U)H.                              (36)

Equivalently

    H/D >= [U(m+n)-1]/(V-U).                            (37)

Equations (31),(36) are simultaneous necessary integer inequalities for every terminal key state.

## 6. What these inequalities do and do not prove

Equations (19)-(22) are exact structural restrictions. Equations (31),(36) use only the strict terminal key order and original top monomial.

They do not, by themselves, visibly contradict all positive integers. In particular (36) is an upper bound on R/H after rewriting `R=H+(m+n)D`, while (31) is a lower bound on the available root multiplicity gamma.

The promising next comparison is with the H6/starting-corner multiplicity restrictions on the actual highest-x root H0 and with the strict-successor/contact arithmetic transported by the radial chain. If those bounds force

    gamma < (U/s)*(floor((s-1)R/H)+2),

the terminal contact is impossible.

No such external multiplicity bound is silently assumed here.