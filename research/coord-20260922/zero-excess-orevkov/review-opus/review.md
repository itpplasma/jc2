# Review: zero excess + abelian Orevkov quotient (zero-excess-orevkov/proof.md)

| Card | |
|---|---|
| Object | `zero-excess-orevkov/proof.md` sha256 `d1f221db633370ac...`, committed in 22ae9893 (= base); unions/proof.md `aa310c1d...` |
| Lemma 2, Lemma 3, Theorem 1 | INDEPENDENT-PASS-WITH-SCOPE (given (B), Theorem A, Orevkov 5.2) |
| Application (2,3), h=3, mu=12 | INDEPENDENT-PASS-WITH-SCOPE: needs only E=0 and S_F = the (2,3)^3 union with distinct kappa |
| Lemmas 4, 5; Theorem 2 | Lemma 4, Lemma 5: IPWS. Theorem 2: CONDITIONAL, only at the step c_j >= 1 (the Chau no-A^1 import, not audited here) |
| Application (3,4), h=2, mu=10 | INDEPENDENT-PASS-WITH-SCOPE: Chau is not needed (Abhyankar-Moh-Suzuki, 3 does not divide 4); k_2 = 2 needs unions (E4) clause 2 |
| Lemma 6 + A_2 | IPWS. Oracle `check_a2_knot.py`: H_1 = Z/3, [K] = 0, lk(K,.) = 0. Lemma 6 is redundant with Orevkov 5.2 (see §5) |
| Imports checked at source | Orevkov 1987 Lemma 5.2 (PDF pp. 8-9): QUOTED-CHECKED. Neumann-Norbury math/0110286v1 Thm 2, Thm 5.2, Prop 5.5, Cor 5.7, §1 remark: QUOTED-CHECKED |
| First bad bridge | None in the reviewed items. Only defects are wording (§6) and the unaudited Chau import |
| Reviewer | Fresh Opus reviewer, not the author, no subagents, no git writes. NN PDF sha256 `9754547840d422d8...` |

## 1. Lemma 2 and Theorem 1

**(i) Branching only over C_x.** Take U_x to be the component of pi^{-1}(B_p) that contains x. pi is etale on X \ Z = A^2 (Keller). Z_i is unibranch at x and the Z_i are pairwise disjoint (Theorem A), so Z ∩ U_x is one irreducible germ, and its image is the single branch C_x. Other branches D of S_F through p have preimages in U_x, but those preimages lie in A^2, where pi is etale. So pi restricted to U_x \ pi^{-1}(C_x) is proper and a local homeomorphism, hence a finite covering of B_p \ C_x. That set is connected because X is normal. So the x-orbit action of G_p factors through pi_1(B_p \ C_x). If C_x is smooth, this group is Z. The claim holds even when other S_F branches pass through p.
**Orevkov 5.2 at the source.** Hypothesis: x in the Stein model, x != infinity, x on l* = pi(l), and mu_x f* = mu_l f*. Conclusion: f* o pi restricted to U ∩ l is a nonsingular embedding. That means the image branch is smooth and r_x = 1. The import (3) matches this. Two things were not re-audited: its proof, which uses Orevkov Lemma 2.1 (a linear resolution chain), and the Stein-model = finite-normalization comparison. Both stay as recorded in the heavy-missing note §4. Since E=0 gives d_x = m_i at every x in Z, every C_x is smooth.
**(ii) Abelian as a quotient of G_p.** A permutation of the fibre is determined by its restrictions to the rho(G_p)-orbits, so rho(G_p) embeds in the product over x in pi^{-1}(p) of the orbit images. Source points give trivial factors, and Z-points give cyclic factors. So rho(G_p) is abelian and rho([G_p,G_p]) = [rho G_p, rho G_p] = 1. The embedding of G_p depends on a path, which changes it by conjugation. The normal closure absorbs this. So rho factors through O(S_F). **PASS.**
**Theorem 1.** At a generic q on Gamma_j, every Z-point gives one m_i-cycle and every A^2-point is fixed. By (2), Σ m_i nu_i <= mu-1, so each component meridian fixes a sheet. In a transitive abelian group all point stabilisers coincide (Lemma 3). So every meridian is trivial, and so are its conjugates. Meridians normally generate pi_1(C^2 \ S_F), so rho = 1, which contradicts transitivity since mu > 1. **PASS.** The argument is specific to dimension 2: Orevkov 5.2 is a statement about a normal surface over a plane curve, and O is a plane-curve-complement quotient. The 3D control does not carry either input.

## 2. Neumann-Norbury: the exact hypotheses, and the (2,3)^3 end

- **Definitions (§1).** O(Sigma) = G/N, where N is the normal closure of the images of [G_p,G_p] over singular p. This is exactly the proof's O(S). A polynomially parametrised curve is a reduced curve whose irreducible components are images of polynomial maps C -> C^2. Each component therefore has one place at infinity. NN §1 remarks explicitly that the closure of the set of non-generic regular values of a polynomial self-map of C^2 is such a curve.
- **Theorem 2 (precise form Thm 5.2).** If d_n >= p_1 q_2 ... q_n - 1 on every component path of the splice diagram at infinity, then the moduli space of such curves with that link is connected and O(Sigma) is abelian. The proof uses LCP invariance (Thm 1; parametrised deformations are automatically LCP), connectedness, and an immersion representative (Lemma 5.4 + Nori).
- **What the statement does not require.** No nodality: O is abelian for arbitrary affine singularities, while the full G stays unconstrained. No transversality. No global coprimality.
- **Reducible links (§5.1).** When components share an initial cabling, their initial coefficients are equated and nothing more is imposed.
- **Positive braid (Prop 5.5).** The criterion is d_n > p_1 q_2 ... q_n along each path, with the projection convention deg x > deg y. This is strictly stronger than (M). Cor 5.7 gives connectedness, and §5.3 (Thms 5.9-5.10) gives an explicit proof that O is abelian. NN §1 attributes "positive braid at infinity => O abelian, for any curve" to Orevkov [17]. The bibliography page was not extracted.
- **Application to the (2,3)^3 end.** Three (2,3) components with m'=1 and pairwise distinct kappa_j = b_j^2/a_j^3 separate at the single (2,3) node, with three arrows. Each path has n=1 and d_1 = p_1+q_1 = 5 > p_1 = 3 (and > 2). So both (M) and positivity hold. The moduli space is the Zariski-open set {kappa_i != kappa_j} inside a product of irreducible parameter spaces, which is connected. The link is the union of three regular fibres of the (2,3) Seifert fibration, i.e. the positive torus link T(6,9) = closure of (σ_1...σ_5)^9, as claimed. Hence **O(S_F) is abelian: PASS.** Only the (M) route is needed, so the positive-braid orientation convention does not matter.
- **(iii) E=0.** The meridian cycles have pairwise distinct lengths 6, 3, 2, and a single Z_i contributes cycles of only one length (m_i). So they come from three distinct Z_i, and (1) gives 11 <= Σ m_i = 11 - E, hence E=0. N=1 is used only to read ā_j as the meridian types. **PASS.**
- **Scope.** This excludes every Keller map whose S_F is that union and has Σ m_i = mu-1. It does not realise the end, and it asserts nothing about positive E.

## 3. Lemmas 4, 5, Theorem 2

- **Lemma 4.** Z~_i -> Gamma~_j is a nonconstant polynomial, hence surjective. So each normalization point with a singular image branch has at least one x in each Z_i over Gamma_j. The image of the germ of Z_i at x is that branch, and the contrapositive of 5.2 gives d_x >= m_i + 1. Distinct pairs (i, x) give distinct terms of E. **PASS.**
- **Lemma 5.** Let x be in Z_i. By §1(i), the meridian of any branch other than C_x is null-homotopic in B_p \ C_x, so it fixes the whole x-orbit. Source orbits are fixed points. So no sheet is moved by the local meridians of two distinct branches. This needs no hypothesis on E. **PASS.** The proof's phrase "carry two missing germs" is loose, but the statement is right.
- **(iv) Theorem 2 at a multibranch point of Gamma_j.** Each local branch meridian is a meridian of Gamma_j at a nearby smooth point of S_F. Gamma_j^reg minus finitely many points is connected, so both meridians are conjugate to gamma_j and both have support M_j. Disjointness then forces 2M_j <= mu, which contradicts M_j > mu/2. So Gamma_j is unibranch everywhere. If c_j were 0, the normalization A^1 -> Gamma_j would be a proper, bijective immersion, so Gamma_j would be smooth and isomorphic to A^1. **PASS up to that point.** Excluding Gamma_j ≅ A^1 is the Chau import, which I did not locate as a reviewed theorem in this pass. Theorem 2 as stated for every Gamma_j is therefore **CONDITIONAL** on it. Points where Gamma_j meets another component are not forbidden; they only give M_j + M_k <= mu. "Multibranch" must mean multibranch in Gamma_j.
- **The mu=10 application.**
  - ā_2 = (1 2 9)(3 7 6) has support 6 > 5. Σ m_i >= 2+3+3 = 8, so E <= 1.
  - c_2 >= 1 comes directly from Abhyankar-Moh-Suzuki: an embedded A^1 needs one parametrization degree to divide the other, and 3 does not divide 4. So Chau is not used here.
  - **k_2 = 2 is load-bearing.** If one Z_i with nu_i = 2 carried both 3-cycles, then Σ m_i = 5, E = 4 >= k_2 = 1, and there is no contradiction.
  - k_2 = 2 follows from unions (E4) clause 2 (one Z_i end is one peripheral orbit), which the unions review passed. I re-derived it: with N=1 the peripheral image is <ā_2>, so the Z_i end component is a single ā_2-cycle, and nu_i m_i = m_i gives nu_i = 1.
  - **Verdict: PASS with this scope** (the stated end data with N=1).

## 4. Lemma 6 and the A_2 check

- **Null-homology.** For z^m = f with f an irreducible branch, arg z = (1/m) arg f pulls back the Milnor fibration. Equivalently, any Seifert surface of K_f lifts to m sheets, each bounded by K. So [K] = 0 in H_1(L). **PASS.**
- **The A_2 model.** z^2 = y^2 - x^3 is uv = x^3 with u = y-z, v = y+z.
- **Oracle** (`check_a2_knot.py`, output `check_a2_knot.out`, reviewer-written):
  - (a) sympy confirms the model is C^2/mu_3 with weights (1,-1) under u=s^3, v=t^3, x=st, and {z=0} is the image of t^3=s^3.
  - (b) The Smith form of [[-2,1],[1,-2]] is (1,3), so H_1 = Z/3. K has weight (1,1) = A(-1,-1), so its class is 0. lk(K,K) = lk(K,gen) = 0 and lk(gen,gen) = 2/3.
  - (c) Monodromy: the lift of K to S^3 closes (deck element 1), while the lift of the image of {s=0} ends at ω·p.
- **Consequence.** Cor 6.2 (pi1-lattice lines 50-55) says every H_1(L_x) is generated by [k_x]. Here H_1 = Z/3 and [k_x] = 0, so the model fails Cor 6.2. "Z/3 is cyclic" is indeed not the condition. **PASS.**

## 5. Remarks (not verdicts)

- **Lemma 6 is redundant with 5.2.** A cyclic local image branched over an irreducible C_x is generated by the meridian's image, so it is totally ramified: d_x = m_i. Orevkov 5.2 then already forces C_x to be smooth. Lemma 6 is an independent second route through Cor 6.2 and is consistent with 5.2: in the double cusp cover, H = pi_1(S~ - K~) is not Z.
- **Theorem 1 + NN Thm 2 reach further than the application claims.** Together they exclude E=0 for any S_F that is polynomially parametrised and satisfies (M), e.g. every union of one-pair (r,s) components (d_1 = r+s). This consequence was not reviewed as a claim.
- **Not reviewed.** Budget (1)/(2) and Theorem A (taken as IPWS), the chi(X) line in §1, §7, and novelty.

## 6. Required wording fixes

- Theorem 2: "multibranch points of Gamma_j".
- Lemma 5: replace "carry two missing germs" with the branch-locus argument of §3.
- §4: make E=0 the only end input, with S_F = the (2,3)^3 union.
- The μ=10 application: cite unions (E4) clause 2 for k_2 = 2.
- Theorem 2: mark it CONDITIONAL on the Chau no-A^1 import, and note that AMS suffices for (3,4).
