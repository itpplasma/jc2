# Complete exclusion of the beta=5,s=12,r=5 Cantor e=2 branch

11 September 2026. AUTHOR PROOF with exact characteristic-zero elimination
certificate; independent review pending. Original unrestricted JC2 remains
OPEN.

This continues the finite Cantor classification after the complete e=1
exclusion.

## 1. Square-core and e=2 Cantor data

Keep

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,

with

    beta=5, d=4, g=20, s=12,
    R=c5 t^5+c0,
    c5*c0!=0.

Put

    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,
    deg U=4,
    deg V<4.

For the surviving Cantor e=2 class the one-step reduction identity is

    R-V^2=lambda t^2 U.                                 (1)

The degree comparison in `primitive-zero-lambda-low-r-cantor-cases.md` gives
`deg V=3` and

    lambda=-v3^2,

where

    V=v3 t^3+v2 t^2+v1 t+v0.

The universal low-order bracket lemma
`primitive-zero-lambda-torsion-low-order-bracket.md` gives

    v0^2=c0,
    v1=0,
    v2!=0.                                               (2)

Also v3!=0 by deg V=3. Thus no later normalization discards a coefficient-zero
stratum.

Expanding (1) gives the exact monic quartic

    U=t^4+((2v2v3-c5)/v3^2)t^3
        +(v2^2/v3^2)t^2
        +(2v0/v3)t
        +(2v2v0/v3^2).                                  (3)

## 2. Constant normalization and high square-root rows

Use the same harmless constant monic-preserving rescaling as in the e=1 proof
to normalize

    v0=1.                                                (4)

It changes c5 by a nonzero complex factor only and preserves source characters.
Write

    K=u t^8+k7 t^7+...+k0.                              (5)

From

    N=K U+V,
    H=(K^2 U+2 K V+v3^2 t^2)/u^2,                       (6)

impose the degree-collapse/source-character high part

    H=t^20+p15 t^15+terms of t-degree <=11,              (7)

where p15 is a complex constant.  The eight coefficients at
`t^19,t^18,t^17,t^16,t^15,t^14,t^13,t^12` solve monically and triangularly for
`k7,...,k0`.  No coefficient parameter is inverted.

Let

    N=sum_(i=0)^12 n_i t^(12-i),
    C_j=sum_(a+b+c=j) n_a n_b n_c.                       (8)

For beta=5 the homogeneous j=0,2,3,4 members of the beta-step integral ladder
are

    (20/3) C_j+10 c5 [t^(11-j)]H=0.                     (9)

Substitute the triangular solutions from (7).

## 3. Linearization in three auxiliary monomials

Introduce the intermediate source coordinates

    X0=v2/v3^4,
    Y0=u/v2,
    Z0=v3^5.                                             (10)

After removing the common nonzero source-character factor, each of the four
polynomials (9) has exactly the form

    D_j(X0,Z0)+A_j(X0,Z0) Y0
      +C_j^(p)(X0,Z0) (Y0 p15)
      +B_j(X0,Z0) Y0^4=0,                               (11)

for j=0,2,3,4.  All coefficients also depend polynomially on the fixed nonzero
constant c5; this dependence is retained in the checker.

Set temporarily

    W=Y0 p15,
    S=Y0^4.                                               (12)

Equation (11) is linear in the three auxiliary variables Y0,W,S.  Let M be the
4 by 4 augmented coefficient matrix with rows

    (A_j,C_j^(p),B_j,-D_j).                              (13)

Every actual branch satisfies

    det M=0.                                              (14)

Using the first three rows, let `Delta` be the 3 by 3 determinant of the
coefficient matrix in `(Y0,W,S)`, and let `Delta_Y,Delta_W` be the Cramer
minors.  The determinant identities hold without assuming Delta!=0, so every
actual branch also satisfies

    Delta_W-p15 Delta_Y=0.                               (15)

Thus no rank stratum is lost.

## 4. Source-invariant coordinates

Because v2,v3,c5 are nonzero, define

    A=v2^3/v3^2,
    X=v2 v3/c5,
    P=c5 p15.                                             (16)

These are invariant under the mu_5 source action; P is in C.  The change from
(10) is

    X0=A/(c5^2 X^2),
    Z0=c5^3 X^3/A,
    p15=P/c5.                                             (17)

After clearing only the nonzero monomial factors already justified above,
(14)-(15) become two exact integer polynomials

    **H(A,X)=0,**
    **L(A,X,P)=0.**                                      (18)

The checker constructs them directly from (3),(6)-(17). Their relevant exact
properties are

    deg_A H=7,    deg_X H=22,
    deg_A L=5,    deg_X L=15,    deg_P L=1,              (19)

and H is primitive as a polynomial in A over Q[X].

## 5. Full resultant certificate — no curve component for any P

Form the full characteristic-zero resultant

    Rcal(X,P)=Res_A(H,L).                                (20)

The exact computation gives

    deg_X Rcal=210,
    deg_P Rcal=7.                                        (21)

If for some fixed P=P0 the equations H=L=0 contained a curve component, then
Rcal(X,P0) would vanish identically as a polynomial in X. Therefore every
X-coefficient of Rcal would vanish at P0.

It suffices to inspect two coefficients. The first two nonzero X-coefficients
occur at X^105 and X^106; after primitive integer normalization they are both
degree-seven polynomials in P.  Modulo 1009 their descending coefficient lists
are respectively

    [267,316,535,657,951,133,361,417],                   (22)
    [918,238,212,455,850,380,975,786].                   (23)

Their leading coefficients are nonzero modulo 1009 and

    **gcd(F105,F106) = 1 in F_1009[P].**                 (24)

Hence the characteristic-zero primitive coefficient polynomials have gcd one
in Q[P].  In particular there is no complex P0 at which all coefficients of
Rcal vanish.

Therefore for every P in C the affine set

    H(A,X)=L(A,X,P)=0                                    (25)

is zero-dimensional.

This certificate is stronger than checking two X-specializations: it uses the
full resultant and therefore also covers a hypothetical component whose degree
drops at selected X-values.

## 6. Source-character contradiction

On a C(z)-branch, (25) implies A and X are algebraic over C. Since C is
algebraically closed inside C(z),

    A,X in C.                                            (26)

Both are nonzero. From (16),

    v2 v3=c5 X in C*,
    v2^3/v3^2=A in C*.                                   (27)

Consequently

    v3^5=(v2 v3)^3/A in C*.                              (28)

A rational function with nonzero constant fifth power is itself a nonzero
complex constant. But source-root symmetry gives

    v3(zeta z)=zeta^(-3 alpha) v3(z),
    zeta^5=1,
    gcd(alpha,5)=1,                                      (29)

which is nontrivial. Contradiction.

Therefore:

**The complete beta=5,d=4,g=20,s=12,deg R=5 Cantor e=2 branch is empty.**

Together with the already proved e=1 exclusion, beta=5,s=12 has no squarefree
degree-five spectral branch. A t-constant remainder remains only in the
lower-degree Keller-descent branch recorded separately.

## 7. Evidence and scope

`check_beta5_s12_r5_e2_certificate.py` reconstructs the equations from the
Cantor identity, solves the eight high rows, builds H and L, computes the full
resultant, and verifies (19)-(24) exactly with SymPy. The modular gcd is a
compact exact characteristic-zero nondivisibility certificate because the
primitive degree-seven coefficient polynomials retain their leading degrees
modulo 1009.

The computation is self-check evidence for the author proof, not independent
review and not unrestricted JC2.
