# Fresh review of bb4 r8c-am-reduction-twig (Theorem AM1)

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for AM1(a) Lemma P, AM1(b) and AM1(c). Section 5 (the no-go remark and next checkpoint) is heuristic and not reviewed as a theorem.
- SCOPE: the (N) leaf (o,k,c)=(3,7,4) in the NQ scope. That means X=A^2_(f,u), the NQ s.1 coordinates y'=c f^5 u+beta(f), Y=X u M,
  the twig Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N with E1..E3 of boundary valence 2 and M=Mbar-pt, and a Keller pair P,Q in O(Y).
- EXCLUDED: every Keller realisation with in_N P or in_N Q primitive (not a scalar times a proper power). This covers the FA/11 checkpoint
  z=(0,3,1), p_N=19, deg P|L0=1 for every z'. It also covers every realisation with (deg P|L0,p_N)=(1,19) or (deg Q|L0,q_N)=(1,19).
- OPEN: the AM-stuck state (c), where in_N A=alpha m^a and in_N B=beta m^c with a,c>=2 and neither dividing the other. Row 8c stays OPEN.
- DEPENDENCIES: NQ (i), the twig relations, (Q1)-(Q2) and the s.1 setting, all IPWS (the bb2 s.3 part is re-derived in the NQ review). No new unreviewed input.
- COMPUTATION: my own GF(p) random-arc oracle on a different code path (review-opus/oracle_arcs.py, oracle_arcs.log). It agrees with every claim.
- CONTROLS: if the Y-regularity (Mbar) condition is dropped, Lemma P fails (v_N(f)=+4) and J(u,-f)=1 has a mate. Without a mate or a plane target, s.3 does not start.
- MINOR: s.3(3) states the common-root form only under (H). s.4 uses the general form, which is standard (proved below). s.5 overstates that "(Q1)-(Q3) are compatible" with the model.

## 1. Frozen inputs
I read proof.md (84 lines), check_twig.py (121 lines) and check_twig.log (21 lines), all untracked at HEAD ba41d089, and I did not author them.
I also read the NQ proof and its Opus review (bb3-r8c-keller-leading-forms). A rerun of check_twig.py seed 1 reproduces its log exactly.
Registry grep (AM1, AM-stuck, Lemma P, proper power, row 8c): there is no prior entry, so the claim is new in the repository.

## 2. Lemma P, reconstructed
Valuations. I recomputed them from the NQ-review reconstruction (Xbar' -> P^2, with L'=H the line at infinity and pi an isomorphism near L').
E2 is the blow-up of L' n Gamma'. In a=x'/y', b=1/y', the monomial x'^i y'^j becomes a^i b^(-i-j), so v_E2=-deg_y' is monomial on C[x'^(+-1)][y'].
Also deg_y' S(f,(y'-beta)/(c x'^5)) = deg_u S. So s_2=deg_u S, and the E2 ray (0,-1) is VERIFIED. E1 is the blow-up of the corner E2 n L'.
It gives v(x',y')=(-1,-2), and on C[f] it is -deg_f, which is all the proof uses. (The NQ-review doubt about the E1 ray in (f,u) does not bear on this.)
Mbar is the blow-up of a point w1=y'/x'^2=l0!=0 of E1, and Mbar meets only E1, since M=Mbar-pt.
Relations. div S = m0 Mbar + sum ord_E(S) E + H_S, with H_S the closure of the zero curve in X. So z_i=H_S.E_i>=0, and m0>=0 because S is in O(Y).
The products (div S).E_i=0 with E1^2=-1, E2^2=-2, E3^2=-4 give s2=s1+m0+z1, s3=2s2-s1+z2 and sN=4s3-s2+z3. By hand, sN=3s1+7m0+7z1+4z2+z3.
Hence s1<=s2<=s3 and sN>=3s3. If sN<=0, then s2<=0 and s2=deg_u S>=0, so S is in C[f] and deg S=s1<=s2=0. VERIFIED.
The oracle confirms the side fact that f is not in O(Y) (ord_Mb f=-1): the relations force it, since m0=-1-z1 for S=f.

## 3. AM1(b), reconstructed
(1) Sigma={Q-g(P)} lies in O(Y), and J(P,S)=J(P,Q)!=0, so every S is nonconstant. By Lemma P, s_N>=1 and p_N>=1.
(2) The (4,-19) grading gives wt J(A,B)=wt A+wt B+15. If p_N+s_N<15, every term of J has positive weight, which contradicts J=const.
If p_N+s_N=15, then J(in P,in S)=J. A nonzero constant term needs the monomial pair {f,u}, so one form has weight +4 or the other has weight -4 with the first at -19.
Both contradict p_N,s_N>=1. So p_N+s_N>15, J(in P,in S)=0, and the two forms are dependent (char 0). VERIFIED.
(3) The Z-grading splits an irreducible relation Phi into homogeneous pieces, and each piece vanishes. So Phi is (p,s)-quasi-homogeneous with p,s>0.
Irreducibility gives Phi=X^(s')-lambda Y^(p'), with p'=p/g, s'=s/g. Comparing multiplicities in the UFD gives s' mult(A)=p' mult(B) for every prime.
So A=alpha h^(p') and B=beta h^(s'). Under (H), p'=1, and hence in S=kappa (in P)^n. VERIFIED. The same-sign weights (Lemma P) are essential here.
(4) Well-ordering: pick S in Sigma with s_N minimal. Then S-kappa P^n is in Sigma with a smaller s_N>=1. Contradiction. The swap handles Q. VERIFIED.
Checkpoint. The weight -19 monomials are f^(19t) u^(1+4t). If deg P|L0=1, u occurs with a nonzero coefficient, so in_N P=u phi(f^19 u^4) with phi(0)!=0.
Then u has multiplicity 1, so in_N P is primitive. At z=(0,3,1), deg_u P=p_1+z1=2 (from the w9r3 IPWS input p_1=2, m0=0), so in_N P=a1 u. This is consistent, and not needed.

## 4. AM1(c), reconstructed
tau o F is again Keller in O(Y), and a_N,b_N are positive integers, so a minimum exists. By (3) in its general form, in A=alpha m^a and in B=beta m^c with m primitive.
If a|c, then (x,y-kappa x^(c/a)) o tau lowers b_N. So there is no divisibility, and a,c>=2. At tau=id, (b) gives a,c>=2, because the gcd of multiplicities of m^a is a. VERIFIED.

## 5. Independent computation (review-opus/oracle_arcs.py, oracle_arcs.log; exit 0, under timeout 120)
Method: valuations along random arcs (N: x'=a t^4, y'=b t; E3; E2: x'=w, y'=1/t; E1; Mbar: x'=1/(tD), D=l0+tw). I stacked 24 random arcs per divisor,
so each linear condition holds identically (dim O(Y) is stable from 12 to 24 arcs). The code uses dense elimination over GF(1000003), with random beta (deg 4), c and l0.
- T0: v_N=4i-19j, v_E3=i-5j and v_E2=-j hold on all 119 monomials (i<=16, j<=6). ord_Mb(f)=-1 and ord_Mb(u)=1.
- T1 (box 119, two seeds): dim O(Y)=79. {span: v_N>=1} has dim 37 (not vacuous), {O(Y): v_N>=0} has dim 1 and {O(Y): v_N>=1} has dim 0.
  On the author's box (i<=12, j<=4) I get their numbers 41/23/1/0.
- T2: on 120 random nonconstant S in O(Y), the measured (s1,s2,s3,sN,m0) give z_i>=0, s2=deg_u, sN>=3s3>=3s2 and sN>=1, with 0 violations.
  The maximum z observed is (6,22,3), and valuations agree across two arcs.
- T3 (behavioural (b)): for P=u and for two P=u+h with h in O(Y) and v_N(h)>=-18, so that in_N P=u is primitive,
  no Q in the O(Y)-box has J(P,Q)=1. Control: with Y dropped, P=u has the mate Q=-f in the full box (solvable). For the two dense P the control is uninformative.
Scope: these are bounded-span checks, not a proof, and no Keller pair is tested.

## 6. Applicability, dependency closure, controls
- Applicability: every actual plane Keller pair whose boundary realises the (N) leaf in the NQ scope. It uses only P,Q in O(Y), J=const!=0, the twig and the s.1 coordinates.
- Reviewed inputs: NQ (i), the twig relations, (Q1)-(Q2), the w9r3 corner data (checkpoint remark only) and AMS (standard, quoted in the NQ review).
  RECALLED (Abhyankar degree-divisibility is equivalent to JC2) appears only in s.5 and is not load-bearing.
- Dimension two: surface intersection numbers on the twig (Lemma P), the two-variable Jacobian weight shift and the UFD common root, and the target coordinate q-g(p).
  In the 3D control (docs/control-normalization.md) none of these exist, and dependence of two leading forms does not follow. The argument does not start there.
- Morrow/Ramanujam model: J=0. It fails s.3(1)-(2), and its forms (f^4u)^2 and (f^4u)^3 are stuck at (2,3), which is consistent with (c).
  Briancon (no mate), Danielewski (no plane target), C*xC and RK (source not A^2), fold cusp (no Mbar): each fails where the author states.
- Minor: s.5 says (Q1)-(Q3) are "compatible" with the stuck state via the model, but the model has z=0 and violates (Q1). The no-go is only heuristic.

## 7. Status recommendation
AM1(a)-(c): INDEPENDENT-PASS-WITH-SCOPE within the card's scope. The (N) leaf is reduced to the AM-stuck sub-cell (c). Row 8c remains OPEN.
