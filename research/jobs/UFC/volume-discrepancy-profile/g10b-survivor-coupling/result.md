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

## Residual source question and falsifier

The remaining source question is on the **equal-pole** branch
$\alpha=\beta=M$, with closed center $c\ne0$. A putative source must
simultaneously realize an actual polynomial Keller pair on the original
$\mathbb A^2_{x,y}$ and a valuation $E$ satisfying
\[
v_E(x)=v_E(y)=-M,\quad v_E(v-c)=\rho>0,\quad
v_E(Q)=-q=-(M+\delta),\quad v_E((P_x,P_y))=\delta,
\]
where $v=y/x$, $P|_E$ is finite and nonconstant, and
$1\le\delta,\rho$, $\delta+\rho\le M$. It must also retain the
reviewed G10b hypotheses: $E$ is a one-component, noncritical
$(P)$-dicritical carrying the $Q$-pole, its center is over a proper common
zero of the two derivative curves (with their finite Bézout intersection
budget), and a distinct strongly non-equisingular common dicritical exists
with both restriction degrees at least two. The latter condition is a
separate Le–Weber survivor requirement; the local chart does not realize it.

The unequal-pole exclusion does not transfer here. In that branch the endpoint
$\delta=\beta$ forces $A_E=M+\rho$ and a monomial valuation, which makes
every nonconstant source polynomial have negative value. In the equal-pole
strict triangle, $A_E=2M-\delta>M+\rho$; the extra discrepancy allows
successive cancellations in $P(x,z+cx)$, where $z=y-cx$. Thus the same
monomial argument has no force. At the boundary $\delta+\rho=M$, the chart's
leading coefficient is nonzero; inside the strict triangle it must vanish.
Neither case conflicts with $dP\wedge dQ=dx\wedge dy$, whose exact order is
already accounted for by $q=3M-A_E$ and nonconstant $P|_E$.

The derivative-curve intersection budget only bounds the total proper
intersection multiplicity by $\deg(P_x)\deg(P_y)$; no source identity found
here bounds that product against $\delta$ or rules out the required
infinitely-near basepoint. The Le–Weber conditions constrain the distinct
strong divisor, but permit the non-strong one-component divisor $E$. Formal
germs and rational full-J controls remain controls, not original-source
realizations. Therefore no source-valid exclusion or construction is obtained.

The smallest strict-triangle falsifier to try is an actual source with
$(M,\rho,\delta)=(3,1,1)$, hence $(q,A_E)=(4,5)$ and positive discrepancy
excess $A_E-M-\rho=1$, satisfying all the simultaneous conditions above.
A proof excluding that first profile alone would not exclude larger strict
profiles; the general missing input is a source theorem controlling the
successive polynomial cancellations (or the infinitely-near gradient
intersection) for all equal-pole residual profiles, while retaining the
distinct strong common dicritical. This is **T1 only**: it addresses at most
the actual-source sign/exclusion question. **T2**, the conditional step from
a sign result to $\mu=1$ / `UFC_CONSUMPTION`, remains separate and untouched.

Inputs: reviewed
`research/coord-20260924/strategy-execution/G10b-boundary-gradient-adapter/result.md`
and `review-luna/review.md`; exact identity and contact bound from
`research/jobs/UFC/global-differentials/volume-poles/continuation-20260925/result.md`.
Consumer: `UFC_SIGN`. No shared state or promotion is claimed.


## Residual follow-up: linear gradient coordinates do not close the source gap

On the equal-pole branch put \(U=x\), \(W=y-cx\), and \(F(U,W)=P(U,cU+W)\). This is an invertible affine linear change of source coordinates, and

\[
(F_U,F_W)=(P_x+cP_y,P_y)=(P_x,P_y).
\]

Moreover \(v_E(U)=-M\) and \(v_E(W)=-(M-\rho)\). Thus the positive common gradient order \(\delta\) is exactly a common infinitely-near zero of both ordinary partial derivatives of the polynomial \(F\), expressed in coordinates adapted to the closed center. The transformation gives no extra equation: the Keller determinant remains a nonzero constant under this linear change, while the center discrepancy excess is still \(e=M-\delta-\rho\). In particular, for the first strict profile \((3,1,1)\), this bookkeeping records a common derivative order one with weights \((3,2)\) and excess one, but does not force either derivative order to increase or contradict the determinant.

This closes only the linear-coordinate version of the gradient-ideal route: using the two partial derivatives after aligning the center is algebraically the same ideal already present in G10b. Bézout still bounds its total projective intersection in terms of the unbounded source degrees and supplies no profile-only contradiction. I found no source-valid exclusion or realization. The next falsifier remains an actual Keller pair and its full G10b survivor data at \((M,\rho,\delta)=(3,1,1)\); the general missing input is a bound on the common infinitely-near derivative order that incorporates polynomial degree or the distinct strong dicritical. This is T1 only; T2 remains separate.

## Actual-source test: affine-fibre exclusion does not reach the survivor

The source-wide affine etale certificate gives a limited exclusion: if both
(P_x=P_y=0) at an affine point, then
\(P_xQ_y-P_yQ_x=0\), contradicting the nonzero Keller constant. Thus the
G10b common derivative basepoint cannot be an affine point; it must be an
infinity point of the projective closures, with its later infinitely-near
centers on the boundary. This is consistent with the frozen profile and does
not constrain its boundary valuation (E).

The other available source-wide certificate says (Q) is unramified on each
affine component of every finite fibre (P=p), and every affine point of
(P=p,Q=q) has intersection multiplicity one. It cannot be applied to the
G10b survivor: (E) is a boundary divisor on which (Q) has a pole, while
the strongly non-equisingular common dicritical (D\ne E) is a separate
boundary divisor. The frozen hypotheses identify no affine branch carrying
either divisor's marked data. In particular, using the certificate on (D),
merging (D) with (E), or transferring either branch label to an affine
component would add an unsupported source hypothesis.

Consequently this actual-source test excludes the affine-basepoint reading
and direct affine-fibre transfers, but leaves the stipulated projective
boundary basepoint, the common infinitely-near gradient order, and the
separate strong dicritical compatible. It produces no realization or
exclusion of the residual equal-pole triples. Exact missing bridge: a
source-carried boundary-to-affine branch transfer (or an independent
polynomial-extension theorem controlling the cancellation depth at (E))
that retains (D\ne E\) and its strong restriction degrees. This remains T1
only; T2 is untouched. Related source certificates are recorded in
`research/jobs/UFC/nonlinear-branch-coupling/nonlinear-certificate/result.md`
and `research/jobs/UFC/label-transport/g10b-profile-labels/result.md`.
