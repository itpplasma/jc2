# R8 CI: the uniform nonresonant `k=5` one-mode pivot

**Hypotheses and scope.** Characteristic zero; exact corrected R5 descending
presentation; BOTH leading roots and all coefficient-zero strata. Let
`d>=5` and let `r` lie in the canonical fifth-response band

    4r <= 2d < 5r.

Define Euclidean remainders

    A=2d-4r,   B=5r-2d,                                  (1)

so

    r=A+B,   2d=5A+4B,                                   (2)

with `A,B>=0`. This note proves the one-mode pivot for `A>=2`. The
case `A=1` is precisely the source resonance `4r=2d-1`; the case `A=0`
is the exact divisible boundary. Neither is deleted. The theorem is
**AUTHOR PROOF**, unreviewed, and uniform over all integer points of the
specified cone. It does not by itself prove mixed-support `CI_d`.

Branch: `worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916`.
Checker: `check_r8_ci_k5_axis.py`, committed immediately before this note.

    TERMINAL CLAIM: prove the recursive low-coordinate fiber-unit theorem.
    ESTABLISHED: exact norm/Fitting support and monic norm descent;
      k=3 cubic response; k=4 nonresonant pivot and its marked boundary work.
    FIRST GAP after this theorem: convert scalar k=4,5 pivots into complete
      mixed-fiber eliminations and establish arbitrary response order.
    FALSIFIER: a zero of the exact norm polynomial in A>=2,B>=0 or a
      mismatch with the actual corrected R_(5r) coefficient.
    FORBIDDEN: finite cases as uniform proof; omission of A=0 or A=1;
      axis nonvanishing as an automatic mixed-support unit theorem.
    CHECK: exact symbolic norm and original one-mode recurrence.

## 1. Fifth response from the defining recurrence

On

    Q(t)=1+u*t^r,   c=0,

write the source-free formal series

    L=lambda+sum_(n>=1) l_n u^n t^(nr),

with

    theta^2=d/3,
    lambda=1/(4(1-2theta)),
    k0=6-8d.

For `n=1,...,5`, direct coefficient extraction from the central corrected
equation gives

    l_n=-H_n/D_(nr),                                      (3)

where

    D_(nr)=(2k0+4nr)lambda-3,

    H_n=k0*sum_(i=1)^(n-1)l_i*l_(n-i)
        +4r*sum_(i=1)^(n-1)i*l_i*l_(n-i)
        -3*(2l_(n-1)+l_(n-2))
        +(3/8)*binom(4,n).                                (4)

The binomial term is zero at `n=5`. This is just R5's scalar recurrence
on the one-mode specialization; no guessed differential equation is being
substituted for the actual system.

Let `l_5(theta,r)` be the rational function obtained from (3)-(4). Form
its complete quadratic-field norm and reduce by `3theta^2=d`. The exact
numerator factors as

    -(1/3) r^6 (4d-3)^2 P_5(d,r),                          (5)

where `P_5` is an integer polynomial in `d,r`. The checker constructs
`P_5` directly from the rational recurrence and verifies (5) by exact
symbolic reconstruction.

## 2. A coefficientwise-positive all-degree certificate

Substitute the Euclidean coordinates (2) into `P_5` and put

    A=2+v.

Then

    P_5((5A+4B)/2,A+B)|_(A=2+v)                           (6)

has exactly **78 nonzero monomials**, and every coefficient is a strictly
positive integer. More strongly, the checker expands (6) by each power
`v^0,...,v^11` and verifies that each nonzero coefficient polynomial in
`B` has strictly positive coefficients. Therefore

    P_5(d,r)>0                                            (7)

for all real `v,B>=0`, hence in particular for every integer
`A>=2,B>=0` satisfying the parity condition that makes `d` integral.
No parity relaxation hurts the argument: (7) is proved on the larger
real cone.

All scalar recurrence denominators are nonzero at both root embeddings.
For the positive root it suffices at the last divisor to prove

    5A+3B > 6*sqrt(d/3).

After squaring, using `2d=5A+4B`, this becomes

    (5A+3B)^2 - 6(5A+4B) > 0.                              (8)

At `A=2+v` the left side is exactly

    25v^2 +30Bv +70v +9B^2 +36B +40,                       (9)

which is strictly positive for `v,B>=0`. Earlier divisors have larger
gaps. At the negative root `P=12theta^2-6theta` is larger still. Thus
(5)-(9) prove

    l_5 != 0                                              (10)

at BOTH leading roots throughout the nonresonant cone.

The source condition is tracked exactly:

    2d-1-4r=A-1.                                          (11)

Hence no pure `b` source contributes when `A>=2`; `A=1` is not covered by
silently setting it to zero.

## 3. Identification with the actual prefix row

Since `5r>2d`, the constructed polynomial `A(y)` contains no coefficient
at formal index `5r`. In the nonresonant range the coefficient of `u^5`
in the ACTUAL residual row therefore equals the recurrence defect with
`l_5` set to zero:

    [u^5]R_(5r) = -D_(5r) l_5.                             (12)

Both factors are scalar units, by R5 and (10). Thus

    [u^5]R_(5r)|_(q_i=0,i!=r,c=0) != 0                    (13)

uniformly in the asserted range.

The checker separately rebuilds the actual polynomial through formal order
four, forms its residual coefficient at order five, and compares it with
(12). In the finite replay over `p=30071`, every available split degree
`5<=d<=30` and both square roots is retained; 72 root/case comparisons
satisfy the equality and nonvanishing. These are regressions for (12),
not the proof of (10).

## 4. Relation to the full CI architecture

For a low base coordinate `q_r`, the canonical response order is

    k=floor(2d/r)+1.

This theorem handles `k=5`, `A>=2`, just as the preceding theorem handles
`k=4`, `A>=2`. Together with the `k=3` cubic theorem they establish a
uniform scalar pivot through three consecutive response bands. The norm
descent theorem explains exactly how such a scalar can become a monic
low-coordinate relation once the normalized finite fiber is shown to be
unit-generated by the remaining prefix rows.

What is **not** proved is that higher coordinates cannot cancel (13) in
that normalized finite algebra. That requires a mixed-support recurrence
or a norm coefficient argument, not another axis specialization.

## Controls and first gap

No free coordinate or determinant minor is inverted. Both roots are treated
by the complete quadratic norm. `A=1` and `A=0` are explicitly outside the
claimed cone. Positivity concerns the scalar parameter polynomial (6), not
complex solution coordinates. No new perfect-power, descent, coverage, or
finite-case inference is used, so the repository's completion, finite-row,
near-Keller, extreme-row, Abhyankar, automorphism and composition controls
retain their previous scope.

**First gap.** Establish a uniform mixed-fiber theorem consuming the
`k=3,4,5` pivots, and find an all-response-order proof replacing the
fixed-`k` norm calculations. Full `CI_d`, `(Res_j)`, B16 and JC2 remain
OPEN. Independent review and repository-wide gates remain with the controller.
