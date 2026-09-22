# (P_w) weighted Oka-Sakamoto: a cone reduction, and exact product groups for new (2,5) and (3,4) unions

| Card | |
|---|---|
| Claim R (AP) | For k = 2 and any coprime (r,s): (P_w) for (Gamma_1, Gamma_2) follows from (P_w) for ONE model, the cone pair K_1 u K_2' = {y^r = x^s} u {y^r = 2^-s (x-1)^s}. In general, pi_1(C^2 \ Gamma_1 u Gamma_2) = M / <<N_1, N_2>>, where M = pi_1(cone pair) and N_j = ker(link group at infinity ->> G_j). |
| Claim M (ECS) | M(2,3) = T23 x T23 and M(2,5) = T25 x T25 exactly, with fill maps = projections. M(3,4): all 9 cross commutators are exact, the remaining relators are fingerprint only. |
| Corollary | (P_w) holds for k = 2 and every pair of type (2,3) or (2,5) with distinct kappa and transverse mutual points (AP + ECS). (3,4) is CONDITIONAL on M(3,4). General (r,s) is CONDITIONAL on M(r,s) = L x L. |
| Direct oracle | This oracle is separate from R. Four NEW unions, each with an exact census (rs transverse mutual points, none at a singular point) and ZvK + GAP: A_4 u nodal (2,5), twice: T25 x Z. A_4 u A_4 (2,5): T25 x T25. B4 u nodal (3,4): B_4 x Z, also exact from a second projection for the central Z. All are exact isomorphisms (Tietze plus an exact word check). Low-index counts equal those of G_1 x G_2 up to index 6. On all 47, 62 and 62 transitive actions of degree <= 6, the Gamma_1 and Gamma_2 meridian images commute. |
| Status | Claim R and Corollary: AUTHOR-PROOF, not reviewed. Claim M and the oracle: EXACT-COMPUTATION-SCOPED. Oka-Sakamoto 1978 is cited only as precedent (not read). |
| Base | 6575d292. No git writes. Only this directory was written (harness-assigned; the task text said r4-weighted-product). |
| Depends on | Standard facts: ZvK for curves monic in y; topological triviality of equisingular families with fixed infinity data (QUOTED, not re-read, as in mu12 Thm D). Consumers: excess-one-mu8 Lemma C, Lemma D (AP); torsion note 16 (P). |
| Controls | Parallel parabolas: fail at R step 1 (translation family not equisingular at infinity) and at step 3 (cone pair meets in 1 < rs = 2 points). Note-15 same-kappa (3,4) translates: nothing is claimed. PP: Lemma C fails (full m-cycle, no fixed sheet). RK: fails (B). Briancon: P_w is pure curve topology, so the Keller input is absent at Lemma C. C3: no plane-curve complement. See section 6. |
| First gap | M(r,s) = L x L for general coprime (r,s): a proof for the cone pair (the Z_r-cover Y = y^r may help), or exact word checks for (3,4). Also k >= 3 (same reduction, model M_k). |

## 1. Setting and the statement proved

Gamma_j = (p_j(t), q_j(t)), with deg p_j = r, deg q_j = s and gcd(r,s) = 1. Its leading weighted form is y^r - kappa_j x^s, with kappa_j = lc(q_j)^r / lc(p_j)^s. In P(1,r,s), the closure of Gamma_j meets L_inf = {z = 0} at the single point q_j = [0:1:kappa_j^(1/r)]. This point is smooth in P(1,r,s), since x, y != 0 and gcd = 1. Moreover, Gamma_j . L_inf = rs/(rs) = 1, so the closure is a smooth branch transverse to L_inf at q_j. Distinct kappa means q_1 != q_2. Then the two closures meet only in C^2, with total intersection rs (weighted Bezout). Transverse mutual points therefore means exactly rs distinct points.

Notation. G = pi_1(C^2 \ Gamma_1 u Gamma_2) and G_j = pi_1(C^2 \ Gamma_j). L = pi_1(S^3 \ T(r,s)) is the torus knot group. K_j is the cone {y^r = kappa_j x^s}; its complement retracts to its link, so pi_1(C^2 \ K_j) = L.

## 2. Claim R (cone reduction)

Step 0 (the link at infinity generates). Fix Gamma = Gamma_j. For weighted radius rho >> 0, Gamma is transverse to the weighted spheres, so the end V = C^2 \ W_rho satisfies V \ Gamma ~ (S^3_w \ T(r,s)) x [rho, inf). Take the vertical line L_R = {x = R} with R^(1/r) > rho. Then L_R lies in V. Gamma is monic in y (no vertical asymptote), so by ZvK, pi_1(L_R \ Gamma) ->> G_j. This map factors through pi_1(V \ Gamma) = L. Hence L ->> G_j. Set N_j := ker.

Step 1 (move Gamma_2 by translations). Translations v in C^2 preserve kappa and the analytic type of Gamma_2. The set of v for which Gamma_1 and Gamma_2 + v meet in rs transverse points at smooth points is Zariski open, and it contains v = 0. It is therefore connected. On it the compactified family in P(1,r,s) is equisingular: the affine singularities are constant, and at infinity there are two fixed transverse smooth branches through q_1 != q_2. So G, together with its meridians, is constant on this set. **Distinct kappa is used here.** If kappa_1 = kappa_2, the two branches pass through one point q, and the affine intersection number jumps with v. For y = x^2, the translate y = (x-a)^2 + b meets it in 1 point for a != 0 and in 0 points for a = 0.

Step 2 (rescaling). Take v = (a,0) with |a| large, and substitute x = a xi, y = a^(s/r) eta. The union becomes Gamma_1^eps u (Gamma_2^eps + (1,0)), where Gamma^eps = phi_eps(Gamma), phi_eps(x,y) = (eps^r x, eps^s y) and eps = a^(-1/r). In the parameter tau = eps t, the maps (eps^r p(tau/eps), eps^s q(tau/eps)) converge coefficientwise to (lc p tau^r, lc q tau^s). So the closures converge in P(1,r,s) to the closures of K_1 and K_2' = K_2 + (1,0). Near q_1 != q_2 the convergence is C^1, because the limits are smooth and transverse to L_inf there. All singular points of Gamma_j^eps lie in the weighted ball B_j of radius O(eps) about the apex.

Step 3 (the cone pair is a stable configuration). The equation kappa_1 x^s = kappa_2 (x-1)^s has s distinct roots x != 0, 1 (u = x/(x-1), u^s = kappa_2/kappa_1 != 1). Over each root lie r common points. That gives rs affine points, so all are transverse, and none is an apex. **Distinct kappa is used again:** for kappa_1 = kappa_2, u^s = 1 loses the root u = 1, and r points go to infinity. On E = P(1,r,s) \ (B_1 u B_2), the configuration closure(K_1 u K_2') u L_inf is transverse. Hence for small eps it is ambiently isotopic to the rescaled union, rel L_inf. The same holds on the spheres dB_j.

Step 4 (van Kampen). The parts are C^2 \ (curves u B_1 u B_2), which has pi_1 = M (removing the cone balls does not change pi_1, since B_j \ K_j retracts to dB_j \ K_j), and the two balls. B_j \ Gamma_j^eps is a rescaled big weighted ball minus Gamma_j, so it has pi_1 = G_j. They are glued along dB_j \ K_j, whose group is L. Therefore G = G_1 *_L M *_L G_2. By Step 0, each L -> G_j is onto, so G = M / <<iota_1(N_1), iota_2(N_2)>>, where iota_j is the apex-peripheral map. With Gamma_2 absent, the same argument gives G_1 = L/N_1, a consistency check.

Step 5 (products pass through). Suppose M = A x B, where the two fill maps M -> pi_1(C^2 \ K_j) = L restrict to isomorphisms A = L and B = L. Then iota_1(L) is generated by K_1 meridians. It therefore lies in A, which is the normal closure of the K_1 meridians. Composing iota_1 with the map that fills K_2' gives the identity of L, since dB_1 \ K_1 -> C^2 \ K_1 is a homotopy equivalence. So iota_1 is the isomorphism onto the A factor, and likewise for iota_2. Hence G = (L/N_1) x (L/N_2) = G_1 x G_2, with the Gamma_j meridians in the j-th factor. The equisingular family over kappa_2/kappa_1 in C \ {0,1} (Step 3) makes M independent of the kappa ratio, so the model with kappa ratio 2^-s suffices. QED Claim R.

## 3. Claim M (the cone pairs, computed)

The models are m23, m25 and m34: (t^r, t^s) together with (2t^r + 1, t^s). The exact census (curves.sage) gives two A_2 / A_4 / E_6 apexes plus 6 / 10 / 12 transverse mutual points. There are no triple points, and the mutual points do not meet the apexes. The ZvK projection x is non-generic: r nodes lie in each of s fibres, which gives braids of exponent 2r.
- m23: G simplified = <f1,f4,f2,f3 | the 4 cross commutators, f1f4f1 = f4f1f4, f2f3f2 = f3f2f3> = T23 x T23. This is exact; the comp-1 strands map to f1, f4 and the comp-2 strands to f2, f3. The low-index counts [1,3,6,11,8,45] are equal to those of the product.
- m25: the 4 cross commutators, the standard T25 relation in each factor, and 2 extra relators. check_words.py proves that every relator is trivial in T25 x T25, using the exact normal form in T25/center = Z2*Z5 plus the exponent sum. Conversely, all relators of T25 x T25 appear verbatim. So the group is exactly T25 x T25, and the counts [1,3,4,7,16,32] are equal.
- m34: all 9 cross commutators appear verbatim (exact), and the counts [1,3,6,15,14,87] are equal to those of T34 x T34. The 5 mixed extra relators are NOT word-checked, because no T(3,4) normal form is implemented. So the claim is: exact centralizing of A and B, and a fingerprint-level product.

## 4. Direct oracle on four new unions (independent of Claim R)

The census is exact over QQbar. Each union has rs mutual points, all transverse, and none on a self-singularity.
| kind | Gamma_1 | Gamma_2 | kappa | sing. length / points | G (exact) | LI 1..6 = G_1 x G_2 |
|---|---|---|---|---|---|---|
| a4n | (t^2, t^5+t^4): A_4 | (2t^2-1, t^5-3t^3+t^2+2t+3): 2 nodes | 1, 1/32 | 16 / 13 | T25 x Z | [1,3,4,7,11,22] yes |
| a4n2 | same | (-3t^2+2, t^5-4t^3-2t^2+3t-1): 2 nodes | 1, -1/243 | 16 / 13 | T25 x Z | same, yes |
| a4a4 | same | (2t^2+1, t^5+3t^4-t^2+5): A_4 | 1, 1/32 | 18 / 12 | T25 x T25 | [1,3,4,7,16,32] yes |
| b4n | (t^3-3t, t^4-2t^2): B4 | (2t^3+t^2-t+1, t^4+t^3-2t+3): 3 nodes | 1, 1/16 | 20 / 18 | B_4 x Z | [1,3,5,11,7,36] yes |
The factor groups G_1 and G_2 were computed separately by the same pipeline (G_a4, G_n25, G_b4, G_n34, ...): T25 = <a,b | ababa = babab>, Z, and B_4 in standard form.
- a4n (also a4n2): the relators are [f2,f1], [f2,f4] and w(f1,f4). Rotating w gives f1f4f1f4f1 = f4f1f4f1f4. So G = T25 x <f2>, and both nodal strands map to f2. This is exact.
- b4n: f2 (all 3 nodal strands) commutes with f1, f3, f6, and f1f3f1 = f3f1f3, f3f6f3 = f6f3f6, [f1, f3f6f3^-1] = 1. With c' = f3f6f3^-1 this becomes the standard B_4. So G = B_4 x Z exactly.
- b4n, second projection (x+y/7, y), with 8 strands and 22 braids, is a separate presentation. All 4 nodal strands map to f2, and [f2,f3], [f2,f4], [f2,f6] appear verbatim. So centrality of the nodal meridian is exact here too, and the counts are equal.
- a4a4: the 4 cross commutators and the two standard T25 relations appear verbatim, and check_words.py proves the 2 long extra relators trivial. So G = T25 x T25 exactly. This is the first nonabelian x nonabelian case outside note 15.
- Actions: every transitive action of degree 2..6 (47 / 47 / 62 / 62 / 62 for a4n / a4n2 / a4a4 / b4n / b4n_c1o7) has commuting Gamma_1 and Gamma_2 meridian images. In every action of a4n, a4n2, b4n and b4n_c1o7, the nodal meridian is central in the image. This is the Lemma C input, checked behaviourally.

## 5. Consumers

(i) Lemma C (excess-one-mu8). Let W = Gamma_1 u Gamma_2 have type (2,3) or (2,5) (for (3,4), conditional on M), with distinct kappa, where Gamma_1 has abelian G_1 (= Z, e.g. nodal) and a ramified meridian with a fixed sheet (B). At generic position, G = G_2 x Z with the Gamma_1 meridian central, so Lemma C kills every transitive rho. Degenerate positions with the same kappa data are small-v limits of the translation family of Step 1. That family is equisingular at infinity and its generic member is transverse. Lemma D (AP) then transfers the kill, provided the local Keller rules L1 give the branch-flattened factorization, as in excess-one-mu8 section 4. This subsumes the mu = 8 kill (type (2,3), cusp u nodal) and extends it to (2,5) unions without computing position by position.
(ii) Note 16 (P). For k = 2 and types (2,3) and (2,5), (P) now holds at AP + ECS level with distinct kappa, and (3,4) is conditional on M(3,4). Note 16 also needs (H*), which is untouched here. The admissible note-15 (3,4) unions through O with the SAME kappa are outside (P_w) (section 6).

## 6. Controls (the failing line of each)

- Parallel parabolas y = x^2, y = x^2+1 (type (1,2), same kappa, G = F_2, not Z x Z; bm finds 2 strands and 0 braids). The hypothesis q_1 != q_2 is violated. Claim R fails at Step 1: translates of y = x^2 meet it in 1 or 0 points, so the family is not equisingular at infinity. It also fails at Step 3: the cones y = x^2 and y = (x-1)^2 meet in 1 < rs = 2 points. Nothing else in the argument uses distinct kappa.
- Note-15 same-kappa (3,4) translates (9 of 12 points affine, fingerprints B_4 x B_4 and B_4 x Z): Claim R says NOTHING about them. Steps 1 and 3 fail, and M would be the pi_1 of two cones sharing their point at infinity. The same-kappa product fingerprints stay open.
- Punctured-plane pairs (C* x C source, chi = 0): (P_w) is not used. Lemma C fails at its fixed-sheet line, because the meridian is a full m-cycle.
- RK factory: no (B), hence no forced fixed sheet, so Lemma C's input fails. Claim R, being pure curve topology, stays true there.
- Briancon: no Keller mate, hence no rho with local Keller rules. The P_w groups are true topology, and the failure again sits at the Lemma C input.
- C3 control: Claim R is a van Kampen computation for plane-curve complements in P(1,r,s), and there is no analogue for a threefold branch divisor. The dimension-two input is L ->> G_j (ZvK, Step 0) together with the planar cone models.

## 7. Files (sha256 prefixes)

curves.sage 0656555c, bm.sage 1bbb6985 (unchanged copy from mu12-nodal-cubics), zvk.sage 739d25d7 (a copy of mu12's, with its 4-strand self-test guarded for d < 4), check_P.g 75eac79a, check_words.py ac855dad, run_all.sh abcfd7fb, computations.log 0b3bc4f1. Reproduce with ./run_all.sh > computations.log (every step is capped at 120 s, about 3 min in total). The G_*.g, bm_*.sobj and gap_*.log files are outputs.
