# R8 terminal: deck-corrected arithmetic of the first source-mismatch row

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF; independent review pending.**
Branch: `worker/r8-jc2-terminal-adjoint-cokernel-gpt-5-6-sol-20260915`.

This note derives the integer arithmetic needed to test the one-order-lag
criterion on a general H6-type homothetic marked support.  It is a reduction,
not a claim that every terminal corner has favorable sign.

**Correction history.** The first pushed version treated a local Taylor order
as one unit of global u-degree.  That is correct only for deck degree `h=1`.
For `h>1`, a fixed spectral row is `u^r P(u^h)`, so one local Taylor order at a
nonzero root raises the highest global u-degree by `h`.  Sections 2--5 below
contain the corrected formula.  Lemma 1 was already correct.

## 1. Local common-power source data

Let `1<m<n` be coprime and put

    K=mn-m-n.

At a nonzero finite root of multiplicity `mu` suppose a common-power Newton
edge uses coprime positive integers `(p,q)` and common top data `(W,mu)`. Put

    D=pW-qmu >0.                                           (1)

Let the monomial Jacobian source exponent be `a-1`, `a>=1`.  The exact toric
source order after

    u=beta+delta^q,       t=delta^(-p) z

and normalization of the size-m and size-n components is

    E=(m+n)D+q-pa.                                         (2)

On the high-degree source branch, the universal source primitive has
homogeneous degree `d>a`; after fixing its homogeneous mode, the abstract ODE
lemma says that its first inhomogeneous angular coefficient is in degree `a`.
Consequently the scalar-adjusted size-`mn` binomial defect first differs from
its primary homogeneous mode in spectral row

    L_* = K W + a.                                         (3)

The size-`mn` defect is normalized at the finite endpoint by `delta^(mnD)`.
If `k_*` is the local Taylor order in `(u-beta)` of the source coefficient in
row `L_*`, then

    mnD + q k_* - p L_* = E.                               (4)

**Lemma 1 (universal local finite index).**

    k_* = K mu + 1.                                        (5)

Proof. Substitute (1)--(3):

    E-mnD+pL_*
      =(m+n-mn)D+q-pa+p(KW+a)
      =q-KD+pKW
      =q+K(pW-D)
      =q(1+Kmu).

Divide by q. QED.

Thus the LOCAL source index is independent of `p,q,D` after the exact Newton
relations are imposed.

## 2. Deck completion of one spectral row

Return to the unshifted H6 spectral chart

    x=u t^rho,       y=t^(-h),       gcd(rho,h)=1.          (6)

For a fixed t-row `L`, polynomial descent permits exactly u-exponents `i`
with

    rho i-L in h Z_(>=0).                                  (7)

Let `r_L in {0,...,h-1}` be the unique residue with

    rho r_L == L (mod h),                                  (8)

and let `q_L>=0` be minimal such that

    i_min := r_L+h q_L,
    rho i_min >= L.                                        (9)

Then every descended coefficient in row L has the form

    u^i_min P(u^h).                                        (10)

At a nonzero root `beta`, put `lambda=beta^h`. Since

    u^h-lambda = h beta^(h-1)(u-beta)+O((u-beta)^2),        (11)

a local Taylor order `k` is equivalently an order `k` in `u^h-lambda`.
The deck-completed basis vector with this order is

    u^i_min (u^h-lambda)^k,                                (12)

whose highest global u-degree is

    i_min+h k.                                             (13)

This is the factor missed in the first version of this note.

## 3. General upper endpoint

Assume the size-r marked support is homothetic at the opposite endpoint. Use
an actual primitive infinity chart

    u=epsilon^(-A),       t=z epsilon^B,       A>0, B>=0, (14)

and let `M_1` be the normalization exponent of a size-one component at this
upper face. Hence sizes `m,n,mn` use respectively

    m M_1, n M_1, mn M_1.                                 (15)

The direct Jacobian source order of the size-m/size-n pair is

    I=(m+n)M_1+B a-A.                                      (16)

For a t-row `L`, the upper support envelope gives

    A i <= mn M_1+B L.                                    (17)

By (12)--(13), the finite source basis vector in row `L_*` has highest u-degree

    i_src=i_min+h(Kmu+1).                                  (18)

Its normalized opposite epsilon order is therefore

    R_opp = mn M_1+B L_* - A i_src.                       (19)

Equation (19) is an exponent identity, not a rank or nonvanishing inference.

## 4. Deck-corrected source-lag formula

Substitute (3),(18) into (19) and compare with (16).

**Theorem 2 (deck-corrected source lag).** Put

    G_h := M_1+B W-A h mu.                                 (20)

Then

    R_opp-I
      = K G_h - A(i_min+h-1),                              (21)

or equivalently the amount by which the finite source coordinate is visible
BEFORE the direct opposite source is

    Lag := I-R_opp
         = A(i_min+h-1)-K G_h.                             (22)

This is an exact integer attached to the actual marked support, the selected
finite root and the source row.

Consequences:

- `Lag>0`: the source coordinate is exposed before the opposite direct source;
- `Lag=0`: the opposite direct source occurs at the same order and may cancel;
- `Lag<0`: the direct opposite source occurs earlier, so a one-coordinate lag
  proof cannot work without additional rows/global marks.

A terminal contradiction still additionally requires that every secondary
source-free resonance have opposite order strictly later than the exposed
coordinate (equivalently lower transformed degree).

## 5. Supporting-line interpretation

If the upper face is written

    j-sigma i <= r C

and the spectral exponent is `L=rho i-hj`, then an infinity chart adapted to
that face satisfies

    A=B(rho-h sigma),       M_1=B h C.                    (23)

Hence

    G_h=B(hC+W)-A h mu.                                    (24)

Thus the lag is a difference of exact lattice distances.  No positivity is
claimed from local source solvability alone.

## 6. H5 calibration

For the literal H5 shape `h=1`, so the deck correction disappears.  The data
are

    A=1, B=2, M_1=6, W=6, mu=15,
    L_*=6K+1,
    i_min=3K+1.

Then

    G_h=6+12-15=3,
    Lag=(3K+1)-3K=1.                                      (25)

This recovers exactly `R_opp=I-1` in the H5 source-cokernel proof.

## 7. What remains for unrestricted use

For an actual routed terminal chart one must obtain `(A,B,M_1)` from its
transported upper face, compute `i_min` from the exact inverse source lattice,
and determine the sign of (22).  On the translated bridge one may equivalently
pull the marks back by its unitriangular inverse before applying this theorem;
one must NOT replace the lost monomial factor by deck invariance after the
translation.

If `Lag>0`, the next obligation is to bound all newly available rational
homogeneous resonances below the exposed coefficient. If `Lag<=0`, (22)
identifies precisely the terminal charts requiring a stacked-row or global
support fallback.
