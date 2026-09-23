# Row 8c via (B): the fibre-monodromy product, and the (N)/(1,9) leaf at partner degree 54 cut from 7 patterns to 2 (bb2, checkpoint 1)

- CLAIM: (B) If nu: A^1 -> A^2 is a polynomial curve meeting D in finitely many points whose loop at infinity is freely homotopic in E to the fibre h_1 of the Seifert piece
  P_1, then rho(h_1) = prod_{q in nu^-1(D)} rho(gamma_q) exactly, each gamma_q a local loop of D at nu(q) (a meridian conjugate when nu is transverse at a smooth point).
  (O) The cycle type of rho(h_1) is the disjoint union over the lifted pieces P~ over P_1 of (o(P~))^{deg P~/o(P~)}; with f_j=1 and nu transverse, Riemann-Hurwitz gives
  sum_Gamma (2-2g_Gamma) = mu + c(h_1) - rs R_1 - L R_2 (R_i = sum_{M_j over C_i}(e_j-1), L = lk(h_1,K_2)), hence mu - c(h_1) <= rs R_1 + L R_2.
  (J2) In the w9r3 (N) leaf, a partner piece Q~ of degree 54 (j=2) has one of only TWO inner/outer patterns: a=3, outer base degrees (1,1,4) or (1,2,3), inner tori
  {retained, retained, e=36 cap}; and exactly one outer torus T~'_k must have complementary core order q_k = |lambda_k . h~_2| = +-6 mod 13 (lambda_k bounds beyond T~'_k).
- STATUS: (B),(O) AUTHOR-PROOF (covering-space tautology). (J2) AUTHOR-PROOF on IPWS inputs + QUOTED (Seifert fibrations of S3 have <=2 exceptional fibres; Heil fibre-slope
  filling; Alexander torus theorem) + EXACT-COMPUTATION-SCOPED (check_j2.py/.log: pattern enumeration; mod-13 test by congruence AND box search, asserted equal). No review.
  The j=2 leaf is NOT decided: 5 of 7 degree patterns (11 of 13 cap assignments) die, 2 survive. Row 8c OPEN.
- BASE: dceb9de8 (clean tree; only this directory written).
- CELL: FA/08 row 8c shared blocker (09 s.3 RED: the (N)/(1,9) leaf at partner degree 54), 09 s.5 attack 1.
- MECHANISM: Fable (B) (advice.md items 5-7) for the product; the checkpoint itself is decided by a re-embedding + Seifert-fibration-of-S3 extension of Q27 (s.3).
- DEPENDS-ON: bb1 Q27 + review-opus (IPWS: genus-0 base, inner menu, 27-cycle lemma, F(mu~_V)=(2,-3), F(h~_2)=(27,18), Lambda={y=3x mod 9}, alpha=13);
  w10r3 (T) and h_1=(2,3), h_2=(3,2) in (l_x,l_y); w9r2 L2 (IPWS, h central); G0 (IPWS, D a curve, F finite etale over A2-D).
- CONTROLS: C*xC: (B) holds (target-side), (J2) fails at s.3 step 1 (dW=S1xS2, tori need not separate). Danielewski A2->Y_(l+1): target not A2, no E, no h_1: (B) hyp (H).
  Fold cusp W=(z^3+wz,w): not etale over A2-D (critical in X), so the cover in (B) step 1 is branched: fails there. Briancon: no mate, no F. 3D control: link S5, no Seifert
  piece, no curve with link h_1: (B) and s.3 void. RK: source boundary not S3: s.3 step 1 (Alexander) fails; (B) as a target statement is not reached (no plane target).
- FIRST GAP: the two surviving j=2 patterns need control of the P_1-side pieces beyond the outer tori: show no complementary W_k has core order q_k = +-6 mod 13. (B)/(O)
  give only d_k | 5 o_k on those tori (s.4); a per-piece orbit bound from (B) is not yet derived.

## 1. Setting (inputs only)
F: X=C^2 -> A^2 Keller, D the non-properness curve (G0), mu = deg, rho: pi_1(A^2 - D) -> S_mu the monodromy of the degree-mu cover
F^-1(A^2-D) -> A^2-D (finite etale there, G0). E = S3_R - N(L_inf) sits in A^2 - D for R >> 0, so rho restricts to pi_1(E). S3 = dW_X is the source sphere,
E~ = the preimage, cut by lifted JSJ tori into pieces P~ covering the JSJ pieces P_i. L2 (IPWS): h_i is central in pi_1(P_i), so on each connected P~ over P_i all
h_i-orbits have one length o(P~) (the fibre degree), and the base degree is deg P~ / o(P~).

## 2. Lemma (B) and the orbit identity (O)
Hypothesis (H): nu: A^1 -> A^2 polynomial, nu^-1(D) = {q_1..q_N} finite, and nu(t) in E for |t| >> 0 with the loop t = R' e^{i theta} freely homotopic in E to h_1.
Proof of (B). Let U = A^1 - nu^-1(D). nu maps U into A^2 - D, so nu^* of the degree-mu etale cover F^-1(A^2-D) -> A^2-D is a degree-mu etale cover of U with monodromy
rho o nu_*. pi_1(U, t_0) is free on loops gamma_1..gamma_N (t_0 near infinity, gamma_i a lasso around q_i), and the big circle is gamma_1...gamma_N in a suitable order
(complement of N points in C; no commutators because U has genus 0 and one end). Apply rho o nu_*: rho(nu_*(big circle)) = prod rho(nu_* gamma_i). The big circle maps to
a loop in E freely homotopic to h_1 (H), so rho(h_1) is conjugate to the product; conjugating the gamma_i absorbs this. Locally nu_* gamma_i is a loop in B_{nu(q_i)} - D;
at a transverse smooth point of C_i it is a meridian of C_i, so rho(nu_* gamma_i) is a conjugate of the meridian monodromy m_i. QED.
Proof of (O). A cycle of rho(h_1) on the fibre over a base point of a regular h_1 fibre in P_1 is an h_1-orbit; it lies in one lifted piece P~, where all orbits have
length o(P~) (L2). So the cycle type is the union of (o(P~))^{deg P~/o(P~)}. For Riemann-Hurwitz: compactify the pulled-back cover to Gamma~ -> P^1 (normal, possibly
disconnected, components Gamma). Branch data: over q in nu^-1(C_i), transverse at a smooth point, rho(m_i) has c(m_i) = mu - R_i cycles when every M_j over C_i has f_j = 1
(one point of M_j over a generic point of C_i, ramification e_j; X-points are fixed). Over infinity: c(h_1). #(nu^-1(C_1)) = rs, #(nu^-1(C_2)) = L for transverse nu.
Then sum_Gamma (2 - 2 g_Gamma) = 2mu - rs R_1 - L R_2 - (mu - c(h_1)). Every Gamma is surjective onto P^1, so it has a place over infinity: #Gamma <= c(h_1),
giving mu - c(h_1) <= rs R_1 + L R_2. QED.
Existence of nu in the (N) leaf. There K_1 = T(2,3) is the link at infinity of C_1 (JSJ piece P_1 a (2,3)-cable space of an unknotted core). I use the coordinates of the
w10r3 model, where h_1 = (2,3) in (l_x,l_y) is the (2,3) curve on the Heegaard torus; then nu(t) = (t^3, t^2)-type pencil members {y^2 = c x^3} (or {x^2 = c y^3}, per
the orientation of the model) have link h_1, with rs = 6 and L = lk(h_1,K_2) = 9 (= (6,9) in (lk K_1, lk K_2), w10r3). That C_1 has this weighted normal form in
target coordinates is RECALLED (Abhyankar-Moh one-pair case), not checked here; (B) itself does not need it, only (H).
Where (B) is dimension-two: pi_1 of a punctured C is free with the loop at infinity a product of puncture loops, and the fibre of a JSJ piece at infinity is itself the
link of a complex curve. In the 3D control the non-properness set is a surface and a curve with link a JSJ fibre does not exist (link at infinity S5, no Seifert pieces).

## 3. Theorem (J2): reduction of the (N)/(1,9) leaf at partner degree 54
Setting as bb1 Q27 s.2 with j=2: Q~ connected over P_2, degree 54, fibre degree o_2 = 9 on every torus, base B' planar (genus 0, IPWS) with no cone points, a outer holes
(one is T~, base degree 1; outer degrees sum 6) and b inner holes (degrees sum 6), a+b = 6. Inner menu (IPWS): R9 (retained, deg 1, cone 1), M9 (cap e=9, deg 1, cone 4),
M18 (deg 2, cone 2), M36 (deg 4, cone 1). check_j2.log: 7 degree patterns, 13 menu assignments. Let M' = V~_1 u Q~ u inner fills: Seifert over a planar surface with
a-1 holes (T~'_2..T~'_a), exceptional fibres 13 (core of V~_1, Q27 step 3) and the inner cones > 1.
Step 1 (re-embedding). Each T~'_k separates S3; S3 - int M' is a disjoint union of W_k with dW_k = T~'_k. By Alexander, T~'_k bounds a solid torus on one side. If W_k is
not a solid torus, the M'-side is a solid torus V_k with core K and W_k = E(K); replace W_k by a solid torus W'_k with meridian the Seifert longitude lambda_K: V_k u W'_k
is a genus-one splitting with |mu_K . lambda_K| = 1, so it is S3. Do this for each k in turn (the W_k are disjoint). In every case the new meridian is
lambda_k := generator of ker(H_1(T~'_k) -> H_1(W_k)), so H_1 of every region containing T~ and the map H_1(T~) -> H_1(S3 - V~_1) are unchanged (Mayer-Vietoris).
Result: S3 = M'(lambda_2, ..., lambda_a), with V~_1 and all covering data on T~ untouched.
Step 2 (no fibre-slope filling). If some lambda_k is the fibre slope, Heil (planar base) gives M'(lambda_k) = L(13,.) # (lens spaces of other cones) # (solid tori), and the
remaining fillings keep an L(13,.) summand, so H_1 has a Z/13 summand: not S3. So no lambda_k is the fibre slope.
Step 3 (Seifert fibration of S3). The fibration of M' extends over every W'_k with core of order q_k = |lambda_k . h~_2| >= 1. So S3 is Seifert fibred over S2 with
exceptional fibres 13, the inner cones > 1, and the q_k > 1. A Seifert fibration of S3 has <= 2 exceptional fibres (QUOTED, Seifert 1933 / standard classification).
Step 4 (mod-13 test). So S3' - V~_1 is a fibred solid torus whose core has order q (q = 1 if 13 is the only exceptional fibre), with meridian mu_X, |mu_X . mu~_V| = 1 and
|mu_X . h~_2| = q. In Lambda coordinates h~_2 = 7 mu~_V mod 13 (check_j2 and review oracle), so q = +-7 mod 13, i.e. q mod 13 in {6,7}. check_j2.log, two paths, asserted
equal: congruence and a box search over Lambda (|x|,|y| <= 300) agree for q in {1,2,4,6,7,19,20}: only 6,7,19,20 pass.
Consequences, per assignment (check_j2.log):
  - >= 2 inner cones > 1 (any two of M9, M18): >= 3 exceptional fibres. Dead: a=2 (all three), a=3 with {M18^3} or {M9,M9,M36} (four assignments).
  - exactly one inner cone: q = 4 (M9) or 2 (M18) fails mod 13. Dead: a=3 {M9,R9,M36} (two), a=4 {M18,M36} (both outer patterns).
  - no inner cone: a=3, inner {R9,R9,M36}, outer (1,1,4) or (1,2,3): the second exceptional fibre must be exactly one outer core with q_k in {6,7} mod 13 (q_k >= 6),
    the other q_k' = 1. These two SURVIVE.
Sanity: at j=1 the same argument gives Q27's conclusion (inner {R9,M18}: q=2 fails) without Moser, as the Q27 review noted.

## 4. What (B)/(O) add on the survivors (orbit lengths o(P~) on the lifted P_1 pieces)
On an outer torus T~'_k (base degree d_k from the Q~ side, fibre degree 9) the lattice Lambda_k = F_* H_1(T~'_k) has index 9 d_k and contains F(h~_2) = 9 h_2 = (27,18)
and F(h~_1) = o_k h_1 = o_k (2,3), where o_k = o(R~_k) for the P_1 piece R~_k across T~'_k. The sublattice they span has index o_k |det((2,3),(27,18))| = 45 o_k, so
    d_k | 5 o_k,   |h~_1 . h~_2| = 5 o_k / d_k   on T~'_k.                                               (check_j2.log, last block)
Survivor (1,1,4): the degree-4 outer torus has 4 | o_k. Survivor (1,2,3): 2 | o and 3 | o on the degree-2 and degree-3 tori. So in both survivors some P_1 piece other
than V~_1 has o >= 3, and by (O) rho(h_1) has cycles of length o_k there, next to the 3^3 of V~_1. (O) then says these cycles arise from a product of 6 conjugates of m_1
and 9 conjugates of m_2 (types (e_j over C_i, f_j=1) plus fixed points). Row 8c predicts o = 1 on central pieces; these survivors are exactly further o > 1 pieces.
The exact remaining question: can the complementary region W_k beyond the survivor's outer torus have lambda_k with |lambda_k . h~_2| = q_k in {6,7} mod 13
while carrying P_1 pieces with d_k | 5 o_k? Neither (T) nor (O) fixes lambda_k; the per-piece information must come from W_k's own JSJ pieces (recursion) or a genus
bound for the components Gamma of (O) (Thom/Kronheimer-Mrowka on F^-1(O_c) in X = C^2), which I did not attempt.

## 5. Scope, non-claims, next step
- Scope of (J2): the inner menu assumes every missing prime met by Q~ over C_2 has f=1 and smooth Y (Q27 review s.3 caveat). A singular-Y (R5) or f=2 inner torus is not
  covered. Step 1 uses only that dW_X = S3 (plane source). No use of mu, budget (B) or linking signs beyond the IPWS lattice data.
- Quoted, not re-proved: Seifert fibrations of S3 have <= 2 exceptional fibres; Heil's fibre-slope filling of a Seifert space with planar base (Heil 1974, "Elementary
  surgery on Seifert fiber spaces"); Alexander's torus theorem. The weighted normal form of C_1 used for existence of nu in the (N) leaf is RECALLED.
- Non-claims: the j=2 leaf is not excluded; no uniform o=1; no graph change; no review; JC2 remains OPEN.
- Next decisive test (first checkpoint of the next chunk): for the two survivors, enumerate the P_1-side pieces R~_k across the outer tori (o_k with d_k | 5 o_k, the
  (2,3) cable-space menu of w9r3 (S)), repeat Steps 1-4 on the region V~_1 u Q~ u R~_k (it has a new exceptional fibre from the P_1 cone) and test whether any R~_k yields
  a complementary core order in {6,7} mod 13. Then feed the survivors' rho(h_1) cycle data into (O) with explicit R_1, R_2 as an independent Euler check.
