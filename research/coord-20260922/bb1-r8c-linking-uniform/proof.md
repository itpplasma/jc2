# Row 8c, (N) leaf: a degree-27 partner piece is impossible; summed linking identities are (T) (bb1, checkpoint 1)

- CLAIM: (Q27) In the w9r3 (N) leaf ((2,3)|(2,3), e=3, o=3, c=4), the partner piece Q~ over P_2 across T~ (o_2=9, degree 27j by review-opus s.3) cannot have
  degree 27 (j=1), for EVERY mu. Mechanism: orbifold Euler count of Q~'s base + inner-torus menu of w9r3 (S) + Moser + a Heegaard lattice test mod 13.
  (S=T) Every projection-formula identity from pulled-back complex curves (pi^*C_i, M_j, closed classes Sigma_J in W_Y) is (T) applied to the cap fibre h0:
  summed complex positivity adds no size information beyond (T) (s.1). (G) For j>=2 the Euler count leaves 7 degree patterns at j=2 (s.3); OPEN.
- STATUS: (Q27) AUTHOR-PROOF on IPWS inputs + QUOTED (Moser 1971 / Burde-Zieschang, as quoted in w9r2) + EXACT-COMPUTATION-SCOPED (check_q27.py/.log:
  enumeration of degree patterns; lattice test by box search AND by exact divisibility, two paths). (S=T): AUTHOR-PROOF. No review. Row 8c OPEN.
- BASE: ecc349be (tree with two untracked coordinator dirs; only this directory written).
- CELL: FA/08 s.4 R7 (multi-active, reducible C) / row 8c shared blocker; the (1,9) partner option of the w9r3 (N) leaf, first gap of w10r3 + review-opus.
- DEPENDS-ON: w10r3 (T),(C) + review-opus (IPWS: F(mu~_V)=+-(2,-3) in (l_x,l_y), Lambda={y=3x mod 9}, o_2=9, d_2=1, |mu~_V.h~_2|=13, Q~ degree 27j with
  all c-cycles of length 27); w9r3 (S) (AP+ECS: missing o=e/gcd(e,r+s-1), base degree gcd, cone (r+s-1)/gcd; f=1 chart); w9r2 L2 (IPWS, h central);
  standard: orbifold Euler characteristic multiplicative under covers; tori in S3 separate and bound a solid torus on one side (Alexander).
- CONTROLS (failing line): C*xC: dW=S1xS2, tori need not separate or bound solid tori, and (T)/Lambda is undefined: s.2 steps 3-5 fail. Danielewski
  A2->Y_(l+1) (danielewski-general/review-luna): target not A2, no JSJ split T of L_inf, no P_2: s.2 void. Fold cusp W=(z^3+wz,w): not etale, E~->E is
  not a covering, no Q~: s.2 step 1. Briancon: no mate. 3D control (docs/control-normalization.md): link at infinity S5, no tori: s.2 void. RK factory: source
  not A2, dW_X!=S3: s.2 step 4. l=+h convention: o_2=3 (review-opus), so Q~ with o=9 does not arise: s.2 step 0.
- FIRST GAP: partner degree 27j, j>=2 (mu>=54): M'=V~_1 u Q~ u fills has >=2 boundary tori; needs the "<=2 exceptional fibres" bound for Seifert
  submanifolds of S3 (Budney/Burde-Murasugi, not quote-checked here) and control of the pieces beyond the extra outer tori.

## 1. Summed complex positivity is (T) (answer to the mechanism question)
W_Y=W_X u (cap 2-handles): the cap Delta_j x D2 is glued along Delta_j x dD2, so its core {p} x D2 is attached along the cap core J_j with framing n_j
(= lk(J_j,h0), h0 the normal circle on the missing torus), and M_j cap W_Y=Delta_j x 0 is the cocore. pi: W_Y -> B_R is proper, so for a closed class
Sigma_J=(Seifert surface of J pushed into W_X) u {p} x D2 one has Sigma_J.pi^*C_i=pi_*Sigma_J.C_i=0 (H_2(B_R)=0). With pi^*C_i=Gamma_i^Y+sum e_j M_j
(M_j disjoint, C/126) and Sigma_J.M_j'=delta: lk(J,dGamma_i)=-e_J [J over C_i], where dGamma_i (in S3=dW_X) = retained cores over K_i (+1 each) minus,
in each cap j', I^{(i)}_{j'} parallel normal circles (boundary orientation of Gamma_i^Y minus disks is NEGATIVE). Projection formula on the pushed-off
cocore Delta'_j gives I^{(i)}_{j'} = -F(lambda_{j'})_i: (r-1)(s-1) for j' over C_i, L=lk(K_1,K_2) otherwise (consistency: Gamma_1^Y meets M_j over the
conductor of the (r,s) cusp, 2delta=(r-1)(s-1)). Substituting, the identity is coordinate i of (T) for g~=h0: e_J mu_{i(J)} = n_J F(mu~_J) +
sum_{K~!=J} lk(J,K~) F(mu~_K~). Both coordinates reproduce (T) exactly, so pulled-back curves (and the orbit curves Gamma_h, which are pullbacks too)
give no information beyond (T), and w11r1's positive-spanning obstruction stands. Genuinely 4-dimensional inputs remain: non-pullback curves, and the
Stein adjunction on Sigma_J (Remark: c1.Sigma_J=-(e_J-1) from div omega=sum(e_j-1)M_j, so n_J <= 2 g_4(J)-1-e_J if g_4>=1, n_J <= -1-e_J if J is
unknotted and Sigma_J is essential; AP, not used below). The information that decides the checkpoint is 3-dimensional: Seifert pieces of S3.

## 2. Theorem Q27: the (N) leaf has no degree-27 partner piece
Setting: S3=dW_X (PLANE: chi(A2)=1), T~ a lift of the JSJ torus T with V~_1 (the (N) leaf solid torus) on one side and Q~ (connected cover of the cable
space P_2 = V_2 - N(K_2), base = annulus with one cone of order s_2=3) on the other, deg Q~ = 27.
Step 0 (inputs, IPWS). o_2=9 on T~ and d_2=1 (T~->T has degree 9), which uses l=-h. h central (L2), so every h-orbit of Q~ has length 9; review-opus s.3:
every c-cycle has length 27, so the cone point of P_2's base lifts with local degree 3 = its order: Q~'s base B' has NO cone points; base degree 27/9=3.
Step 1 (Euler). chi(B') = 3 * chi^orb(annulus with cone 3) = 3 * (0 - 2/3) = -2. B' has genus 0: a vertical torus over a nonseparating curve of B' is
met once by a loop in Q~, so it would be nonzero in H_2(S3)=0. Hence B' is a sphere with a+b=4 holes (a over T, b over dN(K_2)).
Step 2 (degrees). Outer holes: base degrees sum to 3, one of them (T~) has degree 1. Inner holes: an inner torus of Q~ has fibre degree 9.
 Retained: lattice <m_K, t l_K>, h=l_K+rs m_K (cabling slope), ord h = t, so t=9, base degree 1, meridian meets the lifted fibre once (cone 1).
 Missing (f=1, w9r3 (S) with r+s-1=4): o=e/gcd(e,4)=9 gives e in {9,18,36}, base degree gcd(e,4) in {1,2,4}, cap cone 4/gcd in {4,2,1}.
 Inner degrees sum to 3. With a+b=4 the only solution is a=2 (outer {1,2}), b=2 (inner {1,2}) (check_q27.log (3): unique). The degree-2 inner torus is
 an e=18 cap, cone 2; the degree-1 inner torus is retained (cone 1) or an e=9 cap (cone 4).
Step 3 (filling T~). V~_1 is a solid torus with meridian mu~_V; fibre it by the slope h~_2 of Q~. Its core has order |mu~_V.h~_2| = det((2,-3),(27,18))/9
 = 117/9 = 13 (review-opus s.3 value; check_q27.log (1)). So M' := V~_1 u Q~ u (inner fills) is Seifert fibred over a DISK (one hole T~' left, outer
 degree 2) with exceptional fibres {13,2} or {13,2,4}. Every inner fill is a solid torus in S3 (retained fill or cap), so M' is a submanifold of S3.
Step 4 (S3). T~' separates S3; one side is a solid torus. M' is not a solid torus (>=2 exceptional fibres of orders >=2), so W'=S3-M' is a solid torus and
 M' is a Seifert-fibred knot exterior. Moser/Burde-Zieschang (quoted in w9r2): M'=E(T(p,q)) with exactly two exceptional fibres. So {13,2,4} is
 impossible, the degree-1 inner torus is retained, and M'=E(T(2,13)). Its fibration is unique and extends over W' to the Seifert fibration of S3 whose
 exceptional fibres (orders 13, 2) are the cores of a genus-one Heegaard splitting. V~_1 is the fibred neighbourhood of the order-13 fibre, hence
 X~=S3-V~_1 is a fibred solid torus with core of order 2, and T~ is a Heegaard torus: there is mu_X in H_1(T~) with mu_X.mu~_V=+-1, |mu_X.h~_2|=2,
 i.e. h~_2 = +-2 mu~_V +-13 mu_X.
Step 5 (lattice test). Apply F_* (injective on H_1(T~)): (27,18) = +-2(2,-3) +-13 F(mu_X). But (27,18)-(4,-6)=(23,24) and (27,18)+(4,-6)=(31,12) are not
 divisible by 13. Contradiction. Path A: no mu_X in Lambda with |det(mu_X,(2,-3))|=9, |det(mu_X,(27,18))|=18 for |x|,|y|<=400. Path B: exact
 divisibility (no box). Both in check_q27.log (4). Mod 13: F(h~_2) = (1,5), +-2F(mu~_V) = (4,7),(9,6).
Conclusion. No partner piece of degree 27 exists across T~, for any total degree mu (only Q~, its fills and V~_1 were used). With review-opus, the (1,9)
partner option needs a partner piece of degree 27j with j>=2, hence mu>=54 (not 27).

## 3. What remains for j>=2 (first gap, exact)
Euler: B' planar with a+b=2j+2 holes; outer degrees sum 3j (T~ has 1), inner degrees in {1,1,2,4} sum 3j. j=2 leaves 7 patterns (log (3)), e.g.
a=2: outer {1,5}, inner {1,1,2,2}; a=3: outer {1,1,4} or {1,2,3}, inner {1,1,4} or {2,2,2}; a=4: outer {1,1,1,3}, inner {2,4}. M' then has a-1>=1
boundary tori and exceptional fibres 13 plus one per e=9 cap (4) and e=18 cap (2). Two tools would close most patterns uniformly: (i) the bound "a
Seifert-fibred submanifold of S3 has at most two exceptional fibres" (Budney 2006 / Burde-Murasugi; not quote-checked here), forcing at most one
e in {9,18} cap among the inner tori; (ii) when a-1=1, Step 4-5 verbatim with cone 2 or 4 (13 does not divide F(h~_2)-+c' F(mu~_V) for c' in {1,2,4}
must be rechecked per case). With a-1>=2 the complementary pieces are not forced to be solid tori, and the linking/size input of w11r1 (H-size)
is again what is missing.

## 4. Non-claims
One sub-option of one local tuple is excluded (partner degree 27). No uniform e_j | k_j, no graph change, no review. Row 8c, R6 depth>=2 and R7 stay
OPEN; JC2 remains OPEN.
