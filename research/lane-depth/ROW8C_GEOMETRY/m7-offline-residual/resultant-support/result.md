# Resultant of the two m=7 cubic restrictions

**Result: exact elimination identity; no bound on the full off-line residual.**
Scope is the actual m=7 carrier and the frozen source packet at base `5f73e733e6a53ca500c68907b0d9c8fdad24037c`.

## Elimination on the target plane
Put (U=Y-\theta X-\zeta) and
\[
a_i(X)=\lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2.
\]
Then (g_i=U^2-a_i(X)). For monic quadratics (U^2-a_0,U^2-a_1), their resultant in (U) is ((a_0-a_1)^2): evaluate the second polynomial at the two roots of the first, whose product is ((a_0-a_1)^2). The reviewed m=7 identity is
\[
g_1-g_0=a_0-a_1=c(X-x_*),\qquad c=\lambda^2(\beta_1-\beta_0)A\ne0.
\]
Consequently
\[
\boxed{\operatorname{Res}_Y(g_0,g_1)=c^2(X-x_*)^2.}
\]
The square records the two common (Y)-roots counted by the resultant when (X=x_*), including root multiplicity; it is not a claim that either individual restriction has a double zero at each point.

## Pullback divisor statement on each actual (B)
Restrict to the normalization ~B with (P_B=p\circ q_B), (Q_B=q\circ q_B), Δ_B=P_B-x_*, and (h_i=g_i(P_B,Q_B)). Functorial substitution gives
\[
\operatorname{Res}_Y(g_0,g_1)(P_B)=c^2\Delta_B^2.
\]
At every closed point (b\in\widetilde B) with Δ_B(b)\ne0, this resultant is a unit in the DVR \(\mathcal O_{\widetilde B,b}\). Thus (h_0,h_1) have no common zero there, and
\[
\min(\operatorname{ord}_b h_0,\operatorname{ord}_b h_1)=0.
\]
Equivalently, the off-line supports of (D_{0,B}=\operatorname{div}_0(h_0)) and (D_{1,B}=\operatorname{div}_0(h_1)) are disjoint. This is valid on each actual source prime because the target identities restrict to it. It is exactly the same common-zero content as the reviewed ideal identity \((h_0,h_1)=(R(Q_B),\Delta_B)\); it adds no source adapter.

At points on Δ_B=0, the resultant vanishes to order (2\operatorname{ord}_b\Delta_B), while the scheme multiplicity of the common zero divisor remains the reviewed value
\[
\min(\operatorname{ord}_b h_0,\operatorname{ord}_b h_1)
=\min(\operatorname{ord}_b R(Q_B),\operatorname{ord}_b\Delta_B).
\]
The resultant order alone does not determine either individual order or the common divisor order there.

## What it does and does not restrict
For a zero of one restriction away from the line, the only forced conclusion is that the other restriction is nonzero at that point. This does **not** exclude such zeros, bound their total multiplicity, or assign them to (M_i) rather than retained-source, other missing, or exceptional terms. In particular it supplies no improvement to
\(\delta_Bd_i=3I_{iB}+T_{iB}\), no cancellation of \(\delta_B\), and no control of any sign of (a_B\). Both individual divisors may have off-line zeros with disjoint support while satisfying this resultant identity.

So the discriminating test has a precise split answer: the resultant is a valid restriction on the actual (B) (no *common* off-line zero), but it is only target-equation information and gives no source-valid restriction on the existence or multiplicity of an individual off-line zero. The full (T_{iB}) remains open. Any stronger estimate must use additional data of the original Keller source and actual normalizer, retaining all divisor terms and signed (a_B).

## Provenance / non-claims
Exact input hashes and source equations are recorded in `../source-packet.md`. The complete source packet and reviewed identity come from `research/coord-20260924/queue/contact/m7-full-source-incidence/result.md`; no line-scheme or smooth-fibre-only argument was repeated. No actual-source counterexample, residual bound, carrier exclusion, m=9 conclusion, or JC2 conclusion is obtained.
