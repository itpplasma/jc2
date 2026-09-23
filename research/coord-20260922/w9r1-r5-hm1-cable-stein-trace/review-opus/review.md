# Review: w9r1 R5(ii) hM=1, Theorem T2 (t=2) and the t<=1 case

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for the conditional implication. Inputs (i) tau=g for positive braids, (ii) the Seifert Euler pull-back rule, (iii) Lemma C, plus the AP inputs listed below, imply: t=2 has no Keller pair, and t<=1 with D=1 has none. The result's own status stays CONDITIONAL. No bad bridge found.
- REVIEWED BYTES: proof.md sha256 e69d5a481d9c7e60, check_cable_tau.py ae2d2a96f98e45f5 (untracked), base 140b10f5. Reviewer Claude Opus, fresh (not the author), 23 Sep 2026.
- DECISIVE STEP: the sign lemma (s.2), det(m_M,h)=+1. Equivalently, e(dW_Y) = -mu/(rs_t) < 0. My oracle shows it is load-bearing: without it, 6/6 sample (c',s)=(-1,+1) tuples survive Lemma C. With it, 0 survive.
- DEPENDS ON: AP: w8r3 s.2-3 (P_M solid torus, |y|=g, K_cap=(g,x)-cable, n = torus framing); w8r2 Prop. D (BdO QC) and the E1 re-derivation. IPWS: E2/rank-one transfer, paper-03 E1, ADM B2 (k=1, BGV adapter), S1 trace. COND: Lemma C (MPV reading). Not QC'd: (i), (ii).
- PLANE: source S^3 = dW_X (the e(S^3) = -1/lk step, and the knot exterior V_0). Target: the positive T(r,s_t) fibre of S^3_R.
- CONTROLS (first failing line): C*xC has dW_X = S^1xS^2, so it fails at s.2 step 1. C3 has no Seifert or Euler structure (s.2 step 1). Briancon has no mate and fails at setup. Henon is vacuous (M empty). RK factory: the source is not A^2 (s.2 step 1). Danielewski has no T(r,s) end (s.2 step 2 and (3.2)).
- ORACLE: review-opus/oracle_review.py, independent code path, exit 0, under 2 minutes (s.3 below).
- SCOPE NOTES: d != 0 needs E1 with g>=2 (the author does not state this). The t<=1, D=1 step needs 2 <= r < s (the cell predicate). t<=1 with D>=2 stays OPEN.
- FIRST GAP: t<=1 with D>=2 (the author's gap), then QC of (i) and (ii).

## 1. Reconstruction (independent)

Setup. S^3 = dW_X = V_0 u_T P_M and dW_Y = V_0(m_M). Both contain V_0 with the same orientation, since W_X = W_Y \ N(Delta) agrees with W_Y near V_0.
Write m_M = x beta + y lambda', |y| = g, and h = c beta + d lambda'. Set det = xd - yc; E1 gives |det| = 1, and E2 gives rs x = mu c.
If d = 0, then |det| = |c| g >= 2, which contradicts E1. So D = |d| >= 1, and (2.1) applies to both fillings.

Signed quantities. Under the joint flips (all of x,y,c,d) that preserve E2's sign, x/c, cd and det are all invariant.
- e(S^3) = -1/lk(h,h'). The push-off of h into P_M is homologous to d K', so lk(h,h') = cd.
- Pull-back rule (ii). E_cover -> E_t is an orientation-preserving covering with fibre degree 1.
  - At the Delta tube, the map is (theta,z) -> (theta,z^e) with h -> h_t. Upstairs, the meridian and the lifted section curve both map to e*q_0, and H_1(T~) -> H_1(T) is injective, so they coincide. The branched regular fibre therefore contributes 0 on both sides.
  - Retained tubes have degree 1.
  - Hence e(dW_Y) = mu e(S^3_R) = -mu/(rs_t) = -x/c.
  - This extends Scott's covering rule to branching along regular fibres. The reviewer re-derived the extension, and it is classical in spirit.
- (2.1) comes from Seifert invariants. Let q be a section curve with q.h = 1, and write alpha = a q + b h. Then e jumps by -b/a, which gives |jump| = |alpha_1.alpha_2|/(|alpha_1.h||alpha_2.h|) = g/D. This is correct.
- Consequence: |1 - xd| = |yc| = |xd - det|, with xd != 0 (x != 0 since mu > 0). So det = +1.
- Signed cross-check. Calibrate jump = -y/(d det) on S^3_{-1}(T23) = Sigma(2,3,7) (e = -1/42) and S^3_{+1}(T23) = -Sigma(2,3,5) (e = +1/30). It satisfies |H_1| = |e| prod(orders) for all slopes x in [-40,40]. Solving the signed identity -x/c = -1/(cd) - y/(d det) also gives det = +1.
- Conceptually, the lemma is "e(dW_Y) < 0". The other sign, e = g - c'/(AB), is positive.

t=2. Seifert S^3 has at most 2 exceptional fibres, so D = 1 and V_0 is the T(A,c'B) exterior with h = c'AB beta + lambda'. With y = g > 0, E2 forces d = +1: all cover-consistent classes in the oracle have dy > 0. Then x = c'(ABg + c'), i.e. s = c'.

Cone orders (s.3). A lift of a fibred solid torus has core degree k and lifted order a. Since h -> h_t with degree 1 and h_t = c_r^r, we get ka = r, so a | r. Retained tori T_j -> T_t contain the lattice <m, h_t> = H_1(T_t), so they have degree 1 and m_j.h = +-1 (regular fibres). Then (3.1) follows, including the case where both divide r (r >= AB > A+B).

RH (3.2). The preimages number mu/r + Sum(1-1/A_i), mu/s_t + ..., and mu - e + 1 over the three points. Then 2 = -mu + #_r + #_s + #_b, which re-derives (3.2) exactly.

Lemma C algebra (s.4), re-done by hand:
- c'=s=+1: the inequality reduces to e - 1 + g(A+B) <= 0, which is false.
- c'=+1, s=-1 (not needed): e <= 3 - g(A+B), which is false.
- c'=s=-1: e <= g(A+B) - 1. With (ABg-1)(r+s_t) = AB(e-1) + A + B and (3.1), this gives AB <= A+B, contradicting coprime A,B >= 2. Correct.
- The genus formula (1.1) matches the braid count: g^2AB + gs - gA - gB - s + 1 on both sides.

t<=1. K' is the unknot, and lk = cd = +-AD gives |c| = A. The x>0 branch gives e <= 2 - g - x, which is false. The x<0 branch uses det = 1: |x| D = gA - 1. With D = 1:
- For t = 1: e A = |x|(r+s_t) - 1 >= |x|(A+2) - 1, which gives gA <= 3. This uses s_t >= 2, from the cell's 2 <= r < s.
- For t = 0: (g-1)(r+s) - 1 <= 2g - 1 forces g <= 5/3.
Both are excluded. D >= 2 has survivors, e.g. (A,g,D,|x|,r,s,e,mu) = (1,3,2,1,2,3,4,6), which reproduces the author's example.

## 2. Applicability, dependency closure, novelty

- Actual source. X = C^2 gives the ball W_X and dW_X = S^3. Y is normal with k = 1 on M. The cell predicate gives C coprime irreducible with 2 <= r < s.
- Lemma C is applied in S^3 = dB^4 with its complex orientation. Both chiralities c' are treated, so no orientation assumption is hidden.
- The framing n = xy is the (g,x)-cable torus framing. Regular fibres of P_M near T are parallel to m_M, so the product framing equals the torus framing (w8r3, AP).
- (i) Livingston 2004 / Hedden give tau = g for strongly quasipositive knots. The cables are also L-space knots (Hedden's cable criterion). This was not fetched here, so it remains QUOTED-UNCHECKED.
- Novelty: repo grep ("Euler number", "sign lemma"). The w7r3 multiprime review uses additive Euler fillings in a different setting. I found no prior det=+1 lemma.

## 3. Oracle (reviewer, different path)

oracle_review.py does not assume the closed form (3.1). It enumerates raw (x,y,c,d) with |E1| = 1, the E2 sign, and both orientations, for A<B<=9, g<=6, 2<=r<s<60. It applies:
- the calibrated signed Euler jump, against the cover value -mu/(rs);
- RH for e;
- the cone-order divisibility;
- Lemma C with tau from Schubert's genus times the chirality (the "mixed" chirality never occurs).

Output:
- t=2 survivors: 0.
- Cover-consistent classes all have det = +1.
- Dropping the sign filter revives exactly the (c',s) = (-1,+1) residual.
- t<=1: D=1 survivors 0; D>=2: 900 (double-counted orientations).
- Genus via the Alexander product degree (no Burau) matches Schubert.

Limits: the calibration facts (Sigma(2,3,7) and -Sigma(2,3,5) surgeries) come from standard knowledge (d-invariants) and were not re-derived. The oracle checks the arithmetic and sign bookkeeping, not inputs (i)-(iii).
