# R9-05: aggregate all-root source lag and the multiplicity cancellation

15 September 2026. GPT-5.6 Sol. **AUTHOR DERIVATION; exact under the global-polynomial first-source primitive hypothesis stated below.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. Why this is different from the one-root lag

Note 04 routed a first sourced coefficient through one selected nonzero root orbit of

    R(u)=u^r0 product_(i=1)^t (u^h-lambda_i)^e_i,

and obtained a source degree floor using only that multiplicity `mu=e_i`.  That is too weak when several root orbits are present.  A single **global polynomial** sourced coefficient satisfies its equality operator at every root simultaneously.  Its forced zeros therefore multiply.

This note derives the resulting aggregate opposite-end obstruction.  It does not assume squarefreeness and it keeps arbitrary multiplicities `e_i`.

## 2. Exact hypothesis consumed

Retain the native H6 notation

    a=rho-h>0,
    W=rho*r0-h*s0,
    L=sum_i e_i,
    K=mn-m-n>=1,
    L_*=K W+a.

Assume that the complete higher homogeneous/resonant correction on the actual common-power H10 branch has produced a **global polynomial** first sourced coefficient `C(u)` in row `L_*` satisfying

    W R C' - L_* R' C = c_* R^(K+1),          c_* != 0.       (1)

This is exactly the polynomial equality-operator situation isolated in note 07.  The hypothesis is not granted to an arbitrary formal fractional-root remainder: the correction must be globally defined on the same marked pair, or (1) must have been reconstructed directly from the coefficient equations.

## 3. Every nonzero root contributes one extra forced zero

Fix one nonzero orbit root `lambda_i`, choose `beta_i^h=lambda_i`, and write `e_i=mu_i`.

By the local argument of note 07, if

    W=a*e_i,                                                   (2)

then (1) has no polynomial solution.  Hence any surviving polynomial branch has

    W != a*e_i                                                (3)

for every i, and then

    ord_(beta_i) C = K*e_i+1.                                 (4)

The same holds at every conjugate root in the orbit.  Since `C` belongs to the native deck row, its polynomial support has one fixed residue modulo `h`.  Therefore (4) for the full orbit is equivalent to divisibility by

    (u^h-lambda_i)^(K*e_i+1).                                 (5)

The factors for different `lambda_i` are pairwise coprime.  Thus

    C(u) is divisible by
    product_(i=1)^t (u^h-lambda_i)^(K*e_i+1).                 (6)

No generic-root argument is present: repeated roots are encoded by the `e_i`, while distinct root orbits contribute separate coprime factors.

## 4. Include the exact row-image lattice at the origin

For row `L_*`, note 04 proved that the native polynomial image permits exactly one residue class modulo `h`, with minimum exponent

    d0=floor((K*s0+1)/rho),
    i_min=K*r0+1-h*d0.                                      (7)

Hence every nonzero coefficient in that row has the form

    C(u)=u^i_min P(u^h).                                    (8)

Combining (6) and (8), and using `sum e_i=L`, gives the **aggregate degree floor**

    deg_u C >= i_min+h*(K*L+t).                             (9)

The key new term is `h*t`: one unit for every distinct nonzero root orbit.

## 5. Exact aggregate lag

Use the actual strict upper support

    y-sigma*x <= Csup,
    c=rho-h*sigma>0,

and primitive positive integers `A,B` with `A=B*c`.  Let

    M1=B*h*Csup,
    Sslack=Csup-[s0-sigma*r0+c*L] >=0.                     (10)

For a size-`mn` coefficient in spectral row `L_*`, a monomial of global degree `i` has normalized opposite order

    mn*M1+B*L_*-A*i.                                       (11)

The direct Jacobian source for the size-`m,n` pair has order parameter

    I=(m+n)*M1+B*a-A.                                      (12)

Insert the aggregate degree floor (9) into (11).  The latest possible opposite order forced by the global source coefficient is

    R_agg=mn*M1+B*L_*-A*[i_min+h(KL+t)].                   (13)

Define

    Lag_agg := I-R_agg.                                    (14)

Direct substitution using `L_*=KW+a`, (7), and

    M1+B*W=A*(r0+hL)+B*h*Sslack                            (15)

(the identity obtained from (10)) gives complete cancellation of the multiplicity term `K L`:

    Lag_agg
      = h*[ A*(t-d0) - K*B*Sslack ].                       (16)

**Theorem 1 (aggregate all-root lag).** Under the global polynomial source equation (1), either a resonance `W=a e_i` already excludes the branch, or the sourced coefficient has the aggregate lag (16).

This improves the one-root formula of note 04 from

    h*[A*(1-d0-K(L-mu))-K B Sslack]

to a formula independent of the multiplicity distribution except through the number `t` of distinct nonzero root orbits.

## 6. Immediate closure sector

If

    A*(t-d0) > K*B*Sslack,                                 (17)

then `Lag_agg>0`.  Consequently, once the same global normalization is known to have no opposite-end coefficient before the direct source order `I`, the globally forced polynomial `C` is impossible: its aggregate factor (6) places a nonzero coefficient strictly earlier.

In particular, if the starting upper endpoint lies on the actual strict support (`Sslack=0`), every branch with

    t>d0                                                    (18)

has positive aggregate lag.  The H5 calibration is `t=1,d0=0` and is recovered as a special case.

Conversely the only nonpositive aggregate sector is

    A*(t-d0) <= K*B*Sslack.                                (19)

This is substantially narrower than the one-root nonpositive sector and gives the correct target for the stacked/Rees fallback.

## 7. Why this is not yet the universal theorem

Two obligations remain and are not hidden:

1. equation (1) must be attached to an actual global polynomial coefficient of the same marked pair, not a local/formal fractional-root remainder;
2. positive aggregate lag becomes a contradiction only after the **same** global correction is shown to enforce the opposite-end vanishing through order `I-1`.

The raw nonlinear Rees graph of note 09 is precisely the gauge-free place to prove these two statements.  If a real marked column kills the aggregate class, it must appear explicitly there.

For the residual sector (19), keep the complete stack of note 05 and use the determinantal/saturation criterion of note 02.

## 8. Persistence decision

**FOLLOW THROUGH.**  The all-root product removes the main multiplicity loss in the one-root lag.  The next executable step is to derive (1) directly inside the finite nonlinear defect graph, without any fractional-root subtraction, and determine the opposite filtration of that same polynomial class.  If that succeeds, (17) closes the aggregate-positive sector outright; only (19) remains for the stacked fallback.
