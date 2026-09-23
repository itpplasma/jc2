# Review: symmetric clean star for graph duals of type (r,r+1) (w6r1-graph-dual-clean-star)

Card (fresh independent reviewer, Opus, 23 Sep 2026; base HEAD 55087cf6, packet files untracked at review time)
- Verdict: INDEPENDENT-PASS-WITH-SCOPE for Lemmas 1-4 and the star for r = 3,4,5. The star for r >= 6 is CONDITIONAL on (R''), which my independent float scan supports for r <= 15. The exclusion "every C in U_{r,r+1} is not the complete nonproper divisor of a Keller map with mu > 1" is CONDITIONAL on R1 Theorem T (AUTHOR-PROOF, unreviewed).
- Reconstructed claim: for h_sym (x = t^r - r t, y' = t x'), transporting each cusp arc along the ray [c_k, x0 ~ 0] gives e_k = zeta^(2k)[0,K] (r even), or the same star with a paired split near K zeta^(2k) (r odd). This embedded star at j0 = {xi = 0} has chain configuration F_r.
- Depends on: W1 5.2-5.3 (PASS-WITH-SCOPE, Fable review of R1-nofold); C/284 4.1 + C/285 (IPWS); r3 Lemma N (IPWS-scope); R1 Theorem T and Lemma A (AP only; Luna W12 review of R1-straight-arm flags a base-point adapter gap, see section 4).
- Novelty correction: (7,8) is NOT new. R1-straight-arm certified N78s4 in U_{7,8} as clean, with the same Theorem-T condition. (3,4),(4,5),(5,6) are R1 section 5. New results: (8,9) at computation scope, and the uniform reduction of every r to (R'').
- Controls: the star is pure plane-curve topology and carries no Keller content, so it holds for any curve with this parametrisation. The plane and the mate enter only in the C/284 consumer. There C3 fails (no plane curve), Briancon fails (no mate, so no rho), PP and C*xC fail (chi = 0 at (4.2)), RK fails (Omega != A^2), and Henon has mu = 1. The W1 section 4 "star" control is not an embedded star, because its arcs cross.
- First gap: (R'') for all r >= 10 (in particular a uniform proof). Second gap: Theorem T review and its base-point adapter.
- Wording defect (harmless): proof section 2, r odd, says "the partner sheet is the near endpoint". In fact the CARRIED sheet is the near endpoint K + rho x (x < 0), and y_- = K - rho x lies beyond it.

## 1. Reconstruction (validity)
Lemma 1: p' = r(t^(r-1) - 1). On [0,1] p decreases from 0 to 1-r, and on [1,rho] it increases back to 0. The two carried real sheets merge
at the cusp t = 1, x = 1-r. The symmetry (x,y) -> (zeta x, zeta^2 y) with t -> zeta t fixes the sheet t = 0. I checked this.
y(rho zeta^k) = -P_1(rho zeta^k) = K zeta^(2k), with K = r(r-1)rho^2/(2(r+1)). I checked this.
Lemma 2: for real x, conjugation permutes the fibre and y(conj t) = conj y(t). So a nonreal sheet has real y only at a node
(a conjugate-pair collision). The real sheets are y_0 and y_+, plus y_- (t < -rho) for r odd. y_+ - y_0 has derivative
xi_+ - xi_0 > 0, so the carried pair never collide on the open ray. Near c_0 the cusp arc is the real segment (local
model y = +-(x-c)^(3/2)). Given (R''), isotopy extension carries it to [0,K]. Valid.
r odd: there are (r-1)/2 nodes over x = 0 (pairs +-rho zeta^k, since P_1 is even and p is odd; confirmed by PARI, the X factor with exponent r-1).
Along a branch dy/dx = xi. The two arms k and k+(r-1)/2 arrive at the same radial point, and their arg-changes to x0 = eps e^{i theta}
are alpha and alpha -+ pi. They therefore spiral in opposite senses through a total angle pi around the midpoint and end at the antipodal
pair. The region between them contains no puncture, so they isotope to disjoint interiors. Valid.
Lemma 3: take an embedded tree whose arcs have disjoint interiors. Its neighbourhood N(T) is a disk, so van Kampen applies. Every hub-based X_t
contains the SAME hub meridian m_0. X_t^ch = c X_t c^-1 is unique, because free factors are malnormal, and c m_0^k gives the same conjugate.
So H^ch = c F_r c^-1 = F_r. Valid. This agrees with the Fable review of R1-nofold ("a genuine embedded star always generates").
Lemma 4 (openness): valid provided no cusp value of h_sym is also a node value. Otherwise the end disk would split into two critical values.
The author did not state this hypothesis. I verified it exactly (section 2). The r-odd node values near 0 of nearby C stay within
o(eps) of 0 and so off W. Hurwitz root continuity on compact sets suffices; constant x-degree is not needed.

## 2. Independent computations (different code paths)
disc.gp (PARI; implicit F = Res_t(p-X, tp-P_1-Y), disc_Y factored over Q; no R~; log in disc.log, r = 3..8):
disc_Y = const * cusp^3 * node^2 exactly. The node polynomial has degree N = (r-1)(r-2)/2 and irreducible factors each with exponent 2.
It is squarefree, and gcd(node, X^(r-1)-(1-r)^(r-1)) = 1 for every r = 3..8. Every node has real x^(r-1). There are 0 nodes at x = 0 for r
even and (r-1)/2 for r odd. On the open rays: none for r = 3,4,5; one orbit at |x| = 1.891188, 3.610876, 5.176376 for r = 6,7,8.
This matches nodes.log. Consequence: for r = 4,6,8, U4 holds EXACTLY for h_sym. Together with the author's exact U3, h_sym lies in U_{r,r+1},
so Lemma 4 is not needed for r even at r <= 8.
Yn.log (mpmath 30 digits at the PARI x_n): Y_n = -4.32566, -4.84597, -5.34070 against segments [-0.298,1.748],
[-0.932,0.213], [-1.677,-1.025] for r = 6,7,8. These match proof lines 59.
rpp.py / rpp_odd.log (numpy, 40000-point grid on (1-r,0); DISTANCE of every non-carried puncture to [y_0,y_+], not a
sign-change scan): the minimum distance of the nonreal sheets is >= 2.1 for r = 4..15. For r odd, y_- - y_+ > 0 on the whole ray,
with (y_- - y_+)/|x| >= 2.39. So (R'') holds numerically for r <= 15, and the margin shrinks slowly (4.0 at r=6 -> 2.1 at r=15).
Float evidence only, no interval certificate.
I did not rerun the braid/fold tracker (star.py). Given (R''), the index-1 results for r <= 8 are implied by Lemmas 2-3, so the
tracker is corroboration rather than a load-bearing step.

## 3. Applicability to an actual Keller pair
The chain matches R1: C in U_{r,r+1} is the complete irreducible nonproper divisor, one place at infinity, no-fold. CLEAN-CHAIN leads through W1 5.3
(IPWS-scope) to EXISTS-BAD, and then C/284 4.1 + C/285 (reviewed) exclude mu > 1. The finite normalizer X = C^2 ∪ Z and chi(A^2) = 1 enter only
in C/284. Non-generic graph duals (special strata, several singular points per fibre), m' > 1 and unions are NOT covered. The author says
the same.

## 4. Theorem T dependency and the base-point adapter
Theorem T transports a clean basis based FAR, while the star basis here is based at x0 ~ 0, inside the hull. Luna W12 flagged exactly this
adapter as unproved. Reviewer-level repair: prefix every arm by one path gamma from a far x0' to x0 and fan the arms out along gamma. This gives a
geometric basis at x0'. Transport along gamma is an isomorphism F_r -> F_r that sends g_j0 to a conjugate of g_j0', so H^ch is sent to a conjugate
of the new H^ch. Index 1 is preserved, and cleanliness is existential over bases, so the wall non-invariance (which concerns STRAIGHT arms) does
not apply. This repair itself needs review before Theorem T is promoted.

## 5. Scope statement for the integrator
PASS-WITH-SCOPE: Lemmas 1-4; the star and CLEAN-CHAIN for h_sym at r = 3,4,5 (exact node data, reproduced independently); and (R'') => star
for all r. EXACT (new, reviewer): h_sym in U_{r,r+1} for r = 4,6,8 (U4 by PARI; U3 author-exact). CONDITIONAL: the star for r >= 6 on (R'')
(numerical for r <= 15); every U_{r,r+1} exclusion on Theorem T (AP). Not reviewed: section 5 Diophantine filter (not load-bearing).
