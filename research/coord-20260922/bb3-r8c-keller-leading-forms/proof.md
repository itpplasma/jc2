# Row 8c at the (N) leaf: the node valuation is monomial, and a Keller map must pay >=19 at N (bb3)

- CLAIM (Theorem NQ). Take a realisation of the (N) leaf (o,k,c)=(3,7,4) as in bb2 s.1/s.3: coordinates (f,u) on X=A^2, E5 n X={f=0}=:L0, and twig
  Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N. (i) v_N(f^i u^j)=4i-19j and v_E3=i-5j, and both valuations are MONOMIAL on C[f,u] for every beta, c.
  (ii) If (P,Q) is Keller then max(p_N,q_N)>=19 and max(p_3,q_3)>=5 (p_D:=-v_D(P)). (iii) Twig intersection numbers give p_3=2+2z1+z2,
  p_N=6+7z1+4z2+z3, q_3=3+2z1'+z2', q_N=9+7z1'+4z2'+z3', where z_i, z_i' >= 0 count horizontal zeros of P, Q on E_i.
  Hence Fable's pole identity (p_N,q_N)=o(r,s)=(6,9) (z=z'=0) is IMPOSSIBLE for a Keller pair. More generally, every Keller realisation of the
  leaf needs [2z1+z2>=3 and 7z1+4z2+z3>=13] (P nonconstant on L0) or [2z1'+z2'>=2 and 7z1'+4z2'+z3'>=10] (Q nonconstant on L0).
- STATUS: AUTHOR-PROOF (s.2-4) on the bb2 structure lemma (AUTHOR-PROOF, unreviewed), plus EXACT-COMPUTATION-SCOPED cross-check (check_node.py/.log).
  No review. The (N) leaf with horizontal twig zeros (z or z' large) stays OPEN, so row 8c is OPEN.
- BASE: 3a495f80 (other bb3-* directories untracked; only this directory written).
- CELL: FA/08 row 8c (o=1, e_j | k_j), the (N)/(1,9)-type leaf with o=3; gate for R5(ii) hM=1, R6 depth>=2 and sole-active R7.
- MECHANISM: the Jacobian of leading forms at the node N (weight (4,-19) grading), plus quasi-finiteness of F on the source line L0, which is the X-part of
  the curve E5 lying over the same point q0 as N. The (4,-19) weight of u is the decisive number.
- DEPENDS-ON: bb2-r8c-A-morrow-ramanujam s.1 (explicit model), s.3 (structure lemma: pi|X=(f, c f^5 u+beta(f)); AUTHOR-PROOF, uses AMS, RECALLED);
  w9r3 corner chart Q=u^-s, P=u^-r(A0+u^k w^e) (IPWS inputs, used only for p_1=r=2, q_1=s=3, ord_Mbar=0).
- CONTROLS (failing line). Morrow/Ramanujam model P=g^2, Q=g^3, g=f^4u-l0 f: z=z'=0, (p_N,q_N)=(6,9), g|L0=0, so F contracts L0; it fails s.4
  line (Q1) (quasi-finiteness), exactly because it is not Keller (J=0). C*xC: the source is not A^2, and the s.1 setting (structure lemma) fails.
  Danielewski A^2->Y_(l+1): etale and quasi-finite, but the target is not A^2, so there are no P, Q and no chart; fails at s.1 (pole data).
  Fold cusp W=(z^3+wz,w): proper, hM=0, no Mbar; void at s.1. Briancon: no mate, so fails at (Q1) (needs a Keller pair).
  3D control: no boundary curve tree; the twig relations (s.3) are surface intersection numbers, so the argument does not start. RK maps: source not A^2; fails at s.1.
- FIRST GAP: the non-extremal (N) leaf, where horizontal zeros of P or Q meet E1..E3 (z, z' as in (iii)). There p_N+q_N>15, the N-leading forms are
  forced DEPENDENT (s.2, Lemma N(a)), and an Abhyankar-Moh-type reduction at N or E1 is needed. The task's "o>1 forces dependence" holds exactly here.

## 1. Setting (from bb2, restated)
By bb2 s.3, X=A^2_(f,u) and a birational morphism pi: Xbar'->P^2 satisfy pi|X=(x',y')=(f, c f^5 u+beta(f)), c!=0. Here E3 is the strict transform of
Gamma={x'=0}, the line at infinity L' carries no blow-up, and L0={f=0} is contracted to q0=(0,beta(0)). Blow-ups on Gamma (Gamma^2: +1 -> -3 in Xbar'):
- Over q0 the curve E5 (containing L0) is reached along the germ y'=beta(x'), transverse to Gamma. So some BOUNDARY curve over q0 meets Gamma'
  (the first exceptional curve F1, or a later blow-up of Gamma' n F1).
- A blown-up point q!=q0 of Gamma has a fibre inside the boundary, so it also gives a boundary neighbour of E3.
- E3 is a twig curve with boundary neighbours E2 (L' in Xbar') and N only. So all 4 blow-ups on Gamma' are at q0, and N is their last exceptional curve.
Hence v_N is the (4,1) monomial valuation in (x', y''), y''=y'-q0. (In the bb2 model: N=Ed, (4,1) at p=(0,0), beta=0.)

## 2. Lemma N (node valuation) and Lemma N(a) (leading-form Jacobian)
(i) Put beta~(x')=beta(x')-beta(0), so beta~(0)=0 and v_N(beta~(x'))>=4. Then u=(y''-beta~(x'))/(c x'^5) has initial form in_N(u)=y''/(c x'^5)
of weight 1-20=-19, and in_N(f)=x' of weight 4. A monomial f^i u^j has initial form c^-j x'^(i-5j) y''^j. Distinct (i,j) give distinct monomials,
since j is the y''-degree. So the minimal-weight part of P=sum p_ij f^i u^j cannot cancel, and v_N(P)=min{4i-19j : p_ij!=0}.
The same argument for E3 (v(x')=1, v(y')=0, coefficient (y'-q0)^j/c^j) gives v_E3(P)=min{i-5j}. The two paths of check_node.py agree on 12 random (P,beta).
(ii) The canonical coefficients follow as kappa_N=4-19-1=-16 and kappa_E3=1-5-1=-5. This matches bb2's adjunction values and a chart Jacobian (log).
The twig is toric in (f,u): E1=(-1,3), E2=(0,-1), E3=(1,-5), N=(4,-19). Neighbour sums give (0,0)=0*E1 (0 before the Mbar blow-up), 2*E2 and 4*E3,
so the weights are E1 -1, E2 -2, E3 -4, as in bb2.
Lemma N(a). For the (4,-19) grading, J_(f,u) maps weights (a,b) to a+b+15. Since J(P,Q)=1 has weight 0, v_N(P)+v_N(Q)+15<=0, that is p_N+q_N>=15.
If p_N+q_N>15, the lowest part J(in P, in Q) has negative weight and must vanish, so in_N P and in_N Q are algebraically dependent.
If p_N+q_N=15, then J(in P,in Q) must equal 1. The weight -6 monomials f^i u^j (4i=19j-6) have j=2 mod 4, so j>=2.
The weight -9 monomials (4i=19j-9) have j=3 mod 4, so j>=3. So J(in P,in Q) has u-degree >=4 and never contains the constant 1.
The extremal (6,9) case therefore dies at the leading-form level, dependent or not. Equivalently, in (x',y''):
the weight -20 part of J=x'^-5/c needs {v(P) mod 4, v(Q) mod 4}={0,1}, but (-6,-9) gives (2,3).

## 3. Twig relations (intersection numbers on Xbar)
Write div P = sum_E ord_E(P) E + H_P. Here H_P is the closure in Xbar of the zero curve of P on Y, and it is effective because P is in O(Y).
Set z_i = H_P.E_i >= 0. The corner chart gives ord_Mbar P=0 (P|M=A0 u^-2 is not 0) and ord_E1 P=-r=-2; similarly for Q with s=3.
(div P).E_i=0 for i=1,2,3, with E1^2=-1, E2^2=-2 and E3^2=-4, gives:
- p_2 = p_1+z1;
- p_3 = 2p_2-p_1+z2;
- p_N = 4p_3-p_2+z3.
So p_3=2+2z1+z2 and p_N=6+7z1+4z2+z3, and likewise q_3=3+2z1'+z2', q_N=9+7z1'+4z2'+z3'.
At z=z'=0 this is Fable's (r_N,s_N)=o(r,s)=(6,9) with o=3. Horizontal zeros only RAISE the pole orders at N, and the bound is sharp at z=0.
Check: the model has z=z'=0, (p_3,q_3)=(2,3) and (p_N,q_N)=(6,9) by both the toric path and the chart path (log).

## 4. Theorem NQ (the decisive step, dimension two)
(Q1) F=(P,Q) is etale, hence quasi-finite, so F does not contract the affine line L0={f=0} of X: P(0,u) or Q(0,u) is nonconstant.
(Q2) If P(0,u) has degree d>=1, P contains the monomial u^d, and v_N(u^d)=-19d, v_E3(u^d)=-5d. The valuations are monomial (s.2(i)), so the monomial
cannot cancel: p_N>=19d>=19 and p_3>=5d>=5. The same holds for Q.
(Q3) Insert s.3. P nonconstant on L0 gives 2+2z1+z2>=5 and 6+7z1+4z2+z3>=19. Q nonconstant on L0 gives 3+2z1'+z2'>=5 and 9+7z1'+4z2'+z3'>=19.
In particular z=z'=0, which is the extremal case p_N+q_N=15 of Lemma N(a), is excluded twice: by (Q1)-(Q2), and independently by the u-degree count of s.2.
Every Keller pair in C[f,u] satisfies max(p_N,q_N)>=19. In check_node.py, 40 random tame automorphisms (Keller) all pass.
This is a sanity oracle for the bound, not an independent proof.
Dimension-two content: L0 is the X-part of the exceptional curve E5, which lies over the SAME point q0 as the node N. That is forced by the valence of the
twig curve E3 (s.1). Quasi-finiteness then lets one monomial u^d of large N-pole survive. There is no boundary curve tree in the 3D control.

## 5. What this retires, what stays open
- Retired: "the (N) leaf is realised with the pole identity (p_N,q_N)=o(r,s) by some Keller pair". Also retired: the (N) leaf with
  (2z1+z2<=2 or 7z1+4z2+z3<=12) AND (2z1'+z2'<=1 or 7z1'+4z2'+z3'<=9), i.e. both branches of (Q3) fail.
  The bb2 counter-model sits exactly in the retired range, and it is non-Keller at line (Q1).
- Not retired: Fable (A) as a DICTIONARY for o (o=det of the chain). What fails is its pole-order reading (r_N,s_N)=o(r,s) for Keller pairs:
  a Keller realisation of the (N) leaf must carry horizontal twig zeros.
- OPEN (first gap): (N) leaves with enough horizontal twig zeros. Example: z=(0,3,1), giving p_N=19 and p_3=5, with P|L0 of degree 1 and N-leading forms dependent.
  Next checkpoint: combine (Q1) with J|L0 = P1 Q0' - P0' Q1 = 1, where P=P0(u)+f P1(u)+O(f^2), and with the E1-grading.
  In the E1-grading P_-2=c1 H^2 and Q_-3=H^3, H=(lambda-l0)G(lambda), lambda=f^3 u, and z1=2 deg G, z1'=3 deg G (from the E1 face).
  These give an AM-type reduction on E1 u E2 u E3. Also test whether any other o>1 leaf has L0-type pole weight v_N(u)<-(p_N,q_N)
  at z=0; this generalisation is not claimed here.
- NON-CLAIMS: no JC2 statement, no review. The structure lemma of bb2 s.3 is a dependency (AUTHOR-PROOF), and its AMS input is RECALLED.
  The E1-face statement z1=2 deg G is AUTHOR-READING (counting roots at lambda=0 needs care) and is not used in Theorem NQ.
