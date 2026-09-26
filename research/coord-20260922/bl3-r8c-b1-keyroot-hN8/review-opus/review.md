# Fresh review of bl3-r8c-b1-keyroot-hN8 (Props K8/K9, Lemma W, Lemma L0*, Lemma PP, h<=30 table)

CARD
- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for Lemma W, Props K8/K9, Lemma L0* (N and E3), Lemma PP, the h=14 non-square exclusion and the h<=30 table.
- SCOPE: an actual Keller pair P,Q in C[f,u], J=kappa!=0, realising the (N) leaf (3,7,4) at the NQ/TD contract (same as K7): chart (0), twig
  Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N, L0={f=0}, v_N=(4,-19), v_E3=(1,-5) monomial, z=2m, z'=3m. v_E2=-deg_u is not used.
- EXCLUDED: h_N=8 and h_N=9 (all four twig data). With the table: every datum with h_N<=13 or 15<=h_N<=18, and h_N=14 unless phi is a square.
- NOT EXCLUDED: h_N=14 with m_E3=(f^3u psi(f^5u))^2; h_N=19 (the (2,3) cancellation); the other OPEN data up to 30; every h_N>30; the (N) leaf; row 8c;
  production of the NQ contract from an arbitrary residual source (the open (b1) adapter). The table is finite (EXACT-COMPUTATION-SCOPED).
- DEPENDENCIES: NQ (i)-(iii) and (Q2) (Opus IPWS), TD (ii)-(iii) (Opus IPWS), the K7 kernel step (Opus IPWS). No unreviewed input.
- COMPUTATION: all three author scripts rerun byte-identical, exit 0. My own oracle is review-opus/oracle.py (oracle.log, exit 0): brute-force box, sympy exact kernels,
  random exact L0 degrees. No code is shared, and it reproduces the whole h<=30 table.
- CONTROLS: the argument needs the plane (monomial v_N, v_E3 on C[f,u]; L0) and the mate (TD z=2m; J(P,S) identity; L0 immersion). See s.5.
- MINOR: (a) in_E3 P=c m_E3^2 is not stated in TD(iii) (only at N). It follows from TD(ii) at E3, as s.3 shows; the proof should say so. (b) D ignores P0==0 or Q0==0 (harmless, D=2 or 3).

## 1. Frozen inputs
HEAD 6f745727. The directory is untracked. sha256 prefixes: proof.md 82f4e50b8dbffce8, check_hn8.py 12dd99e0cf6d61a0, oracle_hn8.py 7b526346f14e2624,
check_e3.py d42fc3eaeaa6379d (the .py prefixes match the author's), check_hn8.log caf95089994e9d8a, oracle_hn8.log 879d4210498e5161, check_e3.log e20b2cc64b81b2d2.
I also read the K7 proof and its Opus review, the NQ proof s.2-4 (bb3-r8c-keller-leading-forms) and the TD claim with its Opus review card.
Registry grep (h_N, keyroot, NQ/TD contract): no prior entry. A sibling, bl3-r8c-b1-hN8-9-twig-oracle (unreviewed ECS), reaches the same h=8,9 result by the
same E3 window. It is corroboration, not a separate theorem; the coordinator should merge the two.

## 2. Lemma W, Props K8/K9 (reconstructed)
v_N(P)=-p_N is attained by some monomial f^iu^j (v_N is monomial), and every monomial has i-5j>=-p_3 (v_E3 is monomial). From 4i-19j=-p_N we get i=(19j-p_N)/4>=0,
i-5j=-(j+p_N)/4, and 3j=p_N mod 4. So j=-p_N mod 4 and p_N/19<=j<=4p_3-p_N. The NQ twig relations give 4p_3-p_N=p_2-z3. Verified.
TD(iii) gives p_N=2h and h=3+7m1+4m2+m3. For h=8, m=(0,1,1) or (0,0,5); for h=9, (0,1,2) or (0,0,6). Then 4p_3-p_N is 0, -8, -2, -10 respectively.
Every window is empty (j>=1 is needed), so v_N(P)=-2h is impossible. The argument uses no leading form, no L0 and no D. Verified by hand and by brute force.
The TD-free remark is also right. With p_N=16 and j=0 mod 4, j>=4 forces p_3>=5 and z1>=2, which contradicts 7z1+4z2+z3=10.
So at h=8 the Keller input enters only through TD (p_N=2h). h=9 genuinely needs z=2m; the non-TD z=(0,3,0) passes, as the author says.

## 3. Lemma L0* (reconstructed)
J(P,G(P,Q))=kappa G_Q. So J(P,S)=-2 lambda kappa Q-kappa(a2+a4 P) has v=-3h_v. The v-grading shift is s=-(alpha+beta): 15 at N, 4 at E3.
Every monomial of J(P,S) has weight >= v(S)-2h_v+s, which gives v(S)<=-h_v-s. S!=0, and the values are bounded integers, so S_max exists.
If v(S)<-h_v-s, then J(m_v,in S)=0. The algebraic closure C[g] of C[m_v] is torus stable, so g is homogeneous of nonzero weight, m_v=cg^k, and k=1.
Then in S=r m_v^j. Also -6h_v<v(S)<-h_v-s, because v(R)>-6h_v (TD(ii)) and v(G)>=-5h_v. So j is in {2,...,5}, and m_v^j=in(P,Q,P^2,PQ) up to a scalar.
Subtracting it contradicts maximality. Verified.
L0 step: when 3d_P!=2d_Q, the G-terms have degree <=max(d_Q,2d_P,d_P+d_Q), which is strictly below D. So u^D is a monomial of S and v(S)<=v(u^D). Verified.
Immersion: on f=0, P_f Q0'-P0'Q_f=kappa, so (P0',Q0')=(1). This gives D>=2, including the omitted P0==0 or Q0==0 cases.
Minor (a): at E3, TD(ii) gives in P^3=lambda in Q^2. In the UFD C[f,u] this makes in P=c m^2 and in Q=c'm^3, with m homogeneous (a factor of a homogeneous
element in a Z-graded domain is homogeneous). So h_3=p_3/2=1+2m1+m2. Verified.

## 4. Lemma PP, the h=14 dichotomy and the table
PP: the top-j monomial of m^2 survives, so W gives 2j_max<=2(1+m1-m3). Each monomial of g (weight -h/k<0) has j>=1, so m=g^k has j>=k. Verified.
h=14, m=(1,1,0): (p_3,p_N)=(8,28). The unique window monomial is f^12u^4, so m_N=(f^3u)^2.
The E3 weight -8 monomials with v_N>=-28 are f^12u^4(f^5u)^k, so in_E3 P=f^12u^4 Phi(f^5u) with Phi(0)=c!=0. Since f^5u-a is irreducible for a!=0,
m_E3=f^6u^2 phi(f^5u), and gcd(6,2)=2 means m_E3 is a proper power iff phi is a square.
Q2 gives d_P<=1 and d_Q<=2, so there is no cancellation and D>=2, and E3-L0* gives 10>8. The non-square case is EXCLUDED. At N the pp values
{-35,...,-77} (odd powers of f^3u) leave the square case OPEN. Verified.
The same Q2 count shows that cancellation needs d_P>=2, hence h>=19, so L0* applies to every non-pp datum with h<=18.
Table: my oracle derives the data from the NQ closed forms, finds the windows and m-supports by brute force (every m-support is a single monomial),
builds the L0 pairs by brute force (including P0==0 or Q0==0) and forms the pp value sets. It reproduces the author's statuses exactly:
OPEN at h=14, 19, 21, 22, 24-26, 28-30, and nothing OPEN at h<=13 or 15-18.

## 5. Controls and dimension two
- Plane control without a mate (TD review: P=t^2+u^3, Q=t^3; also Morrow g^2,g^3): there is no TD, so z=2m is not available and h=9 passes W.
  J=0 kills the identity J(P,S)=-2 lambda kappa Q and the L0 immersion. Morrow passes W (p_N=6); that is correct, because W is a pole statement.
- Graded C x C* pair (u^2, u^3+lam f/u): Q is not in C[f,u], so it fails at s.1. Its (p_3,p_N)=(10,38) and R0(0,u)=0 match exactly the h=19 cancellation gap.
  The author labels this as a gap, not an exclusion. I confirmed that the nodal (u^2,u^3+5u) cancels exactly.
- 3D control, fold, Briancon, RK, C* x C: void at s.1, since they have no twig, no monomial vertex pair and no L0.
  The decisive two-variable fact is tr.deg 1: J(m,s)=0 implies s in C[g]. No dimension-free step proves the 3D control invertible.

## 6. Computations (own path)
oracle.py: (A-D) the table as in s.4, plus the TD-free p_N=16 statement. (E) exact sympy nullspaces of s->J(m^2,s) on truncated weight spaces:
for non-pp multi-monomial m (f^3u(1+2t), f^3u(1+t)^2, t=f^19u^4) the kernel is C*m^j; for pp m=(f^3u(1+t))^2 there is a kernel at weight -21;
E3 grading at h=14 gives the same dichotomy. (F) 60 random exact trials of deg S(0,u)=max(3d_P,2d_Q), and the nodal-cubic cancellation.
Result: ALL PASS, exit 0, under timeout 120.
