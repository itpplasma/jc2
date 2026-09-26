# The (2,3), h=3, mu=12 end survivor dies at every position: the Keller image is abelian

| Card | |
|---|---|
| Task | Decide the last open configuration of the unions/ Theorem S survivor ((2,3), h=3, mu=12; meridians 6 1^6, 3 1^9, 2 1^10; excess 0): S = three nodal (2,3) cubics, optionally Gamma_3 with a cyclic A_2 cusp. |
| Verdict | **No rho survives. No counterexample.** Every rho: pi_1(C^2 - S) -> S_12 that obeys the local rules has abelian image (nodal case) or a central Gamma_1 meridian (cusp case). A transitive group cannot contain a nontrivial abelian-regular or central element with a fixed point, and the 6-cycle has 6 fixed points. T1, T2 and T3 are never reached. |
| Theorem P (ECS) | At generic position, G = pi_1(C^2 - S) = Z^3 with the meridian of Gamma_j equal to e_j. In the cusp variant, G = Z^2 x B_3, with the Gamma_1 and Gamma_2 meridians central. |
| Theorem D (AP) | Uniform over **all** positions and all members with distinct kappa_j: for a degenerate S_0, rho factors through G of a nearby generic S_t. |
| Kill map | Generic nodal: G abelian. Generic cusp: m_1 central. Degenerate: branch rule plus excess 0 give abelian local images, and van Kampen pushes rho to G_t. |
| Oracles | Two projections (6 and 9 strands) give independent ZvK presentations. Each simplifies in GAP to Z^3, with low-index counts 1, 7, 13, 35, 31 (those of Z^3). A second random generic triple also gives Z^3. The cusp variant gives Z^2 x B_3, which reproduces the known cuspidal cubic group. |
| Extra evidence | Two degenerate positions were computed. In deg1, Gamma_3 passes through the Gamma_1 node. In tan23, Gamma_3 passes through the Gamma_2 node and is tangent to one of its branches. Both give Z^3. |
| T2 | T2 is automatic under the branch rule: sum n_p = 0+6+8+18+24+42 = 98 = 1+97. It never discriminates here. |
| Status | AUTHOR-PROOF (Theorem D, main theorem) plus EXACT-COMPUTATION-SCOPED (Theorem P). No review. |
| Inputs | Branch rule (unions-realize Section 1, AP; source Theorem A); excess 0 (unions Theorem S, from (B) and Lemma 1, IPWS-scope); Gamma_1 and Gamma_2 cusp exclusion (unions-realize Section 6, AP, uses Cor 6.2); standard equisingular triviality (QUOTED, not re-read). |
| Base | 4bbd1504 (origin/main now 22ae9893; no overlap). No git writes. Only this directory was written. |
| Reproduce | `./run_all.sh > computations.log` (Sage 10.9 with sirocco, GAP 4). Every step takes under 5 s. |

## 1. Setting

Gamma_j = (p_j(t), q_j(t)) with deg p_j = 2 and deg q_j = 3. After t -> t + c, p_j = a t^2 + c. The curve is nodal iff q_j has a nonzero linear term in that normal form, and it is an A_2 cusp otherwise. The leading invariant is kappa_j = lc(q_j)^2 / lc(p_j)^3, and the kappa_j are pairwise distinct. Then I(Gamma_i, Gamma_j) = 6 in C^2: the pullback has degree 6 with leading coefficient lc(q_i)^2 - kappa_j lc(p_i)^3, which is nonzero. At infinity, the weighted leading form prod_j (y^2 - kappa_j x^3) is reduced for every member.

From unions/ Theorem S: mu = 12, N = 1, one missing curve Z_j over each Gamma_j with e_j = 1, excess 0 (so d_x = m_{i(x)} at every Z-point), and rho transitive (F6). By Lemma 1, every meridian of Gamma_1 is a 6-cycle with 6 fixed points. unions-realize Section 6 already excludes cusps on Gamma_1 and Gamma_2.

## 2. Theorem P (computation)

Representatives were found by `pick.sage` with a census check. The singular scheme has length 21 at 21 points: 3 self-nodes and 18 transverse mutual nodes, with no triple points.

    gen : (-t^2, 3t^3-2t^2+t+1), (-t^2-3, t^3-t-1), (t^2-1, t^3+t^2+3t)    kappa = -9, -1, 1
    gen2: (2t^2+1, t^3+2t^2-t+3), (t^2-2, 3t^3-t^2+2t-1), (-t^2+2, 2t^3+t+2)
    cusp: gen with Gamma_3 = (t^2-1, t^3+t^2)   (A_2 at (-1,0); length 22 at 21 points)

The braid monodromy comes from Sage's `braid_monodromy` with sirocco certified paths (`bm.sage`). The ZvK relations x_i^b = x_i were built by `zvk.sage` with free reduction. The substitution action was checked against Sage's right action on s_1 and on s_1 s_2^-1 s_3 s_2. Sage's own `fundamental_group_from_braid_mon` did not finish within 120 s, so its result is not used. GAP (`check_G.g`) computed H_1, `IsomorphismSimplifiedFpGroup` and LowIndex(5), and mapped each fibre meridian into the simplified group.

- gen: 6 strands and 22 braids. The simplified group is <f1,f2,f4 | all commutators> = Z^3. Both strands of each component map to one generator. The subgroup counts are [1,7,13,35,31].
- gen with (x,y) -> (x+y/7, y): 9 strands and 27 braids, a separate presentation. It also gives Z^3 with the same counts, and each component's 3 strands map to one generator.
- gen2: Z^3.
- cusp: <f1,f2,f4,f6 | f2 and f4 central, f1 f6 f1 = f6 f1 f6> = Z^2 x B_3. The Gamma_1 strands map to f4 and the Gamma_2 strands to f2, both central. The Gamma_3 strands map to f1 and f6. The subgroup counts are [1,7,14,37,32].

Local meridians: in an abelian G, every local meridian at every self-node and mutual node equals its component generator e_j, so no word extraction is needed. In the cusp variant, every Gamma_1 or Gamma_2 local meridian equals f4 or f2, and the cusp's two local meridians are conjugates of f1.

Consistency: the marked product Z x Z x Z of torsion note 32 (AP) predicts the same answer. Note 04 records the single nodal cubic group Z and the cuspidal group B_3.

## 3. The kill at generic position

**Lemma 0.** Let Q <= Sym(Omega) be transitive and let g be in Q. If g is central in Q, or Q is abelian, then g = 1 or g has no fixed point. *Proof.* Fix(g) is Q-invariant because g commutes with Q. By transitivity it is empty or all of Omega. QED.

Nodal generic: rho(G) is abelian and transitive, and rho(m_1) is a 6-cycle with fixed points, which is a contradiction. Cusp generic: rho(m_1) = rho(f4) is central in the transitive group rho(G), which is again a contradiction. So the set of rho is **empty** before any pruning. The step (2) enumeration has 0 elements, and no T1/T3 computation exists to run.

By equisingular triviality, the result holds on all of the generic locus. P° (21 nodes, transverse, distinct kappa) is Zariski-open and nonempty in the irreducible parameter space C^21, hence connected. Along P° the 21 nodes move continuously and the end is constant (reduced weighted leading form). By Thom's isotopy lemma, (C^2, S) is locally trivial over P°, so G = Z^3 on all of P°. The same holds in the cusp stratum with Z^2 x B_3. (Standard; QUOTED. Two independent representatives agree.)

## 4. Theorem D (every position)

**Theorem D.** Let S_0 = Gamma_1 u Gamma_2 u Gamma_3. Gamma_1 and Gamma_2 are nodal (2,3) curves, Gamma_3 is nodal or cuspidal, the kappa_j are distinct, and the relative position is arbitrary (tangencies of any order, triple points, curves through nodes or the cusp). Then every rho with the survivor's meridian classes that obeys the branch rule and excess 0 at every point has abelian image (nodal case) or central rho(m_1) (cusp case). So no such rho is transitive.

*Proof.* (a) *Local images.* Let p be a singular point of S_0, B_p a Milnor ball, L_p = pi_1(dB_p - S_0), and O an L_p-orbit. By the branch rule, at most one branch beta through p has meridians moving points of O. The meridians of the other branches act trivially on O, so the action on O factors through L_p / <<other meridians>> = pi_1(B_p - beta). If beta is smooth this group is Z. If beta is the A_2 cusp of Gamma_3 and acts nontrivially, then O is a Z_3-point with |O| = d_x = m_3 = 2 by excess 0, so the image is in S_2. In both cases rho(L_p) lies in a product of cyclic groups, so it is abelian. Conjugate meridians of the same branch therefore have equal images, and rho|L_p = psi_p o ab with ab: L_p -> H_1(L_p) = Z^{branches at p}.

(b) *Deformation.* P is irreducible and P° is dense in it, so take S_t in P° (or in the cusp stratum's generic locus) arbitrarily close to S_0. Deform within the nodal or cusp family, so every node and the cusp persist. Choose R so that all S_s are transverse to the weighted spheres of radius >= R, which works because the reduced leading form is fixed. Thom isotopy gives (C^2 - U B_p, S_t) = (C^2 - U B_p, S_0). Hence G_0 = pi_1(E) with E = C^2 - (S_0 u U B_p), since each B_p - S_0 is a cone over dB_p - S_0. Van Kampen gives G_t = G_0 *_{L_p} pi_1(B_p - S_t), iterated over p. Each branch of S_0 at p becomes exactly one irreducible piece of S_t n B_p: a smooth disc, a disc of a persisting node, or the persisting cusp. So H_1(B_p - S_t) = Z^{branches} and H_1(L_p) -> H_1(B_p - S_t) is an isomorphism on meridians.

(c) Define rho_t = rho on G_0 and psi_p o ab on pi_1(B_p - S_t). These agree on L_p by (a) and (b), so rho_t: G_t -> S_12 is well defined. It has the same image, because psi_p(Z^r) = rho(L_p) is contained in rho(G_0). Apply Lemma 0 to G_t = Z^3, or to Z^2 x B_3 where m_1 maps to the central f4. QED.

Remarks. (i) For nodal components, (a) uses only the branch rule, since all branches are smooth. Excess 0 enters only at the cusp. (ii) Some positions are already excluded locally: any curve through the Gamma_1 node (the supports would be 6+6+k > 12), such as deg1. The examples deg1 and tan23 show that G itself stays Z^3 there, so Theorem D is needed only in principle.

## 5. Where each step fails on the controls

- **Punctured-plane pairs.** Lemma 0 needs a meridian with a fixed point. That comes from Lemma 1 via (B), and it fails there: chi(S') = 0 raises the budget to mu, so meridians may be fixed-point-free, and regular abelian images (cyclic covers) are allowed. The cusp step (a) also loses excess 0. The G computations and the branch rule are topological and local, so they survive, correctly without a contradiction.
- **Vitushkin.** Theorem A and (B) are unavailable, so the branch rule, the fixed point and excess 0 all lose their source.
- **Briançon.** There is no mate and no rho, so the result is vacuous.
- **C3 control.** The argument uses pi_1 of plane-curve complements and surface-germ branch rules. It has no three-dimensional analogue, and it claims none.

The decisive two-dimensional property is that pi_1(C^2 - S) of three (2,3) cubics is abelian (Zariski-type), and that degeneration can only add local relators which the branch rule makes abelian.

## 6. Scope, gaps, consequences

- **Closed.** The (2,3) h=3 mu=12 end survivor has no finite-distance realization. The (3,4) h=2 mu=10 survivor was closed by unions-realize Theorem K. Both explicit Theorem S survivors are therefore dead, pending review.
- **Inputs to review.** The branch rule and its Theorem A source (unions-realize Section 1). unions-realize Section 6's exclusion of cusps on Gamma_1 and Gamma_2 (Cor 6.2). The standard topology in Section 3 and Section 4(b): equisingular triviality and uniform transversality at infinity for a reduced weighted leading form.
- **Generalization (not claimed, cheap next test).** Section 4 used only three facts: G_generic has a central or abelian image of some meridian, every component is nodal (or cyclic-cusp), and Lemma 1 gives fixed points. It therefore kills every Keller rho over any union of h nodal (2,3) curves with distinct kappa, for every mu, once G_generic = Z^h is established. Note 32's marked product asserts this (AP). One computation for each h = 2, 4 would confirm it.
- **Not done.** The enumeration of rho into S_12 was not run, because it is empty by Lemma 0. The T1 and T3 tests have nothing to test.
