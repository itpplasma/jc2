# Review: Theorem S (steepest-slope splitting), Cor S, Cor S_k, Keller (K3)

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** for Theorem S and Cor S. Cor S_k: PASS-WITH-SCOPE (peeling checked; same-type groups need Claim R_k, IPWS). Keller (K3): valid only under (N) and the common-coordinate type hypotheses, CONDITIONAL for actual data. |
| Scope | D is a polynomial curve, coprime (deg p, deg q) = (r', s') with 1 <= r' < s' in the SAME coordinates as C. C is reduced and monic in y with growth sigma < s'/r'. Every mutual point is an ordinary node. The coprimality of C is not used. |
| Frozen input | HEAD 15837cbd, proof.md sha256 b8e639cc7890c313..., zvk.sage afec8f91..., bm.sage 1bbb6985... (untracked author dir). |
| First bad bridge | None in Theorem S. |
| Actual-source gap | (N) and the common-coordinate coprime types are cell hypotheses (URT (H2)). No actual Keller datum supplies them, so R7 is narrowed (URT case (c) closed), not closed. |
| Dependencies | Quoted: equisingular families are topologically trivial (the same input as Claim R); Zariski equisingularity of reducible germs; ZvK (standard). Lemma U IPWS-scope, Theorem A IPWS, Claim R_k IPWS (registry l.139, 152). |
| Oracle | Own code path: analytic strand continuation, star lassos from a new base point, no sirocco, own GAP Hurwitz action. m2325a gives the verbatim T(2,3) x T(2,5) presentation. A new non-polynomial C gives Z x T(2,5), as predicted. The equal-slope control gives a nonproduct. |
| Controls | These fail exactly where hypotheses are lost. At sigma = s'/r' the translation count drops (0.1), and the result is a nonproduct. In the 3D control no plane-curve complement or ZvK exists (Steps 1-2). For RK and C*xC, (K3) fails at Theorem A. |
| Caution | (N) is sufficient, not necessary. A mutual point at C's cusp, meeting it with i=2, still gives the product (sec. 4). The local non-product of sec. 5 does not refute (b). |
| Flag | progress |

## 1. Reconstruction of Theorem S

**Step 0.** (C1) makes F_C monic in y with degree n. By (C2), the elementary symmetric a_i(x) satisfies |a_i| <= C(1+|x|)^{sigma i}, so deg a_i <= floor(sigma i). In (0.1), every term with i >= 1 has t-degree at most r' sigma i + s'(n-i), which is less than s'n. Hence deg_t h_v = s'n with leading coefficient lc(q)^n, independent of v, and U is cofinite and contains 0 by (N).

At [0:1:0], T_v fixes L_inf pointwise and fixes the branches of C-bar. Each i([0:1:0]; D_v, C_j) is upper semicontinuous, and their sum deg C * s' - s'n is constant, so each term is constant on U. This is a second route to the author's "leading exponents" line. Zariski then gives a constant topological type, so the quoted triviality applies. Singular points of D_v that land on C are excluded by the definition of U. **Holds.**

**Step 1.** I checked every scaling claim. Let tau_k be the roots of tau^{s'} = -1/b, and xi_k = a tau_k^{r'}. The xi_k are distinct and nonzero because gcd(r', s') = 1 and tau_k != 0; this is the only use of coprimality. The bound |eta| <= M' V^{r' sigma - s'} holds on C over D_Xi. The n graphs over a fixed disc around xi_k have C^1-small slopes by Cauchy. The map xi -> f_k(phi_j(xi)) contracts with Lipschitz constant O(delta), so there is exactly one transverse point per pair (k, j). These s'n points are all the mutual points, so none lies outside. **Holds.**

**Step 2.** For P, the isotopy to vertical discs keeps one transverse point per graph. The lassos gamma_k have trivial monodromy, and the section eta = rho meets a smooth point of every critical fibre, so pi_1(P) = G_C x F_{s'} and c -> omega_C. For Q, the xi-collar retraction holds, and L0 is a regular fibre of y on D_v. At large V this is because q(t) = -v has s' simple roots, with distinct xi_k. Hence pi_1 = Z<mu0> x G_D, and the fibre group maps onto the G_D factor.

One point in c ~ mu0 needs care: the y-ZvK section has to lie beyond the D_v points over the whole base disc |eta| <= R, which may exceed Xi. The free homotopy through {xi} x S^1_rho with |xi| >= Xi avoids D_v because D_v n {|eta| <= rho} lies inside D_Xi. mu0 is central, so the tails do not matter. **Holds.**

**Amalgam.** Eliminating f_k = m_k and mu0 = omega_C leaves exactly the relations of G_C, the relations of G_D, [G_C, m_k] and [omega_C, G_D]. Since the m_k generate G_D, the result is G_C x G_D. P, Q and P n Q are connected. **Holds.**

**Cor S.** Coprime types (r, s) != (r', s') in one class give distinct slopes. A type-(r, s) polynomial curve satisfies (C1) and (C2) with sigma = s/r. Linear maps that fix [0:1:0] preserve (deg p, deg q) when deg q > deg p, so "type in a class" is well defined. **Holds.**

**Cor S_k.** Components of other classes have slope <= 1 < s'/r' and are proper over x. A vertical line in D's class is a regular fibre of x on the rest: (N) and the absence of triple points exclude singular, tangent and mutual-node points on it. For a same-type group, the xi_k sets are disjoint when a^{s'} b^{-r'} (kappa) are distinct. Q is unchanged, with s' * #D points on L0. The iteration replaces Oka-Sakamoto in URT for two or more classes. **Holds**, with the scope stated in the card.

## 2. Keller (K3) and applicability

Each pair meets in N = s'n >= 1 affine points inside a class, or in deg * deg points across classes, and under (N) these are transverse nodes. Lemma U, whose proof ends with Theorem A (source C^2), then leaves at most one ramified component. This consumer is only as strong as its hypotheses. For an actual plane Keller pair, nothing here proves that the mutual points are nodes or that the components have coprime types in one coordinate system per class. The author records both as the first gap. The E=1, mu=6, H=S_3 datum is not matched. The step does not reach dimension-free territory: Steps 1-2 need plane-curve ZvK, and the Keller step needs Theorem A.

## 3. Computation

The author pipeline (sirocco braid monodromy + zvk.sage + check3.g) was read, not trusted. The logs agree with the files: 12 braids with exponent sums 2^10, 3, 5, and the GAP relators listed in gap.log are the product relators verbatim.

## 4. Reviewer oracle (review-opus/run.sh, oracle.log; every step under timeout 120, a few seconds each)

- census.sage: I implicitized f2 by hand as (y-(x-1)/3-2)^2 = (x-1)^5 and checked it against the parametrization. Res_y(f1, f2) has degree 10, is squarefree and does not vanish at x = 0 or x = 1. So there are 10 transverse points, none singular, which is (N). This matches s'n = 10, and deg_t h_v = 10 with lc 1.
- own_bm.py: 4 analytic strands, 12 critical values, lasso radius dmin/8 and an automatic generic base point. The exponent sums 2^10, 3, 5 match. own_zvk.g simplifies to [f2,f4], [f3,f4], [f1,f2], [f1,f3], f3f2f3 = f2f3f2 and (f1f4)^2 f1 = (f4f1)^2 f4, with meridians f2, f3 (cusp) and f1, f4 (the (2,5) curve). This is T(2,3) x T(2,5) verbatim. Low-index counts up to index 6 equal the product's: [1,3,5,9,12,38].
- New instance: the smooth affine cubic C = {y^2 = x^3 + x}, which is not a polynomial curve and has sigma = 3/2. It shares [0:1:0] with the same (2,5) D, and its 10 mutual points are transverse. The oracle gives <f2> x T(2,5), as Theorem S predicts, since G_C = Z.
- Equal-slope control: C = {y^2 = x^3} and D = {y^2 = x^3 + 1}, so sigma = s'/r'. They have no affine mutual points, while s'n = 6. The low-index counts are [1,3,10,31,98,672], not those of T(2,3) x Z ([1,3,5,9,7,28]), so this is not a product. This confirms that the strict inequality in (C2) is needed.
- (N) off: D = (t^2-1, t^5-1) passes through C's cusp, transverse to its tangent cone (i=2), with 8 further nodes. The group is still T(2,3) x T(2,5). Theorem S is silent here. Only the local group of sec. 5 is non-product, so part (b) stays OPEN, not refuted.
