# Unequal-pole gap: the endpoint is unattainable

**Disposition: strict narrowing.** For (0<\beta<M), the contact order in the
(x)-chart is exactly (\rho=M-\beta). The endpoint (q-M=\beta) cannot
occur for a polynomial Keller source with (P|_E) finite and nonconstant.
Consequently
\[
 A_E>M+\rho=2M-\beta,
 \qquad q-M<\beta,
\]
and, since the orders are integers, (q-M\le\beta-1). This is a strict
improvement of the previous bound for this profile; it does not eliminate
all positive gaps.

## Exact contact and endpoint calculation

Use the source-volume setup from `global-differentials/volume-poles/continuation-20260925`:
\(\alpha=M=-v_E(x)\), \(\beta=-v_E(y)\), with \(0<\beta<M\), and in the
projective (x)-chart put \(u=1/x\), \(v=y/x\). Then
\[
 v_E(u)=M,\qquad v_E(v)=v_E(y)-v_E(x)=M-\beta>0.
\]
Thus the closed center has (v=0), and for \(\xi=v-0\) its contact order is
exactly
\[
 \rho=v_E(\xi)=M-\beta.
\]
The exact source-volume identity (q=3M-A_E) now gives
\[
 q-M=\beta\quad\Longleftrightarrow\quad
 A_E=2M-\beta=M+\rho.
\]

## Why equality contradicts polynomiality

For a divisorial valuation centered at a smooth point with regular parameters
\((u,\xi)), the standard surface discrepancy inequality is
\(A_E\ge v_E(u)+v_E(\xi)\). Its equality case is the monomial (toroidal)
valuation in these parameters. One way to see the equality criterion is to
resolve the valuation by point blowups while tracking the two coordinate
axes: blowing up a corner adds both boundary valuations and their log
-discrepancies, preserving zero excess (A-v(u)-v(\xi)); blowing up a point
on only one boundary component increases the excess by one. Hence zero excess
forces the entire sequence to be corner blowups, which is precisely the
monomial valuation. In particular its initial forms are the weighted
monomials for weights \((M,\rho)\), with \(\gcd(M,\rho)=1\).

Under this equality valuation, (x=u^{-1}) and (y=\xi/u) are monomials of
values \(-M\) and \(-\beta=\rho-M\). Distinct (x^i y^j) give distinct
monomials (u^{-(i+j)}\xi^j). Their initial forms cannot cancel: among terms
of the same weight their ratios are distinct powers of the transcendental
residue of \(u^\rho/\xi^M\). Therefore every nonconstant polynomial
\(P=\sum a_{ij}x^iy^j\) has
\[
 v_E(P)=\min_{a_{ij}\ne0}(-iM-j\beta)<0,
\]
since (M,\beta>0). This contradicts finite-valued (P|_E), which requires
\(v_E(P)\ge0\) (indeed the assumed nonconstant restriction has valuation
zero). Thus the discrepancy inequality is strict on the source-valid profile,
and the endpoint is unattainable.

## Scope

This uses the original polynomial coordinates and whole-source polynomiality.
It does not transfer to rational full-J controls, where affine poles can
invalidate the monomial argument. It leaves profiles with
(0<q-M\le\beta-1) possible; no actual valuation realizing one is constructed.
No UFC_SIGN exclusion or downstream graph status is claimed. The endpoint
argument received an independent Luna audit, PASS WITH SCOPE; see
`review-independent-luna/review.md`. The wording above corrects the constants
exception flagged by that review.

Inputs: `research/jobs/UFC/global-differentials/volume-poles/continuation-20260925/result.md`,
`research/jobs/UFC/pointwise-gamma/affine-poles/result.md`, and the exact
volume identity recorded there. Consumer: `UFC_SIGN`.
