# Exclusion of the v2=0 stratum in the beta=5,s=12,r=5 Cantor e=1 branch

11 September 2026. AUTHOR PROOF; independent review pending. This is a scoped
subcase of the cheapest surviving Cantor torsion branch, not an unrestricted
JC2 proof.

## 1. Setup

Keep the primitive lambda=0 square core

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,

with

    beta=5, d=4, g=20, s=12,
    R=c5 t^5+c0,
    c5*c0!=0.

In the Cantor e=1 class from `primitive-zero-lambda-low-r-cantor-cases.md`, put

    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,
    V=v2 t^2+v1 t+v0,

where v0^2=c0 and

    R-V^2=c5 t U.                                       (1)

Thus

    U=t^4-(v2^2/c5)t^3-(2v2v1/c5)t^2
      -((v1^2+2v2v0)/c5)t-(2v1v0/c5).                   (2)

All displayed coefficients are in C(z), while c5,c0 and hence v0 are complex
constants (after choosing one of the two square roots of c0).

## 2. v1 cannot vanish

If v1=0 then (2) gives U(0)=0, hence Q(z,0)=0 identically. Since R(0)=c0!=0,

    N(z,0)^2=R(0)=c0,

so N(z,0) is a nonzero complex constant and N_z(z,0)=0. Also Q_z(z,0)=0 and
R_t(0)=0. Therefore both terms in the scalar bracket vanish at t=0:

    [N,Q](z,0)=0,
    [H,R](z,0)=H_z(z,0)R_t(0)=0,

contradicting J!=0. Hence

    **v1!=0.**                                           (3)

## 3. The v2=0 top equations

Assume now

    v2=0.                                                (4)

Use the degree-collapse form of H and solve the high Euclidean rows of
`N^2=HQ+R` monically, exactly as in the beta-step integral construction. Let
p15 in C be the coefficient of t^15 in H. The homogeneous j=0 and j=4 members
of the beta-step top-integral ladder reduce exactly to

    24 c5^2 p15 v0 v1 -16 c5^2 u^3 +15 v1^6 =0,          (5)

    4 c5^2 p15 v0 v1 +16 c5^2 u^3 +15 v1^6 =0.           (6)

No coefficient parameter is inverted in obtaining (5)-(6). They are direct
coefficient identities in the square system plus the Cantor e=1 relation (1).

Subtract six times (6) from (5):

    112 c5^2 u^3 +75 v1^6=0.                             (7)

Hence

    (u/v1^2)^3 = -75/(112 c5^2) in C*.                   (8)

Substituting (7) back into (6) gives

    c5^2 p15 v0 v1 = -(15/14) v1^6,                      (9)

or, using v1!=0,

    **v1^5 = -(14/15)c5^2 p15 v0 in C.**                 (10)

The right side cannot vanish: if p15=0, (10) would force v1=0, contradicting
(3). Thus v1^5 belongs to C*.

Because v1 is a rational function, v1^5 in C* implies v1 itself is in C*.
But source-root symmetry of V gives

    v1(zeta z)=zeta^(-alpha) v1(z),
    zeta^5=1,
    gcd(alpha,5)=1,                                      (11)

which is a nontrivial character. A nonzero complex constant cannot satisfy
(11). Contradiction.

Therefore:

**The v2=0 stratum of the beta=5,s=12,r=5 Cantor e=1 branch is empty.**

The surviving e=1 branch, if any, must have

    v1*v2!=0.                                            (12)

This is the correct zero-stratum guardrail for the subsequent weighted
normalization `X=v2/v1^2`, `Y=u/v1^2`, `Z=v1^5`; no saturation by v2 is allowed
before this lemma.
