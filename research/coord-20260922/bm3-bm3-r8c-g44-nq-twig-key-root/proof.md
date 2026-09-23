# G44/NQ h77 twig (10,1,0): the K7 target key root is face-determined and cannot exclude (bm3)

- CLAIM: Proposition V (vertex-cone key root) on the lambda0=0 branch, plus No-go K7@h77. For R=P^3-lambda Q^2: ord_N R=-7M,
  ord_E3 R=-2M, in_N R=in_E3 R=r(uf^3)^M with M in {14,22,33,44,55}; the C[P,Q]-normalized root R* has M=14 and (4,-1)-face
  K u^4f^2(t-alpha)^9(11t-13alpha), t=uf^4. No L0 monomial is ever N- or E3-initial, so the K7 contradiction cannot occur.
- STATUS: AUTHOR-PROOF (unreviewed) for Prop V and the no-go; support arithmetic EXACT-COMPUTATION-SCOPED (sympy + PARI/GP,
  check_sympy.log, check_gp.log, both ALL PASS). The intended exclusion of h77/(10,1,0) is NOT proved: it stays OPEN. h209 not attempted.
- BASE: cb36594a (HEAD during work f6baa25b; the new commits touch G44 but none of the inputs used here).
- CELL: FA/08 row 8c (b1), NQ exact same-morphism carrier, d=22, G44 (88,132), h_N=77, twig (10,1,0), lambda0=0.
- MECHANISM: K7 target key root R=P^3-lambda Q^2 with J(P,R)=-2 lambda kappa Q, read at every weight of the normal cone of the vertex (22,66).
- DEPENDS-ON: G44 original edges (C_20260923_ROW8C_G44_ORIGINAL_EDGES, IPWS); NQ/G44 twig refinement s.6 (IPWS); NQ monomial
  formula ord_N=min(4j-19i) (connector s.5, IPWS); dependent-leading-form lemma (as used in K7 s.2(c) and G44 original-frame s.2).
- CONTROLS: h19 square-root pair fails at S1 (not in C[f,u], no vertex (22,66)); Morrow J=0 at S2(a); beta=f^4 is not a control here (S0);
  twoform nonstub pair at S1; 3D control at S2; C*xC pairs, RK maps at S1; Danielewski at S0/S1; fold cusp at S2(a), Briancon at S2. See s.5.
- FIRST GAP: NQ adds nothing at the vertex: N,E3,E2 lie in the open normal cone of (22,66) whose walls are the reviewed faces. Any
  exclusion must use Newt(P) below the lower endpoint (6,2) or other non-face data (open in G44 original-frame).

## 0. Carrier and conventions
Monomials u^i f^j are written as points (i,j). On the lambda0=0 branch the reviewed frame is (U,V)=(u,f), so the reviewed faces are
  ell_(4,-1)(P)=c g^2, ell_(4,-1)(Q)=c' g^3, g=u^3 f (t-alpha)^8, t=u f^4, alpha!=0 (value 22, 33);
  ell_(-2,1)(P)=c h^22, ell_(-2,1)(Q)=c' h^33, h=f(f^2u-beta), beta!=0 (value 22, 33).
The vertex coefficients (of u^22f^66, u^33f^99) of the two faces agree, so the same c, c' appear. Poles as linear forms on (i,j):
N (19,-4), E3 (5,-1), E2 (1,0) (NQ(i), connector s.5; the shear u=c u_old+q(f) preserves them). J(A,B)=A_u B_f - A_f B_u.
For a weight w=(w_u,w_f) write d_w for the maximal w-value on the support and top_w for the w-initial form. J lowers d_w by s_w=w_u+w_f:
s=15 (N), 4 (E3), 1 (E2), 3 (4,-1), -1 (-2,1). kappa=J(P,Q) is a nonzero constant, so J(P,R)=-2 lambda kappa Q.

## 1. The vertex cone (step S0/S1)
(4,-1) and (-2,1) are the two edges at the vertex (22,66) of Newt(P) and at (33,99) of Newt(Q), so the normal cone of those vertices is
C=cone{(4,-1),(-2,1)}. Then N=11/2(4,-1)+3/2(-2,1), E3=3/2(4,-1)+1/2(-2,1), E2=1/2(4,-1)+1/2(-2,1) lie in the open cone C°
(check A). Hence for all w in C°: top_w P=c u^22f^66, top_w Q=c'u^33f^99 (check B reproduces p_N=154, p_3=44, deg_u=22 and
231, 66, 33, each at a unique point). The twig (10,1,0) poles are these vertex values; the NQ data on this branch are a function of the faces.
lambda:=c^3/c'^2 cancels top_w(P^3) against lambda top_w(Q^2) for EVERY w in the closed cone C, including both whole faces (g^6, h^66).
So d_w(R)<3 d_w(P) on C.

## 2. Proposition V (step S2: the Jacobian dichotomy on C)
Fix w in C, put D=d_w(P), rho=d_w(R). J(P,R)=-2 lambda kappa Q has top_w=-2 lambda kappa top_w Q at weight 3D/2.
 (a) rho < D/2+s_w is impossible (all w-weights of J(P,R) would be <3D/2).
 (b) rho = D/2+s_w (Jacobian case): J(top P, top R)=-2 lambda kappa top Q.
 (c) rho > D/2+s_w (dependent case): J(top P, top R)=0, so top R=r G^k with top P=c G^n, G not a proper power.
Interior w in C°. top P is the monomial u^22f^66 and J(u^22f^66,u^a f^b)=(22b-66a)u^(21+a)f^(65+b). Its kernel on monomials is the
ray b=3a (check C, both engines). So (c) gives top_w R=r(uf^3)^M (one point, since w.(1,3)>0 on C); (b) gives top_w R=r u^12f^34 plus
possibly one ray monomial of equal weight, with r=lambda kappa c'/(22c) (the point (12,34) is the unique solution; check C).
Lower wall w=(4,-1): D=22, s=3. (b) means rho=14 and top R solves J(g^2,H)=K g^3. With H=gF this is J(g,F)=K g/2, F of weight 3,
i.e. the reviewed polynomial auxiliary F=uf h(t), h=(t-alpha)(11t-13alpha) up to scale. The kernel adds r g^k of weight 11k!=14, so
  top_(4,-1) R = K' u^4 f^2 (t-alpha)^9 (11t-13alpha),  support (4+k,2+4k), k=0..10, endpoints (4,2), (14,42)   (check D, both engines).
(c) means rho=11m with 14<11m<66, m in {2,3,4,5}, top R=r g^m, u-maximal endpoint (11m,33m).
Upper wall w=(-2,1): D=22, s=-1, (b) would need rho=10.

Proposition V. Let M:=rho_(4,-1)(R) in {14,22,33,44,55}. Then (M,3M) is the unique w-maximal point of supp R for every w in C°. Hence
  ord_N R=-7M, ord_E3 R=-2M, deg_u R=M, in_N R=in_E3 R=in_E2 R=r(uf^3)^M,
  ord_N J(P,R)=-231, ord_E3 J(P,R)=-66 (those of Q), top_(-2,1) R=r h^M (dependent), and d_(-2,1)(R)=M.
Proof. The lower-wall top contains (M,3M) as its high-u endpoint; points just inside C off (4,-1) favour larger i, so (M,3M) is the
top for w near (4,-1). A ray point (m,3m) with m>M has (4,-1)-value m>M=rho_(4,-1), so it is absent; ray points with m<M lose on C°
because w.(1,3)>0 there; (12,34) loses because w.((M,3M)-(12,34))>0 on C° for every admissible M (check G; for M=14 it is
w.(2,8), zero exactly on the wall (4,-1)). Any other point that tied or won at some w in C° would make top_w R of neither form (b) nor
(c). So (M,3M) wins on all of C°. At (-2,1) its value M>=14>10 excludes (b), so top_(-2,1) R=r h^k, and its u-maximal endpoint (k,3k)
must be (M,3M). The J orders follow from J(P,R)=-2 lambda kappa Q and check B. QED
Normalization. The dependent values M=22,33,44,55 are the weights of P, Q, P^2, PQ and are removed by R*:=R-mu_1P-mu_2Q-mu_3P^2-mu_4PQ.
J(P,R*)=-2 lambda kappa Q - mu_2 kappa - mu_4 kappa P keeps top_w = -2 lambda kappa top_w Q on C, and each step lowers rho_(4,-1).
The descent stops only in case (b): the normalized key root has M=14, ord_N R*=-98, ord_E3 R*=-28, in_N R*=r(uf^3)^14, and lower
face K'u^4f^2(t-alpha)^9(11t-13alpha). Surviving exponent pattern (check F): supp(gF) on 4i-j=14 from (4,2) to (14,42), supp(h^14)
on j-2i=14 from (0,14) to (14,42), vertex (14,42) on all of C°. Every leading bracket test of the mechanism passes there:
exactly at (4,-1) (J(g^2,gF)=-g^3, both engines), and trivially (vanishing leading bracket above the threshold) on C° and at (-2,1).

## 3. No-go: why the K7 contradiction cannot occur at h77 (the retirement statement)
K7 closed h_N=7 because an L0 monomial u^D of R was N-initial with pole 19D outside the Jacobian-allowed window. Here:
 (i) Lemma L0 (K7 s.4) needs m not a proper power and 19D>5h=385. Both fail: in_N P=c(uf^3)^22, m=(uf^3)^11, and
     D=deg R(0,u)<=max(3 deg P(0,u), 2 deg Q(0,u))<=max(15,16) (P(0,u), Q(0,u) have 4i<=22, 4i<=33), so 19D<=304 (check H).
 (ii) Unconditionally: supp R lies in 4i-j<=rho_(4,-1)(R)=M, so an L0 point (D,0) has 4D<=M. Since N=4(4,-1)+3(1,0) and
     E3=(4,-1)+(1,0): 19D<=4M+3D<=19M/4<7M and 5D<=5M/4<2M (check H). The vertex (M,3M) of Prop V strictly dominates every
     L0 monomial at N and at E3, for every admissible M, raw or normalized.
 (iii) The allowed windows are nonempty and hit: N-poles 7M in {98,154,231,308,385} lie in {92} u 7Z cap (92,462); E3-poles 2M in
     {28,...,110} lie in {26} u 2Z cap (26,132) (check G). The windows are wide because m is a proper power (radical weight -7, E3 -2).
Retired implication (exact): "On the NQ carrier at G44, lambda0=0, h_N=77, twig (10,1,0), the K7 key root R=P^3-lambda Q^2 with the
N/E3 monomial orders, J(P,R)=-2 lambda kappa Q and the forced L0 monomial yields a contradiction." It is false: Prop V computes the
N/E3 initial data of R and R* from the reviewed faces, and the M=14 pattern passes every test that the mechanism applies.
Equivalence: since N, E3, E2 are interior to the vertex cone C, every leading-form statement about P, Q, R, J(P,R) at these valuations is
the Newton-polygon statement at the vertex (22,66). It adds nothing to C_20260923_ROW8C_G44_ORIGINAL_EDGES; the auxiliary F that already
passed the "cheapest falsifier" there IS the key-root top form at (4,-1). NOT retired: an iterated root (R*^11-nu P^7, next AM
approximate root, in_C R*^11 ~ P^7) or any use of Newt(P) below (6,2); these are the genuine next inputs.

## 4. Second instance (h209, twig (10,34,0), lambda0!=0): not attempted (first checkpoint stop)
Only the orientation: in (f,u) the N- and E3-initial of P is A(0)u^22 (point (22,0), poles 418 and 110), radical u, proper power 22.
The Jacobian point is (12,1) (N-pole 224), the dependent candidates are u^k, 12<=k<=65. The frame (u,f+lambda0) moves the faces
off the (f,u) monomial grid, so s.1 does not apply verbatim. No claim.

## 5. Controls (line where each fails)
- Formal h19 square-root pair: not in C[f,u] and h_N=19. No polynomial Newton polygon with vertex (22,66) and the reviewed faces: S1.
- Morrow dependent outputs P=G^2, Q=G^3: kappa=0, so J(P,R)=0 and case 2(a) (rho<D/2+s impossible) is void: S2 step (a).
- Hostile beta=f^4 (ord_E1(u)=1): not a counter-model to any step here. S0 uses only the N/E3/E2 monomial formula, valid after the shear
  (connector s.3, s.5), and never the raw E1 order of u. This is exactly the case the connector keeps inside the carrier.
- Formal nonstub pair (row8c-twoform-boundary-low): formal along one line, with no global polynomial support and no G44 faces: S1.
- 3D control (docs/control-normalization.md): no two-variable bracket and no plane Newton polygon; the kernel-is-a-ray and
  top-P-monomial dichotomy of S2 is a two-variable Poisson statement.
- C*xC punctured-plane pairs, RK maps: the source is not A^2 = Spec C[f,u], so no N/E3 on a polynomial ring; they fail at S0/S1.
- Danielewski etale A^2->Y_(l+1) (review-luna): no target coordinates, so no R: S0. Fold W=(z^3+wz,w): JF nonconstant: S2(a).
- Briancon: no mate Q, so no R: S2 void.
- Positive control of the no-go: the M=14 pattern (check F) realises every hypothesis the K7 mechanism tests at N, E3 and L0.
  It is a leading-form model, not a polynomial Keller pair.

## 6. Checks
check_sympy.py (sympy 1.14) and check.gp (PARI/GP, solves the auxiliary from an ansatz rather than copying h) both end ALL PASS,
each under 10 s. They verify cone membership, vertex uniqueness, the Jacobian point (12,34) with coefficient -44 and the ray kernel,
J(g^2,gF)=-g^3 exactly with support (4,2)..(14,42), J(h^22,h^14)=0, the admissible M and windows, and L0 domination.
The dependent-leading-form lemma and the faces are reviewed inputs, not recomputed.
Refresh note: commit 9db2459c (connector g44-e1-return-obstruction, AUTHOR-PROOF, unreviewed) claims all of G44 by E1 return. It is
independent of this note and would subsume both NQ branches if it passes review. It is not used here.

CLAIM: Prop V (lambda0=0): ord_N R=-7M, ord_E3 R=-2M, M in {14,22,33,44,55}, in_N R=r(uf^3)^M; normalized R* has M=14 with lower
  face K'u^4f^2(t-alpha)^9(11t-13alpha). The K7 key root cannot exclude h77/(10,1,0) (s.3). The exclusion itself is OPEN.
STATUS: AUTHOR-PROOF (unreviewed) + EXACT-COMPUTATION-SCOPED arithmetic (sympy, PARI/GP). Intended exclusion: OPEN.
BASE: cb36594a.  CELL: row 8c (b1) NQ G44 (88,132), h_N=77, twig (10,1,0), lambda0=0.
MECHANISM: K7 key root read on the vertex normal cone; no-go by face determination.
DEPENDS-ON: G44 original edges (IPWS), NQ/G44 twig refinement and NQ monomial formula (IPWS), dependent-leading-form lemma.
CONTROLS: s.5 (h19 pair S1, Morrow S2(a), beta=f^4 not a control (S0), nonstub S1, 3D S2, C*xC/RK S0-S1, Danielewski S0, fold S2(a), Briancon S2).
FIRST GAP: data below the lower endpoint (6,2) of Newt(P), or the iterated approximate root R*^11-nu P^7; h209 branch untouched.
NON-CLAIMS: no exclusion of G44, of either NQ branch or of row 8c; no NQ production from arbitrary row-8c data; no JC2 statement.
