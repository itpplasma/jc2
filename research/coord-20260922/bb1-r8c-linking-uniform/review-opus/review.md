# Fresh review: bb1 row 8c, (N) leaf, Theorem Q27 and (S=T) (Opus, reviewer, not author)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (Q27). (S=T) is structurally confirmed at AUTHOR-PROOF level; the explicit sign coefficients were not re-derived, and it is not decisive.
- SCOPE: in the w9r3 (N) leaf ((2,3)|(2,3), e=3, o=3, c=4, R7 separated k=2), assuming the row-8c predicates for every missing prime over C_2 met by Q~ (Y smooth, f=1, coprime corner (2,3)):
  no connected partner piece Q~ over P_2 across T~ has degree 27, for any mu. Together with review-opus (degree 27j), option (1,9) therefore needs j>=2, so mu>=54.
  This kills all 60 feasible mu=27 configurations of w11r2 s.4 (inner {M18,R9}).
- BASE: 15837cbd (the author directory is untracked; I reviewed the files as they are on disk). Only review-opus/ was written.
- INPUTS: review-opus (IPWS): F(mu~_V)=+-(2,-3), Lambda={y=3x mod 9}, o_2=9, d_2=1, and every c-cycle has length 27. L2 centrality (IPWS). Chart k=eb+r+s-1 and 03 (8) lambda=nu-b m (IPWS).
  w9r3 (S) and w9r2 L2's lattice formula are only AP, but the part used here (o, eps and cone of a cap) is a two-line consequence of those IPWS inputs, which I re-derived (s.2, oracle G).
  Quoted standard facts: Moser/Burde-Zieschang, and "a Seifert fibration of S3 has <=2 exceptional fibres". These are the same unreceipted standard quotes as the T_hM row of FA/08 s.3.3.
- ORACLE: oracle_q27.py/.log (my own code). It works in an intrinsic Z-basis of Lambda and uses Seifert invariants, not the author's box of F-images. It finds h~_2=72 mu_V+13 e2, so V~_1 is (13,2) in the h~_2 fibration.
  Only core orders q = +-6 mod 13 give a Heegaard complement. For q=2, the smallest |H_1(V~_1 u X~)| is 9. It also re-derives the patterns (1 at j=1; 7 degree tuples at j=2) and the 27-cycle lemma. It agrees with check_q27 paths A and B.
- CONTROLS: C*xC: dW=S1xS2, so genus 0 and "one side is a solid torus" both fail (Step 1, Step 4). l=+h: o_2=3, so there is no o=9 partner (Step 0). The fold cusp is not a covering (Step 1).
  3D control: no torus in S5, so the argument is void. Briancon: no mate. The plane enters as S3=dW_X and through l=-h in Lambda. Both are used.
- FIRST GAP (confirmed): j>=2 (mu>=54). M' has a-1>=1 further outer tori, so the complement is not forced to be a solid torus. Row 8c, R6 depth>=2, R7 and JC2 stay OPEN.

## 1. Reconstruction of Steps 0-2 (VERIFIED)
- Degree. pi_1(P_2) is Seifert over an annulus with one cone point of order 3, with local core generator x, h=x^3 and c=x^(-beta), gcd(beta,3)=1.
  An x-cycle of length L gives h-cycles of length L/gcd(L,3). These must have length 9 by L2, so L=27 (oracle F). The lifted core is a regular fibre, and its local base degree is 3.
- Euler characteristic. The base degree is 27j/9=3j, and chi^orb=3j(-2/3)=-2j. The base has no cone points.
- Genus. B' is orientable, since it covers an orientable orbifold. It has genus 0 because Q~ lies in S3: a vertical torus over a nonseparating curve would have a dual loop meeting it once, but every torus in S3 separates. At j=1 there are 4 holes.
- Inner-torus menu.
  - Retained: the lattice is <m,t l>. The order of h=l+6m is t, so t=9, the base degree is 1 and the cone is 1.
  - Cap: in (l,m_K) coordinates the lattice is <(1,k),(0,e)> with h=(-1,0). This gives o=e/g with g=gcd(e,4), eps=g, h~=(-o,k/g) in (nu,m), and cone=|det((1,-b),h~)|=(k-be)/g=4/g.
    Hence e in {9,18,36} gives (eps,cone) = (1,4), (2,2), (4,1) (oracle G, several b).
- Degree tuples. The outer tori sum to 3, and T~ has 1. The inner tori sum to 3, with parts from {1,2,4}. With a+b=4, the only solution is outer {1,2}, inner {1,2}. My independent multiset enumeration agrees.

## 2. Steps 3-5 (VERIFIED, by a second route)
- Step 3. |mu~_V.h~_2| = |det((2,-3),(27,18))|/9 = 117/9 = 13, because intersection numbers scale by deg(T~->T)=9. Since 13 != 0, h~_2 is not the meridian of V~_1, and the fibration extends over V~_1 with a core of order 13.
  Inner fills are solid tori in S3, so M' = V~_1 u Q~ u fills is a submanifold of S3. It is Seifert over a disk with exceptional fibres {13,2} or {13,2,4}, and its boundary is the single torus T~' (outer base degree 2).
- Step 4. T~' bounds a solid torus on one side (Alexander). M' is not a solid torus, since it has >=2 exceptional fibres, so W'=S3-M' is a solid torus.
  The fibration of M' extends over W'. Otherwise the fibre-slope filling would give a connected sum of >=2 nontrivial lens spaces, which is not S3.
  The core order of W' is 1, because S3 has <=2 exceptional fibres. This also removes {13,2,4} without Moser.
  So X~ = S3-V~_1 is fibred over a disk with the single cone 2: it is a solid torus with core of order 2, and T~ is a Heegaard torus. This is the author's conclusion, reached without the uniqueness phrase.
- Step 5 (my route). In the Lambda-basis e1=(2,-3), e2=(-9,18) (det 9), F(h~_2)=72 e1+13 e2, so h~_2 = 7 mu~_V mod 13 H_1(T~).
  The Seifert invariant of V~_1 is therefore (13,beta) with 7 beta = 1, i.e. beta = 2 mod 13.
  S3 = V(13,beta) u V(q,beta') needs |q beta + 13 beta'| = 1, i.e. 2q = +-1 mod 13, i.e. q in {6,7} mod 13. The actual order q=2 fails.
  Equivalently: every primitive mu_X with |mu_X.h~_2|=2 has |mu~_V.mu_X| >= 9 (oracle D). This matches the author's "13 does not divide (23,24) or (31,12)".
- Dependence on the data: the contradiction uses F(mu~_V)=(2,-3) exactly. A sign flip in one coordinate would give |mu.h|=5 and a different test. That value, and Lambda, are the IPWS review-opus inputs, confirmed there by GAP and HNF.

## 3. Applicability and dependency closure
- The actual-source objects are the lifted JSJ torus T~, the leaf V~_1, the pieces over P_2, the retained fills, and the caps in S3=dW_X (CAP_hM rows, IPWS).
  Nothing in the argument uses mu, the budget identity (B), or linking signs inside X~.
- The one unreviewed ingredient is the (N) leaf itself, which is the hypothesis under test (ECS model, w9r3).
- Scope caveat. The inner menu assumes that every missing prime met by Q~ over C_2 has f=1 and smooth Y (the cell predicates of row 8c).
  An inner torus from an f=2 or singular-Y (R5) missing prime is not covered.

## 4. (S=T)
H_2(W_Y) is generated by the Sigma_J (W_X=B4 plus hM 2-handles). For a closed Sigma, Sigma.pi^*C_i = 0 in B_R.
Splitting Sigma into (surface in W_X) u (core disk), the W_X part is lk(F(boundary),K_i), and the disk part is e_J delta.
With the push-off g~=h0 this is coordinate i of (T). So "pulled-back curves add nothing beyond (T)" is correct in structure.
I did not re-derive the author's signs (I^(i)_j'=-F(lambda_j')_i and the boundary orientation). The Stein adjunction remark is AP and unused.

## 5. Remarks for the j>=2 gap
- Step 5 generalises. Any X~=S3-V~_1 that is a fibred solid torus must have core order = +-6 mod 13.
  The cones seen so far (1, 2, 4 in Q~'s menu, 3 for P_1 cores) all fail, since 2q != +-1 mod 13.
  So for j>=2 it is enough to show that X~ is a fibred solid torus whose core has one of these orders (this is a remark, not proved).
- Non-claims: I claim no uniform e_j|k_j and make no graph change. JC2 remains OPEN.
