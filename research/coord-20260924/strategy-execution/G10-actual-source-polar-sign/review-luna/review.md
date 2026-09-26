# Independent review of G10: actual-source gradient obstruction

**Verdict: PASS WITH SCOPE.** The source-global differential identity and its reduction of the G09 inequalities to nonpositive orders of the relevant gradient ideals are valid on the stated target-polar divisors. The reviewed (t=xy) floor sharpens the possible failure locus to valuations where both source coordinates have poles; it does not prove the G09 inequalities. No JC2 conclusion follows.

## Frozen inputs

The frozen base is `7b3e037070d46d1ef2f7575299fb413451e6dde9` (the commit object resolves exactly). The current shared checkout is at a later commit and contains unrelated untracked research files, which I left untouched. The candidate result hash is `896cf132276a0ed7337c9440adac7d990bb9179a3ffe249423c6858c6b954319`; the patch hash is `b573ccd1161b004d8143dc44872c3370105d2af395d989d9572b03bd0af32576`. All six dependency-file hashes in `freeze.json` match. Reconstructing the patch against an archive of the frozen base succeeds and gives the candidate result hash above. The candidate is a new file on that base.

## Differential identity

For (E\in H_P), the nonconstant residue of (P) makes (v_E) trivial on (mathbb C(P)^\times); its residue field is finite algebraic over (mathbb C(P)), hence separable in characteristic zero. In the completed DVR, choose a coefficient field and uniformizer (s). The derivation

\[
D_P=P_y\partial_x-P_x\partial_y
\]
is a nonzero (mathbb C(P))-derivation, with (D_P(Q)=-1). It extends as (c(s)d/ds), acting trivially on the finite separable residue extension. Writing (Q=s^{-q}h(s)), (h) a unit, gives (operatorname{ord}(dQ/ds)=-q-1); therefore (operatorname{ord}(c)=q+1).

If (x) has pole order (alpha>0), its leading Laurent term differentiates nontrivially in characteristic zero, so
\[
 v_E(P_y)=v_E(D_Px)=q+1+(-\alpha-1)=q-\alpha.
\]
Likewise a pole of (y) of order (eta>0) gives (v_E(P_x)=q-\beta). For a regular coordinate, its residue lies in the algebraic residue extension of (mathbb C(P)), so the extended derivation kills its constant coefficient; its (s)-derivative has order at least zero and the corresponding partial derivative has order at least (q+1). Since (Q\) is a polynomial with a pole, at least one of (x,y) has a pole. The minimum among the two gradient orders is thus attained at a coordinate with maximal pole order (M_E), giving
\[
 v_E((P_x,P_y))=q-M_E.
\]
The symmetric derivation (D_Q=Q_y\partial_x-Q_x\partial_y), with (D_Q(P)=1), gives (v_E((Q_x,Q_y))=p-M_E) on (H_Q). Signs and generator order are consistent. Thus G09's fixed inequality on each divisor is exactly that the corresponding gradient ideal have order at most zero there.

The affine unit-ideal conclusion is also valid: (J=1) forbids a common affine zero of the partials, so Nullstellensatz makes each gradient ideal the unit ideal in (mathbb C[x,y]). This rules out positive order at any valuation centered in the affine source, since polynomial Bezout coefficients are regular at such a center. It does not rule out positive order for a divisor centered at infinity: those coefficients may have poles there. This is a reduction/location statement, not an exclusion of the boundary valuations.

## Scope of the (t=xy) floor

The frozen row-8c proof and its independent review establish, for an actual polynomial Keller pair on the whole original plane and every (H_P) divisor on a common resolved original-source model,
\[
q\le -v_E(xy)=\alpha+\beta,
\]
with the symmetric bound (p\le\alpha+\beta) on (H_Q). This is precisely the cited reviewed (t=xy) polar floor; it uses its monomial differential identity. It supplies a sum of coordinate pole orders, not the maximum bound sought by G09, and it is not a theorem for arbitrary linear (t).

If G09 fails on (H_P), then (q>M_E), while (M_E>0) because (Q) is polynomial and polar. The floor forces the other coordinate pole order to be positive as well: otherwise (alpha+\beta\le M_E). Then
\[
0<q-M_E\le \alpha+\beta-M_E=\min(\alpha,\beta).
\]
The (H_Q) conclusion is identical with (p). Therefore a failure is confined to a two-coordinate pole valuation whose relevant gradient ideal has positive order, bounded by the smaller coordinate pole. Divisors with only one coordinate pole are excluded as failure loci. The floor does not imply (M_E\ge q) (or (p)); for example the arithmetic possibility ((\alpha,\beta,q)=(2,2,3)) satisfies the sum floor but violates the maximum bound. The rational full-J control in the frozen G09 packet realizes this local profile, but is not polynomial on the affine source and hence is not an actual Keller counterexample.

## Scope and disposition

No unsupported bridge found in G10's identities or in its use of the reviewed polar floor. What is established is an exact reformulation: excluding positive gradient-ideal order on all relevant target-polar divisors would prove G09's inequalities; affine smoothness alone does not supply that boundary exclusion. The unresolved actual-Keller boundary case remains open. The packet proves neither the inequalities nor a polynomial counterexample, and makes no inverse-identity or JC2 claim.
