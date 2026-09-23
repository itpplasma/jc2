# Source-linking transfer at row 8c: the w9r3 (N) leaf does not close (w10r3, checkpoint 1)

- CLAIM: (T) Linking transfer: for a closed curve g~ in E~ (source S3 minus all fill/cap cores), F_*[g~]=sum_K~ lk(g~,K~) F_*[mu~_K~] in H_1(E)=Z^{#L_inf}; cap image
  F_*[lambda_cap]=-h_K+(r+s-1)mu_K=-lambda_K-(r-1)(s-1)mu_K, INDEPENDENT of e and b. (C) For the w9r3 (N) leaf V~_1 ((r,s)=(2,3) on both sides, e=3, o=3, c=4, degree 9):
  F_*(mu~_V)=2l_x-3l_y, Lambda=F_*H_1(T~)={x l_x+y l_y: y=3x mod 9}, so the partner fibre degree is o_2=9: option (3,3) is IMPOSSIBLE for every mu. Option (1,9)
  in the completion S3=V~_1 u X~, X~=(partner piece)+(its fill) (forced when mu=9): both fills die (cap: X~=E(T(3,4)) needs |mu~_V.h~_2|=1, actual 13; retained:
  X~ Seifert solid torus with cone 3, no curve mu_X with |mu_X.h~_2|=3, |mu~_V.mu_X|=1). No closed two-piece completion. Hand estimate (pq=54): REFUTED as derivation (s.4).
- STATUS: AUTHOR-PROOF (s.1-4) + EXACT-COMPUTATION-SCOPED (two paths: check_linking.py = linking/winding integers; check_cover_h1.py = cellular H_1 of the explicit
  permutation cover with the three fillings, no linking numbers; both give F_*(mu~_V)=+-(6,-9) in (lk K_1,lk K_2) and o_2=9). Row 8c stays OPEN (no uniform lemma).
- BASE: 6796cc43 (dirty tree; only this directory written).
- DEPENDS-ON: w9r3 (S) (AP+ECS: nu->l+k m_K, m->e m_K, lambda=nu-b m, target fibre h=-l, c=(r+s-1)/g); w9r3 (N) leaf model (check_leaf.py); w9r2 L1-L4 (AP; L2 orbit-wise
  centrality IPWS); Burde-Zieschang/Moser (QUOTED in w9r2); Alexander duality in a homology sphere (standard).
- CONTROLS (failing line): C*xC: dW=S1xS2, H_1(E~) has an extra Z, lk undefined: (T) fails at s.1 line 2. RK G1: source boundary not S3 (row 4): s.1 line 2.
  C3: no 3-manifold at infinity, S5 curve linking vacuous: s.1 void. Briancon: no mate. Henon: mu=1, no cap: s.2 void. W (w8r3): END level, no closed source: s.4 void.
  Danielewski A2->Y_(l+1): no plane link, no (lk K_1,lk K_2) coordinates: s.1 line 1. BGV char-p (BGV-T2.4): no topological linking: s.1 void.
- FIRST GAP: (1,9) when mu>9: the partner piece Q~ (fibre degree 9 on all tori) may have base degree >1 and further lifts of T leading to other P_1-pieces;
  then F_*(lambda~_S) is a sum over all cores in X~ and (T) alone gives no contradiction (s.5). Uniform lemma for all (e,r,s) not attempted beyond s.5.

## 1. The linking transfer (T)
Target: E=S3_R\N(L_inf), L_inf=K_1 u K_2, H_1(E)=Z mu_1+Z mu_2, class of a curve = (lk(.,K_1), lk(.,K_2)); mu_i positive complex meridians.
Source: S3=dW_X is a homology sphere (W_X=B4, chi(A2)=1: PLANE ENTERS HERE), so by Alexander duality H_1(E~)=Z^{#K~} with basis the meridians mu~_K~
of the cores K~ (retained fill cores and cap cores), [g~]=sum lk(g~,K~) mu~_K~; apply the covering F_*: H_1(E~)->H_1(E). This is (T). It is a tautology of
the covering; its content is that F_*[mu~_K~] is known for every core: retained (lattice <m,t l>): F_*mu~=mu_K; cap: F_*lambda_cap=l+(k-be)m_K (w9r3 (S)).
Orientations (complex; dimension-two input): K_1 bounds C_1 cap B_R, near infinity C_1={eta=0} is parametrised by u with u->0 at infinity, so K_1 is the
NEGATIVE u-loop: l=-h, h (C* orbit) along +K_1, lk(h,K_1)=+r s (positive torus knot framing), lk(h,K_2)=lk(K_1,K_2); m_K=eta-loop=+mu_1.
With k-be=r+s-1: F_*lambda_cap=-h+(r+s-1)mu_1=-lambda_1-(r-1)(s-1)mu_1 (lambda_1 Seifert longitude, class lk(K_1,K_2)mu_2). e and b drop out.
(B) enters only through the chart k=eb+r+s-1 (CAP_hM rows 5-7d); the budget identity itself is NOT used anywhere below.

## 2. Target coordinates for the (N) tuple
w9r2 s.1: T=dV_1=dV_2, h_1=2l_x+3l_y, h_2=3l_x+2l_y (l_y.l_x=1), l_x=mu(V_1), l_y=mu(V_2), K_i inside V_i winding s_i=3 times, lk(K_1,K_2)=s_1 s_2=9.
[l_x]=(3,0), [l_y]=(0,3) (H_1(T)->H_1(E) injective, image 3Z^2); [h_1]=(6,9)=2[l_x]+3[l_y], [h_2]=(9,6) (consistency check passes).
Cap images: side 1 (-2,-9); side 2 (-9,-2). Retained: (1,0), (0,1).

## 3. The leaf meridian and Lambda (decides (3,3))
V~_1 = P~ + two retained fills (t=3) + cap (c=4) is a Seifert solid torus whose only exceptional fibre is the cap core C~ (cone 4; the V_1-core lift has cone
3/3=1). Retained cores are regular fibres, so they wind 4 times; the SIGN agrees with C~: on both filling tori (pulled back from dN(K_1) with omega(l,m_K)=1)
omega(M,h~)>0: retained omega(m~,-l~)=+1, cap omega(nu-bm,(k/g)m-o nu)=k/g-bo=(r+s-1)/g=+4. Hence by (T), mu~_V bounding the meridian disk:
  F_*(mu~_V)=+-[(-2,-9)+4(1,0)+4(1,0)]=+-(6,-9)=+-(2l_x-3l_y).
Check: |F(mu~_V).F(h~_1)|=|(2,-3).(6,9)|=36=9*4 (degree 9, cone 4). Writing h~_1=4 lambda~+q mu~_V, integrality forces q=1 mod 4, F(lambda~)=(1,3), so
  Lambda=<(2,-3),(1,3)>={y=3x mod 9}, index 9; ord(h_1)=3 (=o_1, consistent), ord(h_2)=ord((3,2))=9.
So the partner piece adjacent across T~ has o_2=9, d_2=1: option (d_2,o_2)=(3,3) is impossible, for every total degree mu (only leaf data was used).
Path B (check_cover_h1.py): cellular chain complex of the degree-9 cover of the presentation complex of pi_1(P_1)=<q,c,h|[h,q],[h,c],c^3h^bp> (check_leaf model,
a=(0,0,1)), plus the 2-cells of the retained meridians q and the cap word q^4h^-1; SNF torsion-free; kernel of H_1(T~)->H_1(V~_1) is (q_out,h)=+-(12,7),
image +-(6,-9); the full outer lattice lies in {y=3x mod 9}, index 9, o_1=3, o_2=9. bp=1 is excluded because q_out=qc would not lie on T. Agreement with path A.
Sensitivity (recorded, not a claim): with the opposite convention l=+h one gets F(mu~_V)=(6,3), Lambda=3Z^2, o_2=3. The decisive input is l=-h (s.1).

## 4. Option (1,9) in the two-piece completion
If the partner piece Q~ has base degree 1 (always when mu=9, since then T~ is the only lift of T), Q~ has one inner torus over dN(K_2), n=9, o=9:
retained (t=9, e=1) or missing (o=e/gcd(e,4)=9, e=9, cap cone 4). X~=Q~ u fill is Seifert over a disk with cones {3} (retained) or {3,4} (cap).
(a) cap: X~=E(T(3,4)), so V~_1=N(J), J=T(3,4), and the regular fibre of X~ on T~ is lambda_J+12 mu_J, whence |mu~_V.h~_2|=1. But
  mu~_V.h~_2 = F(mu~_V).F(h~_2)/9 = (2,-3).9(3,2)/9 = -13. Contradiction.
(b) retained: X~ is a solid torus with one exceptional fibre of order 3; S3=V~_1 u X~ needs |mu~_V.mu_X|=1 with |mu_X.h~_2|=3. Downstairs:
  -2x+3y=+-3 and -3x-2y=+-9 (x,y)=F(mu_X): determinant 13, no integer solution (brute force |x|,|y|<=200 empty). Independently, (T) gives
  F(mu_X)=3 mu_2=l_y (retained core winds 3), and l_y is not in Lambda (1 != 0 mod 9): mu~_V.mu_X would be -2/9.
No fibre-slope filling occurs (caps c=4, retained regular), so L3's third alternative is absent. Hence no closed completion of the (N) leaf with mu=9.
Hand estimate: its premise F(lambda~) in Z lambda_T with factor 9 is not what (T) gives (F(mu~_V)=2l_x-3l_y is primitive and not a multiple of a meridian);
the numbers pq=54 and winding 12 do not arise. The option dies, but through 13 != 1 and the 13-determinant, not through pq=54.

## 5. Towards a uniform lemma; the first gap
General shape: for a leaf V~_1 with cap cores (winding w_c, image -h_1+(r+s-1)mu_1) and retained cores (winding w_R, image t-independent mu_1),
F_*(mu~_V)=sum w_c(-h_1+(r+s-1)mu_1)+sum w_R mu_1; with all windings of one sign this fixes Lambda and hence o_2=ord(h_2 mod Lambda). At o=1 (e|r+s-1) the
same formula holds with cap cone a=(r+s-1)/e. A uniform "o>1 leaf never closes" needs, for general mu, control of F_*(lambda~_S)=sum over cores K~ in X~ of
lk(J,K~)F_*mu~, with cores over both K_1 and K_2 (images (1,0),(-2,-9),(0,1),(-9,-2) span Z^2), so (T) alone imposes no congruence there. The missing input is
positivity/size of lk(J,K~) (complex orientations make every relevant lk >= 0 if the cores bound complex curves in W_X: NOT established here), or
the 4-dimensional per-side Euler identity (w9r3 FIRST GAP). Not attempted: general (e,r,s); non-coprime corners (R6 depth>=2).

## 6. Verdict
Checkpoint reached. New: the transfer (T) with the e-independent cap image, which turns the w9r3 local counter-model into a closed-level test.
The (N) tuple admits no closed completion with mu=9, and (3,3) fails for all mu. This is a scoped exclusion of one tuple, not a proof of e_j | k_j.
Non-claims: no review, no graph change, no uniform lemma; JC2 remains OPEN.
