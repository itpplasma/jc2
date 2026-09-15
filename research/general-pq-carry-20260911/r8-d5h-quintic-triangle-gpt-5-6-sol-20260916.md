# R8 Fitting continuation: the d=5h quintic triangle kills b at r=3h

**AUTHOR PROOF**, computer-assisted scalar identities, unreviewed. The theorem
is uniform in every integer `h>=2`, at BOTH leading roots, with every higher
coordinate and the source variable `c=mu3` retained. It excludes one infinite
first-nonzero-coordinate family; it does not by itself close B16.

Branch: `worker/r8-resj-ten-generator-fitting-support-gpt-5-6-sol-20260916`.
Checker: `check_r8_d5h_quintic_triangle.py`, commit
`a4f00010e55375236053c0c66556b3d46759fc52`; publication replay 4.08 s.

    TERMINAL CLAIM: b in radical(I_d) for every d, or stronger origin support.
    ESTABLISHED: corrected residual construction; all-index quartic/cubic
      cofactor identity and fifth-band theorem; ten-generator presentation;
      source-image compression and one-dimensional orbit normalization.
    FIRST GAP after this note: extend the triangular quintic mechanism from
      the exact slope d:r=5:3 to the full proposed seventh band 7r>4d,
      then treat first nonzero r<=d/2.
    FALSIFIER: a zero of either displayed scalar pivot, a retained monomial
      outside the triangular support, or a b-monomial after the forced
      vanishing q_(3h+1)=...=q_(4h-1)=0.
    FORBIDDEN: set a higher coordinate to zero without a row; use b=0 as an
      input; divide by c or by a free higher coordinate; finite h as proof.
    CHECK: symbolic coefficient-field identities plus full corrected-square
      regressions with all higher q and c retained at h=2,3.

## 1. Statement

Let `d=5h`, `h>=2`, and put

    r=3h,  u=q_r,
    H=A_d/(q_1,...,q_(r-1)).                              (1)

**Theorem 1.** There is no prime of `H` containing neither `u` nor `b`.
Equivalently,

    b=0 in H[u^(-1)],                                     (2)

and therefore some finite power of `u` annihilates `b` in `H`:

    u^N b in I_d+(q_1,...,q_(r-1))                        (3)

for some `N=N(h)`.

Thus a `b!=0` point of `V(I_d)` can never have first nonzero q-coordinate
`q_(3h)` when `d=5h`. No assumption on `c=mu3` is made.

The proof constructs no rational localization except the named `u`, which is
legitimate on exactly the stratum being excluded. All polynomial identities
used before that localization live in the unsaturated corrected residual
ideal.

## 2. The quintic cofactor rows

Write

    v_j=q_(3h+j),  1<=j<=h-1.                             (4)

Let `w^2=3d=15h`, with either sign. We use the all-index quartic-response
identity proved in `r8-ten-generator-fifth-band-and-obstructions-20260916.md`,
Section 2.1. For a target weight `n` it supplies the scalar function `a(n,i)`
there denoted `h(n,i)`, satisfying

    [t^n]F_4 = sum_i a(n,i) U_i [t^(n-i)]F_3.             (5)

For `n_j=15h+j`, define the ACTUAL polynomial combination

    G_j=R_(n_j)
        -sum_(i=3h)^(5h-2) a(n_j,i) q_i R_(n_j-i)
        -(1/2)a(n_j,5h)c R_(n_j-5h).                      (6)

Every row on the right lies in the defining window. Indeed

    n_j-5h >=10h+1=2d+1,
    n_j-3h <=13h-1 <20h-4=4d-4.                          (7)

The rational scalar denominators in (5) are nonzero here. Besides the R5
pivots, the two new factors are

    5w^2-3j-12w,
    19w^2+3j-48w+36,                                     (8)

which do not vanish for `|w|>=sqrt(30)` and `0<=j<=h`.

### Lemma 2 (exact triangular support)

For every `1<=j<=h-1`, in the quotient (1),

    G_j = beta_j u^4 v_j + T_j(u,v_1,...,v_(j-1)),        (9)

where every monomial of `T_j` has ordinary degree five, and if its positive
offset indices are `i_1,...,i_k`, then

    i_1+...+i_k=j,   1<=i_l<j.                            (10)

No `c`, no `q_(3h+j')` with `j'>=j`, and no lower/higher ordinary degree is
hidden in (9).

Proof. Since `n_j>3d=15h`, no monomial of ordinary degree at most three can
have that weight after `q_<3h=0`. Identity (5), lifted exactly as in the
proved fifth-band row combination, cancels every quartic central term.
Terms containing `c^2` cannot occur: a cubic such term would require a
q-variable of weight `5h+j>d`, while a quartic such term has weight at least
`10h+2(3h)=16h>n_j` for `j<h`. A quintic containing `c` has weight at least
`5h+4(3h)=17h>n_j`. Six q-factors have weight at least `18h>n_j`.

For `j<=h-2` the b-shift is

    n_j-(2d-1)=5h+j+1 <=6h-1,                             (11)

which is neither a surviving one-variable weight nor a two-variable weight;
hence the two b-source terms vanish. At `j=h-1` the shift is exactly `6h`,
so only `u^2` occurs and the b-source contributes at ordinary degree five.
The mu1 shift is `j+2<3h`, and mu0 is outside the row window.

Thus (6) is exactly quintic. Five q-indices have base weight `5r=15h`, so
their offsets sum to `j`. The only monomial with one positive offset is
`u^4 v_j`; every other positive offset is strictly smaller than `j`. This
proves (9)-(10). QED

## 3. The normal quintic pivot is a unit for all h and j

For `1<=j<=h-2`, specialize only for the scalar computation to

    Q=1+U t^(3h)+V t^(3h+j), c=0.                         (12)

This does NOT discard variables from Lemma 2; its weight argument already
proved that the coefficient of `u^4v_j` is scalar and independent of them.
Solve the corrected descending recurrence through ordinary degree three.
If `l_ab` is the coefficient of `U^a V^b`, the only terms needed are

    l_10,l_01,l_20,l_11,l_30,l_21.                        (13)

All use the ordinary R5 divisors. Direct coefficient extraction gives

    beta_j=2(k+2n_j)(l_20 l_21+l_11 l_30)-3(2l_30+l_21).  (14)

The checker derives (13)-(14) from the defining central square, not from a
sample table. After reducing with `w^2=15h`, its denominator is exactly

    2(7w-15)^2(11w-30)(17w-30)^4
      (11w^2-30w-15j)(14w^2-30w-15j)(17w^2-30w-15j),     (15)

and its numerator is

    -2025 w(2w-3) P(w,j).                                (16)

Every factor in (15) is nonzero in the stated range. For example the smallest
quadratic-linear factor, at the largest allowed j, is bounded below at the
positive root by

    10w^2-30w+30=10(w^2-3w+3)>0,                         (17)

and the negative root only increases it.

To prove `P!=0` uniformly, enlarge the integer range to the real rectangle

    |w|>=5,  0<=x=15j/w^2<=1.                            (18)

Put `x=t/(1+t)`, multiply by `5(1+t)^3`, and substitute separately
`w=5+z` and `w=-5-z`. The checker expands the resulting two polynomials in
`t,z`. Each has exactly 48 nonzero coefficients; all are strictly positive
for the first substitution and strictly negative for the second. Hence
`P(w,j)` has the corresponding fixed sign on (18). Since the actual roots
satisfy `|w|>=sqrt(30)>5`, beta_j is a scalar unit at BOTH roots.

This is coefficientwise positivity of a parameter polynomial, not a sign
claim about arbitrary complex solution coordinates.

## 4. The final offset retains the exceptional b pivot and is still a unit

At `j=h-1`, the monomial `u^2 v_(h-1)` has weight

    2(3h)+(4h-1)=10h-1=2d-1,                             (19)

so its coefficient in `b=L_(2d-1)` uses the exceptional source divisor
`k lambda-3/2`, not the ordinary R5 divisor. Moreover the exact two source
terms in `R_(16h-1)` contribute

    [u^2v_(h-1)]b * (-2 l_20+3/2) u^2.                   (20)

Recomputing (14) with precisely these two changes gives beta_(h-1). Its
denominator is

    4(7w-15)^2(11w-30)(17w-30)^4
      (13w^2-30w+15)(16w^2-30w+15),                      (21)

and its numerator is `-81 w P_res(w)`, where

    P_res=49722336w^10-677533700w^9+3822019800w^8
      -11274470085w^7+17028225000w^6-6008524425w^5
      -22887569250w^4+41859230625w^3-31342747500w^2
      +10406930625w-970481250.                           (22)

Both polynomials `P_res(5+z)` and `P_res(-5-z)` have all eleven
coefficients strictly positive. The denominator factors in (21) are
nonzero for `|w|>5`. Therefore beta_(h-1) is also a unit at both roots.
The special source pivot is retained rather than silently replaced by the
ordinary recurrence.

## 5. Localized triangular collapse

Localize (1) only at `u`. From (9) with `j=1`, the tail is empty, so

    v_1=0 in H[u^(-1)].                                   (23)

Inductively suppose `v_1=...=v_(j-1)=0`. Every tail monomial in (10)
contains at least one of those variables. Since beta_j and u are units,
(9) gives `v_j=0`. Hence

    q_(3h+1)=...=q_(4h-1)=0 in H[u^(-1)].                 (24)

No higher coordinate was set to zero: (24) is forced by actual polynomial
combinations of the residual rows.

## 6. Weight 2d-1 disappears, so b=0

The descending construction makes `b=L_(2d-1)` a weighted-homogeneous
polynomial of weight

    wt(b)=10h-1.                                         (25)

After (24), the only surviving variable weights available to a monomial in
b are

    3h;  4h,4h+1,...,5h-2;  5h                          (26)

(the last is source `c`). No nonnegative combination occurring as a monomial
has total `10h-1`:

- two c's already weigh `10h`;
- one c leaves `5h-1`, but one q never has that weight and two q's weigh at
  least `6h`;
- without c, one or two q's weigh at most `5h-2` and `10h-4` respectively;
- three q's start at `9h`; replacing any `3h` factor by another surviving q
  raises the weight by at least `h`, so the next possible weight is `10h`,
  not `10h-1`;
- four q's weigh at least `12h`.

Therefore the homogeneous polynomial b has no surviving monomial and

    b=0 in H[u^(-1)].                                    (27)

This proves Theorem 1. Since localization kills b, clearing a finite power of
u gives (3). QED

## 7. Checks

The symbolic checker independently derives (14)-(16) and (20)-(22). The
normal sign certificate contains 48 signed coefficients at each root side;
the resonant certificate contains eleven positive coefficients after each
shift. It then reconstructs the FULL corrected residual algebra for
`h=2,3`, both roots, retaining every `q_i` with `i>=3h` and c. Every computed
`G_j` has exactly the triangular support (9)-(10); the original-square oracle
is replayed in one embedding and conjugacy is computed explicitly in the
other. All checks pass in 4.08 seconds. Finite replays are regressions only;
the all-h proof is Sections 2-6.

## First gap

The next target is the full strict seventh band

    7r>4d,  5r<=3d,                                      (28)

for which the exact scout now confirms q_r^7 membership at representative
fixed degrees. The `d=5h,r=3h` theorem proves the boundary `5r=3d` by a
stronger direct b-exclusion mechanism, but does not yet supply the arbitrary
Euclidean-remainder cascade. Even a complete odd cascade tends to `r>d/2`;
first nonzero `r<=d/2` remains a separate terminal obstacle.

## Controls

Both roots and c=0/c!=0 strata are retained. Only u is inverted, after the
hypothesis that u is the first nonzero coordinate. No free later coordinate
is inverted. The proof uses the exceptional b pivot at the unique resonant
offset. The d=3 exceptional axis, A4/A5 nonflat tower, seven-border-row
positive-dimensional family, delayed-CRT controls, Abhyankar control and all
upstream chart/descent controls are untouched. The conclusion is about the
corrected residual algebra and does not promote finite computations or the
ten-dimensional special fiber to global freeness.
