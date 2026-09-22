# Review: Lemma K*, Brieskorn forcing, and the end-constellation screen (r2-brieskorn-screen)

| Card | |
|---|---|
| Frozen inputs | Base 4bbd1504, directory untracked. sha256 prefixes: proof.md d8371eb6, screen_ends.py 24d05842, screen.log 8512d626, all_gap.log 3cc69000, braid_cover.g afa55efe, monodromy_h1.sage ce0430b1, compare.log 8214502a. |
| Lemma K* (Sec 1) | INDEPENDENT-PASS-WITH-SCOPE. Needs a one-line wording fix to k_z^1 (see 1). |
| Brieskorn forcing (Sec 2) | INDEPENDENT-PASS-WITH-SCOPE, including the identification (p,q) = (r,s). |
| H_1 table, BAD sets | EXACT-COMPUTATION-SCOPED, confirmed by my own oracle (Fox calculus plus brute-force homomorphisms, no GAP): 66/66 cyclic entries and every all-action list for m <= 6 agree. |
| Screen (Sec 4) | INDEPENDENT-PASS-WITH-SCOPE for the 12 kills. The 7 PASS? entries are now settled as survivors: A_2 m=7 and m=8 pass, m=9 is BAD, and (9) at mu=12 has E=2. Result: 12 killed and 51 survive, with nothing left unknown. |
| Conditional | The L5 split kill (Sec 5) is CONDITIONAL on Sigma/EDGE (gluing-two-branch, AP), which I did not review. The closed form is checked on 66 entries and not proved. It is not load-bearing. |
| Scope | Actual Keller counterexample, finite normalizer X = C^2 ∪ Z. The screen covers split, N=1 end data with coprime (r,s) and the listed mu, and uses only the cyclicity in Cor 6.2. |
| Deps | (B), Theorem A, and Cor 6.2 are IPWS. Lin-Zaidenberg is QC. The unions Sec 1 Seifert-end description (AP) is used only for e_i = 1 when N = 1, which I re-derived (see 3). The branch rule is re-derived here from Theorem A. |
| Exclusion power | Real but small: 12 hypothetical end data die, and neither live residual (irreducible edge M = mu/2, (2,3) h=3 mu=12) is touched. |

## 1. Lemma K* (reconstructed)
- **Local degree.** pi is finite and étale on C^2. Over a generic point of the branch beta near z, the preimages near x are the t_x points of Z_{i,x}, each of multiplicity m_i, plus c_x étale sheets. So d_x = t_x m_i + c_x and exc_z = Σ(d_x − m_i). Summing over z gives exactly the Σ_x term of (B), so (1.1) holds with equality.
- **Step 1 (pigeonhole).** This is valid. Wording fix: k_z^1 must count only Z-points over the branch beta, or the conclusion must name the branch that x lies over. If k_z^1 also counts Z-points over other branches, K* still yields a point with t=1 and c=0, but its germ is the other branch's germ. This does not affect the screen, whose count is Σ_{x over Γ_j} c_x ≥ #BAD.
- **Step 2 (branch rule).** Z is unibranch at x (Theorem A), so Z_{i,x} maps onto a single branch beta. Near x, pi^-1(beta' \ z) lies in C^2, where pi is étale, so the meridians of beta' act trivially on the local orbit O_x. The action therefore factors through the knot group of f. With c_x = 0 and t_x = 1, the meridian is a single m-cycle, and the action is transitive because X is normal and hence locally irreducible. For m ≤ 3, conjugate m-cycles generate Z/m, so (X,x) = {w^m = f}, a normal hypersurface.
- **Step 3.** QHM gives a finite H_1(L_x). Cor 6.2 (IPWS, pi1-lattice) gives that the direct sum over Z_i is cyclic, so each summand is cyclic. Valid.
- **Screen form.** A Z-point with BAD(m,f) needs c_x ≥ 1, so #BAD ≤ exc_z ≤ total excess. Valid.
- **m ≥ 4 correction.** Confirmed: A_2 at m=4 has an S_4 action with H_1 = Z/8, which passes.

## 2. Brieskorn forcing (reconstructed)
- Meridians of Γ_j at smooth points are conjugate to a_j. By the branch rule, two branches at one point have disjoint local supports, which needs 2·supp(a_j) ≤ mu. So supp(a_j) > mu/2 makes Γ_j unibranch everywhere.
- Coprime degrees make t ↦ (p_j,q_j) birational, so the map is a proper bijection A^1 → Γ_j and Γ_j ≅ C. Lin-Zaidenberg then gives Γ_j = φ({x^p = y^q}).
- At infinity, y = x^{s/r}(c + …): the first characteristic exponent already has denominator r, so the knot at infinity is T(r,s). φ induces a proper homeomorphism of the complements, so the groups at infinity are isomorphic. Their centre quotients Z/r * Z/s ≅ Z/p * Z/q (Kurosh) give {p,q} = {r,s}, and r,s ≥ 2 makes the point singular. Valid.

## 3. Applicability to the screen data
- **N = 1 forces e_i = 1.** The peripheral group of K_j at infinity is <c_j f^{k_j}, f>. The component of the tube preimage that holds Z_i's end has size m_i·e_i. With ρ(f) = 1 it is a single meridian cycle of length m_i, so e_i = 1.
- Hence Z_i → Γ_j is bijective, there is one Z-point over z per nontrivial cycle, t_x = 1, and m equals the cycle length.
- The total excess is mu − 1 − Σm_i ≤ mu − 1 − supp(w) = E. The inequality is equality unless some m_i = 1, and in either case E is an upper bound. Only one part can have supp > mu/2.
- My recheck (`recheck_kills.py`, `recheck_kills.log`) parses every datum in screen.log and recomputes E and #BAD from my own BAD sets. It reproduces the 12 kills and 51 survivors with no mismatch.
- The kills rest on BAD(A_2) ∋ 3, 6, BAD(E6) ∋ 3, 4, 6 and E ∈ {0,1}. Four of the kills use A_2 at m=6 alone, and my enumeration confirms all three action types fail there: Z^2, (3,9) and (2,2,4).
- Enumeration completeness (the 63 data) is not needed for the soundness of a kill. I did not re-enumerate the constellations.

## 4. Computations (independent oracle, `oracle_fox.py`)
- **Method.** My own Artin action on the free group builds the knot group. I enumerate every homomorphism with x_1 equal to a fixed m-cycle; each x_k must then be an m-cycle, and transitivity is automatic. The m-sheeted cellular chain complex comes from Fox lifts, with one extra 2-cell lifting x_1^m. Then coker(d2) = H_1 ⊕ Z^{m−1}, read by SNF in sympy. This shares no code with GAP LowIndex/AbelianInvariants or with the Sage monodromy method.
- **All actions, m ≤ 6** (`fox_all_m6.log`), 30 cases: every H_1 multiset agrees with all_gap.log. Examples: A_2 m=6 gives {Z^2, (3,9), (2,2,4)}; E6 m=4 gives {(3,3,3), Z^2, (2,16)}; E6 m=6 gives five types, matching. The BAD sets A_2 {3,6}, A_4 {5}, A_6 {}, E6 {3,4,6}, E8 {3,5,6} and y^3=x^7 {3,6} are confirmed.
- **Cyclic, m = 7..12** (`fox_cyclic_7_12.log`): all 36 entries agree with the table, including E6 m=12 = Z^6 and y^3=x^7 m=7 = (Z/3)^6.
- **New, A_2 at m = 7, 8, 9** (`fox_a2_m7_9.log`):
  - m=7: cyclic 0 passes; PSL(2,7) gives (2,14), which is non-cyclic.
  - m=8: Z/3, Z/48, Z/48, all of which pass.
  - m=9: (2,2), (2,2,2,6), Z^2+3 and (3,27), all of which fail, so BAD.
  - Hence (7), (7,2), (8), (8,2), (2/7) and (2/8) pass, and (9) survives (1 BAD ≤ E = 2).
- **Card count.** The card says 5 PASS?, but section 4 lists 7 (5 with h=1 and 2 with h=2). Fix the card.

## 5. Controls
- **Punctured plane.** (B) gains χ(S') = 0, so the excess grows by one and the pigeonhole loses a point. Cor 6.2's rank step fails (H_1(U) = Z). This is the correct failing line.
- **C3.** Steps 2 and 3 need plane-curve germs, knot groups, 3-manifold links and Cor 6.2 (U ≃ C^2). None exists for 3-fold normalizer germs, so this is the dimension-two input.
- **RK factory and Vitushkin.** These have no (B) and no Theorem A, and the Vitushkin case also has no Lin-Zaidenberg. Correct.
- **Whitney cusp.** exc = k = 1, so the hypothesis fails. Correct.
- **Briançon and Hénon.** Vacuous, since there is no mate or S_F is empty.
- **B_4 edge covers.** Undecided, as the author says.
- No control satisfies all the hypotheses (plane source, Keller mate, QHM normalizer) while escaping the conclusion.

## 6. Requested fixes (non-blocking)
1. Restrict k_z^1 to Z-points over beta.
2. Change the card's "5 PASS?" to 7, or to 0 once this review's m=7..9 data are adopted.
3. Mark the L5 kill CONDITIONAL on Sigma/EDGE.
4. The closed form looks like a special case of known Brieskorn-manifold homology formulas, but I did not check the literature, so it stays ECS on 66 entries.
