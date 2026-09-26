# Fresh review of bb2 r8c-B-cusp-monodromy: Lemma (B), orbit identity (O), reduction (J2) (bb3, reviewer, not author)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (B), (O) and (J2), with the scope in s.4. The j=2 leaf is not decided. Row 8c and JC2 remain OPEN.
- CLAIM REVIEWED: research/coord-20260922/bb2-r8c-B-cusp-monodromy/proof.md s.2-4 and check_j2.py/.log, read as they are on disk at base 3a495f80.
- EVIDENCE: (B), (O): proofs reconstructed, plus a numerical monodromy oracle (oracle_B.py/.log). (J2): proof reconstructed on IPWS inputs, with its three QUOTED facts
  unchanged. oracle_J2.py/.log is my own code, independent of check_j2.py: recursive partitions, an intrinsic Z-basis of Lambda by extended Euclid (no box), and
  analytic core-order residues. It agrees with check_j2.log on the 7 degree patterns, the 13 assignments, the 2 survivors, h~_2 = 7 mu~_V mod 13, q in {6,7} mod 13,
  and d_k | 5 o_k.
- BASE: 3a495f80 (clean tree). I wrote only research/coord-20260922/bb3-r8c-B-review/.
- CELL: FA/08 row 8c, the shared gate (FA/10 s.3: (N)/(1,9) leaf, partner degree 54).
- MECHANISM: (B) is covering-space theory on nu^*(F); (O) combines L2 centrality with Riemann-Hurwitz. (J2) combines re-embedding, Heil fibre-slope filling, the
  bound "S3 has <=2 exceptional fibres", and the Heegaard test mod 13. PROVENANCE NOTE: (J2) uses neither (B) nor (O) (s.3). FA/10 s.4 item 12 credits the 5-of-7 kill to
  "Fable (B)"; it should credit the Seifert extension of Q27 (the Q27 review's s.5 remark, now proved).
- DEPENDS-ON: bb1 Q27 + review-opus (IPWS: genus-0 base, inner menu, F(mu~_V)=(2,-3), F(h~_2)=(27,18), Lambda, 13); w10r3 h_1=(2,3), h_2=(3,2); L2 (IPWS); G0 (IPWS).
- CONTROLS (line where each fails):
  C*xC: dW = S1xS2, so tori need not separate: (J2) Step 1. (B) holds, since it is target-side.
  Danielewski A2->Y_(l+1): the target is not A2, so there is no E and no h_1: hypothesis (H) of (B) is void.
  Fold cusp: CORRECTION to the author. With D enlarged to the discriminant, (B) HOLDS: two transpositions multiply to the 3-cycle at infinity. What fails is (O)'s
    count c(m_i) = mu - R_i: here c = 2 with R = 0, because X-points are ramified. Keller is used exactly there.
  Briancon: no mate, so no F. 3D control: link S5 and no Seifert pieces, so (B) and (J2) are void. RK: dW_X != S3, so (J2) Step 1 fails.
- FIRST GAP (confirmed, sharpened): pure Seifert topology cannot kill the survivors. S3 = V(13,2) u V(6,-1) (|13(-1)+6*2| = 1; oracle_J2: q=6 admits |mu_X.mu~_V|=1) realises Steps 1-4 for the survivor data.
  An exclusion therefore needs non-Seifert information from the P_1-side pieces R~_k beyond the outer tori.

## 1. Lemma (B) (VERIFIED)
U = A^1 - nu^-1(D). Pull back the degree-mu etale cover to get an etale cover of U with monodromy rho o nu_*. pi_1(U) is free on the lassos, and the big circle is
their product in a suitable order. nu_*(big circle) is freely homotopic in A^2-D to h_1 (H), so rho(h_1) = g (prod rho nu_* gamma_i) g^-1. Replacing each factor by its
g-conjugate gives the stated product. Each nu_* gamma_i is a path conjugate of a small loop in B_{nu(q_i)} - D. At a transverse smooth point that loop is a meridian;
at contact of order k it is m^k; at a singular point it is some local loop. Oracle: for the cover t y^3 - y + 1 = 0, numerical tracking gives rho(big) = rho(lasso_0)
rho(lasso_4/27), a 3-cycle (oracle_B.log). Remarks: "nu(t) in E" should read "the big-circle image is freely homotopic in A^2-D to h_1". Only that weaker statement is
used. The identity holds for one Hurwitz system of conjugates, not for arbitrary representatives. (B) is classical monodromy theory; the new part is its use here.

## 2. Orbit identity (O) (VERIFIED with scope)
Cycle type. The cycles of rho(h_1) on the fibre over b are the components of the preimage of the fibre circle. Each component lies in exactly one component P~ of
F^-1(P_1). Since h_1 is central (L2) and pi_1(P_1) acts transitively on the P~-part of the fibre, h_1 permutes its own orbits. Hence all orbits in P~ have length o(P~).
Riemann-Hurwitz. At a generic point of C_i, place M_j (e_j, f_j) gives f_j cycles of length e_j, and each X-point is a fixed point (etale). So
c(m_i) = mu - sum f_j (e_j - 1), which equals mu - R_i when every f_j = 1. The oracle shows this at e=2: cycle type [1,2]. #nu^-1(C_i) = lk(h_1, K_i), because the affine
intersection equals the linking at infinity and free homotopy in E preserves linking. Summing over the components: sum (2-2g) = 2mu - sum_p (mu - c_p). Each component
has a place over infinity, so mu - c(h_1) <= rs R_1 + L R_2. Scope: nu must be transverse at smooth points of D, avoid Sing D, and have f_j = 1. The values rs = 6 and
L = 9 are w10r3 inputs that I did not re-derive. That the (N) leaf has such a nu is only RECALLED (Abhyankar-Moh one-pair case). Nothing in (J2) depends on this.

## 3. Theorem (J2) (VERIFIED on IPWS inputs + QUOTED)
- Base. deg Q~ = 54 and o = 9 give base degree 6. chi(B') = 6(-2/3) = -4. There are no cone points, since every c-cycle has length 27 (IPWS). B' has genus 0, since every
  torus in S3 separates, so B' has 6 holes. The patterns follow: outer degrees contain the 1 of T~ and sum to 6; inner degrees come from {1,2,4} and sum to 6; a + b = 6.
  By hand and in oracle_J2 this gives 7 degree patterns and 13 menu assignments. (b = 5 is impossible: a = 1 would need 1 = 6.)
- Step 1. S3 - int M' is a disjoint union of W_k, each with a single boundary torus: a component with two boundary tori would give a loop meeting T~'_k once.
  Alexander plus the longitude swap keeps S3 and M', and the new meridian lambda_k is intrinsic to W_k. So q_k = |lambda_k.h~_2| is a property of the actual W_k.
  The author's Mayer-Vietoris remark is not needed: the lattice data on T~ lie in V~_1 u Q~ and are untouched.
- Step 2. Heil: a fibre-slope filling gives #L(alpha_i, beta_i) # (S1xD2)'s. The L(13,.) summand survives the later fillings, so H_1 has a Z/13 summand and the result is
  not S3.
- Step 3. q_k >= 1. The fibration extends over every W'_k and has exceptional fibres 13, inner cones > 1, and q_k > 1. Any Seifert fibration of S3 has at most two of them.
- Step 4. S3 - V~_1 is fibred over a disk with at most one cone q, so it is a solid torus with |mu_X.mu~_V| = 1. In my basis, h~_2 = 7 mu~_V + 13 v.
  So q = +-(v.h~_2) mod 13, which lies in {6,7} mod 13 (analytic, oracle_J2). The q <= 30 that are realised are 6, 7, 19, 20. The same residues follow from Seifert
  invariants: beta = 2 and 2q = +-1 mod 13.
- Kill list, re-derived: >= 2 inner cones kills 7 assignments; a single cone 4 or 2 kills 4. The 2 survivors are a=3 with inner {M36,R9,R9} and outer (1,1,4) or
  (1,2,3); both need exactly one q_k in {6,7} mod 13 and the other q_k = 1. Also verified at j=1: q = 2 fails, which reproduces Q27.
- s.4 lattice fact, VERIFIED. |det(h_1,h_2)| = 5, so <9h_2, o_k h_1> has index 45 o_k inside Lambda_k of index 9 d_k. Hence d_k | 5 o_k, and the survivors need 4 | o,
  or 2 | o and 3 | o. This is lattice algebra, not a consequence of (B)/(O).

## 4. Scope, non-claims, recommendation
- Scope. (B): any finite etale cover of A^2-D and any polynomial nu with finite nu^-1(D) satisfying (H), up to Hurwitz-system conjugation. (O): L2 centrality is
  needed for the cycle type; f_j = 1, transversality and the w10r3 values rs = 6, L = 9 are needed for the inequality. (J2): every missing prime that Q~ meets over C_2
  must have f = 1 and smooth Y, which is the inner-menu caveat of the Q27 review. An R5 (singular-Y) or f = 2 inner torus is not covered. The three standard quotes
  (Heil 1974, Seifert 1933 <= 2 exceptional fibres, Alexander) are accepted but were not quote-checked here.
- Non-claims. No exclusion of the j=2 leaf, no uniform o = 1, no graph or status change (coordinator-owned). Row 8c, R6, R7 and JC2 remain OPEN.
- Recommendation. Record (J2) as INDEPENDENT-PASS-WITH-SCOPE: the 5 dead patterns (11 assignments) are excluded under the scope above. Record (B) and (O) as
  INDEPENDENT-PASS-WITH-SCOPE, as tools. Fix the provenance in FA/10 s.4 item 12 and the fold-cusp control line. The next test is the one the author names, on the
  P_1-side pieces R~_k. Because of the counter-model S3 = V(13,2) u V(6,-1), that test must use data beyond the Seifert structure of S3.
