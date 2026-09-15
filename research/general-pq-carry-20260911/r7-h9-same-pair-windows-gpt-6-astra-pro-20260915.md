# R7-4: same-pair endpoint-window comparison

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; unreviewed.** This is a general comparison theorem, not a full source-contact exclusion.

## Theorem

Let

    R=sum_j R_j(u)t^j in C[u,t,t^(-1)]

be finite. At distinct finite points `alpha_i`, use reduced positive slopes `sigma_i=B_i/A_i` and substitutions

    u=alpha_i+s^(A_i), t=v*s^(-B_i).

At infinity use slope `beta=E/C` and

    u=s^(-C), t=v*s^E.

All windows are formed from the SAME residual R.

(a) If every finite pullback has no negative powers of s, the infinity pullback has no negative powers, and

    sum_i sigma_i > beta,

then R is constant.

(b) Fix a scalar c0. If every finite pullback of `R-c0` has only strictly positive powers of s, the infinity pullback has no negative powers, and

    sum_i sigma_i >= beta,

then `R=c0`.

Both inequalities are sharp.

### Proof

Powers of the independent Laurent variable v separate the t-indices j. Infinity regularity gives

    deg R_j <= floor(beta*j).

Thus negative j are absent and `R_0` is constant. Finite regularity gives, for j>0,

    ord_(alpha_i) R_j >= ceil(sigma_i*j).

The sum of these orders cannot exceed the degree, proving (a). Under the strict source condition,

    ord_(alpha_i) (R-c0)_j >= floor(sigma_i*j)+1,

whose sum exceeds `beta*j` already when the slope sum equals beta; j=0 is also killed because the constant coefficient vanishes at a finite point. This proves (b).

Sharpness follows from monomials

    t^j product_i (u-alpha_i)^(sigma_i*j)

at the regular threshold, and by adding one to every finite exponent in the strict case below threshold. Polynomiality in u is essential.

## Application to a source-contact face

For the original Laurent pair with polynomial u-coefficients put

    R=t^(-p)*J_(u,t)(F,G).

At a contact root `alpha`, let the full faces H,K have weights `mD,nD` for `(-a,b)` and satisfy

    (m+n)D=(p+1)b-a,
    J(H,K)=c0*t^p.

Then `R-c0` has strictly negative weight at that root (unless zero), hence under `delta=s^a`, `t=v*s^(-b)` it has strictly positive s-order. Therefore a full source-contact equation supplies the strict finite window in part (b), without projecting away negative Laurent rows.

Consequently, if the ACTUAL opposite endpoint of the same F,G supplies infinity regularity with `beta` no larger than the sum of the contact slopes, the complete Jacobian is forced to be `c0*t^p`.

## Exact remaining gap

U1's opposite-endpoint record must still be shown, at a general corner, to imply the required infinity window for these same coefficients; the H5 infinity slope cannot simply be imported. More importantly, the theorem is a constant-Jacobian consumer, not an emptiness theorem: one still must prove that the surviving fractional/contact profiles admit no common coefficient vector satisfying both original endpoint records, all marks, polynomial descent, and all source equations.

**U2 mapping.** Obstruction (1) is retained rather than projected away; (2) uses exact valuations; no integral-root assumption is made in (3). Obstruction (4), adapted collapse/degree lowering, remains open.

Controller T1--T3 and H9's three surviving H5 degree families remain unchanged.
