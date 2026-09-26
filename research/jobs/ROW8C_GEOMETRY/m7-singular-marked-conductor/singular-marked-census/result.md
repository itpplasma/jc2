# m=7 marked-point conductor census: source-data block

**Disposition: precise block with an exact set-theoretic narrowing.** The frozen inputs determine the marked subscheme on every already actual m=7 prime and its normalized branch multiplicities. They do not supply one concrete original source with which to enumerate those points, determine the singular local rings of the prime curves, evaluate their conductors, or classify every prime by retained/missing source center. The m=9 selected-root smoothness adapter cannot fill these gaps.

## Exact result on every actual m=7 prime

Fix the registered actual m=7 split-chart source, its finite normalizer, and every actual prime $B\mid\Gamma_3$. Write $\Delta=P-x_*$ and $h_i=g_i(P_B,Q_B)$. The independently reviewed actual-prime identity gives, in the coordinate ring of each normalized $B$,
\[
(h_0,h_1)=(h_i,\Delta_B)=(\Delta_B,R(Q_B)).
\]
Thus the complete marked support on that $B$ is exactly
\[
\operatorname{Supp}\operatorname{div}_0(\Delta_B)\cap
\operatorname{Supp}\operatorname{div}_0(R(Q_B)),
\]
including both roots of the degree-two $R$, with their multiplicities (a double root is allowed). For each branch $b\mapsto(x_*,\omega)$, with $m_\omega=\operatorname{mult}_\omega R$,
\[
\ell_{\widetilde B,b}\bigl(\mathcal O_{\widetilde B,b}/(\Delta_B,R(Q_B))\bigr)
=\min\{\operatorname{ord}_b\Delta_B,
             m_\omega\operatorname{ord}_b(Q_B-\omega)\}.
\]
This identifies the exact normalized marked scheme and keeps every $B$; it does not list its points or determine their branch orders from a source polynomial.

For a possibly singular curve local ring $A=\mathcal O_{B,y}$, its normalization quotient $C=\bar A/A$, conductor $\mathfrak c$, and marked ideal $J=(\Delta_B,R(Q_B))A$, the singular local length differs from the normalized sum by
\[
\ell(A/J)-\sum_{b\mapsto y}\min(s_b,m_\omega e_b)
=\ell((J\bar A\cap A)/J)-\ell(C/JC).
\]
The reviewed duality and cusp computation do not evaluate either term for any actual marked point. In particular, smoothness of $\widetilde B$ (a normalization) is not smoothness of $B$ at $y$, and does not imply $C=0$.

The requested non-unit-conductor points are exactly the marked points lying in the nonnormal locus of $B$: for this curve local ring, $\mathfrak c_y=A$ iff $A=\bar A_y$ (equivalently, $B$ is regular at $y$), while $\mathfrak c_y\subsetneq A$ iff $C_y\ne0$. Thus the identities above locate the candidate points on every branch, but do not determine which candidates are singular. The required missing implication is a source-derived determination of the image ring $A\subset\bar A_y$ at each such point; normalized branch orders alone cannot supply it.

## Why the requested census does not follow

**Audit outcome.** The marked-support narrowing above is valid on each already
actual normalized m=7 prime: the line-ideal identity is scheme-theoretic, so
it retains both roots of $R$, any root multiplicity, and the minimum of the
two branch orders. It yields no further prime-by-prime classification. In
particular, it does not say which roots occur on which $B$, which $B$ is
retained or missing, or whether the image local ring at a marked point is
normal. These are separate source-adapter data, not consequences of the
normalized support identity.

The center test requires the ordered pair $(v_B(x),v_B(y))$: both entries
nonnegative means retained, while either negative means missing. Its sum
$a_B=v_B(xy)$ cannot replace that pair, and no prime or sign sector is
discarded by this block. The m=9 `ROW8C_M9_MARKED_CONDUCTOR_ZERO` result
concerns smooth marked branches of the m=9 target curve and its target-curve
conductor. Its scope does not assert smoothness of m=7 source primes. The
separate m=9 cusp branch calculation is also conditional m=9 source data and
supplies no m=7 local ring or conductor.

The m=7 source packet fixes the carrier as an actual-source scope and records equations/identities valid for every admitted $B$, but it contains no selected concrete Keller pair, no source-coordinate formulas for all generic $B\mid\Gamma_3$, and no branch-by-branch solution of $\Delta_B=R(Q_B)=0$. The reviewed line-ideal and incidence results explicitly leave the branch labels, local orders, singular normalization defects, and complete incidence vector unevaluated.

The two-coordinate center criterion says for any actual generic prime that it is retained exactly when $v_B(x),v_B(y)\ge0$, missing exactly when at least one is negative. It classifies a prime only after those two valuations are known. A signed value $a_B=v_B(xy)=v_B(x)+v_B(y)$ does not recover the pair and may have either sign; therefore this criterion does not provide the requested all-prime census from the current m=7 ledgers. The m=9 retained-root adapter proves smoothness/transversality only at its two selected m=9 points. It supplies no local-ring data on m=7 primes or their other marked points.

Accordingly no conductor value, sign of the two-output correction, or complete $T_{iB}$ allocation is assigned here. The complete divisor ledgers remain component-resolved and retain every actual prime, both signs of $a_B$, retained/missing components, exceptionals, and infinity terms.

## Verifier, review, and next falsifier

Verifier status: proof_context.py job reports this capsule runnable. The cited inputs are recorded as INDEPENDENT-PASS-WITH-SCOPE; the finite-duality audit passes with scope. No verifier computes an actual marked-point census, and this packet has not received independent review.

Next falsifier: provide one frozen original m=7 Keller pair and its common finite normalizer; for every generic prime $B\mid\Gamma_3$, compute $(v_B(x),v_B(y))$ and retain its signed $a_B$; then solve the common marked ideal on the same source, list every point and every normalized branch, compute $(A,\bar A,C,\mathfrak c)$ and both correction lengths there, and tabulate both cubic orders with all total-transform components. A single omitted prime, branch, sign sector, or nonzero conductor correction falsifies any claimed exhaustive census or smoothness transfer. Until those data are supplied, the result is a block at the source adapter, not a source-level no-go or an m=7 exclusion.

## Proof-graph and global-path status

No proof-graph edge is closed by this local result. `NORMALIZER_DIVISOR_BRIDGE` remains open, including the source-specific-intersection input to `ROW8C_GEOM_CONSUMPTION`. The controller path map keeps an actual-source joint-geometry bridge as a global backup; these results supply neither the same-source marked-ring adapter nor the complete component and infinity data needed by that route.
