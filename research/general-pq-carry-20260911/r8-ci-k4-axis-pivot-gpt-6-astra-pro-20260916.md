# R8 CI: the uniform nonresonant `k=4` one-mode pivot

**Hypotheses and scope.** Characteristic zero; the exact corrected normalized
R5 descending presentation; BOTH leading roots and all coefficient-zero
strata. Let `d>=4` and let an index `r` satisfy

    d/2 <= r < 2d/3.

Put

    A=2d-3r,   B=2r-d,

so `d=2A+3B`, `r=A+2B`, with `A,B>=0`. This note proves the scalar
one-mode pivot when `A>=2`. The source resonance `A=1` is deliberately
excluded and is the previously proved marked family `3r=2d-1`; `A=0`
is the exact divisible boundary and is not claimed here. The theorem is
**AUTHOR PROOF**, unreviewed. It is an all-`d` statement in the specified
integer region, not a finite-degree extrapolation. Full `CI_d` remains OPEN.

Branch: `worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916`.
Input head before this note: `c313ca46f2fd26e58519d273c7f85531daec6cdb`.
Checker: `check_r8_ci_k4_axis.py`, already committed at that head.

    TERMINAL CLAIM: exclude every nonzero normalized low-coordinate fiber.
    ESTABLISHED: exact R5 recurrence; norm/Fitting support and recursive
      monic norm descent; cubic response and the marked A=1 certificate.
    FIRST GAP after this theorem: k>=5 fibers and the A=0 k=4 boundary.
    FALSIFIER: a zero of the displayed norm polynomial in A>=2,B>=0,
      or an original recurrence whose R_(4r) coefficient differs.
    FORBIDDEN: finite replay as all-d proof; deleting the source-resonant
      A=1 family; identifying an axis scalar with full mixed-support CI.
    CHECK: symbolic quadratic-field norm plus original-recurrence replay.

## 1. Canonical Euclidean coordinates

On the one-mode specialization

    Q(t)=1+u*t^r,   c=0,

write the source-free formal leading series

    L(t)=lambda + sum_(n>=1) l_n u^n t^(nr),

where

    theta^2=d/3,
    lambda=1/(4*(1-2theta)),
    k0=6-8d.

For a formal coefficient at index `nr`, the R5 scalar divisor is

    D_(nr)=(2k0+4nr)lambda-3.

The first index strictly above `2d` in the present band is `4r`.
The integer change of variables is exact:

    2d=3r+A,
    d=2A+3B,
    r=A+2B.                                             (1)

Moreover

    2d-1-3r=A-1.                                       (2)

Thus the exceptional `b` source enters the pure one-mode coefficient
exactly when `A=1`. This is why the nonresonant theorem starts at `A=2`.
No parameter stratum is being divided out.

## 2. The formal fourth response

For `n=1,...,4`, coefficient extraction from the ORIGINAL central
`c=b=0` equation gives recursively

    l_n = - H_n / D_(nr),                               (3)

where

    H_n = k0 * sum_(i=1)^(n-1) l_i*l_(n-i)
          +4r * sum_(i=1)^(n-1) i*l_i*l_(n-i)
          -3*(2l_(n-1)+l_(n-2))
          +(3/8)*binom(4,n),                            (4)

with missing `l`'s zero. Equations (3)-(4) are just the one-mode
coefficient form of the reviewed R5 descending recursion, not a new
ODE assumption.

Let `l_4(theta,r)` be the rational function determined by (3)-(4), and
let its conjugate be obtained by `theta -> -theta`. Reducing the product
`l_4(theta,r) l_4(-theta,r)` by `3theta^2=d`, its numerator factors as

    -(1/3) r^6 (4d-3) P_4(d,r),                         (5)

up to the explicitly nonzero square of the recurrence denominators.
The checker derives (5) symbolically from (3)-(4); `P_4` is not fitted
from integer values.

Substitute the Euclidean coordinates (1), then put `A=2+v`. The exact
expanded polynomial

    P_4(2(2+v)+3B, (2+v)+2B)                            (6)

has **45 nonzero monomials and every coefficient is strictly positive**.
The checker additionally separates (6) by each power `v^0,...,v^8` and
verifies that every coefficient polynomial in `B` has strictly positive
coefficients. Hence

    P_4(d,r)>0   for A>=2, B>=0.                         (7)

The denominator factors are also nonzero at BOTH root embeddings. The
only potentially delicate positive-root comparison reduces to

    4(A+B)^2 - 3(2A+3B) > 0,                            (8)

and after `A=2+v` the left side has nonnegative coefficients with
positive constant term. At the negative root the corresponding R5
pivot inequalities are stronger. Thus (5)-(8) prove

    l_4 != 0                                             (9)

at both leading roots for every integer point in the theorem's range.

This is a literal coefficientwise positivity certificate in the integer
parameters `v,B`; it does NOT assert positivity of any complex free
coordinate.

## 3. The actual residual row

In the nonresonant range `A>=2`, the constructed polynomial `A(y)` has
no `b` contribution of pure `u`-degree four at weight `4r`, and `c=0`.
The actual polynomial construction has no coefficient `a_(4r)` because
`4r>2d`. Consequently the coefficient of `u^4` in the actual residual
row `R_(4r)` is exactly

    gamma_(d,r) = -D_(4r) * l_4.                         (10)

Both factors are scalar units by the R5 divisor theorem and (9). Thus

    [u^4] R_(4r)|_(q_i=0,i!=r,c=0) != 0                 (11)

for every `A>=2`, at both roots.

The checker independently reconstructs the actual descending one-mode
polynomial and compares its `R_(4r)` coefficient with (10) at every
split finite-field test available for `4<=d<=24`; both roots are used.
Those finite checks are regression only. The all-degree proof is
(3)-(10).

## 4. What this contributes to the recursive CI program

The recursive norm-descent theorem reduces `CI_d` to unit generation on
normalized fibers. Equation (11) supplies the canonical pure fourth
response for the entire nonresonant band

    d/2 <= r < 2d/3,  A>=2.

It is the correct scalar pivot to be consumed in a mixed-support fiber
elimination. It is NOT by itself such an elimination: on the normalized
fiber `q_r=1`, higher coordinates are retained in the finite free algebra
and can contribute other terms to `R_(4r)`. Therefore this note does not
silently replace the remaining multiplication matrices by their axis
sections.

The exceptional subfamilies are explicit rather than discarded:

- `A=1`: `3r=2d-1`, the source-resonant marked family. The existing
  adjacent-certificate theorem handles its first boundary in the cubic
  formalism with the `b` correction retained.
- `A=0`: `3r=2d`, the exact divisible boundary. The existing `d=3h,
  r=2h` cascade proves a polynomial certificate there, but this note does
  not claim that its mechanism has already been generalized to every
  later recursive stage.

## Controls and first gap

No free coefficient is inverted. Both leading roots are retained through
the complete quadratic norm. The argument is one-mode only at its stated
coefficient scope; it makes no section-to-global inference. The true `d=3`
family is outside `d>=4`. No perfect-power, descent, coverage, or finite-row
inference is introduced, so the completion, near-Keller, extreme-row,
Abhyankar, triangular-automorphism and Jacobian-zero controls retain their
upstream scope.

**First gap.** Convert the nonzero scalar pivot (11), together with the
already monic higher-coordinate free cover, into a unit theorem for every
mixed normalized `k=4` fiber, and prove the analogous all-degree response
for `k>=5`. Until that is done, full `CI_d`, `(Res_j)`, B16 and JC2 remain
OPEN. Independent review and repository-wide gates remain with the controller.
