# R8 CI: the uniform nonresonant `k=6` one-mode pivot

**Hypotheses and scope.** Characteristic zero; exact corrected R5 descending
presentation; BOTH leading roots and all coefficient-zero strata. Let `r`
lie in the canonical sixth-response band

    5r <= 2d < 6r,

and define

    A=2d-5r,   B=6r-2d.                                  (1)

Then

    r=A+B,   2d=6A+5B,                                   (2)

with `A,B>=0`. The theorem below covers `A>=2`. The source resonance is
`A=1`; the exact divisible boundary is `A=0`. Both are kept as separate
obligations. The result is **AUTHOR PROOF**, unreviewed, and all-degree in
its stated cone. It proves a scalar response pivot, not full mixed-support
`CI_d`.

Branch: `worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916`.
Checker: `check_r8_ci_k6_axis.py`, committed immediately before this note.

    TERMINAL CLAIM: recursive normalized-fiber unit generation for CI_d.
    ESTABLISHED: norm/Fitting support, monic norm descent, and uniform
      nonresonant k=3,4,5 scalar pivots.
    FIRST GAP after this theorem: all-response-order control and the
      conversion of scalar pivots into a mixed-support triangular cascade.
    FALSIFIER: a zero of the exact norm certificate in A>=2,B>=0 or a
      mismatch with the actual corrected R_(6r) coefficient.
    FORBIDDEN: axis nonvanishing as mixed-fiber exclusion; deleting A=0,1;
      finite characteristic as proof of the all-d assertion.

## 1. Sixth formal response

On the one-mode specialization

    Q(t)=1+u*t^r,  c=0,

write

    L=lambda+sum_(n>=1) l_n u^n t^(nr),
    theta^2=d/3,
    lambda=1/(4(1-2theta)),
    k0=6-8d.

For `n=1,...,6`, coefficient extraction from the ORIGINAL central equation
is the scalar recurrence

    l_n=-H_n/D_(nr),                                      (3)

    D_(nr)=(2k0+4nr)lambda-3,

    H_n=k0*sum_(i=1)^(n-1)l_i*l_(n-i)
        +4r*sum_(i=1)^(n-1)i*l_i*l_(n-i)
        -3*(2l_(n-1)+l_(n-2))
        +(3/8)*binom(4,n),                                (4)

where the last term is zero for `n>4`. This is R5's proved descending
recursion restricted to one mode; no new formal model is substituted.

Let `l_6(theta,r)` be the rational function defined by (3)-(4). Form its
complete conjugate product and reduce with `3theta^2=d`. The numerator is
exactly

    - r^6 (4d-3)^2 P_6(d,r) / 243                         (5)

up to the product of the displayed nonzero recurrence denominators. The
checker derives (5) symbolically and reconstructs the numerator; no integer
values of `d,r` enter that derivation.

## 2. Uniform positivity of the complete norm

Insert (2) in `P_6`, then put `A=2+v`. The expanded polynomial

    P_6((6A+5B)/2,A+B)|_(A=2+v)                           (6)

has exactly **210 nonzero monomials**, all with strictly positive integer
coefficients. The checker verifies this complete coefficient list, not
sampled evaluations. Hence

    P_6(d,r)>0                                            (7)

throughout the entire real cone `v,B>=0`, which contains all integer
parameters `A>=2,B>=0` of the theorem.

The recurrence divisors are nonzero at both embeddings. The last and
smallest positive-root gap is

    P-6r = 6A+4B-6theta,

where `P=12theta^2-6theta`. Its positivity follows from

    (6A+4B)^2-6(6A+5B)>0.                                 (8)

After `A=2+v`, the left side becomes

    36v^2+48Bv+108v+16B^2+66B+72,                         (9)

which is strictly positive. Earlier divisors have larger left sides; the
negative embedding increases `P`. Thus (5)-(9) prove

    l_6 != 0                                              (10)

at both roots for every nonresonant point in the cone.

The source is tracked rather than discarded:

    2d-1-5r=A-1.                                          (11)

Therefore it does not alter the pure sixth response when `A>=2`.

## 3. Actual-row identification

Because `6r>2d`, no polynomial coefficient of `L` exists at formal index
`6r`. In the nonresonant range, the pure `u^6` coefficient of the actual
residual is exactly the missing-recursion defect

    [u^6]R_(6r)=-D_(6r)l_6.                               (12)

Both factors are units, so the coefficient is nonzero at both leading
roots. The checker independently computes the residual defect with the
sixth coefficient omitted and replays (12) over every available split
finite-field instance through `d=35`. These finite replays test the
identification only; the uniform nonvanishing is (5)-(10).

## 4. Pattern and next theorem

For response order `k`, the canonical Euclidean variables are

    A=2d-(k-1)r,
    B=kr-2d,
    r=A+B,
    2d=kA+(k-1)B.                                        (13)

The source resonance is always `A=1`, and the divisible boundary `A=0`.
The scalar calculations now prove the nonresonant pivot for `k=3,4,5,6`.
Moreover the last positive-root denominator has the general form

    P-kr = kA+(k-2)B-6theta.                              (14)

Its square-gap after `A=2+v` has positive coefficients for every `k>=4`;
so denominator nonvanishing is no longer the obstacle at higher response
order. The unresolved issue is the numerator of the response and, still
more importantly, its mixed-support use on the normalized finite fiber.

## Controls and first gap

No free coordinate is inverted. The complete quadratic norm retains both
leading roots. `A=0` and `A=1` are explicitly excluded from the theorem,
not thrown away. Positivity applies only to the scalar norm polynomial,
not to complex solution variables. The note introduces no new coverage,
descent, perfect-power, or finite-case inference; repository hostile
controls therefore keep their upstream scope.

**First gap.** Prove an all-`k` response-numerator theorem, preferably by
a structural differential/continued-fraction argument rather than expanding
larger norms, and combine it with the recursive norm descent to rule out
mixed normalized fibers. Full `CI_d`, `(Res_j)`, B16 and JC2 remain OPEN.
