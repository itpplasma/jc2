# R7-4 fractional resonance: exact local classification and hostile controls

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; unreviewed.**

Full marked-pair exclusion remains OPEN. This note shows that the requested alpha1 integral-absorption argument does not follow from the extracted rational source and local lattice symmetry alone.

## Polynomial multiplier equation

Let

    z=delta^b*t^a,
    B=beta*delta^r*t^s*H(z), H(0)!=0,
    d=b*s-a*r>0,
    T=(p+1)b-a,
    J(B,U)=c0*t^p.

By physical pole confinement, `V=B*U` is polynomial and divisible by `rad(B)`. Homogeneity forces

    V=delta*t^(p+1)*P(z).

Writing `A0=(p+1)r-s`, direct differentiation gives

    A0*P + T*z*(H'/H)*P - d*z*P' = c0.          (1)

Hence `A0 != 0`, `P(0)=c0/A0`, `rad(H)|P`, every root of `P` is simple, and at a root `c` of `H` of multiplicity `h`,

    (T*h-d)*c*P'(c)=c0,

so `T*h != d`. Also

    deg P = (A0 + T*deg(H))/d

is a positive integer.

## One-binomial classification

For `H(z)=(z-c)^h`, equation (1) has a polynomial solution exactly when

    A0 != 0,
    N=(A0+T*h)/d is an integer >=1,
    A0/d is not a positive integer.

Indeed, multiplying (1) by `H` yields a triangular coefficient recurrence. The top equation is precisely `d*N=A0+T*h`; the constant equation gives `P(0)=c0/A0`; and the only possible internal resonance is `A0=d*k` for a positive integer `k`, where the inhomogeneous recurrence is inconsistent. Conversely, outside those resonances the recurrence determines all coefficients and the top condition terminates it.

## Fixed-slope fractional controls for every denominator

For every integer `q>=2`, set

    Z=delta^2*t-1,
    B_q=delta^(q-2)*t^(q-1)*Z^(q+1),
    U_q=delta^(3-q)*t^(2-q)*Z^(-q).

A direct calculation gives

    J(B_q,U_q)=1.

At the same weights `(-1,2)` for every q,

    wt(B_q)=q,
    wt(U_q)=1-q,
    gamma=(1-q)/q.

The effective vertex exponents are `(e,W)=(3q,2q)`, so `gcd(e,W)=q`, while the divisor content of the effective polynomial is 1. Thus the fractional denominator divides the vertex gcd but is not absorbed by polynomial divisor content. For `q>=3`, `U_q` has a negative t power; for `q>=4` it also has a pole at delta=0.

Therefore local lattice symmetry, fixed slope, fixed source exponent, and divisor primitivity do **not** imply `gamma in Z_{>=0}` or absorption by `eta Q^h`. The missing information must come from the original pair's simultaneous endpoint constraints.

These controls are rational-source controls, not complete marked Keller pairs.

## Scope and U2

This addresses obstruction (3) at the extracted rational-source level and shows why obstruction (1), the original opposite-endpoint block, is essential. It neither solves obstruction (4) nor claims a B16 consequence. Controller T1--T3 and H9's three H5 degree families remain unchanged.
