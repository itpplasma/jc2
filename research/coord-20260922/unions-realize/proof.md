# Unions at finite distance: the (3,4), h=2, mu=10 end survivor dies uniformly at the E6 point

| Card | |
|---|---|
| Task | Realize the unions/ Section 3 end survivor ((3,4), h=2, mu=10, a_1 = transposition, a_2 = two 3-cycles, N=1) as an actual union S = Gamma_1 u Gamma_2 and apply the finite-distance tests. |
| Theorem K (AP) | No Keller rho realizes this end, for **every** (3,4) union (any Gamma_1, any position, any distinct kappa_j). Step 1 uses the node rule: Gamma_2 (meridian 3^2 1^4) has no multibranch point, so Gamma_2 is a triangular-affine image of (t^3, t^4) (Lemma C). Step 2 uses (B): with excess 1, one of the two Z-points over the E6 point has orbit exactly a 3-cycle. The local cover there is z^3 = y^3 - x^4, with H_1(L_x) = Z/4 + Z/4. That group is not cyclic, which contradicts Cor. 6.2. |
| Realizations (ECS) | (i) E6 u shifted E6, with 12 transverse mutual nodes and 2 E6 points. (ii) Two-cusp u E6, with 12 mutual nodes, 1 self-node, 2 cusps and 1 E6 point. For both, pi_1 was computed by Sage (Zariski-van Kampen): 6 generators and H_1 = Z^2. In GAP, two presentations agree on H_1 and on the subgroup counts for index <= 4 (1, 3, 6, 15). The local meridian words at all 14 or 16 singular points were extracted by conjugating the braids. |
| Kill map | 3^2 on the two-cusp curve: (a) at its self-node, since 6+6 > 10. 3^2 on either E6 curve: (b) plus 6.2 at the E6 point. The transposition on Gamma_1 is never used. (c) is not reached. T1 is not needed. |
| Uniformity | Uniform over the (3,4) h=2 family. The kill applies to every rho whose (3,4) component has meridian 3^2 1^4 carried by two missing curves with e=1 and (B)-excess <= 1. The computed groups serve as a check of the setting. They are not the proof. |
| Oracles | H_1(Sigma(3,3,4)) = (Z/4)^2 was obtained two ways: from the Sebastiani-Thom Seifert form, calibrated on A_1, A_4, D_4, E_6, E_8 and Sigma(3,3,3), and from a GAP branched cover of the braid group (s1 s2)^4. |
| Not done | Exhaustive enumeration of Keller-type rho: G -> S_10 exceeded the 2-minute cap (LowIndex and a vectorized backtrack), because the intransitive branches dominate. Theorem K does not need it. |
| (2,3), h=3, mu=12 | Partial result. With zero excess, a cusp on the 6-cycle component or on the 3-cycle component is killed: the local H_1 is Z^2 (not a QHS), non-cyclic (2,2,4) or (3,9), or D_4's (2,2). What remains is the configuration with nodal 6-cycle and 3-cycle components, and Gamma_3 nodal or with a cyclic A_2 cusp. Every local test passes there. Deciding it needs T1 on an actual G. |
| Status | AUTHOR-PROOF (no review). Inputs: (B) and Theorem A (IPWS), node rule (Lemma U appendix, AP), Cor. 6.2 (AP, unreviewed). The computations are EXACT-COMPUTATION-SCOPED. |
| Base | HEAD 559747b5 at write time (task base 7946cf2c). No git writes. Only this directory was written. |

## 1. Setting

The notation follows unions/proof.md. Each Gamma_j = (p_j(t), q_j(t)) has deg p_j = 3 and deg q_j = 4. The survivor has mu = 10, N = 1, a_1 = (0 4) and a_2 = (1 2 9)(3 7 6). By (E4), each nontrivial cycle is one missing curve Z_i with e_i = 1: m = 2 over Gamma_1, and m = 3, 3 over Gamma_2. So sum m_i e_i = 8. Identity (B) then gives

    sum_{x in Z} (d_x - m_{i(x)}) = mu - 1 - sum m_i = 1.          (1)

Adding unramified missing curves (m = 1) only lowers the right side. d_x is the local degree of X -> C^2 at x, which equals the size of the local-monodromy orbit O_x.

**Branch rule (Theorem A, local form).** Let p in S have branches beta, beta' with local meridians m_beta, m_beta'. Then no local orbit O contains points moved by both m_beta and m_beta'. *Proof.* Suppose m_beta moves a point of O. The preimage of beta in O has components indexed by orbits of the peripheral group <m_beta, lambda_beta>. The component through a moved point is ramified (lambda permutes the m-cycles, so all of them have the same length), hence it lies in Z. So two Z-germs would pass through the point x of O. That contradicts Theorem A (the Z_i are smooth and disjoint). QED. At a transverse node this is the Lemma U disjoint-support rule. The same argument applies at self-nodes and at points with several branches.

## 2. Lemma C (unibranch (3,4) curves)

**Lemma C.** A polynomial curve (p, q) with deg p = 3 and deg q = 4, all of whose singular points are unibranch, is (a s^3 + c, e s^4 + f s^3 + k) with a, e nonzero. Its only singular point is the E6 point, locally y^3 = x^4.

*Proof.* The total delta is (3-1)(4-1)/2 = 3. Singular unibranch points come from parameters where p' = q' = 0, and p' has degree 2.
- (i) p' has a double root. Then p = s^3 + c. After subtracting f(p - c), we get q - q(0) = e s^4 + g s^2 + h s. A singular point needs h = 0. If g is nonzero the branch is (s^3, g s^2 + ...), which is A_2 with delta 1, so a multibranch point must carry the remaining delta. If g = 0 the curve is the stated one, with E6 and delta 3.
- (ii) p' has simple roots +-1 (so p = t^3 - 3t + c) and both are cusps. Then q' is proportional to (t^2-1)(t-gamma), so q = t^4 - 2t^2 + lambda p + const. That is affinely the two-cusp curve, which has the node t = +-sqrt3.
- (iii) Only t = 1 is a cusp. In u = t - 1, p - p(1) = 3u^2 + u^3. The tangent form l has u-order 3 or 4, since it has degree <= 4. Order 3 gives A_2. Order 4 gives l = c u^4, and l - (c/9)(p - p(1))^2 = -(2c/3) u^5 + ..., which is A_4 with delta 2. So a node is needed.

QED. Lemma C uses no Lin-Zaidenberg input.

## 3. Theorem K

**Step 1.** Gamma_2 has no multibranch point. At such a point, two conjugates of a_2 (each of support 6) would need disjoint supports by the branch rule, and 12 > 10. By Lemma C, Gamma_2 is the E6 curve. Let p0 be its E6 point.

**Step 2.** Gamma_2 is homeomorphic to its normalization, and Z_i -> Gamma_2~ has degree e_i = 1. So each of Z_1 and Z_2 (the two 3-cycles) has exactly one point x_1 or x_2 over p0, and these points are distinct. Their orbits satisfy O_j ⊇ (3-cycle j) and d_{x_j} = |O_j|. By (1), (|O_1| - 3) + (|O_2| - 3) <= 1, so some O_j is exactly the 3-cycle. This holds whether or not Gamma_1 passes through p0. If it does, the branch rule makes Gamma_1's meridians trivial on O_j, so the action on O_j factors through the E6-germ group.

**Step 3.** On O_j, every local meridian of the E6 germ acts as a 3-cycle. They are conjugate inside the local group, and that group acts on the 3 points through a group generated by 3-cycles, which is Z/3. So the local cover is the cyclic triple cover branched along y^3 = x^4, namely z^3 = y^3 - x^4. It is normal because the singularity is isolated, and L_{x_j} = Sigma(3,3,4).

**Step 4.** H_1(Sigma(3,3,4)) = Z/4 + Z/4. This was computed two independent ways (Section 5). Cor. 6.2 (pi1-lattice) says every H_1(L_x) is generated by the single class [k_x]. The source of that corollary is that disc(Lambda_E) is generated by the images of the D_i, and only D_j meets the exceptional curves over x_j. Z/4 + Z/4 is not cyclic, which is a contradiction. QED.

Remarks. (a) The transposition component Gamma_1 and the 12 mutual nodes do not enter the proof. Mutual nodes have disjoint supports and defect 0. (b) If Gamma_2 were the graph dual (two-cusp) curve, test (a) alone would kill it at its self-node. (c) The kill needs only the local rho at p0 and the count (1). It is therefore independent of G, and every extension of the survivor dies.

## 4. The realizations and pi_1 (`curves.sage`, `pi1.sage`, `local.sage`, `crosscheck.sage`)

- **(i) E6 u E6.** Gamma_2 = (t^3, t^4) with kappa = 1, and Gamma_1 = (t^3 + 2, 2t^4 + 1) with kappa = 8. The singular locus is 14 points: 12 transverse mutual nodes (intersection length 12 at 12 points) and 2 E6 points. All have distinct x, and there are no vertical tangencies.
- **(ii) Two-cusp u E6.** Gamma_1 = (t^3 - 3t + 1, 2(t^4 - 2t^2) + 5) with kappa = 8, and Gamma_2 = (t^3, t^4). The singular locus is 16 points: 12 mutual nodes, 1 self-node, 2 cusps and 1 E6 point. All 16 have distinct x.

Braid monodromy was computed by Sage 10.9 (sirocco), taking about 3 s per case. Each braid was classified by exponent sum and then conjugated to s0, s0^2, s0^3 or (s0 s1)^4 (libbraiding `conjugating_braid`). The local meridians are x_i * c^-1. This gives 12 or 13 nodes, 0 or 2 cusps, and 2 or 1 E6 points, matching the census above. The local words are in `G_*.g`.

For both realizations, pi_1 has 6 generators (fibre meridians: strands 0, 1 and 5 on Gamma_1, strands 2, 3 and 4 on Gamma_2), and H_1 = Z^2. The ZvK and Puiseux presentations agree in GAP on the subgroup counts for index 1..4 (1, 3, 6, 15).

Enumeration of rho: G -> S_10 with meridian classes (2 1^8, 3^2 1^4) was attempted two ways. GAP LowIndexSubgroups up to index 10 and a symmetry-broken vectorized backtrack both exceeded the 120 s cap without finishing, so no list of rho is claimed. Theorem K shows that every such rho that extends the survivor fails either (1) or Cor. 6.2.

## 5. Local oracles (`brieskorn_h1.sage`, `e6cover.sage`, `cusp23.g`, `computations.log`)

- **Sebastiani-Thom.** coker(S + S^T) with S = L_3 ⊗ L_3 ⊗ L_4 gives [4, 4]. The calibration cases (2,2,5) -> [5], (2,3,3) -> [2,2], (2,3,4) -> [3], (2,3,5) -> [] and (3,3,3) -> [3,0,0] are all correct.
- **GAP.** The ZvK group of the braid (s1 s2)^4 was taken. From the kernel of the map to Z/3, the lifts of the meridian cube were removed, and the abelianization was computed. The 3-fold cover gives [4, 4]. The 2-fold covers give [3] for both the E6 and the cusp germs, which are the A_2 and E6 surface checks.

## 6. The (2,3), h=3, mu=12 survivor (partial)

The meridians are a 6-cycle (Gamma_1), a 3-cycle (Gamma_2) and a transposition (Gamma_3). The excess is 0, so every d_x = m_i. A (2,3) polynomial curve is (t^2, t^3 + b t), which is a cusp for b = 0 and a node otherwise.

At a cusp, the orbit is exactly the m-cycle. `cusp23.g` enumerates all transitive trefoil actions on m points with an m-cycle meridian:
- m = 3 is cyclic only, with H_1 = (Z/2)^2 (D_4). This is killed by 6.2.
- m = 6 cyclic gives H_1 = Z^2. Then X is not a QHM, which Theorem A excludes.
- m = 6 non-cyclic gives H_1 = (2,2,4) or (3,9). These are killed by 6.2.
- m = 2 gives Z/3, which is allowed.

So Gamma_1 and Gamma_2 are nodal. Their self-nodes need disjoint supports, which is 6+6 = 12 for Gamma_1 and possible. Every local test then passes: all nodes are smooth points of X, the only possible singular point is an A_2 point on Z_3 with cyclic Z/3, and the defect is 0. This configuration is the residual. It needs T1 (and 6.3 with s = 3) on pi_1 of three nodal cubics, a degree-9 curve with 6 strands and target S_12. That was not run.

## 7. Controls

- **Punctured-plane pairs.** Step 2 fails at (1): with chi(S') = 0 the budget grows by 1, and |O_1| = |O_2| = 4 becomes affordable. Step 4 fails because Cor. 6.2's rank step fails (H_1(U) = Z). Steps 1 and 3 are local and survive.
- **Vitushkin.** Theorem A and (B) are not available, so Steps 1, 2 and 4 all lose their source.
- **Briançon.** It has no mate and no rho, so the result is vacuous.
- **C3 control.** The argument uses plane-curve germs and 3-manifold links of normal surface points. It has no analogue in dimension 3.

## 8. First gap and next step

The (3,4) h=2 mu=10 survivor is closed, pending review of Cor. 6.2 and the branch rule. The next targets are:
- The (2,3) all-nodal residual (Section 6): compute G for three generic nodal cubics and decide T1.
- The general lemma behind Theorem K. When a (3,4) component carries k >= 2 missing 3-cycles with e = 1, (1) forces a Sigma(3,3,4) point once the excess is < k. Every (h+2)-constellation from the unions splitting lemma is screened by the same count.
