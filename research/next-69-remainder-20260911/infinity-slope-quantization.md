# Quantization of the beta=9 infinity slope

11 September 2026. AUTHOR PROOF under the actual source-root symmetry and the proved infinity identity A_*=D_*^6; independent review pending. This is an arithmetic restriction on the weighted infinity calculation, not a sector exclusion.

## 1. The top approximate root is nonmonomial

At the corrected p=6,beta=9 frontier let

    delta=max_j deg_z(u_j)/j>0.

The infinity argument proves

    A_*=D_*^6,

where D_* is monic of t-degree nine. Because A is depressed, D is depressed, so the t^8 coefficient of D vanishes.

If D_*=t^9 were monomial, then A_*=t^54. Every coefficient u_j attaining the defining slope delta would then have zero top symbol, contradicting the definition of delta. Hence D_* has a nonzero lower coefficient.

Thus for some

    2<=j<=9

the coefficient d_j(z) of t^(9-j) in D attains the infinity slope:

    deg_z d_j=delta*j>0.                                  (1)

## 2. Source-root character quantizes delta

Uniqueness of the monic approximate sixth root makes D invariant under the actual source-root action

    D(zeta z,zeta^alpha t)=D(z,t),
    zeta^9=1.

Therefore

    d_j(zeta z)=zeta^(alpha*j)d_j(z).                     (2)

Every Laurent monomial z^k occurring in d_j satisfies

    k == alpha*j  (mod 9).                                (3)

Apply this to the top monomial in (1). Since its exponent is k=delta*j,

    **delta*j is a positive integer,**
    **delta*j == alpha*j (mod 9).**                       (4)

Equivalently

    delta=alpha+9h/j                                     (5)

for an integer h<=0, subject to delta>0.

This gives a finite list of possible slopes for each of the six admissible alpha values. In particular, since j<=9 and delta*j is a positive integer,

    **delta>=1/9.**                                       (6)

No genericity is used.

## 3. Consequence for the forced-scalar carrier

The corrected sixth polynomial part is

    E6=-18(sigma t+rho),
    sigma=eta z^Delta,
    Delta=9-alpha,
    rho in C.

Its infinity weighted degree is

    W_delta(E6)=Delta+delta.                              (7)

Because 1<=Delta<=8 and (6),

    Delta/delta<=72,

hence

    **W_delta(E6)<=73delta.**                             (8)

Therefore every associated-graded contribution to the explicit left-hand carrier above weight 73delta must cancel identically. This is a valid replacement for any attempt to set the whole post-scalar polynomial part to zero.

Combined with `infinity-unconditional-r3-bootstrap.md`, the only weighted range in which the remaining scalar carry can interact nontrivially with the forced carrier lies below the unconditional R3 bound 99delta; in the nondegenerate quotient branch the R3 bound is 81delta.

## 4. Scope and next calculation

The theorem does not identify which j realizes delta and does not assert that the 73delta cancellation by itself forces R3 to vanish. Its use is to make the next associated-graded carrier calculation finite: only the finitely many quantized slopes (5) and the weight window between the carrier and R3 bounds need be considered.

No historical novelty or unrestricted JC2 conclusion is claimed.
