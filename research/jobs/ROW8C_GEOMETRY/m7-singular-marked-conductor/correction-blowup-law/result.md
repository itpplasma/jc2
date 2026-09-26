# Blowup law for the two-output normalization correction

**Disposition: NARROWED (exact conditional transformation identity).** The
correction has an exact change formula under a source blowup once the actual
strict-transform local ring, weak transform of the two-output ideal, and
exceptional multiplicities are specified. The formula retains both conductor
terms at each stage and the normalized exceptional contribution. The listed
evidence supplies none of these blowup-specific local data at every actual
singular marked prime, so it gives neither invariance nor a sign for the
change.

## Setup and exact formula

Let $A$ be the actual one-dimensional local domain at a singular marked
point, $\bar A$ its semilocal normalization, $C=\bar A/A$, and
$J=(h_0,h_1)A$ the actual two-output ideal. Assume $A/J$ has finite length.
Write
$$
 K_A(J)=(J\bar A\cap A)/J,\qquad
 \kappa_A(J)=\ell K_A(J)-\ell(C/JC)
                =\ell(A/J)-\ell(\bar A/J\bar A).
\tag{1}
$$
The equality is the length identity from the exact normalization sequence;
it does not discard either correction term.

Blow up the source surface at the marked point and take the strict transform
of this curve. Let $A'$ denote the semilocal strict-transform ring over the
center (so lengths below sum over all its local factors), with normalization
the same $\bar A$ and conductor quotient $C'=\bar A/A'$. Suppose the chosen
two-output transform is the **weak transform** $J'$: locally the total
transform satisfies
$$
 J\mathcal O_{X'}=\mathcal O_{X'}(-eE)J',
\tag{2}
$$
where $E$ is the exceptional divisor and $e\ge0$ is the common exceptional
coefficient actually removed from both generators. Restrict (2) to the
normalization of the strict transform. For each branch $b$ over the point,
put $v_b(E)=\operatorname{ord}_b(E|_{\widetilde B'})$. Then
$$
 J\bar A=(E|_{\bar A})^e J'\bar A,
 \qquad
 \ell(\bar A/J\bar A)-\ell(\bar A/J'\bar A)
       =e\sum_b v_b(E).
\tag{3}
$$
Here lengths and sums are taken over the same finite cluster above the center.
Thus the
change law is
$$
\boxed{\displaystyle
 \kappa_{A'}(J')-\kappa_A(J)
   =\ell(A'/J')-\ell(A/J)+e\sum_b v_b(E).}
\tag{4}
$$
Equivalently, with every conductor term visible,
$$
\boxed{\displaystyle
 \kappa_{A'}(J')-\kappa_A(J)=
 [\ell K_{A'}(J')-\ell(C'/J'C')]
 -[\ell K_A(J)-\ell(C/JC)].}
\tag{5}
$$
Equations (4) and (5) agree by (1)–(3). If the chosen transform is not the
weak transform in (2), replace $e\sum_bv_b(E)$ in (4) by the directly
computed normalized length difference
$\ell(\bar A/J\bar A)-\ell(\bar A/J'\bar A)$; no exceptional coefficient
may be inferred from the word “blowup” alone.

## What the law does and does not decide

The exceptional term in (4) is nonnegative under (2), but the singular-ring
length difference $\ell(A'/J')-\ell(A/J)$ is not specified by it. In
particular, (5) shows that the change in contraction excess and the change in
$C/JC$ must both be evaluated; finite duality or a calculation on the
formal cusp does not determine these two changes for an actual marked source
point. For a principal ideal the two normalization corrections cancel at
each stage, as in the reviewed input, but that cancellation supplies no
two-generator blowup law beyond (4).

This is a conditional transformation identity, not a value of
$\kappa(J)=\ell((J\bar A\cap A)/J)-\ell(C/JC)$ for an actual m=7 point.
It does not assert invariance, sign, or a uniform bound over blowups, and it
does not replace the complete component-resolved $T_{iB}$ ledger.

## First falsifier / required next input

For an actual singular marked $B$, compute on the same source blowup the
actual $A\to A'\subset\bar A$, the total transform of both generators
and common exceptional coefficient $e$, every $v_b(E)$, and the four
finite lengths $K_A(J), C/JC, K_{A'}(J'), C'/J'C'$. Check (4) branch by
branch, retaining all strict-transform points. A mismatch falsifies the
claimed weak-transform convention or the length accounting; a verified
example with nonzero $\kappa_{A'}-\kappa_A$ falsifies any proposed
invariance. No actual-source example or such evaluation was present in the
listed inputs.

## Evidence and status

Inputs were read from the dispatched package, including the reviewed exact
normalization sequence and principal-output cancellation, the m=7 local
ideal identity and branch-length formula, and the complete different/incidence
ledger. They establish (1), but do not name a blowup chart or provide the
length data required to specialize (4). No capsule-specific verifier or
independent review has been run; the formulas here are a conditional local
algebra derivation, not a reviewed promotion. The next useful check is the
actual-ring computation in the falsifier paragraph, followed by independent
Luna review if it produces a decisive value or sign.
