# R8 CI: the uniform nonresonant `k=6` one-mode pivot

**Hypotheses and scope.** Characteristic zero; exact corrected R5 descending
presentation; BOTH leading roots and every coefficient-zero stratum. Let
`d>=4` and let `r` satisfy the canonical sixth-response band

    5r <= 2d < 6r.

Put

    A=2d-5r,   B=6r-2d,

so that

    r=A+B,   2d=6A+5B,   A,B>=0.                          (1)

This note proves the one-mode pivot for the nonresonant cone `A>=2`.
`A=1` is exactly the source resonance `5r=2d-1`; `A=0` is the divisible
boundary. Neither is discarded. All new statements are **AUTHOR PROOF**,
unreviewed. The theorem is uniform in all integer points of the stated
cone; it is not a finite-degree extrapolation. It does not by itself prove
the mixed-fiber unit theorem, `CI_d`, B16, or JC2.

Branch: `worker/r8-maximal-rank-gpt-6-astra-pro-20260916`.
Input: recursive norm descent and the preceding `k=4,5` axis theorems imported
from `worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916` at
`fbcb87536bbdeeee846df5af12c302d60573bb82`.
Checker: `check_r8_ci_k6_axis.py`.

    TERMINAL CLAIM: prove the recursive normalized-fiber unit theorem.
    CHECKPOINT: the canonical pure sixth response is a scalar unit on the
      entire nonresonant k=6 cone, at both leading roots.
    FIRST GAP: convert k=3,4,5,6 scalar pivots into mixed-fiber unit
      generation; replace fixed-k norm calculations by an all-k theorem.
    FALSIFIER: a zero of the exact shifted norm polynomial in A>=2,B>=0,
      a vanishing R5 divisor, or mismatch with the actual R_(6r) coefficient.
    FORBIDDEN: axis nonvanishing => mixed-support exclusion; finite replay
      => all d; omission of A=0 or A=1; inversion of a free coordinate.

## 1. Exact sixth response from the defining recurrence

On the one-mode specialization

    Q(t)=1+u*t^r,   c=0,

write

    L=lambda+sum_(n>=1) l_n u^n t^(nr),
    theta^2=d/3,
    lambda=1/(4(1-2theta)),
    k0=6-8d.                                               (2)

For `n=1,...,6`, coefficient extraction from the corrected central equation
gives

    l_n=-H_n/D_(nr),
    D_(nr)=(2k0+4nr)lambda-3,                             (3)

with

    H_n=k0*sum_(i=1)^(n-1) l_i*l_(n-i)
        +4r*sum_(i=1)^(n-1) i*l_i*l_(n-i)
        -3*(2l_(n-1)+l_(n-2))
        +(3/8)*binom(4,n).                                (4)

The binomial term is zero for `n>4`. Equations (3)-(4) are the literal
one-mode specialization of the reviewed R5 scalar recursion. No auxiliary
ODE or generic system is substituted for the corrected residual equations.

Let `l_6(theta,r)` be the rational function obtained recursively. Form its
complete quadratic-field norm and reduce by `3theta^2=d`. If `nred` denotes
the reduced numerator, exact simplification gives

    nred = - r^6 (4d-3)^2 P_6(d,r) / 243,                 (5)

where `P_6` is an integer polynomial. The checker derives `P_6` from
(3)-(4), verifies integrality, and reconstructs (5) exactly.

## 2. A 210-term coefficientwise-positive certificate

Substitute (1), so

    d=(6A+5B)/2,   r=A+B,

and put `A=2+v`. Then the exact polynomial

    P_6((6A+5B)/2,A+B)|_(A=2+v)                           (6)

has exactly **210 nonzero monomials**, and every coefficient is a strictly
positive integer. Its degree in `v` is 19. More strongly, for every
`j=0,...,19`, the coefficient of `v^j` is a nonzero polynomial in `B`
whose every coefficient is strictly positive. The ordered coefficient vector
has SHA256

    754e4d80760e50d079adbb2dd1d8cd6563c761f90a912f5f397806aae77f609c. (7)

Consequently

    P_6(d,r)>0                                             (8)

for all real `v,B>=0`, hence in particular for every integer point with
`A>=2,B>=0`. This proves norm nonvanishing on a larger real cone than the
required lattice; no parity argument or sampled-degree interpolation is used.

## 3. R5 divisors and the source resonance

For the positive leading root, the last potentially smallest divisor reduces
to

    P_root-6r = 2(3A+2B-3theta).

Since `d=(6A+5B)/2`, positivity follows after squaring from

    2(3A+2B)^2-18A-15B > 0.                               (9)

After `A=2+v`, the left side is

    18v^2+24Bv+54v+8B^2+33B+36,                           (10)

strictly positive for `v,B>=0`. Earlier divisors are farther from zero; at
the negative leading root the corresponding `P_root` is larger. Thus all
scalar divisions made in (3) are legitimate at BOTH roots throughout the
claimed cone.

The corrected source location is retained exactly:

    (2d-1)-5r=A-1.                                        (11)

Hence `A=1` is precisely the pure source resonance, while no pure `b` source
contributes for `A>=2`. This is why the theorem does not silently absorb the
resonant boundary into the source-free recurrence.

Equations (5),(8)-(10) prove

    l_6 != 0                                               (12)

at both leading roots for every nonresonant integer point.

## 4. Identification with the actual canonical residual row

In the band `5r<=2d<6r`, the constructed polynomial `A(y)` has no coefficient
at formal index `6r`, since `6r>2d`. For `A>=2`, (11) excludes a pure source
correction at this monomial. Therefore the coefficient of `u^6` in the
ACTUAL corrected residual row is exactly the recurrence defect obtained by
setting the absent `l_6` coefficient to zero:

    [u^6] R_(6r) = -D_(6r) l_6.                            (13)

Both factors are scalar units, so

    [q_r^6] R_(6r)|_(q_i=0,i!=r,c=0) != 0                 (14)

uniformly at BOTH leading roots. The row belongs to the prefix: from
`5r<=2d`, `6r<=12d/5<=3d-2` for `d>=4` whenever the cone has an integer
point. Every coordinate-zero stratum remains present; (14) is an axis
coefficient theorem, not a localization at `q_r`.

## 5. Verification and relation to the CI architecture

`python3 check_r8_ci_k6_axis.py` gives **81 PASS, 0 FAIL** under its
58-second hard budget. It independently:

- constructs the rational recurrence through order six;
- forms the complete conjugate norm and verifies (5);
- verifies the 210 positive coefficients, the twenty positive `v`-slices,
  degree 19, and the frozen SHA (7);
- checks (9)-(11);
- reconstructs the actual one-mode `R_(6r)` coefficient modulo 30071 at
  BOTH split roots over the finite regression range and verifies (13).

The finite replay is regression only. The all-degree proof is the symbolic
norm plus the positive Euclidean-cone certificate.

Together with the previously proved `k=3,4,5` results, this supplies scalar
pivots in four consecutive response bands. Recursive norm descent explains
how a successful normalized finite fiber produces an honest monic coefficient
inside the original prefix ideal. What remains unavailable is the theorem
that higher internal coordinates cannot cancel these scalar axis pivots in
the normalized finite algebra.

## Controls and first gap

No free coordinate, determinant minor, or polynomial in the low variables is
inverted. Both leading roots are treated through the complete quadratic norm.
The exceptional `A=0,1` faces are explicitly outside the theorem. Positivity
is a statement about the scalar parameter polynomial (6), never about complex
solution coordinates. No new chart-coverage, perfect-power, or finite-row
inference is introduced, so the completion, near-Keller, extreme-row,
Abhyankar, automorphism, composition, and d=3 controls retain their upstream
scope.

**First gap.** Prove mixed-fiber unit generation from the `k=3,4,5,6` pivots,
or prove an all-response-order theorem that controls the full normalized
finite algebra. Until then, uniform `CI_d`, `(Res_j)`, B16 and JC2 remain
OPEN. Independent review and repository-wide promotion remain with the
controller.
