# Independent proof audit: conditional R6 two-prime cap lattice

## Freeze

- Candidate: `research/coord-20260922/bp1-r6-multi-prime-cap/proof.md`
- Frozen base: `ac36b41d138a18c1bd7b271cf16a739c26e01915`
- Candidate SHA-256: `5833c6bd37e0da6fb83d1d2135f0fabdffeb4af4e92470ac4e48d28884883622` (matches)
- Patch SHA-256: `6c3dfa5da9e10d39bc84b4ea4c427f0e0ddf7a416497dc1cc86ea8e55ac44b80` (matches freeze receipt)
- `git apply --check candidate.patch` and `git apply --stat` succeed; the patch adds only `proof.md`.
- The cited Bridge B, primitive two-prime, Q4 source-count, I=2 control and Q3 review inputs are present at the frozen base. The packet was audited against that base, not inferred from current summaries.

## Verdict

**PASS, conditional scope** (repository evidence label: `INDEPENDENT-PASS-WITH-SCOPE`).

The displayed peripheral maps, signed cap classes, simultaneous longitude equations, edge lattices, lifted fibre vectors, and incidence-tree consequence are valid under the packet's full simultaneous source contract. I found no unsupported inference within that conditional claim.

This is not an actual-source admission theorem and does not close the Q4 carrier, R6(c), or JC2.

## Reconstructed argument and checks

1. **End and local cap frame.** With ((n_1,n_2)=(4,14)), (m=2), (a=13), (eta=-1),
   \[
   c_\infty=2g(C)=24,\quad w_Q=c_\infty+n_2-1=37,\quad B=ma-c_\infty=2.
   \]
   The local adjunction exponent is (k_i=2b_i+4+14-1=2b_i+17). In the common ((m_1,\ell_1)) frame the reviewed Bridge B local calculation gives
   \[
   \pi_i(m_i)=2m_1,\quad \pi_i(d_i)=-h_\eta+k_i m_1,
   \quad \lambda_i=d_i-b_i m_i,
   \]
   hence \(\pi_i(\lambda_i)=-h_\eta+17m_1\). Since
   \(h_\eta=\ell_1+(w_Q+n_1)m_1=\ell_1+41m_1\), this is
   \[
   \pi_i(\lambda_i)=-\ell_1-24m_1.
   \]
   The two columns give \(\begin{pmatrix}2&-24\\0&-1\end{pmatrix}\), determinant (-2), and lattice \(\langle2m_1,\ell_1\rangle\). The common-frame calculation uses the expressly assumed common (u,A_0) and common tube; it does not infer those from the scalar ledger.

2. **Cable and signed caps.** The target cable formulas specialize to
   \[
   m_0=2m_1,\quad \ell_1=2\ell_0,\quad
   h_C|_{T_1}=26m_1+\ell_1,\quad h_C|_{T_0}=13m_0+2\ell_0,
   \quad h_0|_{T_0}=14m_0+\ell_0.
   \]
   The splice determinant is \(13\cdot1-2\cdot14=-15\); the two fibres are not identified. On either actual missing orbit, (e_i=2) and (\ell_1=\sigma_i^{-24}=1), so (g_i=\gcd(2,2)=2), (N_i=1), and signed (A_i=+1). The primitive lifted fibre is (h_i=m_i-\lambda_i), whose image is (\ell_1+26m_1=h_C|_{T_1}\). Thus both distinct cap slopes have regular signed order (+1), even if their cable pieces later lie in one connected cover.

3. **Retained orbits and restoration.** The two missing cycles use four of nine sheets. On the remaining five, (m_1) is fixed; since (\ell_1) commutes with it, the remaining peripheral orbits have longitude lengths (f_a) summing to five and lattices (\langle m_1,f_a\ell_1\rangle\). For the full source link, the standard preferred-longitude identity includes every other component. Applying the common peripheral maps and then abelianizing (E(J)), where ([\ell_1]=0), gives exactly
   \[
   2=-24\bigl(\nu_i+\operatorname{lk}(K_i,K_{3-i})\bigr)
       +\sum_a\operatorname{lk}(K_i,R_a).
   \]
   The mutual-linking term and the separate cap meridians are retained. These equations do not determine the unknown framings/linkings and are not presented as a contradiction.

4. **Shared splice lattice.** For a (P_0=\pi_1(T_0)\)-orbit (U), the action is transitive and abelian, hence its point stabilizer is the kernel on (U); its index is \(|U|\). A basis matrix (B_U) for that kernel therefore has \(|\det B_U|=|U|\). The cable and companion sides restrict the same global action on the same amalgamated torus group, so they have the same edge lattice. The fibre vectors are \((13,2)\) and \((14,1)\); multiplying each by its exact permutation order puts it in (L_U). Therefore their source coordinates are the stated columns of
   \[
   B_U^{-1}\begin{pmatrix}13N_C(U)&14N_0(U)\\2N_C(U)&N_0(U)\end{pmatrix},
   \]
   and their intersection is \(15N_C(U)N_0(U)/|U|\). Integrality follows from membership in (L_U); no particular action, orbit list, or homology survivor is claimed.

5. **Filling graph.** Cutting the filled source (S^3) along the actual lifts of (T_0) gives the bipartite cover-incidence graph. It is connected; collapsing vertex spaces maps (S^3) onto that graph, so the graph has trivial fundamental group and is a tree. A cable vertex with no missing outer orbit has meridian-fixed sheets; its retained outer fillings extend its cover across the cable solid torus. Hence such a vertex is a solid-torus leaf. With at most two cable vertices containing missing cycles, the packet correctly allows either one cable piece with two missing boundary tori or two distinguished cable vertices connected through companion pieces. It does not transfer the one-prime star conclusion to this case.

## First gap and surviving scope

**First bad bridge:** none inside the stated simultaneous conditional contract.

The first open bridge for an R6 application is source admission: the reviewed Q4 packet proves a finite curve and a nonnegative scalar ledger only. It does not supply a smooth finite normalizer with exactly these two missing (\mathbb A^1\) primes, the common marked collars/tube, a common transitive degree-nine action, or the simultaneous source (S^3) filling. The packet marks these as extra hypotheses and does not smuggle them in from Q4. The previous Q3 two-prime packet's triple-point count obstruction therefore does not invalidate this Q4-conditional calculation.

**Conditional suffix that survives:** all peripheral and cable formulas above, the two-cap restoration equations, the common edge-lattice presentation, and the tree/leaf description, assuming the entire contract and stated cable recognition.

**Non-claims:** no actual Q4 Keller source; no computed (\rho), edge orbit list, (\nu_i), or linking matrix; no integral homology contradiction; no exclusion of R6(c), and no JC2 conclusion. The primitive coprime two-prime Stein adapter is not used to bridge the nonprimitive ((4,14)) case.

**Reopening condition:** provide an actual-source admission theorem satisfying the simultaneous contract, or a proved strengthening that removes one of its assumptions. Only then can the action-specific edge and restoration equations be evaluated for an exclusion.

## Audit summary

```text
VERDICT: PASS (conditional scope)
REVIEWED SCOPE: the complete simultaneous conditional cap/lattice packet
FIRST BAD BRIDGE: none under the stated contract; actual-source admission is open
EVIDENCE: exact frame arithmetic, cable vectors, longitude relations, lattice kernels, and tree argument above
REPLACEMENT ARGUMENT: none needed
CONDITIONAL SUFFIX THAT SURVIVES: all displayed conclusions under the full contract
UNNECESSARY DEPENDENCIES: the primitive coprime two-prime adapter is not used; Q4's finite census only identifies a candidate carrier
NON-CLAIMS: no admitted Q4 source, action-specific computation, homology obstruction, R6 closure, or JC2 proof
REOPENING CONDITION: establish an actual-source adapter or weaken one contract hypothesis with proof
```
