# Fresh review: w10r3 row-8c source-linking transfer and the (N) leaf (Opus, reviewer, not author)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for (T) and for (C)'s two exclusions. One defect in s.4: the model of X~ used there does not exist. The conclusion survives through a simpler argument, which also sharpens it.
- SCOPE: (T) holds for any closed curve in E~ when dW_X=S3. (C): for the w9r3 (N) leaf ((2,3)|(2,3), e=3, o=3, c=4, n=9), F(mu~_V)=+-(2l_x-3l_y) and Lambda={y=3x mod 9}, so o_2=9 and (3,3) is impossible for every mu.
  REPAIRED: any partner piece over P_2 with o=9 has all c-cycles of length 27, so it has degree divisible by 27. Hence (1,9) needs mu>=27, and mu=9 is impossible for that reason (not through 13 and det 13).
- BASE: 35209b2a (the author directory is untracked; I reviewed the files as they are on disk). Only review-opus/ was written.
- INPUTS REVIEWED: 03-marked-collar (6),(7),(8) (IPWS). (7) gives h=(k/e)h0-d0 -> -l, so l=-h is a REVIEWED input. (8) lambda=d0-b h0 uses only the normal frame and never uses e|k.
  Chart k=eb+r+s-1 (CAP_hM, IPWS). L2 orbit-wise centrality (IPWS). Not reviewed but not decisive: w9r2 L1/L3/L4 (AP) are used only to name the leaf and the options. The (N) leaf is the object under test (ECS model).
- ORACLES (own code): oracle_gap.g does GAP Reidemeister-Schreier on the cover with fills: pi_1(V~_1)=Z, meridian +-(12,7) -> +-(6,-9). oracle_lattice.py enumerates all index-9
  lattices by HNF; the unique survivor is {y=3x mod 9} with ord h_2=9. It also checks 13 and det 13, and finds no c in S_9 with c^3=h^-beta for a 9-cycle h (the three-3-cycle control has 18 solutions). Logs: *.log.
- CONTROLS: C*xC: dW=S1xS2, so (T) fails (Alexander duality) and no leaf is given (L3). RK factory: dW_X!=S3, same line. C3: no 3-manifold. Briancon: no mate. Henon: mu=1, no cap.
  The decisive dimension-two input is the complex orientation l=-h. With l=+h one gets o_2=3 and (3,3) survives, which I confirmed with check_linking's sensitivity run.
- FIRST GAP (theirs, sharpened): closing the (N) leaf when mu>=27, partner o=9 with c-cycles of length 27; the uniform statement "o>1 leaves never close" is still open. Row 8c and JC2 stay OPEN.

## 1. (T) reconstructed
When dW_X=S3 (W_X=B4, which is where the plane enters), Alexander duality gives H_1(S3 \ cores)=Z^{#cores}, and [g~]=sum lk(g~,K~)[mu~_K~]. Applying F_* gives (T). This is a tautology, as the author says.
For (C) even less is needed. mu~_V bounds a meridian disk of the solid torus V~_1. That disk meets the cores inside V~_1, so the relation holds in H_1(P~) directly.
The images of the core meridians:
- Retained core. F is etale on C^2, so the fill solid torus covers N(K_1) without branching and m~ -> +m_K=mu_1.
- Cap core. By 03 (6),(8), d0 -> l+k m_K and h0 -> e m_K. So F(lambda)=l+(k-be)m_K=l+(r+s-1)m_K, and b and e drop out as claimed.
Sign of l. Hand check: Q=u^-s and t.(P,Q)=(t^rP,t^sQ) give u -> t^-1 u, so h=-l. This agrees with 03 (7).
Orientation of K_1. K_1 is the boundary of C_1 cap B_R. Infinity is at u=0, so K_1 is the negative u-loop, which is +h. The meridian m_K is the positive eta-loop, the boundary of a transverse complex disk, so lk=+1.
Orbits of a positive-weight circle action link positively, so [h_1]=(lk(h,K_1),lk(h,K_2))=(rs,lk(K_1,K_2))=(6,9). This matches 2[l_x]+3[l_y] with [l_x]=(3,0) and [l_y]=(0,3), since K_i winds s_i=3 times in V_i.
So the cap image is (-2,-9) and the retained image is (1,0). All of this is VERIFIED.

## 2. The leaf meridian and Lambda (decides (3,3)): VERIFIED
Winding signs. Every core of V~_1 is a fibre, and I orient each one along h~. The meridian disk of a Seifert solid torus meets all coherently oriented fibres with the same sign: +1 for the exceptional core (cone 4) and +4 for the regular retained cores.
Which meridian is positive. On both filling tori (oriented by pulling back dN(K_1)): omega(m~,h~)=omega(l~,m~)=+1 and omega(lambda,h~)=k/g-bo=(r+s-1)/g=+4. Both are positive.
Why that fixes the sign. h~ is homologous to c times the core in the fill (c=1 retained, c=4 cap), so the positive meridian is M in both cases, never M in one and -M in the other.
Therefore F(mu~_V)=+-[(-2,-9)+4(1,0)+4(1,0)]=+-(6,-9)=+-(2l_x-3l_y). The GAP oracle confirms this through a code path that uses no linking numbers.
Consistency: |F(mu~_V).F(h~_1)|=36=9*4. Integrality of lambda~ forces q=1 mod 4, so F(lambda~)=(1,3) and Lambda=<(2,-3),(1,3)>, of index 9. This is the unique HNF survivor.
The partner fibre degree is o_2=ord(h_2 in Z^2/Lambda)=9, because the torus T~->T is a covering and a closed lift of t h_2 exists iff t h_2 is in Lambda.
With n=d_2 o_2=9 this forces d_2=1, so (3,3) is impossible. Only leaf data enters, so this holds for every mu.

## 3. Option (1,9): the conclusion holds, but s.4's model is inconsistent (DEFECT, repaired)
Take any connected piece Q~ over P_2. Its group is pi_1(P_2)=<q,c,h | h central, c^3=h^-beta>, with gcd(beta,3)=1 because the V_2 core has cone s_2=3.
- Because h is central (L2, IPWS), every h-orbit on a fibre of the cover has length o=9. Since gcd(beta,9)=1, h^-beta is also a product of 9-cycles.
- On a c-cycle of length n, c^3 splits into cycles of length n/gcd(n,3). This length must equal 9, so n=27.
Consequence: Q~ has degree 27j. When mu=9, the only candidate is a degree-9 piece, so no piece has o=9 and (1,9) cannot occur.
Brute-force check in S_9: a 9-cycle h has 0 cube roots c with c^3=h^-beta, for every admissible beta.
The error in s.4: it says "X~ is Seifert over a disk with cones {3} or {3,4}". But when o=9 the V_2-core lifts with local base degree 27/9=3, so its cone is 1, not 3. Base degree 1 is impossible.
So the torus-knot exterior E(T(3,4)) and the solid torus with cone 3 do not exist. The arithmetic in s.4 is correct (I recomputed 13, det 13 and the empty system), but it rules out configurations that cannot occur anyway.
The corrected statement is stronger: any closure of the (N) leaf has mu>=27, and the partner piece at T~ has degree divisible by 27. This takes the place of the author's "(1,9) open when mu>9".
Hand estimate (pq=54, winding 12): I agree it is not a derivation, because F(mu~_V) is primitive and is not a multiple of a meridian.

## 4. Scope and non-claims
- This excludes, for one local tuple, the partner (3,3) (all mu) and every closure with mu<27. It is not e_j|k_j and not a uniform lemma. It is not the case o=1 or the non-coprime corners (R6 depth>=2).
- (T) is a tautology. Its value is the e- and b-independent cap image; any uniform use needs signs of lk(J,K~) inside X~, which s.5 correctly flags as unestablished.
- The two author checkers use the same inputs ([h]=(6,9) and cap word q^4h^-1) but different combinatorics, and my oracles agree with both. All inputs agree with 03 (7),(8).
- The dimension-two content is the complex orientation (l=-h, positive linking) together with dW_X=S3. The C3 control does not reach this.
