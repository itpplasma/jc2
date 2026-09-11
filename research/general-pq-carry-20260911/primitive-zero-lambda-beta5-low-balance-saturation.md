# Forced saturation of the four lowest beta5,s14 balance orders

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This combines the universal endpoint trichotomy, the cube-defect multiplicity law, and the universal balanced-leading saturation control. It proves that the four beta5,s14 balances

    a=3,6,9,12  (rho=1,2,3,4)

cannot be closed at leading endpoint order: every actual survivor is forced onto the exact saturation locus

    q^3=36 G r^2,
    n=q^2/(6r).

Thus these four orders are one next-jet problem, not four independent coefficient cases.

## 1. Setup

Take

    (alpha,beta,p,q_target)=(4,5,8,12),
    d=4, Delta=1, delta=4,
    g=20, s=14.

For a balance order

    a=3rho,
    rho in {1,2,3,4},                                    (1)

write the leading hatted data

    Hhat=G+...,
    Nhat=x^rho n+...,
    Qhat=x^(2rho) q+...,
    Rhat=x^(3rho) r+... .                                (2)

Then

    n^2=Gq,                                               (3)

and

    (rho-8)nq' +(12-2rho)n'q
      +8Gr' -2(16-3rho)G'r=0.                            (4)

For these four endpoint orders the fixed t^5,t^10,t^15 remainder modes have not yet entered the first hatted remainder slice. The higher-band variable-tail theorem therefore gives

    deg r<=2.                                             (5)

Also

    deg q<=2s-g=8,
    deg n<=s=14.                                         (6)

## 2. Degree comparison forces the full 14/8/2 degrees

Put

    j=deg q,
    e=deg r.

Equation (3) and monicity of G give

    deg n=(20+j)/2.                                      (7)

The N,Q term in (4) has top w-degree

    (20+3j)/2-1,                                         (8)

with top coefficient, after removing nonzero leading coefficients,

    (rho-8)j +(12-2rho)(20+j)/2
      =60-10rho-j.                                       (9)

For `rho<=4` and `j<=8`, (9) is nonzero.

The H,R term has top degree

    20+e-1,                                               (10)

with top coefficient proportional to

    4e-(16-3rho)20.                                      (11)

For `rho<=4` and `e<=2`, (11) is nonzero.

Hence the two exact polynomial degrees in (4) must agree. Equations (8),(10) give

    3j=20+2e.                                             (12)

With integer `0<=e<=2`, `0<=j<=8`, the only solution is

    **e=2, j=8.**                                        (13)

Then (7) gives

    **deg n=14.**                                        (14)

Thus every survivor uses the full allowed variable-tail, Q and N degrees.

## 3. Local multiplicities force divisor equality

At a root of G write

    A=ord G,
    B=ord q,
    C=ord r.

For roots not dividing r, the universal cube-defect theorem gives

    A=3B                                                   (15)

because `rho=1,2,3,4` all lie below `4delta/3=16/3`.

At a root of r, `C<=2`. The local leading-order alternatives are those of `primitive-zero-lambda-balance-cube-defect.md`.

### rho=1,2,3

If N,Q were strictly earlier, its coefficient would require

    B/A=3-rho/2,

namely `5/2,2,3/2`. Combined with the strict-order inequality and `C<=2`, none is possible with positive integral A,B.

If H,R were strictly earlier, its coefficient would require

    C/A=4-3rho/4,

namely `13/4,5/2,7/4`; again `C<=2` and integrality make these impossible.

Therefore every root of G lying over a root of r obeys

    **3B=A+2C.**                                         (16)

### rho=4

Here the two strict ratios are `B=A` and `C=A`.

- N,Q-earlier requires `A<C`, hence with `C<=2` the only possible local pattern is `A=B=1,C=2`.
- H,R-earlier requires `C=A` and `B>A`, so its contribution `3B-A` is at least `2C+3`.

Now sum the quantity `3B-A` over the roots of G. Since `deg q=8` and `deg G=20`, the total available excess, including any roots of q outside G, is exactly

    3*8-20=4.                                            (17)

An H,R-earlier root already contributes at least five, impossible. The sole N,Q-earlier pattern contributes two, but it can occur only when r has one double root and then the remaining degree of G away from r is nineteen, contradicting (15), where that degree must be a multiple of three. Hence the strict alternatives are impossible and (16) holds here as well.

## 4. No missing roots and the global divisor identity

Let `C_G` be the total multiplicity of r at roots which also lie in G. Summing (15)-(16) over roots of G gives

    3*deg(q|_G)=20+2 C_G.                                (18)

Any root of q outside G contributes a nonnegative multiple of three to `3 deg q`. Since `deg q=8`,

    24=20+2 C_G+3E,
    E>=0.                                                 (19)

As `0<=C_G<=deg r=2`, the only integer solution is

    C_G=2,
    E=0.                                                  (20)

Thus every root of r lies in G, q has no root outside G, and globally

    **3 div(q)=div(G)+2 div(r).**                        (21)

Therefore for one constant `C in C*`,

    q^3=C G r^2.                                         (22)

## 5. The leading coefficient forces C=36

Let the leading coefficients of n,q,r be `n0,q0,r0`. Since G is monic, (3) gives

    n0^2=q0.                                              (23)

With `j=8,e=2`, the top coefficient of (4) is

    4(26-5rho)n0 q0 -24(26-5rho)r0=0.                  (24)

For `rho=1,2,3,4` the common factor is nonzero, hence

    r0=n0 q0/6.                                          (25)

Taking leading coefficients in (22) and using (23)-(25),

    C=q0^3/r0^2=36.                                      (26)

Thus

    **q^3=36 G r^2.**                                    (27)

Finally (3),(27) and the leading coefficient sign give

    **n=q^2/(6r).**                                      (28)

## 6. The leading balance is identically saturated

`primitive-zero-lambda-balanced-leading-saturation.md` proves that (27)-(28) make the complete balance equation (4) an identity for every delta,rho. Thus no further manipulation of (4) can exclude these orders.

An exact primitive marked control is

    r=w^2,
    q=c w^3(w^5+1),  c^3=36,
    n=(c^2/6)w^4(w^5+1)^2,
    G=w^5(w^5+1)^3,

which has the required degrees, is depressed and primitive, and contains the marked w^4 factor at kappa=0.

## 7. Frontier consequence

The four orders

    a=3,6,9,12

are now one **saturated next-jet/opposite-end problem**. They must not be reopened as four leading coefficient systems.

The remaining beta5 endpoint types are:

1. the saturated family (27)-(28), requiring a next-jet or opposite-end theorem;
2. `a=15,rho=5`, whose raw fixed t^5 candidate is excluded by balance-degree
   quantization before the common next-jet model;
3. the constant-tail resonance `a=16`, now known to require `rho>=6`;
4. the narrow balance resonance `a=18,rho=6`.

This is a reduction and a stopping rule, not a closure of beta5,s14 or unrestricted JC2.
