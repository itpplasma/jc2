# Retained source components over an irreducible S_F: degrees e_D, node punctures, and the cycle-loop test

Card (Opus frontier author, 23 Sep 2026, base 56129efc; writes only this directory)
- Claim: (E) For each component D of Sigma = F^{-1}(Gamma), D~ -> A^1 is etale of degree e_D, and chi(D~) = e_D - m_D <= 1. Here m_D counts escaping D-sheets over finite points. Summed over D, this is exactly Theorem Sigma / C/284 (4.2), with no new global content. (N) At an ordinary node, every puncture of D~ over a node-branch point has ramification e_P = m_i of the Z-curve it enters. So a component with e_D = 1 escapes at no node (when all m_i >= 2 there). (P) If the C/284 sheet s lies on D with e_D = 1, then D~ = A^1, and l_p(s) = s iff D keeps the identification at p. This is automatic when n_p = 2d-mu = 1. DECISION (b): (B)+RH+chi(A^2)=1 do NOT force e_D = 1. A single retained component of degree d >= 2 satisfies every identity (profile section 4), and the B_4 model cover has e_D = 2.
- Status: (E),(N),(P) AUTHOR-PROOF (unreviewed). The decision is an exact arithmetic obstruction, not a realization. Checks: EXACT-COMPUTATION-SCOPED (check_controls.py, check_b4_profile.py).
- Depends on: C/284 Thm 4.1, (3.1), (4.2) and the tube-transport Lemma (IPWS via C/285); C31, C126; Lemma P (r2-r5, AP); Theorem A/(B) (genus-drop, AP); gluing-two-branch Thm Sigma (AP).
- Novelty: gluing-two-branch sect.2(c) applies RH to the whole curve Abar~ -> Gtilde. The per-component split, the node-puncture index (N) and the loop criterion (P) are not in the repository (grep e_D, longitude, "component D of").
- The task's implication is FALSE as stated. Its step "both whiskers transport to the same point of D, crossing the source node x" needs nu_D(t_1) = nu_D(t_j). With e_D = 1 this can fail: D may pass through two different points of F^{-1}(p), or escape to Z.
- Controls (failing line): Fold cusp W: e_D = 1, D~ = C*, m_D = 1. (P) fails at "s in Fix K_cusp", because (4.2) fails (n_1 = 0, chi(source) = 0). PP: d = 0, so there is no D; fails at (4.2). RK D_4: the components over the C*-branch curve have e_D = 1 and m_D = 0 (exact), yet rho is transitive. It fails at the hypotheses (S_G reducible, Gamma~ = C*, Omega != A^2), so Lemma P and (4.2) are unavailable. C3: no plane curve, no D~ -> A^1; fails at (E). Cross-control (iv): (P) uses the source components and (4.2), so it says nothing about immersed curves. With k = 0, (4.2) forces d = 1 and n_node = 2-mu < 0 before (P) is reached. Briancon: no mate, so no Sigma. Henon: mu = 1.
- First gap: show that the C/284 sheet (or some sheet in R ∩ ⋂Fix K_i) lies on a component with e_D = 1, or else exclude the one-component profile of degree d >= 2 by source data beyond counting. When n_p >= 2 we also need nu_D(t_1) = nu_D(t_2).
- Bypass: NO. Gen_P is replaced by the source statement "e_D = 1 for the C/284 sheet (+ node identification if n_p >= 2)". It is bypassed only where that holds; in the regime mu = 2d-1 with all m_i >= 2 over nodes, e_D = 1 already gives exclusion.

## 1. Setting

F is a Keller map with S_F = Gamma irreducible and normalization nu: A^1 -> Gamma. The finite singularities are N ordinary nodes and k unibranch points y_i (C/284 profile); sections 2 and 3 also hold for general multibranch p with r_p branches. pi: Y -> A^2 is the finite normalization, X = A^2 = Y \ Z, and Z = ⊔Z_i with Z_i ≅ A^1 and generic index m_i (Theorem A). d = |R| is the number of retained sheets over Gamma°, and n_p = #F^{-1}(p). Sigma = F^{-1}(Gamma) ⊂ X has components D. The tube group is Gamma_T = im pi_1(P_T), with P_T the normal circle bundle over Gamma° (C/284 sect.2).

## 2. Lemma E (degrees), AUTHOR-PROOF

(i) F|_D lifts to D~ -> A^1 = Gamma~ because D~ is normal and D~ -> Gamma is dominant. The lift is etale: F is a local isomorphism, so each branch of D at x maps isomorphically onto a branch of Gamma at F(x). Let e_D be the degree of the extension to the smooth completion \bar D~ -> P^1.
(ii) D° = D ∩ F^{-1}(Gamma°) is connected (D irreducible minus finitely many points). By C31 and the C/284 transport lemma, the components D correspond one-to-one to the Gamma_T-orbits on R, and e_D is the size of the orbit. So sum_D e_D = d.
(iii) RH on \bar D~ -> P^1 (ramified only at punctures Q): chi(D~) = chi(\bar D~) - #Q = 2e_D - sum_Q e_Q = e_D - m_D, since the e_Q over ∞ sum to e_D; m_D = sum of e_Q over the finite punctures. So m_D >= e_D - 1, with equality iff D~ ≅ A^1.
(iv) Near a branch t of Gamma at p, the n_p points of F^{-1}(p) each carry exactly one retained sheet (the germ of Sigma at x is isomorphic to (Gamma,p)). The other d - n_p sheets converge in Y to Z. So sum_D m_D = sum_p r_p(d - n_p). Using chi(Sigma) = sum chi(D~) - sum_p n_p(r_p - 1) and chi(Sigma) = 1 - mu·chi(A^2 \ Gamma) = 1 - mu·sum(r_p - 1):
    sum_p [n_p - r_p d + mu(r_p - 1)] = 1 - d,
which is Theorem Sigma (sum Delta_p = d - 1). For nodes and unibranch points it is C126 plus (4.2). So the per-component inequality in (iii) is the ONLY new information. The identity gives
    sum_D chi(D~) = 1 - (mu-d)·sum_p r_p(r_p-1) - sum_p (r_p-1)Delta_p = 1 - 2N(mu-d)   (nodes + unibranch).   (E1)
Where chi(A^2)=1 enters: only in (iv), through chi(source) = 1.

## 3. Lemma N (node punctures) and Proposition P, AUTHOR-PROOF

**Lemma N.** Let p be an ordinary node with branch meridians gamma_1, gamma_2, the tube-whiskered gamma_1 = m (Lemma T), and local group Z^2. Take a retained D-sheet sigma over branch 1 that escapes to y ∈ Z. Then the local orbit O_y contains no Z-sheet over branch 1, and gamma_1 acts trivially on O_y. The germ Z_y maps onto branch 2 with m_{i(y)} = d_y = |O_y|, and the D~-puncture over t_1 has e_P = m_{i(y)}.
Proof. gamma_1 fixes sigma. Z^2 acts transitively and abelianly on O_y, so all stabilizers coincide, and gamma_1 is trivial on O_y. The tube longitude of branch 1 is gamma_2·gamma_1^a in H_1 of the Hopf-link complement (linking number 1 with branch 2). It acts on O_y as a d_y-cycle. It is a Gamma_T element, so it preserves R (C/284 lemma). Hence all of O_y is retained over branch 1, and Z_y does not lie over branch 1. So (Y,y) is the cyclic cover branched along branch 2, of degree d_y = m_i. The D-sheets near t_1 at P are cycled by the local loop around t_1, which is this longitude, so e_P = d_y. QED
Corollary. e_D >= e_P. So a component with e_D = 1 has no puncture over any node-branch point unless it enters a Z_i with m_i = 1.

**Proposition P.** Let s ∈ R ∩ ⋂_i Fix(rho K_i) be the C/284 sheet (same tube frame) and let D ∋ s. Assume e_D = 1 and that m_i >= 2 for every Z_i meeting \bar D over a node. Then:
(a) D~ = A^1, and F|_D : D -> Gamma is finite and birational. Proof: e_D = 1 means D has exactly one sheet over each point of Gamma°, and the tube whisker tau_i carries s to it. s ∈ Fix K_i means that sheet is a local-degree-one point over y_i, i.e. it lies in X (by (3.1)). So D has no puncture over any t_{y_i}, and by Lemma N none over node branches. Then m_D = 0 and chi(D~) = 1 by (iii).
(b) For a node p with D-points x_j := nu_D(t_j) ∈ F^{-1}(p): l_p(s) = s iff x_1 = x_2. Proof: lift tau_{p,2} from s; it ends in the inverse ball U_{x_2}, near branch 2. The arc in F_p stays in U_{x_2} (F is an isomorphism there) and ends near the Sigma-branch at x_2 over branch 1, on some component D'. Then tau_{p,1}^{-1} returns to a D'-sheet. If D' = D, injectivity of D~ -> A^1 forces x_2 = nu_D(t_1) = x_1. Conversely, x_1 = x_2 closes the loop at s. (Same argument for r_p >= 3 and l_{p,j}.)
(c) If n_p = 2d - mu = 1 at every node, then x_1 = x_2 = the unique point, so G = <m, K_i, l_p> fixes s. That contradicts transitivity (mu > 1). Such S_F is EXCLUDED in the sub-case "C/284 sheet on an e_D = 1 component".
Scope: (P) is conditional on e_D = 1, which is not proved. The counting can never supply it (section 4).

## 4. Decision: (B)+RH+Euler do not force e_D = 1 (exact obstruction)

**One-component profile.** Given any Keller-consistent numerical datum (mu, d, N, k, n_i, m_i) with d >= 2, put all of R into ONE Gamma_T-orbit (e_D = d). The only constraints on D are then: RH for a degree-d cover of P^1 branched over the 2N node-branch points, the k unibranch points and ∞; n_p unramified X-points over each branch point; escaping cycles of length m_i at node branches (Lemma N); and chi(D~) = e_D - m_D. By (iv) these add up to (E1) automatically. So (E1), (4.2), Sigma, (B) and RH never exclude it.
Explicit instance (L5-type singularity profile N = 2, k = 2, i.e. the Gen_3 curve L5 = (t^3-3t, t^5-5/2 t^4+5t^2-5t)): mu = 5, d = 3, n_node = 1, (n_1,n_2) = (2,2), one Z_1 with m = 2 and f = 1.
- Checks: (4.2) gives 2+2 = (2-1)·3+1. Sigma: Delta_i = 5-2-2 = 1 each, sum 2 = d-1. (B): 4 = 2+1+1.
- D: the node-branch monodromies (12),(12),(23),(23) in S_3 are transitive with product 1. So ∞ is unramified and RH gives g = 0. The punctures are 4 at node branches (e = 2), 1 at each cusp (e = 1), and 3 over ∞, so chi(D~) = 2-9 = -7 = 1 - 2N(mu-d).
- check_b4_profile.py (ii) recomputes this.
Nothing in this datum distinguishes e_D = 1 from e_D = 3. The C/284 sheet exists by the union bound, but its component has degree 3, and (P) never starts. This is an arithmetic obstruction, not a realization; mu = 5 is not claimed realizable.
**Mechanism.** chi(D~) <= 1 bounds m_D from below, never e_D from above. Lemma N pushes the other way: every node escape FORCES e_D >= m_i >= 2. By (iv), each node branch has mu - d >= 1 escaping sheets (since pi(Z) = Gamma, M = mu - d >= 1), so the components carrying them have e_D >= 2. The count leaves room for an e_D = 1 component only among the n_p X-sheets at each node.

## 5. Tests on model data (which step uses the Keller source)

**B_4 = (t^3-3t, t^4-2t^2), cover 1 of pi1-lattice (mu = 4, the reviewed S_4 image).** Meridian m = (34), so R = {1,2} and d = 2. Node <(34),(12)> has orbits {1,2},{3,4} and n_node = 0. Cusp <(34),(23)>: n = 1, and sheet 2 escapes into the orbit {2,3,4}. Cusp <(23),(12)>: n = 1; in its own local frame the retained set is Fix((12)) = {3,4}, sheet 4 stays and sheet 3 escapes into {1,2,3}.
The node's second meridian is a transposition disjoint from m (conjugation-invariant, so frame-free). By Lemma N the branch-1 longitude acts on R as that transposition and swaps 1,2. So there is ONE component with e_D = 2, m_D = 2·2+1+1 = 6, chi(D~) = -4, g = 0 (double cover branched at the two node-branch points).
Keller-free steps: (E)(i)-(iii), Lemma N and the orbit data hold on the model. Keller step: (E1) predicts 1 - 2N(mu-d) = -3 but the model gives -4. This is the known "fails Sigma by one" (gluing-two-branch sect.5). Also there is no C/284 sheet: the tube-whiskered cusp groups generate G (r3 (d)). So B_4 tests nothing positive for (P). It confirms that e_D >= 2 is the generic behaviour once a node carries escapes.
**Gen_3 curve.** For L5-type data (section 4): (P)(c) applies whenever the C/284 sheet has e_D = 1, because n_node = 1. The obstruction is exactly the e_D = 3 profile. No rho data for L5 is used; the r3 exclusion of L5 is independent.

## 6. Controls (each fails on the named line)

- Fold cusp W = (z^3+wz, w) on C^2 \ {3z^2+w = 0} (chi = 0): Sigma = D = {(-2z,-3z^2), z != 0}, and W(-2z,-3z^2) = W(z,-3z^2) is exact (check_controls.py). So e_D = 1, D~ = C*, and m_D = 1 over the cusp. (E1) with chi(source) = 0 gives sum chi = 0 (correct). (P)(a) FAILS at "s ∈ Fix K_cusp": n_1 = 0, because (4.2) needs chi(source) = 1. So an e_D = 1 component alone does not give a fixed sheet. This is why (P) must use the C/284 sheet.
- PP u = z^m+w^2+w^3, v = w on C* x C: F^{-1}(S) ⊂ {z = 0}, which is not in the source, so d = 0 and there is no D. With no singular points, the source-Euler identity reads 0 = d - chi(source), so d = 0 on C* x C, whereas the Keller form (chi = 1) would need d = 1. So it fails at (4.2) before (E) says anything.
- RK D_4 control G = tau_2∘(x+y^2,y)∘tau_2, Jac = 1 (exact). S_G ⊇ {16 s t^4 = 1} ≅ C*. The components D± = {y = ±i√2 x^2} map by x -> t = ±i√2/(2x), bijectively (exact). So e_D = 1, m_D = 0, D~ ≅ Gamma~ = C*, and still rho is transitive (D_4). The sheets are moved by the meridian of the other component {s = 0}. It fails at the hypotheses of Lemma P and (4.2): S_G is reducible, Gamma~ is not A^1, and chi(Omega) != 1. An argument "e_D = 1 ⇒ intransitive" without Lemma P's generator list would prove too much here.
- C3 control (docs/control-normalization.md): the non-proper locus is a surface, there is no branch-curve normalization A^1, and the (E)(i) lift does not exist. Fails at (E).
- Cross-control (iv) (nodal immersed curves, nonabelian G): (P) uses source components and (4.2). With k = 0, (4.2) reads 1 = d, and then n_node = 2 - mu < 0. So nodal-only S_F never reaches (P), and nothing is claimed about G being abelian. Curve data + H_1 is not used.
- Briancon: no Keller mate, so no Sigma. Henon: mu = 1, S_F empty.

## 7. Where this leaves Gen_P and next step

Exact reduction (new, AUTHOR-PROOF): for irreducible S_F with nodes + unibranch points and all m_i >= 2 over nodes, a C/284 sheet on an e_D = 1 component excludes S_F whenever n_node = 1. In general it reduces Gen_P to nu_D(t_1) = nu_D(t_2) at the nodes with n_p >= 2.
Open alternative: every C/284 sheet lies on components of degree >= 2. Candidate source-side inputs, none tried here:
(1) D~ has genus 0 and one-place-type data at ∞ inherited from Gamma (Chau (C): degree/pole data constant). This may bound the ramification of \bar D~ -> P^1 over ∞.
(2) Intersections D·D' in the source plane: all components are affine plane curves, and their intersections are exactly the Sigma-nodes at the n_p points. Compare this with Bezout / Abhyankar-Moh for the polynomial curve D in (P)(a).
(3) Refining the union bound in C/284 to count sheets per Gamma_T-orbit. That needs K_i-fixed sets distributed over orbits, which is exactly the missing information.
Files: proof.md, check_controls.py (fold and RK exact), check_b4_profile.py (B_4 cover-1 orbits and the L5-type profile).
