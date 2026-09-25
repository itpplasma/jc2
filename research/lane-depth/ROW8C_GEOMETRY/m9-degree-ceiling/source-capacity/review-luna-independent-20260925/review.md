# Independent review: source-capacity continuation (2026-09-25)

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** The source-degree identity, strict nonlinear inequality, and all-prime m=9 contact transfer are valid under the stated same-source hypotheses. No first bad bridge occurs in the displayed argument.

## Generic fiber and Bézout

Set (A=\mathbb C[x,y]), (B=\mathbb C[P,Q]), (K=\operatorname{Frac}B), and (L=\mathbb C(x,y)). Since (J(P,Q)=1), (P,Q) are algebraically independent and (L/K) is finite of degree \(\mu\). The generic fiber algebra (A\otimes_B K) is a finite-dimensional domain over (K), hence a field equal to (L), of dimension \(\mu\). After localizing the target, clearing denominators and generic freeness give a finite locally free algebra of rank \(\mu\), so generic fibers have length \(\mu\).

At each affine fiber point, the invertible Jacobian makes the two differentials independent. The zero-dimensional local fiber is reduced, and each local intersection multiplicity is one. Thus the affine intersection total is \(\mu\). The two degree-homogenized equations have degrees \(d_P,d_Q\), no common component for generic target values, and neither contains the source line at infinity. Bézout, with every infinity point retained, gives
\[
\mu+\iota_\infty(P-a,Q-b)=d_Pd_Q.
\]

For nonlinear \(F\), \(d_P+d_Q>2\), so the top homogeneous part of the constant-Jacobian identity gives \(J(P_{d_P},Q_{d_Q})=0\). In a projective chart this implies \(q^{d_P}=c p^{d_Q}\), and homogeneously \(Q_{d_Q}^{d_P}=cP_{d_P}^{d_Q}\). A positive-degree binary form has a zero on \(\mathbb P^1\); both top forms vanish there. This common source-infinity point contributes positive local intersection, so \(\iota_\infty\ge1\) and \(\mu\le d_Pd_Q-1\). This includes one-linear/one-nonlinear cases; if both degrees are one, the map is affine linear and \(\mu=1\).

## m=9 transfer

The frozen finite-flat and divisor ledgers apply to the same hypothetical actual Keller source and its complete normalizer. For every actual prime \(B\mid\Gamma_3\), retained or missing, they give \(\mu=\sum_B\epsilon_B\delta_B\) and, for either \(i\),
\[
4\delta_B=3I_{i,B}+T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}.
\]
The finite-root sum retains all root multiplicities and \(\sum_{b\mapsto\alpha}e_b=\delta_B\). The contact partition is exhaustive and uses actual nonnegative coefficients and intersection multiplicities. Weighting by each actual \(\epsilon_B\) and summing all primes proves \(\mathcal C_i=4\mu=4d_Pd_Q-4\iota_\infty\), hence \(\mathcal C_i\le4d_Pd_Q-4\) for nonlinear \(F\). No retained, missing, or exceptional term is suppressed. Source infinity is distinct from target-infinity terms in other ledgers; conductor, bad-locus and other corrections are not set to zero. The excluded two-distinct-missing-prime crossing is not used.

## Scope and provenance

The continuation and patch digests match the freeze; all 23 listed dependencies and all 21 source-pin inputs rehash. Seven dependencies were uncommitted at the requested base, and two actual-prime-admission files remain untracked in the present checkout. Their exact bytes are pinned, so this is reproducible from the frozen worktree packet, not from the base commit alone. The m=9 contact conclusion is conditional on the cited actual-source normalizer/divisor hypotheses; it constructs no Keller realization.

The pins contain no total-degree bound or complete source-infinity profile, so no uniform \(\mu\) bound is derived from them. Phrase this epistemically: **no uniform bound is derivable from the pinned inputs; whether one exists remains open.** Varying degrees alone would not prove unbounded \(\mu\) (triangular automorphisms are counterexamples to that inference). The result neither proves an unbounded family nor an m=9 exclusion or JC2.

**Exact scope:** source-dependent Bézout identity and complete all-prime m=9 contact equality for the same actual Keller source, assuming the frozen finite-flat and effective divisor restriction ledgers. No uniform numerical ceiling follows from those pins.
