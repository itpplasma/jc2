# Graph peeling: a graph component splits off any transverse union (mixed-type case (c), graph class)

| Card | |
|---|---|
| Claim | **Thm G.** Let Gamma_1 = {y = q_1(x)} (q_1 in C[x], deg n >= 1) and let C be any affine plane curve (possibly reducible). Put phi(x,y) = (x, y - q_1(x)). Assume (G1) every point of Gamma_1 n C is a smooth point of C at which C is transverse to Gamma_1, and (G2) the closure of phi(C) avoids [1:0:0]. Then pi_1(C^2 \ Gamma_1 u C) = Z x pi_1(C^2 \ C), inclusion-induced, Gamma_1 meridian = generator of Z, C meridians in the second factor. **Cor M.** Gamma_1 of type (1,n), Gamma_2 a polynomial curve of coprime type (r',s') != (1,n) in the same direction class, all mutual points ordinary transverse nodes: G = G_1 x G_2. So URT case (c) is closed whenever one of the two types is (1,n). **Cor k.** If all but at most one component are graphs, each graph satisfying (G2) against the rest, and (H2) holds, then G = prod G_j. (K3) follows for these unions. |
| Status | Thm G, Cor M, Cor k: AUTHOR-PROOF, from Oka-Sakamoto 1978 (QUOTED-CHECKED, w3r1-l1-lit-oka-domrina item 1, affine version, reducible curves allowed, inclusion-induced). Hypotheses verified exactly for the 6 graph-class oracle instances of w3r2/w3r3 (all found PRODUCT there); new k=3 prediction Z x T23 x T23 and non-coprime n24 prediction Z x Z confirmed EXACT-COMPUTATION-SCOPED (two projections + independent Burau word oracle; section 4). Not reviewed. |
| Base | 61145f7e. No git writes. Only this directory was written. |
| Depends on | Oka-Sakamoto (QC); triangular automorphism (elementary); degree of a proper polynomial parametrization. (K3) additionally: Lemma U (IPWS-scope), Theorem A (IPWS), exactly as URT (K). Claim R_k is not used except in Cor k when the leftover non-graph part is a same-type class. |
| Control: parallel parabolas | Fail at (G2), section 2 line **(D)**: phi(y=x^2+1) = {y = 1}, deg h = 0 < deg p_2 = 1, so its closure passes through [1:0:0], the affine count is 0 < 1 = deg, and Oka-Sakamoto does not apply. G = F_2. |
| Control: tacnode | y=0 u y=x^2: (G1) fails, h = t^2 has a double root. |
| Control: triple point | Three concurrent lines: peeling y=0 leaves C = two lines meeting y=0 at one point; 1 < 2 = deg C (G1/G2 count fails). G = Z x F_2. |
| Control: C*xC (z^2,w^2), RK | Topology holds (two lines, O-S). (K2) fails at the Theorem A line of Lemma U (source not C^2), as in URT (K). |
| Controls: C3, Briancon, Henon | C3: no plane-curve complement; O-S and the peeling live in C^2 \ curve (fails at the O-S step). Briancon: no mate, no rho. Henon: S_F empty. |
| First gap | Mixed pairs with r, r' >= 2 (e.g. (2,3) u (3,4), (2,3) u (2,5)): no automorphism straightens a coprime (r,s) curve with r >= 2 (Abhyankar-Moh-Suzuki: it is singular). Section 5 proves the peeling route cannot reach them: affine delta forces deg psi(G1) deg psi(G2) >= 12 > N (9 resp. 10) for every automorphism psi, so no automorphism reaches Oka-Sakamoto position; ingredient (a) fails at pi_1 of the exterior piece (tube model), (b) at the missing common generic pencil. |

## 1. Proof of Thm G

Input (Oka-Sakamoto 1978, affine form, QUOTED-CHECKED in w3r1-l1-lit-oka-domrina item 1): if affine curves C1, C2 of degrees d1, d2 meet in exactly d1 d2 distinct points, then pi_1(C^2 \ C1 u C2) = pi_1(C^2 \ C1) x pi_1(C^2 \ C2), the isomorphism is induced by the two inclusions, meridians of Ci go to factor i, and C1, C2 may be reducible.

**Step 1 (straighten the graph).** phi(x,y) = (x, y - q_1(x)) is a polynomial automorphism of C^2 with inverse (x, y + q_1(x)). It maps Gamma_1 onto the line Lz = {y = 0}, and C^2 \ (Gamma_1 u C) homeomorphically onto C^2 \ (Lz u C'), C' = phi(C), taking meridians to meridians.

**Step 2 (count).** Let d = deg C' (closure in P^2). The closure of Lz meets L_inf only at [1:0:0]. By (G2) the closures of Lz and C' have no common point at infinity, so by Bezout the affine intersection multiplicities of Lz and C' add up to d. By (G1), transported by phi, every affine point of Lz n C' is a smooth point of C' where C' is transverse to Lz. So every multiplicity is 1, and Lz n C' consists of exactly d = d * 1 distinct points.

**Step 3 (split).** Oka-Sakamoto with C1 = C', C2 = Lz gives pi_1(C^2 \ Lz u C') = pi_1(C^2 \ C') x Z, inclusion-induced. Pull back by phi. **QED.**

(G1) is exactly "every mutual point is an ordinary node of Gamma_1 u C" (Gamma_1 is smooth; a point on two components of C is singular on C). (G2) is the only condition at infinity.

## 2. Cor M, and the exact line where "different types" enters

Let Gamma_2 = (p_2(t), q_2(t)) be properly parametrized, and put h = q_2 - q_1 o p_2. Then C' = phi(Gamma_2) is parametrized by (p_2, h). Its degree is max(deg p_2, deg h), and its unique point at infinity is [0:1:0] if deg h > deg p_2, [1:c:0] with c != 0 if the degrees are equal, and [1:0:0] if deg h < deg p_2. Hence

**(D)  (G2) holds  <=>  deg_t h >= deg_t p_2.**

Under (G1), the affine points of Lz n C' are the roots of h. They are simple (transversality to a unibranch smooth point: the intersection multiplicity is ord_t h) and pairwise distinct points (two roots giving one point would be a self-singular point). So the affine mutual count is deg h.

Now let Gamma_1 have type (1,n), n >= 2, and let Gamma_2 have coprime type (r',s'), s' > r', in the same direction class [0:1:0]. Then deg(q_1 o p_2) = n r'. If n r' = s', then gcd(r',s') = 1 forces (r',s') = (1,n), the same type. **Different types therefore give n r' != s', so deg h = max(s', n r') > r' = deg p_2 and (D) holds. This is the analogue of "distinct kappa".** It also recovers the census count max(s r', s' r) of w3r2/w3r3.

- **Parallel parabolas** y = x^2, y = x^2 + 1: same type (1,2), and h = 1 has deg 0 < 1 = deg p_2. **(D) fails**: C' = {y = 1} passes through [1:0:0], its affine intersection with Lz is empty, 0 < 1, and Oka-Sakamoto is not applicable. G = F_2, as it must be.
- Same type (1,n) with deg h >= 1 (for example the same-kappa pair y = x^3, y = x^3 + x^2 - 1): (D) holds, and Thm G gives Z x Z. So for graphs, the only same-type obstruction is deg h = 0 (disjoint translates). This settles the graph part of the "same kappa" residual stratum.
- Gamma_2 need not have coprime type: Thm G only needs (D). Example n24 (section 4): (t^2, t^4 + t) against the graph y = 2x^2 + x - 1.

## 3. Cor k and the Keller corollary

**Cor k.** Let S = Gamma_1 u .. u Gamma_k satisfy (H2) of URT (ordinary transverse nodes, no triple points). Suppose Gamma_1..Gamma_m are graphs, each in its own linear coordinates, and that each Gamma_i (i <= m) satisfies (D) against every Gamma_j with j > i. Then pi_1(C^2 \ S) = Z^m x pi_1(C^2 \ Gamma_(m+1) u .. u Gamma_k).
Proof: apply Thm G with Gamma_1 and C = Gamma_2 u .. u Gamma_k; (G1) is (H2) for the pairs (1,j), and (G2) holds componentwise by (D). Induct on m. The remainder is one curve (so the result is a full product), or a union covered by URT (then a full product again).

**(K3) for these unions.** Every pair of components meets (deg h >= 1), and each mutual point is a transverse node. The product structure gives URT (K1): the meridian normal closures are the factors and commute. Lemma U then gives rho(G_i) = 1 or rho(G_j) = 1 for every pair, so rho factors through a single G_w. This is verbatim URT (K1)-(K3); Theorem A (source C^2) enters only in Lemma U's last line.

- **C* x C, (z^2, w^2) on C* x C*:** S_F = two lines, and Thm G gives Z x Z. (K2) fails at the Theorem A line: the Z-curves meet over the origin.
- **RK:** the topology holds; Theorem A is absent (source Omega != C^2).
- **C3:** Step 1 has a 3-dimensional analogue, but Step 3 (Oka-Sakamoto) is a statement about plane-curve complements, and the C3 control has no branch curve in C^2. It fails at Step 3.
- **Briancon:** no mate, so no rho. **Henon:** S_F is empty.

## 4. Exact computations (consistency and one new prediction)

All runs used `timeout 120`, with each call taking at most 3.3 s. Pipeline: sirocco braid monodromy (bm.sage), own ZvK (zvk.sage), GAP check3.g (copied unchanged from w3r3: sha 1bbb6985 / afec8f91 / b84db3f6). New files: curves.sage (c46f65a7), hyp_check.sage (5222a7d4), rels_dump.g (d636d47b), burau_oracle.sage (093b1cb9). Logs: hyp_check.log, gap_k3.log, gap_k3c.log, gap_n24.log, burau_k3c.log.

- **(i) Hypothesis check, independent of ZvK (hyp_check.log).** The six graph-class oracle instances of w3r2/w3r3 were regenerated from their curves.sage: p12_23, p13_23 and p12_25, seeds 1 and 2. For each, h = q_2 - Q_1(p_2) has deg h in {4, 6, 5} >= deg p_2, h is squarefree, and res_t(h, p_2 - X) is squarefree (distinct points). So Thm G applies and predicts PRODUCT, which is what their GAP runs found. Thm G does not cover the other two pairs of the 6/6 count ((2,3) u (3,4) and the w3r3 Puiseux-pair pairs).
- **(ii) New k = 3 prediction, k3c.** The graph y = Q(x) from (t, t^2 - t/2 + 1/3), the A_2 cusp (t^2, t^3 + t^2), and the A_2 cusp (3t^2 + 1, t^3 + 2t^2 - 1), with kappa 1 and 1/27. Exact QQbar census: pair counts 4, 4 and 6, all transverse, none at a self-singular point, and an empty triple-point ideal. Cor k (peel the graph) plus Claim R (k = 2, IPWS) predicts Z x T23 x T23. Two projections (x, and x + y/7) were run.
  - GAP: all 8 cross-component commutators and both braid relators appear. Low-index counts [1,7,15,39,33] equal the product's, and 0 noncommuting meridian pairs over 94 transitive actions.
  - The burau_oracle.sage maps into Z x B_3 x B_3 through the faithful reduced Burau representation of B_3; this is a new code path. Every simplified relator is trivial (14/14 and 11/11), no cross commutator is missing, and both braid relators are present. Mutation control: inverting one letter of the longest relator makes it nontrivial.
  - Hence G = Z x T23 x T23 exactly (Tietze) in both projections.
- **(iii) n24:** the graph y = 2x^2 + x - 1 together with the non-coprime smooth (t^2, t^4 + t). Census: 4 transverse points. G simplifies to 2 generators with the single relator [f1, f3], so G = Z x Z exactly, as predicted.
- Scope: these runs certify the pipeline's relator lists. The cross-checks are the second projection and the Burau code path.

## 5. First gap: both r, r' >= 2 (e.g. (2,3) u (3,4), (2,3) u (2,5))

**Obstruction to the peeling route (AUTHOR-PROOF, elementary).** The Thm G mechanism is "a polynomial automorphism puts the pair in Oka-Sakamoto position". That needs some automorphism psi with deg psi(Gamma_1) * deg psi(Gamma_2) = N, where N = max(s r', s' r) is the affine mutual count (N is psi-invariant, since the N points stay distinct). The affine delta-invariant is also psi-invariant. For coprime type (r,s) it equals the arithmetic genus of the quasi-smooth closure of degree rs in P(1,r,s), namely (r-1)(s-1)/2. A degree-d plane curve has affine delta at most (d-1)(d-2)/2. So:
- (2,3): delta 1, hence deg >= 3. (3,4): delta 3, hence deg >= 4. So d1 d2 >= 12 > N = 9.
- (2,3) u (2,5): the (2,5) curve has delta 2, hence deg >= 4. So d1 d2 >= 12 > N = 10.

No automorphism reduces these pairs to Oka-Sakamoto. A graph has delta 0 and can reach degree 1, and that is exactly why Thm G works.

**Ingredient (a) (far translation; sketch, NOT verified).** For distinct slopes, the local intersection at the shared point at infinity depends only on the first Puiseux terms, so the affine count N is constant on the translation family (the censuses give N = max formula in all runs). Translate Gamma_2 by (a,0) with |a| >> 1 and balance x^(s/r) against (x-a)^(s'/r'). This suggests that the N nodes sit at |x| ~ |a|^(r s'/(s r')) (the exponent is 8/9 for (2,3) u (3,4)). There Gamma_1 is in its conical end, and Gamma_2 looks like r' nearly horizontal discs y ~ c_k a^(s'/r').
- A ball B about these nodes then carries the model K_1 u {r' parallel lines}. Its group is L x F_(r') by Oka-Sakamoto (the cone is at [0:1:0], the lines at [1:0:0]).
- **First failing step:** van Kampen needs pi_1 of the exterior piece, the complement of Gamma_2's core together with the end of Gamma_1 outside B. It must identify F_(r') with the r' sheets of Gamma_2 joined by Gamma_2's monodromy. No model for that piece exists (it is the "tube model" of URT section 6), and the scaling itself was not checked.

**Ingredient (b) (toric compactification).** Not attempted beyond this failing step: after separating the slopes s/r and s'/r' in a fan, the closures are disjoint at infinity. But the Oka-Sakamoto proof degenerates C1 to d1 parallel lines of one pencil that is generic at infinity for both curves. For both curves, every toric pencil x = const has its base point at the shared point, so no such pencil exists.

**Residual after this packet:** URT case (c) with both types non-graph (r, r' >= 2), and non-coprime or several-Puiseux-pair components that are not graphs. The graph subcase is closed by Thm G / Cor M / Cor k.

## 6. Novelty check

docs/repo-atlas.md and the URT/w3r2/w3r3 packets use weighted cone limits and Oka-Sakamoto only across distinct direction classes. None of them straightens a graph component; C/16-general-translated-nori.md uses the shear only for disjoint parallel graph translates (the F_k control, exactly the (D)-failure case). The triangular-automorphism reduction is classical and elementary; the claim here is its use for URT case (c). No literature priority is asserted.
