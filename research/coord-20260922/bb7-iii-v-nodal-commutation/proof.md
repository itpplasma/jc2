# R7 III* stratum (V): the three-node covering lemma excludes D = C+(0,d) at every mu

| Card | |
|---|---|
| Claim | **Theorem V.** Let C={y^2=x^3}, D=C+(0,d), d!=0 (stratum (V) of bb6 s.1, one scaling orbit). No plane Keller map, of any degree mu, any excess, any Y, has ramified part exactly C u D. **Lemma NC** (the requested nodal-commutation lemma, strong form): for every transitive permutation representation rho of pi=pi_1(C^2 - C u D) that satisfies (*) at the three mutual nodes, rho(N_C) and rho(N_D) have disjoint supports (so they commute), and then one of them is trivial. |
| Status | AUTHOR-PROOF (unreviewed), all mu. The group presentation P6 (s.2) is derived by hand and cross-checked EXACT against bb6's two Sage projections (s.4). Checkpoint mu=9 also confirmed EXACT (0 of 317 classes pass (*)). |
| Base | 68f61227. No git writes. Only this directory was written. |
| Cell | FA/08 R7, III* equal-kappa shared end, (V) (FA/14 s.3 R7(i), s.5 attack 2). |
| Mechanism | The Z/3 cover (x,y)->(x^3,y) turns C u D into two parabolas and a common tangent line. Reidemeister-Schreier shows that the C-local meridians a_0,a_1,a_2 at the three mutual nodes are the three cyclic meridians of B_3=pi_1(C^2-C), and likewise b_i for D. The cusp relations put every moved point in at least 2 of the 3 supports. (*) at 3 nodes then forces supp H_C and supp H_D to be disjoint, by pigeonhole in Z/3. |
| Depends on | Theorem A (IPWS), giving (*) at an affine mutual node (bb6 filter K1). S6: rho factors through pi_1(C^2-(C u D)) (as used by bb6/SP, IPWS). bb5 s.1 normal form and bb6 s.1 strata (IPWS). **No** QC, no Lemma G, no budget (B), no equisingular triviality. |
| Control C*xC | The source is not C^2, so Theorem A fails. It fails at s.3 line "(*) holds at n_0,n_1,n_2". |
| Control Danielewski | The target is Y_(l+1), not A^2, and there is no C u D in A^2. It fails at the hypothesis line of Theorem V (review-luna: no plane branch curve). |
| Control fold cusp W | W=(z^3+wz,w) has an irreducible branch curve: no D, no mutual node. It fails at the s.3 line "S, T both nonempty (K0)". |
| Control Briancon | It has no mate, so there is no rho. There is no input. |
| Control 3D | The branch locus is a surface in C^3. There is no plane nodal pair and no B_3 node structure, so it fails at s.2 (the presentation) and s.3 (*). |
| Control RK | The source is not A^2, so Theorem A fails at s.3 (*) (registry l.217: Theorem A fails for RK). |
| First gap | (L) (y^2=x^3+q1x+q0, 2 mutual nodes) is NOT reachable by a (*)-only argument: bb6's two mu=6 K1-survivors satisfy (*) with noncommuting normal closures (s.5 no-go). Nodal III* and other shared ends are untouched. |

## 1. Setting
F: C^2 -> A^2 is Keller, with transitive monodromy rho: pi -> Sym(Omega), |Omega|=mu, and ramified part exactly C u D.
By S6, rho factors through pi = pi_1(C^2 - C u D). K0: rho(m_C) != 1 and rho(m_D) != 1.
The affine intersection C n D is {y=d/2, x^3=d^2/4}: three points n_0,n_1,n_2 with x != 0. So they are smooth points of both curves, and deg h = 3 makes them transverse nodes.
Theorem A gives (*) (bb6 K1): at each n_k, if (alpha_k, beta_k) is a pair of local meridians of C and D along one path, then supp rho(alpha_k) n supp rho(beta_k) = empty.

## 2. The presentation P6 (hand derivation)
Put X = x^3. Then phi(x,y) = (x^3, y) maps C and D onto P1 = {X=y^2} and P2 = {X=(y-d)^2}.
phi restricts to an unramified Z/3 cover C^2 - (C u D u {x=0}) -> C^2 - (P1 u P2 u L), where L={X=0}.
Project to X. P1 u P2 is monic of degree 4 in y, so there are no vertical asymptotes. The fibre over X is C minus {-s, s, d-s, d+s}, with s = sqrt X.
Take d>0 and a base fibre X=eps>0, with generators g1..g4 around -s, s, d-s, d+s in real order. g1, g2 are P1 meridians and g3, g4 are P2 meridians.
The singular fibres are:
- X=0, which is L. Here s turns by pi, so the monodromy is beta_0 = sigma_1 sigma_3.
- X=d^2/4, the single node of P1 n P2. Along the real segment, s and d-s collide, which gives sigma_2^2 with local meridians exactly (g2, g3).
ZvK with L kept removed (c = meridian of L, the lift of the loop around 0) gives
 Gamma~ = < g1..g4, c | g_i^c = beta_0(g_i), [g2,g3] = 1 >.
In one Hurwitz convention this is g1 = g2^c, g3 = g4^c, (g2^c)^c = g2^c g2 (g2^c)^-1, and the same for g4.
Put a = g2, b = g4, a_i = a^(c^i), b_i = b^(c^i). The kernel of Gamma~ -> Z/3 (c -> 1, a,b -> 0) is pi_1 of the cover. Its Reidemeister-Schreier generators are a_i, b_i and t = c^3, where t is the meridian of {x=0}.
Refilling {x=0} kills the normal closure of t. That closure is <<c^3>> of Gamma~, since c commutes with c^3. Therefore
 **P6: pi = < a_0,a_1,a_2,b_0,b_1,b_2 | a_(i+2) = a_(i+1) a_i a_(i+1)^-1, b_(i+2) = b_(i+1) b_i b_(i+1)^-1, [a_i, b_(i+1)] = 1 (i mod 3) >.**
The a-relations are the cyclic three-meridian presentation of B_3 = pi_1(C^2 - C), and the same holds for b.
The node relation [g2,g3] = [a_0, b_1] and its deck rotations say that **(a_i, b_(i+1)) is a local meridian pair at the node n_i**. The deck group permutes the three nodes.
Convention independence. Another Hurwitz convention changes each cusp relation to a_i = a_k^(+-1) a_j a_k^(-+1) with {i,j,k} = {0,1,2}, and changes the node pairing to (a_i, b_(sigma(i))) for some bijection sigma. The proof in s.3 uses only these two features.

## 3. Lemma NC and Theorem V (every mu)
Let S_i = supp rho(a_i), T_i = supp rho(b_i), S = S_0 u S_1 u S_2, T = T_0 u T_1 u T_2.
(i) Covering property. If a_i = w a_j w^-1 with w = a_k^(+-1), then S_i = S_j w (the image under rho(w)).
A point of S_j \ S_k is fixed by rho(a_k). A point of S_j n S_k is sent into S_k. Hence S_i is contained in S_j u S_k.
All three rotations hold in P6, so **every p in S lies in at least two of S_0, S_1, S_2**, and every p in T lies in at least two T_j.
(ii) Pigeonhole. Suppose p is in S n T. Put I = {i : p in S_i} and J = {j : p in T_j}, so |I| >= 2 and |J| >= 2 in Z/3.
Then sigma(I) and J are subsets of size >= 2 of a 3-element set, so they meet: some i in I has sigma(i) in J.
That means p is in S_i n T_(sigma(i)), a sheet moved by both local meridians at n_i. This contradicts (*). **So (*) at n_0, n_1, n_2 forces S n T = empty.**
(iii) Each rho(a_i) preserves S_i and fixes everything outside it, so S is invariant under H_C = <rho(a_i)>. Since S n T = empty, H_D = <rho(b_j)> fixes S pointwise.
So rho(N_C) = H_C and rho(N_D) = H_D have disjoint supports and commute (Lemma NC). N_C is the normal closure of a_0, and it contains every a_i by the cusp relations.
pi is generated by the a_i and b_j, so S is invariant under the transitive group rho(pi). Hence S = empty or S = Omega.
K0 gives S nonempty, so S = Omega, and then T = empty, which contradicts K0 for D. **QED** (Theorem V). Lemma G is not needed; it would also close the argument.
Scope: every mu, every excess, every Y, the whole of (V) (a single scaling orbit, bb6 s.1). Only (*) at the three mutual nodes is used.
It does not use the cusps' own local structure (K2), the budget, T1, or F1-F7. The crosswalk filters are therefore unused: the decisive filter is (*) alone.

## 4. Exact cross-checks (GAP 4, each under timeout 120)
- prof.g -> prof.log: the transitive-class profile of P6 by index 1..8 is [1,3,7,19,9,87,26,144]. It is identical for bb6's Sage presentations V_c1.g (projection c1) and V_c2.g (c2), which come from an independent generic-projection braid monodromy. H_1 = Z^2.
- nodestats.g -> nodestats.log (tests the node pairing): over all 152 transitive classes of index <= 7, the multiset of per-node data [|supp alpha n supp beta|, {|supp alpha|, |supp beta|}] at the three mutual nodes is identical for P6 with pairs (a_i,b_(i+1)) and for bb6's Sage LOC local pairs, in both projections.
  Negative control nodestats_neg.g, with the wrong pairing (a_i, b_i): the multisets differ, so the test discriminates.
- run_p6.g -> run_p6.log: bb6's unmodified filter.g on P6 up to mu=8 gives [295, 229, 0, ...]. This equals VL8's (V) row.
- run_p6_9.g -> run_p6_9.log (checkpoint mu=9): [419, 317, **0**, 0, 0, 0]. That is 317 classes with K0 and none with (*), as s.3 predicts. Runtime 101 s.
sha256 (12 chars): P6.g 82406e2f89d3, P6_wrongpairs.g 3fccb6f8d2d7, nodestats.g f0455f09b9da, nodestats_neg.g 9dc488ea62ba, prof.g 08341f4ca277, run_p6.g fb644f23b91d, run_p6_9.g d7f221f3aa37.

## 5. What is specific to dimension two; no-go for (L)
- Dimension two. (*) is Theorem A: each point of X over a node lies on a single missing branch. The source is C^2, so the local structure over a normal crossing is a product. The 3D control has no nodal pair of plane curves, and for it the analogue of P6 does not exist.
- Why (V) works. The three mutual nodes are the deck orbit of ONE node downstairs. Their C-meridians therefore are the full cyclic generating triple of B_3 (and the same for D). "At least 2 of 3" on both sides exceeds 3. This is a Z/3 pigeonhole that needs k = 3 nodes carrying all of the cyclic meridians.
- **No-go (retires "(*)-only nodal commutation" at (L)).** At (L) there are 2 mutual nodes. bb6 run8.log (IPWS, EXACT) exhibits mu=6 classes that pass K1 at both mutual nodes and at D's own node, with image of order 48. These are bb5's first noncommuting L-representation. So the implication "(*) at the mutual nodes => [rho N_C, rho N_D] = 1" is FALSE on (L). Any (L) closure must use the budget (B) or another Keller input, as bb6 s.4 says. The attack-2 plan item "(L): add a local Keller constraint" stands. Lemma NC does not transfer.
- Registry grep ("commutation", "three mutual", "Z/3 cover", "(V) at"): no prior claim. T/46 (cyclic cover of decomposable p) is a different mechanism.

## 6. Non-claims and consumer
- Consumer: FA/14 R7(i) "equal-kappa III* (V) at mu>=9" is excluded at the stated dependence. (L) at mu>=9, nodal III* members, (2,3)/(1,3), k>=3 shared ends, g>=2 equal kappa and row 8c remain OPEN. JC2 remains OPEN.
- Owed: a fresh independent review of s.2 (ZvK in the X-projection plus Reidemeister-Schreier and the node pairing) and s.3. The exact checks in s.4 corroborate s.2. They are not a proof of the group isomorphism.
