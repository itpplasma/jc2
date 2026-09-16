# Native terminal validation and exact scope

TERMINAL CANDIDATE: NONE. No polynomial Poisson pair or plane Keller counterexample is asserted. This file records the decoder and rejection controls actually checked.

## Complete two-equation normal form

Write F=A+wB and G=C+wE with A,B,C,E in C[q,r]. Set T=q^n r and

    K0=A_q C_r-A_r C_q,
    K1=A_q E_r+B_q C_r-A_r E_q-B_r C_q,
    K2=B_q E_r-B_r E_q.

The exact reduced bracket is N0+w N1, where

    N0=-K0+2T K1+T K2
        +q^n(A_q E-B C_q)
        +n r q^(n-1)(B C_r-A_r E),

    N1=2K0+K1+(1+2T)K2
        +q^n(B_q E-B E_q)
        +n r q^(n-1)(B E_r-B_r E).

The full equation is N0=1 AND N1=0. Both parts are retained in every matrix. This is not a trace equation. The formula follows by reducing w^2=w+T and w^3=w(1+T)+T.

## Native polynomials and field degree, for every n>=2

Let D=1+x^n y. The polynomial formulas are

    q=xD, w=D^n,
    r=sum_{j=1}^n binomial(n,j) x^(n(j-1)) y^j.

They satisfy q^n r=w(w-1). Differentiation gives J(q,w)=n q^n. Differentiating the relation then gives the polynomial identities

    J(q,r)=n(2w-1),
    J(w,r)=n^2 r q^(n-1).

These imply J(F(phi_n),G(phi_n))=n{F,G}(phi_n) for every F,G by the derivation rule.

The surface field is C(q,w), with r=w(w-1)/q^n. The extension to the native field is obtained by adjoining D with D^n=w; conversely x=q/D and y=w(D-1)/q^n. The polynomial Z^n-w is Eisenstein for the prime w in C(q)[w], so the field degree is exactly n. No birational identification with the native plane is used.

For even n, direct substitution gives phi_n(1,0)=phi_n(-1,-2)=(1,1,0), and the two source points are distinct. Thus a genuine bracket-one pair would yield native P=F(phi_n)/n, Q=G(phi_n) with literal Jacobian one and this collision, without any H9/H10 or coverage hypothesis.

## Executed independent controls

scripts/check_structural.py reconstructs the relation, all three generator Jacobians, and both collisions separately at n=2,4,6. Along with the finite-jet identities, polynomial Poisson shears, two actual affine charts, and the following falsifier, it performs 99 exact assertions over QQ using SymPy 1.14.0.

The colliding control

    F=q, G=r(2w-1)

has bracket 1+6q^n r, NOT 1. The sum identity with -6/(n-1){w,rq} is checked independently. scripts/poisson.py expands its native P,Q and rejects it by the globally nonconstant Jacobian, despite its exact collision. Pointwise Jacobian checks and a sum of brackets cannot pass this validator.

The additional control in 09 has a true rational bracket-one mate with a q-denominator. It is excluded from polynomial candidates before native acceptance; its two nonzero divisor principal parts are proved explicitly.

## Validator limits

validate_rational_candidate accepts QQ polynomial input, reduces the bracket exactly, reconstructs expanded QQ[x,y] native coordinates, computes the full native Jacobian, and checks the two distinct source points. It is a rational-coefficient validator, not a claimed arbitrary-number-field implementation. No algebraic-coefficient candidate was produced, so no number-field candidate or inverse identities were checked.

No final native P,Q exists to commit. The producer equation for unrestricted mixed F,G remains OPEN; the unbounded theorems in 01,05,09 retain only their stated family scopes.
