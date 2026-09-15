# R8 terminal: the `ell0-3` overlap closes H5 A/B after the exact primary-row correction

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-adjoint-cokernel-gpt-5-6-sol-20260915`.

## Scope, dependencies, and correction history

This note works at the literal H5 A/B scope and consumes, without promoting,
the following review-pending worker results at exactly their written scopes:

1. `r8-h10-six-overlap-transfer-gpt-6-astra-pro-20260916.md`: exact row
   dictionaries and the finite/polar source windows;
2. `r8-h10-two-endpoint-source-primitives-gpt-6-astra-pro-20260916.md`:
   the finite equation `3R'-2(H'/H)R=kappa` and explicit A/B primitives;
3. `r7-h10-critical-six-overlap-resonance-gpt-5-6-sol-20260915.md`:
   classification of the rational polar homogeneous modes, fixed-total-order
   collapse, absence of odd modes, and the critical normalization of the
   primary mode;
4. `r8-terminal-first-source-mismatch-gpt-5-6-sol-20260915.md`.

All zero coefficient strata and both family-A quadratic roots are retained.
No fixed-degree computation or generic rank inference is used.

**Correction.** The first pushed version of this note incorrectly put the
`f_1^3` term of the deficit-three primary resonance in the highest reversed
coefficient. Its transformed degree is three, not four. The correction does
NOT destroy the H5 contradiction: it changes the final source functional from
`-kappa/9` to an explicit scalar `Omega_A` or `Omega_B`, proved nonzero
uniformly below. The present file supersedes that draft.

## 1. Frozen arithmetic

Put

    s=m+n,       h=mn,       K=h-s,
    E=3s-2,      I=6s+1=2E+5,
    ell0=6K+4.                                             (1)

The critical source direction is absorbed by the primary polar homogeneous
mode

    r4 * epsilon^(2E) * Fbar^varrho,
    m varrho = K+2/3 =: p0,                               (2)

where `r4=[z^4]R !=0`. We study

    ell3=ell0-3=6K+1.                                     (3)

Its exact row parameters are

    q3=3K+1,
    v3=3ell3-3h,
    D3=3E+4.                                               (4)

The finite window reconstructs `a_0,...,a_E`; the polar window reconstructs
`a_(E-1),...,a_D3`. Hence the overlap is exactly

    a_(E-1), a_E,                                         (5)

and `a_E` occurs at reversed order

    D3-E=2E+4=I-1.                                        (6)

Thus the direct polar source, which begins at order `I`, cannot enter `a_E`.

## 2. Finite value of `a_E`

After the inherited source-free subtraction the finite source term is

    delta^E H^K R.                                        (7)

Set

    c3=[z^ell3]H^K R.                                     (8)

The row dictionary is

    F(delta)=(1+delta)^q3 A(delta),
    A(delta)=sum_r a_r delta^r.

Therefore the source contribution `c3 delta^E` gives

    a_E^(fin)=c3.                                         (9)

The first-inhomogeneous-coefficient theorem gives

    c3=r4 [z^ell3]H^p0-kappa/9.                           (10)

## 3. Correct primary polar contribution to `a_E`

Write

    f_j(epsilon)=[z^(6m-j)]Fbar,       j=0,1,2,3,

and let

    A_j=[z^(6m-j)]H^m.                                    (11)

For a size-m row of spectral deficit `j`, the reversed endpoint transform has
maximum extra x-degree

    d_j=j+floor(j/2),       x=epsilon/(1-epsilon).         (12)

Thus

    d_1=1,       d_2=3,       d_3=4.                      (13)

The deficit-three coefficient of `Fbar^varrho` is

    varrho f0^(varrho-1) f3
      +varrho(varrho-1) f0^(varrho-2) f2 f1
      +binom(varrho,3) f0^(varrho-3) f1^3.                (14)

After the common factor `x^(2E)` is removed, the three summands in (14) have
maximum reversed degrees respectively

    4,       3+1=4,       1+1+1=3.                       (15)

Consequently the coefficient `a_E`, which sits at degree four by (6), sees
ONLY the first two summands. Their top coefficients are fixed by the finite
face and equal

    a_E^(primary)
      =r4{varrho A3+varrho(varrho-1)A2 A1}.               (16)

On the other hand, the ordinary fractional-power coefficient is

    [z^ell3]H^p0
      =varrho A3+varrho(varrho-1)A2 A1
         +binom(varrho,3)A1^3.                            (17)

Equations (10),(16),(17) therefore give the finite-minus-primary discrepancy

    Omega := a_E^(fin)-a_E^(primary)
       = r4 binom(varrho,3) A1^3-kappa/9.                 (18)

All free intermediate marked coefficients occur below the maximum degrees in
(15); they cannot change (16).

## 4. No other polar term reaches `a_E`

The next independent rational homogeneous mode begins at order `2E+2` and
has top spectral degree `ell0-2`. To reach `ell3` it uses spectral deficit one,
whose reversed extra degree is at most one. Hence its total reversed degree is
at most

    2E+3 < 2E+4,                                          (19)

so its `a_E` contribution is zero. All nonlinear products at that total order
collapse to the same complete power by the inherited theorem. There is no
independent odd mode. Modes beginning at order at least `2E+4` have top
spectral degree at most `ell0-4` and do not reach row `ell3`.

The direct polar source begins at order

    I=2E+5,                                                (20)

and the reverse transform never lowers the smallest x-power, so it also has
zero `a_E` contribution.

Thus compatibility of the SAME global row forces

    Omega=0.                                               (21)

It remains to show that (21) is impossible on A and B.

## 5. Family B: explicit positive scalar

Family B has

    n=(5m-1)/2,       m>=3 odd,
    H=z(z-beta)^5,

and the inherited source primitive is

    R_B=-kappa*z*(z-beta)*(14 beta^2-21 beta z+9z^2)/(14 beta^3).

Hence

    A1=-5m beta,
    r4=-9kappa/(14 beta^3),
    varrho=(15m^2-24m+7)/(6m).                            (22)

Substitution in (18) gives

    Omega_B/kappa
      =(5m-1) P_B(m)/224,                                 (23)

where

    P_B(m)=9375m^5-54375m^4+113250m^3
           -101850m^2+37555m-4739.                        (24)

Put `u=m-3>=0`. Then

    P_B(u+3)=9375u^5+86250u^4+304500u^3
             +512400u^2+408580u+122776,                   (25)

whose coefficients are all strictly positive. Therefore

    Omega_B !=0                                           (26)

for every permitted odd `m>=3`.

## 6. Family A: both quadratic roots simultaneously

Family A has

    n=4m-1,       m>=2,
    H=z(z-beta)^4(z-b beta),
    2b^2-5b+5=0.                                          (27)

The inherited primitive gives

    A1=-m(4+b) beta,
    r4=kappa(2b-7)/(10 beta^3),
    varrho=(12m^2-18m+5)/(3m).                            (28)

Reduce (18) modulo `2b^2-5b+5`. One obtains exactly

    Omega_A/kappa = (A_m b+B_m)/60,                       (29)

with

    A_m=6912m^6-36288m^5+71712m^4-66528m^3
        +29880m^2-6300m+500,

    B_m=38592m^6-202608m^5+400392m^4-371448m^3
        +166830m^2-35175m+2785.                           (30)

Put `u=m-2>=0`. Then

    A_(u+2)=6912u^6+46656u^5+123552u^4+161568u^3
            +107640u^2+33732u+3740,

    B_(u+2)=38592u^6+260496u^5+689832u^4+902088u^3
            +600990u^2+188337u+20875.                     (31)

Thus `A_m>0` and `B_m>0` for every `m>=2`. The two quadratic roots are

    b=(5 +/- i sqrt(15))/4,                               (32)

so

    Re(A_m b+B_m)=5A_m/4+B_m>0.                           (33)

Therefore neither quadratic root can make (29) vanish:

    Omega_A !=0                                           (34)

uniformly on both family-A embeddings.

## 7. H5 A/B closure

Equations (21), (26), and (34) contradict `kappa!=0` on both infinite
families.

**Theorem (H5 A/B terminal closure, AUTHOR PROOF).** Under the inherited
literal H5 marked embedding, complete-resonance classification, exact endpoint
transfer and source-primitive theorems listed above, neither

    A: n=4m-1,
    B: 2n=5m-1

admits a complete polynomial solution with nonzero source.

The proof is symbolic in `m`, retains both A roots, and uses no finite-degree
extrapolation. Combined with the separately reviewed family-C theorem, it
would close the three-family H5 terminal endgame after independent review of
this note and its review-pending dependencies.

It is **not** unrestricted JC2. General H6 terminals have nontrivial deck
characters and different opposite support; those are addressed separately by
the source-lag reduction on this branch.

## 8. Relation to the earlier critical-row no-go

There is no contradiction with the theorem that the critical six-overlap row
is exactly resonant. The critical source is absorbed by the primary mode; the
next row is automatic. At deficit three the inhomogeneous finite source first
appears. The primary mode still almost absorbs it, but the exact transformed
degree bookkeeping leaves the nonzero scalar (18). That scalar is the first
actual source cokernel on the H5 A/B families.
