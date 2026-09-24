# Global chart intersection after finite-jet control

25 September 2026. **NARROWED / OPEN.** The actual chart pair supplies one exact global differential relation, but the pinned chart data do not determine the intersection of their coordinate subrings inside the source function field. Consequently they do not yet yield an incompatible coefficient or divisor condition for the same global polynomials (P,Q). The surviving correction class is the set of polynomial pairs in the common source ring satisfying all seven retained-branch restrictions and the exact global Jacobian equation; no member or emptiness result is established.

## Exact common source and chart pair

Keep the literal (m=9) source carrier from the reviewed root-support packet:
\[
 X=\operatorname{Spec}R=\mathbb A^2_{x,y},\qquad R=\mathbb C[x,y],\qquad K=\operatorname{Frac}(R)=\mathbb C(x,y),
\]
with one fixed pair (P,Q\in R), (J_{x,y}(P,Q)=1), and finite normalizer (X\hookrightarrow Y\xrightarrow{\pi}\mathbb A^2_{X,Y}). The exact chart pair is (U_0,U_1\subset Y), the reviewed split charts for the actual first-exceptional primes (M_0,M_1\subset Y\setminus X). For each (i=0,1),
\[
U_i=\operatorname{Spec}\mathbb C[t_i,w_i,D_i^{-1}],\quad M_i=(t_i=0),\quad U_i\setminus X=M_i,
\]
and in that chart
\[
\pi^*(dx\wedge dy)=-t_i^2D_i^{-1}\,dt_i\wedge dw_i,
\qquad \operatorname{ord}_{M_i}(g_i\circ\pi)=3,
\]
where (g_0=H), (g_1=H+1/16), and the target normalization is
\(\nu_3(z)=(X,Y)=(z^2,z^3+z)\). Both chart function fields embed in the same (K(Y)=K=\mathbb C(x,y)), since (Y\) is birational to (X\) and (X\) is dense in (Y). Their chart coordinate rings are subrings of this field. The same source polynomials therefore have chart images (P,Q\in\mathbb C[t_i,w_i,D_i^{-1}]\) on both charts; they are not independently chosen chart functions.

## Exact global relation and its limitation

The whole-source Keller equation is the identity of rational two-forms
\[
 dP\wedge dQ=dx\wedge dy\quad\text{in }\Omega^2_{K/\mathbb C}.
\]
Its pullback to each (U_i) gives the same chart coefficient identity
\[
 \det\frac{\partial(P,Q)}{\partial(t_i,w_i)}=-t_i^2D_i^{-1}.
\]
This is genuinely stronger than every finite congruence modulo powers of the model-curve ideal in the earlier control: it holds identically on both actual charts and on their common function field. It is, however, just the exact Keller equation transported through the chart, not a new contradiction. The displayed chart data provide neither the rational expressions for (x,y) in ((t_i,w_i)), nor a presentation of the overlap/intersection
\[
 \mathbb C[t_0,w_0,D_0^{-1}]\cap\mathbb C[t_1,w_1,D_1^{-1}]\subset K,
\]
nor the actual prime equations of the retained curves. Thus membership in (R=\mathbb C[x,y]\) cannot be converted from these inputs into a cross-chart coefficient relation. In particular, no pole cancellation, leading coefficient, or divisor degree comparison between the charts follows merely from their separate displayed volume-form orders.

## Preserved retained-branch ledger

The actual restrictions remain simultaneous on this one (P,Q\). For
\[
\varphi_0=H\circ\nu_3=\tfrac7{16}z^2(8z^2+1),\qquad
\varphi_1=\varphi_0+\tfrac1{16},
\]
there are seven distinct values in (Z_0\sqcup Z_1): two simple and one double root in (Z_0), and four simple roots in (Z_1). At every such value \(\alpha\), the actual chart (U_i\) forces one local branch on the retained prime (B_{i,\alpha}\mid\Gamma_3\), with
\[
\epsilon_{B_{i,\alpha}}=1,\quad e_{b_{i,\alpha}}(q_{B_{i,\alpha}})=3,\quad
I(B_{i,\alpha},M_i)=m_i(\alpha),\quad \delta_{B_{i,\alpha}}\ge3.
\]
The three (Z_0) branches and four (Z_1) branches may group into the same or different actual primes. For every prime (B\) over \(\Gamma_3\), retain every point in every root fiber, \(\sum_{b\mapsto\alpha}e_b=\delta_B\), every retained/missing/exceptional divisor term, and the complete DVR identity
\[
\mu=\sum_{B\mid\Gamma_3}\epsilon_B\delta_B.
\]
The forced branches do not determine the remaining fiber points or the other terms. Missing-prime separation and its coefficient lower bound remain scoped to missing primes; they are not transferred to these retained branches.

## Checkpoint theorem and falsifier

**Theorem (chart-intersection data are insufficient for a new global coefficient obstruction).** From the chart identities just listed and the reviewed seven-root local adapters, one can assert a common function field, simultaneous polynomial membership (P,Q\in\mathbb C[x,y]\), the two exact chart differential identities, and the seven local retained-branch conditions. These statements do not specify the embedded subring intersection or chart transition data needed to infer an additional coefficient/divisor relation on (P,Q\). The finite-jet model does not falsify this conclusion because it has no actual (U_i), no full normalizer, and no exact global (J=1\).

The falsifier for the open residual would be an actual cross-chart calculation in this same (K=\mathbb C(x,y)\): explicit chart transition/coordinate expressions and common-ring membership, followed by a derived coefficient or divisor identity that contradicts the seven forced branches while retaining every other prime and exceptional term. No such identity is obtained here.

**Surviving correction class.** Relative to the earlier two-curve jet control, the unresolved global correction is not an arbitrary element of a formal completion. It is a pair \((P,Q)\in R^2\) whose pullbacks lie in both actual chart rings, satisfy (dP\wedge dQ=dx\wedge dy\) in (K), and realize all seven local branch conditions plus the full retained/missing/exceptional divisor ledger. Existing input neither constructs this class nor proves it empty. This is an exact-global-source formulation of the remaining gap, not a JC2 result.

## Source boundary

The result uses the live proofs `ROW8C_M9_FINITE_ORDER_POLYNOMIAL_LIFT_CONTROL`, `ROW8C_M9_RETAINED_ROOT_PRIME_ADAPTER`, `ROW8C_M9_RETAINED_BRANCH_SUPPORT`, and the current all-seven-root source-local packet. It does not modify the graph, queue, plan, or any shared authority file. No computational claim is made.
