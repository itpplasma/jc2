# Coefficient-variation confinement in higher primitive lambda=0 bands

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

The universal first-intermediate-band closure moves the primitive lambda=0 frontier to larger square remainders. This note gives the correct replacement for the first-band statement `R in C[t^beta]`: in every higher band, all coefficient-field variation of R is confined to one explicit low-degree tail. When the top remainder degree lies above that tail, the same argument confines all coefficient-field variation of H as well.

## 1. Setup

Keep the primitive lambda=0 square core

    A=H^2+N,
    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,                             (1)

with

    deg_t H=g,
    deg_t N=s<g,
    deg_t Q=2s-g>=0,
    deg_t R<g.                                            (2)

Write

    R=sum_(j=0)^(g-1) r_j(z)t^j.                         (3)

The approximate square root H is monic and depressed in the normalized chart, so

    deg_t H_z<=g-2.                                      (4)

Put

    M=3s-g-1.                                             (5)

Then

    deg_t[N,Q]<=M.                                       (6)

No assumption `s<2g/3` is made below.

## 2. Highest variable coefficient of R

Suppose some coefficient r_j depends on z and let

    j0=max{j:r_j'(z)!=0}.                                (7)

In

    [H,R]=H_z R_t-H_t R_z,                               (8)

the term `-H_t R_z` contributes at degree

    g+j0-1

with coefficient exactly

    -g r_j0'(z).                                         (9)

No other term reaches this degree:

- `H_z R_t` has degree at most `(g-2)+(j0-1)=g+j0-3` because all coefficients of R above j0 have zero z-derivative and only R_t occurs there;
- lower variable coefficients in R_z multiplied by lower terms of H_t remain below `g+j0-1`;
- the leading term `g t^(g-1)` of H_t is unique at its degree.

If

    g+j0-1>M,                                             (10)

neither `[N,Q]` nor the scalar right side of (1) can cancel (9). Therefore

    g+j0-1<=M.

Using (5):

    **j0<=3s-2g.**                                       (11)

Thus, putting

    h_R=max(3s-2g,-1),                                   (12)

all coefficients of R above degree h_R are z-constant.

## 3. Source symmetry sparsifies the constant high part

The actual source-root action gives

    R(zeta z,zeta^alpha t)=R(z,t),
    zeta^beta=1,
    gcd(alpha,beta)=1.                                   (13)

A z-constant coefficient of t^j can therefore be nonzero only when `beta|j`. Hence R has the exact form

    **R=P(t^beta)+R_var(z,t),**                          (14)

where

    P in C[T],
    **deg_t R_var<=3s-2g.**                              (15)

For `s<2g/3`, the right side of (15) is negative, recovering the earlier theorem `R in C[t^beta]`. For `s>=2g/3`, (14)-(15) are its precise higher-band replacement.

## 4. If the top remainder degree is above the variable tail, H also collapses

Assume R has top degree

    r=deg_t R>3s-2g,                                     (16)

with leading term `c t^r`, `c in C*`. Let

    m=deg_t H_z

if H_z is nonzero.

The product `H_z R_t` then has exact top degree

    m+r-1.                                                (17)

By (15),

    deg_t(H_t R_z)<=g-1+(3s-2g)=M.                       (18)

Also `[N,Q]` has degree at most M. Hence if `m+r-1>M`, the leading term of (17) cannot cancel in (1). Therefore

    **deg_t H_z<=3s-g-r.**                               (19)

If the right side is negative, this says H_z=0.

As in the earlier degree-collapse theorem, source symmetry now implies

    **H=P_H(t^beta)+H_var(z,t),**                        (20)

with P_H in C[T] monic and

    **deg_t H_var<=3s-g-r.**                             (21)

Thus whenever the top fixed remainder term sits above the variable R-tail, both H and R have all coefficient-field variation confined to explicit low degrees.

## 5. First higher-band consequences

The higher-band complexity is not arbitrary.

For beta=5,d=4,g=20:

- s=14 gives `deg R_var<=2`; every coefficient of R in t-degree >=3 is constant, and any top beta-step term r=5,10,15 satisfies (16);
- the corresponding H-variable bounds are respectively `<=17,12,7` from (19), with stronger bounds when r is larger.

For beta=7,d=3,g=21:

- s=14 gives `deg R_var<=0`; all positive-degree coefficients of R are constant;
- the first higher band is therefore already almost in the fixed-remainder situation.

The exact admissible s-ranges must still be intersected with the original degree/arithmetic constraints before selecting a case.

## 6. Frontier effect

The primitive lambda=0 higher-band problem should now be organized by the low variable-tail degree

    h_R=3s-2g,

not by arbitrary coefficient-field polynomials R. A useful next theorem would either:

1. force `R_var=0` from endpoint/original-descent data, returning to a fixed spectral remainder; or
2. derive a second beta-step integral/Euclidean reduction controlling the finitely many low variable coefficients.

No spectral squarefreeness or genericity was used here.

## 7. Non-claims

This theorem does not close any higher band by itself and does not assert that the low variable tail vanishes. It does not restore the retracted beta9 degree drop or identify any of the three distinct covers.
