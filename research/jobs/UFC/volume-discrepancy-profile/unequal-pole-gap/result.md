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

## Remaining-gap investigation: precise source-side block

Write \(\delta=q-M\) and \(e=A_E-(M+\rho)\). The source-volume identity and
\(\rho=M-\beta\) give the exact bookkeeping
\[
\delta=\beta-e.
\]
The reviewed endpoint argument proves only \(e\ge1\), so for a positive
remaining gap it leaves precisely \(1\le e\le\beta-1\), equivalently
\(1\le\delta\le\beta-1\). The general smooth-surface discrepancy inequality
\(A_E\ge M+\rho\) supplies no further restriction on this excess. It contains
no information about the relation of the residue of \(P\) to the higher
coefficients of the valuation, which is where polynomial cancellation can
occur once equality (the monomial case) is left.

No uniform source argument was found that excludes these excesses, and no
actual polynomial Keller pair and divisor realizing one was constructed. The
previous finite-prefix explorations and rational/Kummer controls do not answer
the source question: they do not provide a whole-source polynomial Keller
example or a theorem for every such source. The precise missing input is a
source-uniform restriction on the positive discrepancy excess \(e\) under
\(J(P,Q)\in\mathbb C^*\), \(P|_E\) finite nonconstant, and \(Q\) polar.
Without such a theorem (or an actual source construction), the remaining
positive gaps are unresolved. This is a scoped block on the requested
source question, not evidence that a gap is attainable or that none is.
This capsule addresses **T1** only and proves neither the universal divisorwise
sign nor a counterexample to it. **T2**, the conditional implication from a
sign theorem to generic degree one, is untouched.

## Source-wide restriction attempt: branch-resolved valuation excess

Keep (0<\beta<M), (\rho=M-\beta), and write
\[
 e=A_E-(M+\rho),\qquad \delta=q-M=\beta-e.
\]
The remaining positive-gap branches are exactly
\[
 e=1,2,\ldots,\beta-1
 \quad\Longleftrightarrow\quad
 \delta=\beta-1,\beta-2,\ldots,1.
\]
For each such branch, the discrepancy excess is the excess over the two
coordinate-axis valuations at the closed centre. In a point-blowup description
it records the non-corner contributions in the valuation path; the surface
inequality gives only (e\ge0), and the reviewed polynomiality argument
excludes its zero case. Neither fact bounds or rules out any of the listed
positive integers.

The place where source polynomiality would have to act can be stated without
suppressing branches. In the (c=0) chart every monomial of the source
polynomial is
\[
 x^iy^j=u^{-(i+j)}\xi^j,
\]
and the valuation of a sum can rise above the minimum of the monomial values
only through cancellation in the associated graded ring. At (e=0), the
reviewed monomial-valuation argument forbids such cancellation. For (e>0),
the available source-volume identity fixes only (A_E=2M-\delta); it gives
no associated-graded relation between those cancellations and the second
polynomial (Q) needed to enforce (dP\wedge dQ\in\mathbb C^*\). The
finite-target coefficient signs and rational full-J controls do not supply
that relation, so they cannot be used to discard any (e\)-branch.

**Disposition of this next test: precise source-input block.** No new
source-wide restriction on (1\le e\le\beta-1) follows from the reviewed
valuation inequality, volume identity, or polynomiality-at-the-monomial-case
argument while retaining every branch. This is not an impossibility result:
it neither realizes a branch nor proves that one is excluded. The missing
input is a theorem linking the positive-excess associated-graded cancellation
of (P\) to the constant Jacobian with a whole-source polynomial pair. The
strict endpoint result above is unchanged; no sign or graph status is inferred.
