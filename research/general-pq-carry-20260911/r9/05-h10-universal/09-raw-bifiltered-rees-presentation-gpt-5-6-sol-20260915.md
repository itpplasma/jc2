# R9-05: raw bifiltered/Rees presentation with no inherited endpoint gauge

15 September 2026. GPT-5.6 Sol. **AUTHOR CONSTRUCTION; OPEN for the source-survival theorem.**

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. Purpose

Notes 04 and 07 show that the positive-lag idea becomes unsafe exactly when one represents homogeneous completions by fractional/formal roots and then assigns the resulting remainder an opposite endpoint. This note replaces that operation by a finite bifiltered presentation on the **actual raw marked coefficients**. It is a construction, not an H10 proof.

## 2. Raw finite module

Fix one marked corner and one H9 branch. Let `A` be the coefficient ring of note 02, retaining every `F` coefficient, root parameter, source mark, nonzero scalar and H9 equation. Let

    V = A^(S_G)                                            (1)

be the finite free module on the actual allowed translated `G` monomials. The complete marked Keller system is

    T(g)=b,
    T=[B_marks ; L_F],                                    (2)

where `L_F` contains every coefficient of `J(F,G)` and

    L_F[(p+q-1,i+j-1),(q,j)]
       +=(p*j-i*q) f_(p,i).                               (3)

No endpoint projection is performed in defining `T`.

## 3. Finite-root coordinates are an invertible change of the same variables

Select an H9 nonzero root parameter `beta` and localize only by the already required condition `beta!=0`. Put

    x=u-beta.                                              (4)

For a fixed `t` row, conversion between global monomials and Taylor monomials is

    u^r=sum_(k=0)^r binom(r,k) beta^(r-k) x^k.            (5)

The matrix is triangular with diagonal one, hence invertible over `A[beta]`. Thus using Taylor coefficient variables at the selected root is merely a basis change on the SAME raw polynomial coefficient module. No new formal tail or endpoint is introduced.

The inverse is

    x^k=sum_(r=0)^k binom(k,r)(-beta)^(k-r)u^r.           (6)

All zero strata are retained.

## 4. Two filtrations on actual polynomials

Let `(pN,qN)` be the selected positive Newton pair from note 04. For a Taylor monomial

    x^k t^j

define the finite-root weight

    nu(k,j)=qN*k-pN*j.                                    (7)

This is exactly its `delta` order under

    x=delta^qN, t=delta^(-pN)z.                           (8)

For the opposite support choose the primitive positive `(Ainf,Binf)` of note 04 and define the opposite pole weight of a global monomial

    u^r t^j

by

    omega(r,j)=Ainf*r-Binf*j.                             (9)

Equation (5) shows that `x^k` has global degree exactly `k`; lower terms have strictly smaller opposite weight. Hence a nonzero `k`-jet has an intrinsic opposite degree floor `Ainf*k` before the fixed deck/row shift. This is the elementary uncertainty mechanism behind source lag, now stated on actual polynomials.

## 5. Bifiltered expansion of the actual matrix

Rewrite every polynomial entry of (3) in the Taylor basis (4), but do not discard any term. Each matrix entry is then a finite sum

    sum_c a_c x^(r_c)                                     (10)

multiplying a source basis monomial in a fixed `t` row. Each summand has an explicit pair of shifts `(Delta nu,Delta omega)`, computed from (7),(9) and the input/output row labels.

Introduce two bookkeeping variables `X,Y`. Replace each summand by

    a_c x^(r_c) X^(Delta nu-nu_min) Y^(omega_max-Delta omega), (11)

where `nu_min` is the minimum finite shift occurring in that matrix entry and `omega_max` its maximum opposite shift. The exponents in (11) are nonnegative. Doing this entrywise, with independent row/column shifts if necessary, gives a finite polynomial matrix

    T_Rees(X,Y)                                            (12)

over a polynomial extension of `A`.

The construction is purely finite because both marked supports are finite.

- `X=Y=1` recovers the exact raw matrix `T` after the invertible Taylor/global basis changes.
- `X=0` retains the finite-root leading pieces.
- `Y=0` retains the opposite highest-degree pieces.
- Mixed specializations retain only cancellations supplied by **actual raw columns** of `T`.

One may equivalently define (12) as the Rees module of the two finite filtrations, avoiding a choice of entrywise shifts. The explicit finite matrix description above is enough for computation and minors.

## 6. Source vector

Apply the same row shifts/homogenization to the complete affine right side `b`, including

- every prescribed `Q` source/face mark;
- every zero residual row;
- the unique Jacobian source coefficient `-h*kappa*t^(rho-h-1)`.

Call the result `b_Rees(X,Y)`. Then any actual marked solution gives

    T_Rees(1,1) g=b_Rees(1,1).                            (13)

Every proposed source-lag obstruction must now be expressed as nonmembership of the appropriate leading class of `b_Rees` in the image of the corresponding specialization of `T_Rees`. No subtraction outside this module is permitted.

## 7. What positive lag becomes

At a surviving H9 source face, the finite-root associated graded (`X=0`) contains the source-preimage problem whose arithmetic location is

    L_*=K W+a,
    k_*=K mu+1.                                           (14)

The deck completion of note 04 converts the protected Taylor order to the global degree floor

    i_min+h k_*.                                          (15)

Positive `Lag` says this degree floor reaches the opposite filtration strictly before the direct opposite source. A rigorous same-gauge proof must therefore show:

> the finite-root source preimage class in `coker/gr(T_Rees)` survives every actual higher-column differential up to opposite order `I`.

If it survives, positive lag is contradictory. If it dies, the killing differential explicitly identifies the actual marked coefficient column that invalidates the one-coordinate argument. Either outcome is useful and cannot be hidden in a formal remainder.

This survival theorem is **not proved here**.

## 8. Nonpositive lag and finite termination

For `Lag<=0`, keep all `S+d` residual rows of note 05. The bifiltered matrix is still finite. Therefore any iterative cancellation analysis terminates after finitely many filtration levels bounded by the number of actual row/column monomials; there is no infinite resonance case list.

On any rank stratum, failure of source survival is recorded by actual minors of a finite specialization of `T_Rees`. Returning to `X=Y=1` gives exactly the augmented-minor/saturation target of note 02. Thus the Rees construction is compatible with rank-drop and collision strata rather than replacing them by a generic field calculation.

## 9. Falsifier and next calculation

**Falsifier for the positive-lag route:** an explicit actual raw column/differential of `T_Rees` kills the finite source class before opposite order `I` on an admissible H9 fibre. Such a column is a legitimate counterexample to the one-coordinate mechanism and must be retained in the full stack; it is not a failure of H10 itself.

**Next executable calculation:** on the narrow positive-lag conditions

    d0=0, mu=L, Ainf>K Binf Sslack,                       (16)

write the first two finite-root graded blocks of (12) symbolically, with all allowed deck characters, and classify the actual columns capable of hitting the `(L_*,Kmu+1)` source class. If none exist, the positive-lag subroute closes. If some exist, their equations define the next H9/refinement stratum. No rational Groebner campaign is required.

## PERSISTENCE DECISION

**FOLLOW THROUGH on the raw Rees path.** The construction removes the same-gauge ambiguity and makes every possible cancellation an actual finite column. The mission remains OPEN because the source-survival theorem, especially for `Lag<=0`, is not yet proved.
