# R8 CI: the pure quartic pivot is a unit on the entire quartic strip

**Hypotheses and scope.** Characteristic zero, the corrected normalized R5
GGV descending construction, d>=4, BOTH leading roots. Let
`theta^2=d/3`, `lambda=1/(4(1-2theta))`, and choose an integer coordinate
index `r` in the quartic strip

    d/2 < r <= 2d/3,    r <= d-2.                                  (1)

Set `c=0`, set every `q_i=0` except `q_r=u`, and consider the actual prefix
row `R_(4r)` (indeed `2d<4r<=3d-2`). Theorems below are **AUTHOR PROOF**,
unreviewed. They prove its pure `u^4` coefficient is nonzero at both roots.
This is a scalar pivot theorem, not yet a mixed-support elimination theorem.

Branch: `worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916`.
Parent checkpoint: norm-support commit `ef42b5caa4068b6365bc3b54cb6cdf09e2ebb728`.
Inputs: R5 exact recurrence/source formula and the committed cubic-response
factorization. No finite-degree extrapolation is used.

    TERMINAL CLAIM: construct triangular low-coordinate certificates for J_d.
    ESTABLISHED: cubic pivots above 2d/3, d=3h and d=3h+2 boundary
      certificates, norm-support reduction.
    FIRST GAP after this note: mixed quartic tails must be eliminated
      polynomially; the scalar q_r^4 pivot itself is no longer a gap.
    FALSIFIER: a zero conjugate norm in any of the three cases below, or a
      source term omitted at 3r=2d-1.
    FORBIDDEN: one-mode section implies the full mixed-support theorem;
      using the ordinary a_(3r) recurrence when 3r is the prescribed top
      coefficient or the b slot; finite sign checks as an all-d proof.
    CHECK: `check_r8_ci_quartic_pivot.py`; symbolic recurrence, all three
      boundary cases, exact conjugate norms, fixed original-square replays.

## 1. One-mode descending coefficients

Put

    P=12theta^2-6theta,  k=6-8d,
    D_n=(2k+4n)lambda-3,
    Q=1+u t^r.

In the nonresonant interior `3r<=2d-2`, write

    L=lambda+A1*u*t^r+A2*u^2*t^(2r)+A3*u^3*t^(3r)+...

The exact R5 coefficient recurrence gives

    A1 = -3theta/(P-r),                                           (2)

    A2 = 3*(3r^2 theta-r^2-24r theta^3+12r theta^2
             +144theta^5-144theta^4+36theta^3)
         / [4*(r-P)^2*(r-P/2)],                                  (3)

    A3 = r^3*(2theta-1)*(r+12theta^2-12theta+3)
         / [2*(r-P)^3*(r-P/2)*(r-P/3)].                           (4)

These are identities obtained by successively killing the `t^r,t^(2r),t^(3r)`
coefficients of the ORIGINAL normalized equation with `c=b=0`; every divisor
is one of R5's proved scalar units. Formula (4) is not used when `3r` is the
special `b` or prescribed-top slot.

For `3r<=2d-2`, substitution into the `t^(4r)` coefficient gives

    Gamma_4 = 3 r^3 Phi(r,theta)
      / [8*(r-P)^4*(r-P/2)^2*(r-P/3)],                            (5)

where

Phi = r^4 +172r^3 theta^2-138r^3 theta+26r^3
      -384r^2 theta^4-48r^2 theta^3+468r^2 theta^2-240r^2 theta+33r^2
      -5760r theta^6+13824r theta^5-12816r theta^4+5688r theta^3
      -1188r theta^2+90r theta
      +13824theta^8-34560theta^7+34560theta^6-17280theta^5
      +4320theta^4-432theta^3.                                   (6)

The checker derives (2)-(6) from the recurrence rather than importing them.

## 2. Interior nonvanishing: 2d-3r >= 2

Introduce the integer strip coordinates

    x=2r-d >=1,   s=2d-3r >=0,
    d=3x+2s,      r=2x+s.                                      (7)

The present interior is `s>=2`. Let `v=s-2`. Direct conjugation of (6),
using `theta^2=d/3`, gives

    9 Phi(theta) Phi(-theta) = sum_(j=0)^8 v^j P_j(x),           (8)

with the following coefficient rows, each listed in DESCENDING powers of x:

P_0: 41990400 404331264 1743419008 4383066496 6999598864
     7240813680 4719975552 1766715120 289942992
P_1: 291340800 2527089664 9539884416 20254801856 26040066048
     20213025840 8749522800 1625911488
P_2: 866986240 6556825152 20863520160 35661882624 34455809880
     17805955356 3838596264
P_3: 1447564160 9213757376 23594015040 30324826656 19529591328
     5034538512
P_4: 1485852256 7607541456 14650351992 12558480840 4038207561
P_5: 961791456 3703141728 4757626584 2037337164
P_6: 384005520 986501628 633337902
P_7: 86582088 111169692
P_8: 8450649.                                                     (9)

Every displayed integer is strictly positive. Since `x>=1,v>=0`, the norm
in (8) is positive. Thus `Phi` is nonzero at both embeddings. R5's divisor
units make the denominator of (5) nonzero. Hence `Gamma_4` is a unit in the
complete root algebra throughout `s>=2`.

This is an exact positivity certificate, not a numerical sign sample.

## 3. The b-source resonance: 2d-3r=1

Here

    3r=2d-1,

so the coefficient at `t^(3r)` is `b`, and using (4) would be WRONG. Write
`d=3x+2`, `r=2x+1`, `x>=1`. Solving the actual b pivot gives

    B3 = -r^3*(r+12theta^2-12theta+3)
      / [2theta*(r-P)^3*(r-P/2)].                                (10)

At the `4r` row the two b-source terms contribute exactly

    B3*(-2*A1+3) u^4.                                            (11)

Adding (11) to the nonsource coefficient built with `B3` yields

    Gamma_4^res = -3r^3 Psi(r,theta)
       / [8theta*(r-P)^4*(r-P/2)^2],                             (12)

where

Psi = 63r^3 theta-4r^3+144r^2 theta^3-492r^2 theta^2+226r^2 theta-12r^2
      -5184r theta^5+8352r theta^4-4404r theta^3+756r theta^2+3r theta
      +10368theta^7-17280theta^6+9216theta^5-864theta^4
      -648theta^3+144theta^2.                                   (13)

Its exact conjugate norm is

    Psi(theta)Psi(-theta) = -(16/3) Q(x),                        (14)

    Q(x)=218700x^7+827772x^6+1308879x^5+1115588x^4
         +550017x^3+155340x^2+22887x+1314.                       (15)

Every coefficient of Q is positive and `x>=1`, so the norm is strictly
negative, in particular nonzero. The extra denominator `theta` is nonzero;
the other denominators are the proved pivots. Thus the SOURCE-CORRECTED
quartic pivot is a unit at both roots. This case is load-bearing: omitting
(11) produces a different coefficient.

## 4. The prescribed-top boundary: 2d-3r=0

Now `d=3x`, `r=2x` and `x>=2` (the condition `r<=d-2`). The coefficient
`t^(3r)=t^(2d)` of L is the prescribed `a_(2d)=-c^2/4`, hence ZERO on
`c=0`; neither (4) nor the b formula applies. Use only `A1,A2` in L. The
actual quartic coefficient becomes

    Gamma_4^top = 3r^3 Xi(r,theta)
      / [8*(r-P)^4*(r-P/2)^2],                                  (16)

with

Xi = r^3+48r^2 theta^2-60r^2 theta+18r^2
     -576r theta^4+864r theta^3-396r theta^2+36r theta+9r
     +3456theta^6-6912theta^5+5184theta^4-1728theta^3+216theta^2.
                                                                    (17)

After `r=2x`, `theta^2=x`,

    Xi(theta)Xi(-theta)
      =4x^2*(1567504x^4-1766016x^3+783720x^2-163296x+13689).
                                                                    (18)

Put `x=2+w`. The quartic factor in parentheses becomes

    1567504 w^4 +10774016 w^3 +27807720 w^2
      +31939520 w +13773913,                                     (19)

whose coefficients are all positive. Since `w>=0`, (18) is nonzero.
Therefore the top-boundary quartic pivot is a unit at both roots.

## 5. Uniform theorem and meaning for the CI program

**Theorem 1 (quartic pure-mode unit).** For every integer pair `(d,r)`
satisfying (1), the coefficient of `q_r^4` in the actual one-mode
specialization of `R_(4r)` at `c=0` is nonzero at BOTH leading roots.
The proof is Sections 2-4, which exhaust the integer `s=2d-3r>=0`:
`s>=2`, the b resonance `s=1`, and the prescribed-top boundary `s=0`.

Equivalently, after setting every other q coordinate and c to zero,

    R_(4r) = Gamma_(d,r) q_r^4,   Gamma_(d,r) in K_d^*.          (20)

This theorem extends the committed cubic pure-power unit from
`3r>2d` to the entire next Newton strip `d/2<r<=2d/3`.

It does **not** yet imply

    q_r^N in J_d+(q_1,...,q_(r-1)).                              (21)

For (21), all higher coordinates must remain and their mixed cubic/quartic
terms must be cancelled polynomially. Theorem 1 proves that the final pure
quartic coefficient needed by such a cascade cannot vanish; it closes the
scalar-pivot part of that route.

A useful bookkeeping observation is that after the already committed boundary
certificates, the next untreated coordinate in each degree congruence class
lies in this quartic strip: for d=3h+1 it has strip distance s=2; after the
d=3h certificate the next coordinate has s=3; after the d=3h+2 certificate
the next coordinate has s=4. Thus no new scalar nonvanishing theorem is
needed for the immediate next descent in any congruence class.

## 6. Controls and first gap

The checker independently derives the nonresonant recurrence, then replaces
its third step by the actual b pivot at `s=1` and by the prescribed top
coefficient at `s=0`. This explicitly tests the two places where a formal
all-interior recurrence would be invalid. Exact fixed-degree original-square
replays are supplemental only.

The theorem is a one-mode scalar statement. Complex mixed q coordinates are
not assigned signs; no section-to-global inference is made. No free
coordinate is inverted. The d=3 exceptional family is outside (1).
Completion, finite-row, near-Keller, extreme-row, Abhyankar, triangular and
composition controls retain their upstream scope because this note introduces
no coverage, descent, or perfect-power inference.

**First gap.** Construct a polynomial mixed-tail cancellation using the unit
quartic pivot, preferably in the norm-coefficient formulation of
`r8-ci-norm-support-gpt-5-6-sol-20260916.md`. Full CI_d, B16 and JC2 remain
OPEN. Independent review and repository-wide promotion remain with the
controller.
