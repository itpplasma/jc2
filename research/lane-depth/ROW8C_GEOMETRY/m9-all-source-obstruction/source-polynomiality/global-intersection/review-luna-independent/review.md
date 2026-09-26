# Independent proof audit: M9 cross-chart/source-polynomiality checkpoint

**Verdict: PASS, with scope.** The packet correctly records an exact common-field
Jacobian identity and seven simultaneous retained-branch restrictions, and it
derives no additional cross-chart coefficient or divisor obstruction from
them. The residual class remains open. Read “chart-intersection data are
insufficient” as a report that no such deduction is obtained from the displayed
inputs, not as a formal theorem that no consequence can be derived from all
actual-source hypotheses.

## Freeze and source provenance

The frozen base commit `286aa91d74e69f8725c4f5f8ad7f40e85d690210` exists. The
candidate, patch, and source-pin manifest match their freeze digests:

- `result.md`: `c8d8a9ecda041dd8e00e57be2fe7032b0b32b5d0c4b22c4557db944893b44a9a`
- `candidate.patch`: `f836e4d44f0fa05ea7e2d34e15a3d77cee9e1572cd6ab8d58b9167f7ead3d5c1`
- `source-pins.json`: `462067998512f8fea667e66fa6cb2c0a915da0197540374084a987f302f0cb34`

All six source pins match the live files. Five also match their blobs at the
frozen base. The root-support file differs at that base because the freeze
explicitly hashes live-worktree inputs; its pinned digest matches the revised
file committed at `c4ad863a` (`b9c1c66aa9597be1427f20a6be0a9df7d402cb808ccd042c80544e63a7bb5458`).
That exact root-support revision now has the independent review
`root-support/review-luna-independent/review.md`, integrated in `c4ad863a` and
registered in the current proof graph. I read that review; it supports the
seven local incidences in their stated actual-normalizer scope while leaving
the global grouping and complete fibers open. This resolves the freeze’s
then-pending-review caveat without changing the pinned source bytes.

## Mathematical reconstruction

For each actual chart (U_i), the source two-form is
\[
 dx\wedge dy=-t_i^2D_i^{-1}\,dt_i\wedge dw_i.
\]
The source Keller identity (dP\wedge dQ=dx\wedge dy), pulled back to that
chart, gives
\[
 \det\!\frac{\partial(P,Q)}{\partial(t_i,w_i)}=-t_i^2D_i^{-1}.
\]
Thus the two coefficient identities are exact restrictions of one global
identity in the common source function field. Since both charts are opens of
the same birational normalizer, their function fields identify with the same
source field; (P,Q\in\mathbb C[x,y]) are the same global functions on both.
This verifies common-field consistency. No transition formula between the
chart coordinates, embedding of their coordinate-ring intersection, or
cross-chart valuation calculation is supplied. The two order-two volume-form
statements alone therefore yield no comparison of leading coefficients,
poles, or divisor degrees between the charts. The packet does not claim that
they do.

For the branch ledger,
\[
 \varphi_0=\tfrac7{16}z^2(8z^2+1),\qquad
 \varphi_1=\varphi_0+\tfrac1{16}.
\]
The first has a double zero at (0) and two simple zeros; the second has four
simple zeros, disjoint from the first set. At each root the cited root-support
lemma has (g_i\circ\pi=t_i^3h) with (h) a unit, and the restriction of
(f_3\circ\pi) to (M_i) has order (m_i(\alpha)\in\{1,2\}). For a local
branch, (I=\operatorname{ord}_b(t_i)>0) and residue index (e) satisfy
\(m_i(\alpha)e=3I\), while the sum of these (I)'s at the point is
(m_i(\alpha)). If (m=1), this forces the unique branch ((I,e)=(1,3)).
If (m=2), each (I) is even and their sum is two, so it forces one branch
((I,e)=(2,3)). Every such branch is retained: inside (U_i), the only
missing divisor is (M_i), and it is not a component of (f_3\circ\pi=0).
This yields all seven stated local incidences and δ_B\ge3. It does not
identify which marks share a global prime or determine the remaining points
in any fiber.

The full identity \(\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B\) remains
bookkeeping over every prime. In particular, the missing-prime coefficient
lower bound is not applicable to the forced retained branches, where
\(\epsilon_B=1\). No contradiction follows from the seven marks or from the
separate chart Jacobian identities.

## Proof-audit disposition

VERDICT: PASS
REVIEWED SCOPE: The stated chart pair, common source field and exact pulled-back
Jacobian identity; the seven forced retained branches; and the claim that this
packet obtains no additional cross-chart obstruction and leaves the global
correction class open.
FIRST BAD BRIDGE: none in that scoped claim. The first unavailable bridge to a
stronger exclusion is from simultaneous global membership and the two local
chart identities to an actual cross-chart coefficient/divisor relation. The
packet does not take that bridge. Its heading “Theorem” should not be read as
proving formal non-implication from the full actual-source hypotheses.
EVIDENCE: Hashes and input provenance above; chart equations checked against the
pinned source; local branch count and retained status reconstructed from the
reviewed root-support argument. No computation or new source theorem is used.
REPLACEMENT ARGUMENT: none needed for the scoped checkpoint.
CONDITIONAL SUFFIX THAT SURVIVES: If a future same-source chart-transition or
common-ring calculation supplies a coefficient/divisor identity, it must be
combined with all seven local restrictions and the complete retained, missing,
and exceptional ledger before it can support an exclusion.
UNNECESSARY DEPENDENCIES: The finite-jet lifting control is useful context for
why the global step remains open, but it is not needed to verify either chart
Jacobian identity or the seven-root incidence calculation.
NON-CLAIMS: No m=9 exclusion; no bound on \(\mu\); no determination of prime
grouping, complete residue maps, or unmarked fibers; no construction or
emptiness proof for the surviving polynomial-pair class; no JC2 conclusion.
REOPENING CONDITION: Exhibit the actual transition/coordinate expressions (or
equivalent common-ring data) in \(K=\mathbb C(x,y)\), derive a source-global
coefficient or divisor constraint, and check it against every retained,
missing, and exceptional term, with an independent review of the new bridge.
