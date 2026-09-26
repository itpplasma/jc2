# G10b survivor coupling: arithmetic compatibility ledger

**Disposition: strict narrowing of the survivor profile; no realization or
UFC_SIGN exclusion.** On the reviewed same-source G10b survivor $E$, the
permitted integer triples are exactly
\[
\boxed{M\ge2,\qquad 1\le \rho\le M-1,\qquad
1\le\delta\le M-\rho.}
\]
Here $M=\max(\alpha,\beta)$, \(\rho\) is the contact order at the closed
center on the original line at infinity, and
\(\delta=q-M=v_E((P_x,P_y))>0\). “Exactly” describes compatibility with the
listed necessary inequalities and the prior survivor conditions; it does not
assert that every such triple is realized by a Keller source or valuation.

## Derivation

The reviewed G10b survivor has $q>M$, so \(\delta=q-M\) is a positive
integer. Its reviewed original-plane polar floor gives
\[
0<\delta\le\min(\alpha,\beta),
\]
which in particular forces both source coordinates to have poles. Relabel
coordinates so \(\alpha=M\). The source-volume continuation applies at this
same valuation because $P|_E$ is finite and nonconstant and $Q$ has pole
order $q$. It proves
\[
q=3M-A_E,\qquad A_E\ge M+\rho.
\]
Substituting $q=M+\delta$ yields $A_E=2M-\delta$, hence
\[
\delta+\rho\le M. \tag{*}
\]
Since both \(\rho\) and \(\delta\) are positive integers, (*) implies
$M\ge2$, \(1\le\rho\le M-1\), and \(1\le\delta\le M-\rho\).
Conversely, these inequalities are precisely (*) together with positive
integral orders; they also imply the prior G10b bound \(\delta\le M\).

The two center branches agree with this ledger:

- If \(\beta<M\), then the $x$-chart coordinate $v=y/x$ has positive
  valuation, the center has $c=0$, and the continuation gives
  \(\rho=M-\beta\). Thus \(\delta\le\beta\) is exactly
  \(\delta+\rho\le M\). As \(\beta>0\), this is the branch
  $1\le\rho\le M-1$.
- If $\beta=M$, then c is nonzero and $\rho=v_E(v-c)\ge1$, with no
  equality \(\rho=M-\beta\) asserted. The discrepancy inequality adds
  \(\delta+\rho\le M\) to the prior \(\delta\le M\). It again gives
  precisely $1\le\rho\le M-1$ and $1\le\delta\le M-\rho$.

The endpoint audit sharpens the unequal-pole branch. If $\beta<M$, then
$\rho=M-\beta$, and equality $\delta=\beta$ would force
$A_E=M+\rho$. The equality valuation is monomial in $(u,v)$; every
nonconstant polynomial in $x,y$ then has negative valuation, contrary to
finite nonconstant $P|_E$. Hence the source-valid unequal branch satisfies
$\delta\le\beta-1$, equivalently $\delta+\rho\le M-1$. The boundary
$\delta+\rho=M$ can therefore occur only on the equal-pole branch $\beta=M$.

On that equal-pole branch, the chart coefficient at order $M+\rho-1$ is
nonzero exactly when $q=2M-\rho$, equivalently $\delta+\rho=M$.
Every strict-triangle value $\delta+\rho<M$ forces that coefficient to
vanish. A formal differential-germ model realizes the cancellation and the
exact Keller two-form identity, but it does not provide polynomials on the
original affine plane; source polynomiality remains unresolved.

In either branch, $A_E=2M-\delta$, so the compatible values also satisfy
$M+\rho\le A_E\le2M-1$, and $q=M+\delta\le2M-\rho$. The common
proper derivative basepoint and the other G10b Le–Weber survivor conditions
remain in force; this arithmetic coupling neither removes that basepoint nor
controls its intersection multiplicity.

## Scope and next obstruction

The result narrows the numerical profile to \(\rho+\delta\le M\), including
removal of $M=1$ and all triples with \(\rho+\delta>M\). The table is a
compatibility set, not a construction: no source-valid valuation realizing a
listed triple is exhibited, and no residual equal-pole triple is excluded by
these local calculations. The first remaining obstruction is to rule out the common
infinitely-near derivative basepoint on the G10b one-component, noncritical
polar dicritical for this residual range, or else construct an actual Keller
source there.

Synthesis note: the strict unequal-pole endpoint and equal-pole coefficient
criterion above are additional source-valid necessary conditions beyond the
initial arithmetic ledger. Accordingly, “no remaining triple is excluded” in
the preceding summary should be read as “no residual equal-pole triple is
excluded”; the unequal endpoint $\delta=\beta$ is excluded.

Inputs: reviewed
`research/coord-20260924/strategy-execution/G10b-boundary-gradient-adapter/result.md`
and `review-luna/review.md`; exact identity and contact bound from
`research/jobs/UFC/global-differentials/volume-poles/continuation-20260925/result.md`.
Consumer: `UFC_SIGN`. No shared state or promotion is claimed.
