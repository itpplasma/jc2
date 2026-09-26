# G16: coincident nodal images of the two split index-three primes

**Status:** AUTHOR-PROOF; independent review pending. This is a conditional source lemma and degree filter, not an actual Keller realization, a Q54 adapter, a JC2 proof, or a status promotion.

**Authoring base:** 061ec7d2c27abf19288bc585be142a29ab13d451 (main, also origin/main at freeze). No authoritative document was edited. See freeze.json and source-manifest.json for hashes.

## Claim and exact source contract

Let F=(P,Q): A²→A² be an actual plane Keller pair, π:Y→A² its degree-μ finite normalizer, and D its complete reduced nonproper divisor. Assume the reviewed S14 split-face carrier in the original common output coordinates, including its extra same-coordinate projection gate: the two distinct actual missing primes M,N over the split roots have restriction degrees (nP,nQ)=(2,3), normal index e=3, and residue degree f=1. For N, the required gate is that every active image component has nP≥2 in this same output frame; the literal projection menu (2,3),(3,2) satisfies it. The result below does not transfer to the S14 split producer without this gate or to arbitrary pairs of index-three primes.

Assume M,N have the same reduced image component W⊂D, and first take the nodal stratum. Then:

1. The fiber over the node p∈W contains four distinct points qM+, qM−, qN+, qN− in π⁻¹(p).
2. In one common local fiber of the etale cover over a punctured ball at p, these points index four disjoint monodromy orbits of size three. Thus
   \[
   \mu=12+|\Omega_{\rm rest}|\ge12.
   \]
3. If α,β are positive meridians of the two local branches of the nodal W, and cM+, cN+, cM−, cN− are the corresponding 3-cycles on those four orbit blocks, then on their union Ω₄,
   \[
   \rho(\alpha)|_{\Omega_4}=c_{M,+}c_{N,+},\qquad
   \rho(\beta)|_{\Omega_4}=c_{M,-}c_{N,-}.
   \]
   The four cycle supports are pairwise disjoint; α fixes the two minus blocks and β fixes the two plus blocks. Every other local branch meridian at p acts identically on Ω₄ by the reviewed C/126 rule.

Here Ωrest retains every other local orbit, all additional primes over W, retained labels, and all sheets from other target components. This is a local node-ball equation only: the two local branches belong to one irreducible global image W; they are not two global meridian coordinates. It supplies no identification of Q54 words, cap slopes, or separately transported global clusters.

## Exact coincident-image criterion in the source packet

The reviewed actual-adapter proof places the entire restrictions in one output frame as
\[
X_i(v)=v^2+B_i,\qquad
Y_i(v)=L_i v^3+C_i v^2+D_i v+E_i,\qquad
L_0=-\lambda,\quad L_1=\lambda,\quad\lambda\ne0.
\]
Set F_i=E_i−C_iB_i and δ_i=D_i/L_i. Equality of the two reduced monic image equations is equivalent to
\[
B_0=B_1,\quad C_0=C_1,\quad F_0=F_1,\quad \delta_0=\delta_1.
\]
Equivalently, B,C,E agree and D₁=−D₀. In that case the two normalization maps identify by v₁=−v₀. The common cubic is nodal exactly when δ≠0, with node preimages v=±√(−δ); δ=0 is the cusp stratum and is not covered by the four-orbit result. This coefficient test is exact in the common original output coordinates; it does not say the full Jacobian equation forces or forbids the equalities.

## Proof of the four-orbit equation

Because f=1, each finite map of smooth normalizations Mⁿᵘ→Wⁿᵘ and Nⁿᵘ→Wⁿᵘ has degree one and is an isomorphism. The node therefore has two distinct preimages on each normalization. Theorem A says actual missing primes are analytically unibranch at finite points and pairwise disjoint. Hence these four normalization points give four distinct points of Y over p.

Use one small target ball at p, one local basepoint, and one connector to the common fiber. Reviewed C/126 indexes local-cover monodromy orbits by points of the finite fiber π⁻¹(p); distinct points yield disjoint orbits in this same fiber. At each of the four points the missing germ maps to one smooth local branch of the nodal W. The other target branches act pointwise trivially on that orbit. Filling those other branches leaves the complement of one smooth branch, whose cyclic action is transitive on the local orbit. The reviewed local count is
\[
|O_q|=e_q f_q+r_q.
\]
Here e_q=3, f_q=1; the meridian has one length-three cycle and r_q fixed retained labels. Transitivity forces r_q=0, so |O_q|=3. Applying this separately to the four distinct q's gives four disjoint 3-orbits and the displayed action. This argument does not compare global tube-transported sets across distinct connectors and does not infer disjointness from setwise preservation.

A separate Luna subagent's hostile audit independently checked this four-orbit step and its f=1 gate; its note is retained under subaudit/. The G16 packet remains author-proof pending a frozen independent review.

## Chau and exact degree consequences

The common component W has normalization projection degrees (2,3) in the unchanged output pair P,Q. The checked hypotheses of CHAU04-T1 therefore force
\[
\deg P:\deg Q=2:3,\qquad (\deg P,\deg Q)=(2K,3K)
\]
for an integer K≥1, after one generic source-coordinate choice; the target pair remains fixed. Chau's common weighted leading scalar is also compatible: for leading coefficients 1, ±λ on W, the invariant β²/α³ is λ² on both branches. Thus Chau is a source filter on other components, not a contradiction for this coincident pair.

As a scoped arithmetic check, Jelonek's primary Theorem 15 gives for the nonproper value curve S
\[
3\le\deg S\le\frac{\deg P\deg Q-\mu}{\min(\deg P,\deg Q)}
=3K-\frac{\mu}{2K},
\qquad\text{hence}\qquad \mu\le6K(K-1).
\]
The first inequality uses W⊂S and δ≠0, so W is a cubic. Together with μ≥12, the inequality rules out K=1. For K=2 it forces μ=12 and deg S=3, hence S=W. The branch locus Δ is contained in S, and e=3 makes W a branched component; hence Δ=W. The existing same-map sole-nodal-cubic argument (R25 note 14, hostile recheck note 15) excludes this: π₁(A²−W)≅ℤ would give a transitive cyclic μ-sheet action, hence a μ-cycle meridian, whereas the full-boundary support budget gives meridian support ≤μ−1. The sole-cubic sublemma is included in the independent scoped review research/r25-terminal-algebraization/reviews/20260920-global-branch-monodromy-consumer-review.md, which accepts it as a producer. That review's broader verdict is REPAIR because a later same-map consumer needs another relation; it does not review this G16 composition. Accordingly the note14 proof is AUTHOR-PROOF, note15 hostile-rechecks it, and the G16 composition remains AUTHOR-PROOF pending its own review.

This K≤2 deduction is validation, not new source coverage: the literature already excludes it. MOH83-DEG100 states that a counterexample must have max(deg P,deg Q)>100; here that is 3K>100, so K≥34. Stronger, GGHV22 Theorem 2.1 excludes every degree pair with maximum <125 except (72,108) and its swap. Along this 2:3 ray, among K≤41 only K=36, (72,108), escapes that theorem. The four-orbit mechanism's new content is μ≥12 and the local permutation equation, not the low-degree exclusions.

## Named consumer, first gap, and scope

**Named consumer:** S14-coincident-nodal-degree-slices may discard this exact source profile for any independently bounded degree slice K≤2, and future complete marked-cover consumers must account for four distinct local 3-orbits (two per branch) whenever this nodal coincidence profile is admitted. The currently available Moh/GGHV results already cover the first use; GGHV leaves K=36 as its stated exceptional degree pair and all K≥42 outside its <125 scope.

**First remaining gap:** no source-global relation presently rules out the four coefficient equalities defining coincidence with δ≠0, or contradicts the local action when K=36 or K≥42. The cusp stratum δ=0 is also open to this argument. The full complement π₁(A²−D), all extra target components, and transported global labels remain uncomputed; no Q54 identification follows.

No claim is made that two source primes are interchangeable, that the single reduced component contributes two global meridian coordinates, or that the split carrier is realized by a polynomial Keller pair.

