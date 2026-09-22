# Claim R_k and the Union Reduction Theorem (same-type classes); k = 3 exact oracle

| Card | |
|---|---|
| Claim | **Claim R_k** (all k >= 2): let Gamma_1..Gamma_k be polynomial curves of ONE coprime type (r,s) in one coordinate system, with pairwise distinct kappa. Assume every mutual point is a node of the union (two smooth transverse branches, not on a self-singular point, no triple points). Then pi_1(C^2 \ U Gamma_j) = G_1 x .. x G_k, with the Gamma_j meridians in factor j. **URT** (section 2): the same holds for unions of several direction classes, each class being single-type. For a Keller rho, at most one component is ramified, and rho factors through pi_1(C^2 \ Gamma_w). |
| Status | Claim R_k: AUTHOR-PROOF (one step, consumes Thm 2; no iteration needed). URT with one direction class: AP. URT with >= 2 classes: CONDITIONAL on Oka-Sakamoto 1978, QUOTED-UNCHECKED. Keller corollary: AP from Lemma U (IPWS-scope) and Theorem A (IPWS). k = 3 oracle: EXACT-COMPUTATION-SCOPED. |
| Base | 56129efc. No git writes. Only this directory was written. |
| Depends on | Claim R Steps 0-5 (IPWS, k = 2; r1-r4-weighted-product/review-opus). Thm 2, M_k = L^k (IPWS, r2-r5-cone-pair-product/review-opus). Lemma U (pi1-lattice/appendix-lemma-u.md; IPWS-scope per frontier-index). Theorem A (A) (IPWS). Quoted: topological triviality of equisingular families (the same quoted input as Claim R and Thm 2). |
| Oracle | Three (2,3) curves (A_2 cusp, nodal cubic, A_2 cusp; kappa 1, 1/8, 1/27). Exact census: 18 transverse mutual points, no triple points. ZvK + GAP gives G = T23 x Z x T23 EXACTLY: the 10 product relators appear verbatim, and every mixed relator is trivial under a faithful Burau oracle. Cross-checks: a second projection and a second seed agree. On all 94 transitive actions of degree <= 5, the meridians of distinct components commute. |
| Control: same kappa | Fails at R_k Step 1/3 (a crossing escapes to infinity; Thm 1 Step 2). Parallel parabolas give F_2. |
| Control: tangency | Outside the hypotheses; the tacnode local group <a,b|(ab)^2=(ba)^2> is nonabelian. |
| Control: triple point | Excluded by hypothesis: three concurrent lines have G = Z x F_2. |
| Control: C*xC* (z^2,w^2) | The product holds (Z x Z), but Keller step K2 fails: the Z-curves meet at the origin, so Theorem A fails (chi(source) = 0). |
| Control: PP | S_F is irreducible, so the statement is empty. |
| Control: RK | The topology holds; K2 fails, because the source Omega is not C^2 (Theorem A is absent). |
| Controls: C3, Briancon, Henon | C3: there is no plane-curve complement, so Step 0 (ZvK) fails. Briancon: no mate, so no rho. Henon: S_F is empty, so the statement is vacuous. |
| First gap | Case (c): two types in one direction class. The Z/r cover of Thm 1 Step 1 does not straighten a type-(r',s') cone (not a graph for r' != r), and weighted rescaling collapses the slower curve onto r' sheets of {eta = 0}. Also OPEN: non-coprime types (several Puiseux pairs at infinity), same kappa, tangency, triple points. |

## 1. Claim R_k (proof)

Notation as in Claim R. L = T(r,s) knot group, q_j = [0:1:kappa_j^(1/r)] in P(1,r,s). The q_j are pairwise distinct, and each closure of Gamma_j is a smooth branch transverse to L_inf at q_j.

**Step 0.** L ->> G_j with kernel N_j (Claim R Step 0, verbatim; one component at a time).

**Step 1 (translation family).** Let U be the set of v = (v_1..v_k) in C^(2k) such that the curves Gamma_j + v_j have only nodal mutual points: every pair meets in rs reduced points (the intersection scheme is finite flat of degree rs over all of C^(2k), because the q_j are fixed and distinct), no mutual point is a self-singular point, and no point lies on three curves. Each condition is Zariski open, and v = 0 lies in U by hypothesis. So U is a nonempty Zariski-open subset of C^(2k), hence connected. On U the family in P(1,r,s) is equisingular: the self-singularities are rigidly translated, there are sum_{i<j} rs nodes, and the k fixed transverse branches at infinity are unchanged. So G and its meridians are constant on U (quoted fact).

**Step 2 (cone limit).** Choose distinct p_1..p_k in C with no triple point of the cones K_j' = {eta^r = kappa_j (xi - p_j)^s}. This is possible:
- For i != j, K_i' n K_j' is the r-fold lift of the s roots xi = (p_i - u p_j)/(1-u), where u^s = kappa_j/kappa_i != 1. These are rs transverse points with eta != 0 (Claim R Step 3 with the apexes p_i, p_j).
- K_l' passes through a given point (xi_0, eta_0) with eta_0 != 0 only if kappa_l (xi_0 - p_l)^s = eta_0^r. For fixed p_i, p_j this is a nontrivial polynomial condition on p_l.
- So the cone configuration lies in Thm 2's generic stratum G_k, with distinct p_j and distinct c_j = kappa_j.

Put v_j = (a p_j, 0) and rescale (x,y) = (a xi, a^(s/r) eta) with eps = a^(-1/r) -> 0. By Claim R Step 2, applied to each j, Gamma_j^eps + (p_j,0) converges in P(1,r,s) to the closure of K_j'. The convergence is C^1 near q_j, and the singular points lie in weighted balls B_j of radius O(eps) about (p_j,0). K_l' stays at positive distance from (p_j,0) for l != j (there eta^r = kappa_l (p_j-p_l)^s != 0), so for small radius each ball B_j meets only Gamma_j^eps. On E = P(1,r,s) \ U B_j the cone configuration together with L_inf is transverse, so it is isotopic to the rescaled union for small eps. In particular each cone node carries exactly one mutual node. That accounts for all sum rs nodes, and there are no triple points, so v lies in U (this is the review's "good set nonempty" remark, for k).

**Step 3 (van Kampen).** As in Claim R Step 4, pi_1 of the outer part is M_k := pi_1(C^2 \ U K_j'). The balls give G_j, glued along dB_j \ K_j' with group L. So
G = M_k *_L G_1 *_L .. *_L G_k = M_k / << iota_1(N_1), .., iota_k(N_k) >>.

**Step 4 (product).** By Thm 2, Phi = (f_1..f_k): M_k -> L^k is an isomorphism, where f_i fills every cone except K_i'.
- iota_j(L) is generated by K_j' meridians, and f_i kills these for i != j.
- f_j o iota_j = id_L, because dB_j \ K_j' -> C^2 \ K_j' is a homotopy equivalence.

So Phi o iota_j is the inclusion of L as the j-th factor, and G = L^k / (N_1 x .. x N_k) = prod L/N_j = prod G_j. Each Gamma_j meridian lies in factor j. **QED Claim R_k.** No induction on k is used; Thm 2 enters once.

## 2. Union Reduction Theorem (statement and assembly)

**Hypotheses (H).** S = Gamma_1 u .. u Gamma_k, k >= 2, where each Gamma_j is a polynomial curve.
- (H1) Partition the components by their point on L_inf in P^2 (the direction classes). For each class C there are affine linear coordinates (x,y) sending its direction to [0:0:1] in which either C has one component, or all components of C have the same type (r_C, s_C), with 1 <= r_C < s_C and gcd(r_C, s_C) = 1, and pairwise distinct kappa. A class of lines is parallel lines, which have the same leading data, so it has at most one member.
- (H2) Every mutual point is an ordinary node of S: two smooth branches, transverse, not at a self-singular point, and no three components through a point.

**Conclusion (T).** pi_1(C^2 \ S) = prod_j G_j, with G_j = pi_1(C^2 \ Gamma_j) and the meridians of Gamma_j in factor j.
- Proof for one class: Claim R_k.
- Proof for several classes C_1..C_m: the union of a class C has P^2 closure meeting L_inf only at its direction point. So class unions A = C_1 and B = C_2 u .. u C_m meet in exactly deg A * deg B affine points (Bezout), which are distinct by (H2). Oka-Sakamoto (1978; affine version: C1 n C2 = d1 d2 distinct points implies pi_1 = pi_1(C^2\C1) x pi_1(C^2\C2), via inclusions) gives G = G_A x G_B. Induct on m. **QUOTED-UNCHECKED**; a Sonnet task checks it.

**Keller corollary (K).** Let F be a Keller map with S_F satisfying (H), and let rho: pi_1(C^2 \ S_F) -> S_mu be its transitive monodromy.
- (K1) The meridian normal closure of Gamma_j is exactly factor j, because G_j is normally generated by its meridians (Gamma_j irreducible). These closures commute pairwise.
- (K2) Every pair of components meets: rs >= 1 within a class, deg * deg >= 1 across classes. Each meeting is a transverse node, so Lemma U gives rho(G_i) = 1 or rho(G_j) = 1 for every i != j.
- (K3) Hence rho is nontrivial on at most one factor G_w, and rho factors through pi_1(C^2 \ S_F) -> G_w = pi_1(C^2 \ Gamma_w). Every Gamma_i with i != w has m_i = 1: it is an unramified missing curve, still inside S_F = pi(Z).

The downstream consumer is the irreducible-branch sector with unramified extra components, for example the b_1 boundary-torus repair of r2-union23-t1 review section 3 when Gamma_w is a cusp.

## 3. Where the plane enters

(T) is pure curve topology. Its dimension-two inputs are ZvK surjectivity (Step 0), the planar cone models and cyclic cover of Thm 1/2, and Oka-Sakamoto. The Keller exclusion enters in exactly one line: the last sentence of Lemma U, "Z is not unibranch at x or two Z_i meet, against Theorem A". Theorem A (A) (Z_i = A^1, disjoint, unibranch in the finite normalizer X = C^2 u Z) uses that the source is C^2. Nothing in (K) uses (B) or chi(A^2) = 1. Those enter only in the downstream fixed-sheet consumers, not here.

## 4. Oracle: exact k = 3 union (run_all.sh, about 1 min, log computations.log)

Curves (curves.sage):
- u3: (t^2, t^3+t^2) is an A_2 cusp with kappa 1; (2t^2-1, t^3+t^2-t+2) is a nodal cubic with kappa 1/8; (3t^2+1, t^3+2t^2-1) is an A_2 cusp with kappa 1/27.
- Exact QQbar census: each pair meets in 6 = rs reduced points, none of them self-singular. The triple-point ideal is empty (dim -1). The union singular scheme has length 23 at 21 points: 18 nodes + node + 2 cusps.
- These are not cones (they have lower-order terms), so the oracle tests Claim R_k itself, not Thm 2.

Pipeline: sirocco braid monodromy (bm.sage) -> own ZvK (zvk.sage), both unchanged copies from r1-r4. Then check3.g (GAP; new, k-component) and burau_check.sage (new exact word oracle).
- The oracle maps each T23 factor to the reduced Burau representation of B_3, which is faithful (Magnus-Peluso), and each Z factor to its exponent sum.
- This is a different code path from check_mixed.py (Z2*Z3 normal form) and from the reviewer's PSL2 oracle.
- A word is trivial in the product iff each of its projections is.

| run | strands / braids | simplified G | mixed relators trivial | product relators verbatim | LI 1..5 = prod | noncommuting pairs over 94 actions |
|---|---|---|---|---|---|---|
| u3, projection x | 6 / 21 | 5 gens, 12 rels | 2/2 | 10/10 | [1,7,15,39,33] yes | 0 |
| u3, projection x+y/7 | 9 / 25 | 5 gens, 12 rels | 2/2 | 10/10 | same, yes | 0 |
| u3b (kappa 1, 1/8, -1/27; new coefficients) | 6 / 22 | 5 gens, 12 rels | 2/2 | 10/10 | same, yes | 0 |

- Hence G = T23 x Z x T23 exactly (Tietze) in all three runs. Every strand of component i maps into factor i. The factor groups (G_cA, G_nB, G_cC, ...) were computed separately by the same pipeline: T23, Z, T23.
- Mutation control: flipping one exponent in mixed relator 12 of u3 makes the oracle print False.
- Sanity: [a,b] and (ab)^3 are nontrivial in B_3, and the braid relation is trivial.
- Scope: the oracle certifies the relator lists produced by the pipeline, not the pipeline itself. The second projection is the cross-check.

## 5. Controls: the failing line of each

- **Same kappa** (note-15 (3,4) unions through O, parallel parabolas). With q_i = q_j, Step 1 fails: the intersection scheme is not finite flat of degree rs, and translates meet in 1 or 0 points. Step 2 fails too: u^s = 1 loses u = 1, so r points escape to infinity. This is Thm 1 Step 2. Parallel parabolas have G = F_2. The argument splits no same-kappa pair. (The reviewer's c = 1 (2,3) cone computation, T23 x T23, shows that the hypothesis is not sharp, but nothing is claimed there.)
- **Tangential mutual point.** (H2) fails. In Step 1, the node count is not the equisingular type. Locally, the tacnode group is <a,b | abab = baba>, with non-commuting meridians. Lemma U needs a transverse node, and the Z^2 local group is what gives a common moved sheet.
- **Triple point.** (H2) fails. Three concurrent lines give Z x F_2.
- **F = (z^2,w^2) on C* x C*.** S_F = {u=0} u {v=0}: two classes, meeting transversally at 0. (T) holds, with G = Z x Z. (K2) fails in the Lemma U line: over the origin, X = C^2 and Z = the two axes, which meet. Theorem A fails because the source C* x C* has chi = 0. Both components are ramified, as expected.
- **PP**, u = z^m+w^2+w^3, v = w. S_F is irreducible, so (H) needs k >= 2 and the statement is empty.
- **RK factory.** (T) is topology and holds. (K2) needs Theorem A for the finite normalizer of a source C^2. For an RK map, the source Omega in C^2 is a proper open subset, so the Theorem A line fails.
- **C3 control.** There is no plane-curve complement, so Step 0 (ZvK) and the cone models do not exist.
- **Briancon.** No mate, so no rho.
- **Henon.** S_F is empty.

## 6. First gap and residual union strata

- **(c) Mixed types in one class** (for example (1,2) u (2,3); a mixed pair meets in max(s r', s' r) points).
  - Weighted rescaling by the steeper weight collapses the other curve onto {eta = 0}.
  - Rescaling by the slower weight collapses the steeper curve onto the s-fold vertical line. This suggests a tube model, a strip around xi = 0 crossed by r' sheets of the cone.
  - The Thm 1 Step 1 cover Y = y^r does not straighten a type-(r',s') cone when r' != r.
  - So the first failing step is Thm 1 Step 1, and option (ii) was not attempted.
- **Residual union strata:**
  - same kappa (note 15, parallel curves);
  - tangential mutual points and triple points (non-nodal strata);
  - components with non-coprime reduced type (several Puiseux pairs at infinity);
  - mixed types in one class;
  - after (K), the single ramified Gamma_w with unramified companions (the irreducible sector plus m_i = 1 curves).

Files (sha256 prefixes): curves.sage 6af78b52, bm.sage 1bbb6985, zvk.sage 739d25d7, check3.g b84db3f6, burau_check.sage 807a5de5, run_all.sh cb39aedc, computations.log 3bbbf4f3. G_*.g, bm_*.sobj, gap_*.log and mut_u3.log are outputs.
