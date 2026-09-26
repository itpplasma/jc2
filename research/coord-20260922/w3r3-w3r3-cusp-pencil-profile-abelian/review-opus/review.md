# Review: one T(d,d+1) cusp + d nodes on a (d+1,d+2) polynomial curve has pi_1 = Z

- Object: `../proof.md` (sha256 04ec62ec) and its scripts (g0_pencil c2b50c84, direct_g 718a0bcd, check_sing 401e3ee5, routeA_slice 2814a68b), untracked at base fbd3f786. Reviewer: fresh Opus agent, not the author.
- Verdict (Theorem, route A, all d >= 2): INDEPENDENT-PASS-WITH-SCOPE. Scope: plane polynomial curves (p,q), deg (d+1,d+2), whose affine singularities are exactly one T(d,d+1) cusp and d ordinary nodes; both normal forms P_{a,b} and Q_d.
- Verdict (normal form, section 0): PASS. The Q_d case (beta = 0, cusp tangent x = 0) is real and was missing from the task's step (0).
- Verdict (route B, section 1): not promoted. The reduction lemma is trivially correct, but G_0 = Z^2 is ECS by the author for d = 2..7 only, and I did not replay it. It is not needed for the Theorem.
- Consumer (section 4): PASS by a shorter bridge (section 4 below). The zero-excess route is not needed and was not checked.
- First bad bridge: none. Imprecision at L3: "open condition on delta" does not show that the member's count equals the generic count. The explicit upper bound in section 2 below repairs this.
- Dependencies: Lemma S, the ZvK presentations and Lemma L (review-foundation-a, IPWS-scope; its Lemma L scope names "generic-direction" translations), and Hattori (classical). I reconstructed the note-40 counting corollary (AUTHOR) for these two strata myself (section 2), so the Theorem does not rest on it.
- Oracles (this directory, all under 2 min): a parametric double-point census (no implicit equation, no Hessian), an exact general-position certificate of the slice in splitting fields mod 10007, and vertical-projection ZvK with coset enumeration.
- Controls: (i) (t^(d+1),t^(d+2)) and (ii) the graph-dual ratio are both on Sigma (count < d+3), so Lemma L is unavailable and the group is nonabelian. C3, Briancon and fold have no plane-curve / Keller-mate input. The argument fails where it should.

## 1. Normal form (reconstructed)
Multiplicity d at t=0 forces ord p, ord q >= d, so p = t^d(alpha t+beta) and q = t^d(gamma t^2+delta t+eps). The only degree-preserving target automorphisms are affine with y -> y + c x (x^k has degree k(d+1) > d+2).
- beta != 0: kill eps. The Puiseux pair (d,d+1) forces delta' != 0, which gives P_{a,b}. If a = b, then t = -a also maps to the origin (my oracle: one extra parameter at the origin for every d), so the origin is not unibranch.
- beta = 0: eps != 0. Kill delta and rescale t (kappa^2 = eps/gamma) to get Q_d = (t^(d+1), t^d(t^2+1)). This branch has y-order d and x-order d+1, so it is T(d,d+1) with tangent x = 0.

Oracle `oracle_param.sage` (GF(32003); `oracle_param_32003.log`):
- For d = 2..7 and each of P_{2,1}, P_{7,-3}, a random (a,b) and Q_d: gcd(p',q') = t^(d-1); 2d ordered off-diagonal double-point pairs, reduced and all transversal; no extra parameter at the origin.
- For P, the d node u-values are distinct and disjoint from the 2 critical values: d+2 distinct vertical singular fibres.
- `oracle_qimage` finds exactly d distinct node images for Q_d, so there is no triple point.
- The graph-dual ratio has gcd t^(d-1)(t-t0) and only d-1 nodes, i.e. an A_2 cusp. This agrees with check_sing.log by a different code path.

## 2. Route A (reconstructed independently)
Setup. Stratum L_a: p = t^d(t+a) is fixed, q = t^(d+2) + delta t^(d+1). Y = {(delta,u,v) : Res_t(p-u, q_delta-v) != 0}.
- The discriminant D is irreducible: it is the image of (delta,t). It is reduced, and monic of degree d+1 in v over the simply connected base C^2_(delta,u).
- Every member is birational since gcd(d+1,d+2) = 1. So H_1(Y) = Z, and Lemma S is in scope with no non-birational clause.

Slice. The slice {u = u0} is C^2_(delta,v) minus the lines v = xi_j^(d+2) + delta xi_j^(d+1). It contains whole fibres over points off Bif, and Lemma S makes pi_1(slice) surject onto pi_1(Y).
- Affine map: I rederived X = u - a xi^d and Y = u xi - a u + a^2 xi^d. Hence ((u-X)/a, Y + aX) = (xi^d, u xi), an invertible affine map of the dual plane, so collinearity is preserved.
- Asymptotics: as u -> infinity, the rescaled points tend to (omega^(-j), omega^j) on XY = 1. These are d+1 distinct points on an irreducible conic with distinct first coordinates. Both conditions are open, so the lines are in general position for |u| >> 0. This part is a proof.
- Exact certificate: `oracle_slice.log` checks d = 2..9 at (a,u) = (2,3), (-3,5), (1,11), plus the Q-slice. All 32 cases have distinct slopes and no concurrent triple. The certificate is valid in char 0 because the roots are algebraic integers and each determinant is nonzero modulo a prime of the splitting field.
- Hattori gives pi_1(slice) = Z^(d+1). Hence pi_1(Y) is abelian, and so equals Z.
- Q_d: in L' (p = t^(d+1), q = t^(d+2) + c t^d) the dual points (omega^(-j)U^d, omega^j U^(d+2)) lie exactly on XY = U^(2d+2). Same conclusion.

Member (L3, repaired). Fibre the target plane in a direction (alpha,beta) that is generic for the member h. Then u' = beta u - alpha v, and the fibre coordinate v' makes D monic of degree d+2, since the line beta p - alpha q = c has d+2 roots and constant leading coefficient -alpha. This is the reviewed Lemma L in a linear coordinate change.
- No Bif component contains a whole u'-line: each member is reduced and has finitely many singular fibres.
- Upper bound, for every member and every direction:
  - The branch at t=0 has multiplicity >= d, so delta_0 >= d(d-1)/2 and there are at most d other singular points (total delta d(d+1)/2).
  - Smooth tangency parameters are roots of beta p' - alpha q', of degree d+1 and vanishing to order >= d-1 at t=0. There are at most 2.
  - So there are at most d+3 singular fibres. The generic count D is at most this maximum.
- Our h has gcd(p',q') = t^(d-1) (oracle). For a generic direction it has d+1 singular points plus 2 simple tangencies, i.e. d+3 distinct fibres, and any line count is at most D. Hence D = d+3 and h is off Sigma.
- Lemma L and the two presentations then give pi_1(C^2 minus h) = pi_1(Y) = Z. The same holds verbatim in L' for Q_d.
- For P members the vertical form already suffices when the d+2 vertical fibres are distinct (true for all P seeds in my oracle). For Q_d it does not (only 2 node u-values), so the direction form is genuinely needed there.

Group consistency (`oracle_zvk_small.log`): vertical-projection ZvK, a different projection from the author's shear, gives 1 generator and index-1 coset enumeration for P_{2,1} (d = 2,3), P_{-3,5/2} (d = 3) and P_{7,-3} (d = 2), i.e. Z. At d = 4 it gives 3 generators with H_1 = Z, and coset enumeration exceeds its cap (`oracle_zvk_d4.log`). That is inconclusive, as it was for the author. It is not load-bearing.

## 3. Controls
- (i) a = b = 0: the member c = 0 of L' has a single singular point, so its count is below d+3 and it is on Sigma. Lemma S gives only a surjection onto Z, and the torus-knot group is nonabelian.
- (ii) Graph-dual ratio: the extra singular parameter lowers the tangency count to 1, so the count is d+2 and it is on Sigma. direct_g shows epimorphisms onto S3 and S5, so G is nonabelian.
- d = 1 is outside the Theorem: T(1,2) is smooth.
- The dimension-two input is ZvK/Hattori for plane-curve complements. The theorem uses no Keller data. The mate and the plane enter only in section 4.

## 4. Consumer bridge (checked, shorter than the packet's)
- w3r1 H1 assumes that S_F = Gamma, mu = d+2 >= 4, and that rho(m) is a transposition.
- Gamma is irreducible, so all meridians are conjugate. pi_1 = Z makes them equal, so im(rho) = <(12)>.
- This group is not transitive on mu >= 3 sheets. But the source C^2 (retained sheet, connected cover) forces transitivity, so every such marked action is vacuous at every d, including the w3r2 class d=5, u=1, mu=7.
- Independently, the IPWS abelian-complement automorphism theorem (UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM) excludes S_F = Gamma outright.
- Briancon has no mate and so no rho. The fold and C3 have no polynomial plane S_F of this profile.

## 5. Scope, non-claims, novelty
- Not reviewed: route B at general d, the author's G_0 runs, the zero-excess consumer route, and whether Q_d has the profile for d > 7. The Theorem is conditional on the profile, so it does not need that.
- Mod-p censuses are evidence that the hypothesis class is nonempty; they do not prove it in char 0.
- Novelty: route A instantiates note 28 section 3's fixed-p principle, and the hyperbola witness comes from note 27/28. The new content is the stratum-specific affine reduction, the Q_d normal form, and the Keller consequence for the H0 lane.
