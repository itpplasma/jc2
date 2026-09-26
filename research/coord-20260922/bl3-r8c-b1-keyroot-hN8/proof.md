# Row 8c (b1), (N) leaf: h_N=8 and h_N=9 fail the E3/N monomial window; the Jacobian key-root bound improves to 19D<=h+15 (bl3)

- MECHANISM: K7 extension. (W) E3/N monomial window: the pole orders (p_3,p_N) must be attained by one monomial of C[f,u].
  (L0*) key root R=P^3-lambda Q^2, maximised over R+span{1,P,Q,P^2,PQ}; the Keller identity J(P,S)=-2 lambda kappa Q+(higher) fixes
  v(S_max)=-h_v-s_v at every monomial twig vertex v (s_N=15, s_E3=4); the L0 monomial u^D and the L0 immersion (D>=2) finish.
- CLAIM. At the NQ/TD contract (the same contract as K7): (1) Prop K8/K9: there is no Keller realisation with h_N=8 or h_N=9. Each of
  the two twig data per h has NO monomial of v_N-weight -2h with v_E3>=-p_3, so there is no in_N P at all (s.2). (2) Lemma L0* (general h):
  if m is not a proper power and 3d_P!=2d_Q (d_P=deg P(0,u), d_Q=deg Q(0,u)), then 19max(3d_P,2d_Q)<=h+15. With the L0 immersion,
  max(3d_P,2d_Q)>=2, so h_N>=23. The same holds at E3 with 5D<=h_3+4, h_3=1+2m1+m2. (3) Lemma PP: if m=g^k with k>=2, then m1>=m3+k-1.
  Scoped table (exact, h<=30): every datum with h<=13 or 15<=h<=18 dies at (W) or L0*. First escapes: h=14, m=(1,1,0), m=(f^3u)^2
  (proper power), and h=19 (three data, m=u, cancellation (d_P,d_Q)=(2,3)).
- STATUS: (1) AUTHOR-PROOF (unreviewed) on IPWS inputs, plus EXACT-COMPUTATION-SCOPED with two independent code paths.
  (2)-(3) AUTHOR-PROOF (unreviewed). The h<=30 table is EXACT-COMPUTATION-SCOPED (finite; not a proof beyond h<=30).
  Every datum surviving at h_N=14 or at h_N>=19 stays OPEN. No promotion.
- BASE: 6f745727 (origin/main at writing). Only this directory is written.
- CELL: FA/08 row 8c, (N) leaf (3,7,4), AM-stuck (b1), NQ/TD contract; FA/17 s.3 RED (b1) "smallest h_N=8"; FA/17 s.5 attack 1.
- DEPENDS-ON: NQ(i) (v_N=(4,-19), v_E3=(1,-5) monomial on C[f,u]); NQ s.3 twig relations p_2=p_1+z1, p_3=2p_2-p_1+z2, p_N=4p_3-p_2+z3,
  (p_1,q_1)=(2,3); (Q2) u^d in P implies 5d<=p_3 and 19d<=p_N. TD(ii)-(iii) (z=2m, z'=3m, v(R)>3v(P) on [E1,N], in_v P=c m_v^2); all Opus IPWS.
  J_(f,u)(P,Q)=kappa!=0. The K7 lemma (reviewed) that J(m^2,s)=0 with s homogeneous and m not a proper power gives s=r m^j.
  Not used: v_E2=-deg_u, Thm OC, the chart, node-wise (V), or leading forms alone.
- CONTROLS (line where each fails):
  - Graded C x C* pair P0=u^2, Q0=u^3+lam f/u: Q0 is not in C[f,u] (f/u), so (W) and L0* do not apply (s.1). Its pole shape
    (p_3,p_N)=(10,38), m=u, is exactly the h=19 datum (0,4,0), and R0(0,u)=0 is the (2,3) cancellation escape (s.4). It is a control for the gap.
  - Morrow P=g^2, Q=g^3, g=f^4u-l0 f: (p_3,p_N)=(2,6) PASSES (W) (h=3; (W) is a pole statement). It fails at the L0 immersion
    (P(0,u)=Q(0,u)=0, a point) and at L0*'s identity J(P,S)=-2 lambda kappa Q (J=0).
  - Fold W=(z^3+wz,w): JF is not constant, so L0* (J(P,S)) and the immersion step fail. It has no twig, so (W) is void.
  - Briancon: no mate Q, so there is no R and L0* is void. Danielewski A^2->Y_(l+1) (review-luna): no target coordinates (P,Q), so it is void at s.1.
    RK maps and C* x C pairs: the source is not A^2 and there are no NQ coordinates (f,u), so it fails at s.1.
  - 3D control (docs/control-normalization.md): no boundary twig and no monomial vertex pair (E3,N), so (W) does not start. L0* uses
    two-variable facts: the J weight shift and "J(m^2,s)=0 implies s in C[m]" (transcendence degree 1).
- FIRST GAP: h_N=14, m=(1,1,0) with m_N=(f^3u)^2 and m_E3=(f^3u psi(f^5u))^2 (a proper power at both monomial vertices). Here v_N(S_max) is in
  {-49,-63,-77}, in S=r(f^3u)^(7,9,11), and the next target key polynomial is needed. Next come h=19 (the (2,3) nodal-cubic cancellation) and h>=21.
- NON-CLAIMS: no exclusion of h_N=14, of h_N>=19, of the (N) leaf or of row 8c. No production of the NQ contract from an arbitrary source.
  No JC2 statement. The general induction on h_N belongs to connector/Sol/Astra Max; L0* and PP are offered to it as lemmas.

## 1. Setting
X=A^2_(f,u), P,Q in C[f,u], J(P,Q)=kappa. v_N(f^iu^j)=4i-19j and v_E3=i-5j are monomial (NQ(i)). J maps weights w1,w2 to w1+w2+s,
with s_N=15 and s_E3=4. By TD(iii), z=2m and z'=3m, so p_N=2h and q_N=3h with h=3+7m1+4m2+m3. Also p_3=2h_3 and q_3=3h_3,
with h_3=1+2m1+m2, and p_2=2+2m1. By TD(ii) at v in {E3,N}: in_v P=c_v m_v^2, in_v Q=c_v' m_v^3 and v(R)>-6h_v.

## 2. Lemma W and Propositions K8, K9
Lemma W. p_N=-v_N(P) is attained by a monomial f^iu^j of P, and every monomial of P has i-5j>=-p_3. With i=(19j-p_N)/4 this means
there is an integer j with j = -p_N mod 4 and p_N/19 <= j <= 4p_3-p_N = p_2-z3. The same holds for Q with (q_2,q_3,q_N,z3').
(Proof: v_N is monomial, so its minimum is attained by a monomial; v_E3 is monomial, so every monomial is bounded; solve for i.)
h=8: 7m1+4m2+m3=5, so m=(0,1,1) or (0,0,5).
 - m=(0,1,1): z=(0,2,2), z'=(0,3,3), p=(p_2,p_3,p_N)=(2,4,16), q=(3,6,24). The P-window is j<=4*4-16=0 < 16/19, so it is empty.
   Directly: the weight -16 monomials are f^(15+19k)u^(4+4k), with v_E3=-5-k<-4. There is no in_N P, so no m, D or (c)/(d) is needed.
   (P(0,u) is constant and deg Q(0,u)<=1 by (Q2).) The Q-window is also empty: j<=0.
 - m=(0,0,5): z=(0,0,10), p=(2,2,16), q=(3,3,24). The windows are j<=-8 and j<=-12, both empty. It also dies by (Q1)
   (P and Q are constant on L0).
 Moreover, p_N=16 fails (W) for EVERY twig datum z with p_1=2, whether or not TD holds (check_hn8, line "p_N=16 fails").
h=9: m=(0,1,2) gives p=(2,4,18), window j<=-2; m=(0,0,6) gives p=(2,2,18), window j<=-10. Both are empty; Q is empty too.
 (Without TD, p_N=18 passes (W) for z=(0,3,0) and (1,1,1). So h=9 uses z=2m.)
So h_N=8 and h_N=9 have no Keller realisation at the NQ/TD contract. The h=7 datum (0,0,4) also dies at (W). QED.

## 3. Lemma L0* (the key-root bound, both vertices)
Let v be N or E3, and let m_v (weight -h_v) not be a proper power. Put S=R-G with G in span{1,P,Q,P^2,PQ}. Then
J(P,S)=-2 lambda kappa Q - kappa d_QG(P,Q). The d_QG terms have v>=-2h_v>-3h_v, so v(J(P,S))=-3h_v. Every monomial of J(P,S)
has weight >=v(S)-2h_v+s, so v(S)<=-h_v-s. Take G maximising v(S): the values are integers bounded above, so a maximum exists.
If v(S)<-h_v-s, then J(in P,in S)=0, so in S=r m_v^j. Since v(S)>-6h_v (by v(R)>-6h_v and v(G)>=-5h_v), j is in {2,3,4,5}. Each such
m_v^j is a scalar times in(P^a Q^b) with 2a+3b=j, so subtracting it raises v(S). That contradicts maximality. Hence v(S_max)=-h_v-s.
On L0: S(0,u)=P0^3-lambda Q0^2-G(P0,Q0). If 3d_P!=2d_Q, then deg S(0,u)=max(3d_P,2d_Q)=:D for every G, since the G-terms have degree
<=max(2d_P,d_P+d_Q)<D. So u^D is a monomial of S and -h_v-s=v(S)<=v(u^D). This gives 19D<=h+15 at N and 5D<=h_3+4 at E3.
L0 immersion: on f=0, J=kappa reads P_f(0,u)Q0'-P0'Q_f(0,u)=kappa, so gcd(P0',Q0')=1. Hence P0 constant forces d_Q=1, and Q0 constant
forces d_P=1. So D>=2 whenever it is defined. Then N gives h>=23, and E3 gives h_3>=6.
This strengthens K7's Lemma L0 (19D>5h there, 19D>h+15 here) and needs no window (-6h,-5h) other than j<=5. It reproves K7: D=2, 38>22.

## 4. Lemma PP (the proper-power case) and the first escapes
Every monomial of m_N has 1<=j<=1+m1-m3. The top-j monomial of m^2 (resp. m^3) survives, and (W) caps its j at p_2-z3=2(1+m1-m3)
(resp. 3(1+m1-m3)). The weight is negative, so j>=1. If m_N=g^k, every monomial of m_N has j>=k, so k<=1+m1-m3. Hence m1>=m3+k-1>=1
and h>=10. In the proper-power case the maximal S may stop at in S=r g^j' with k not dividing j', v(S)=-j'h/k in (-6h,-h-15).
L0* then excludes only when 19D>(6-1/k)h; at h=14 (k=2, D<=4) 76<77 fails. This is the genuine escape (i).
h=14, m=(1,1,0): (p_3,p_N)=(8,28), (q_3,q_N)=(12,42). The N-window forces in_N P=c f^12u^4, so m_N=(f^3u)^2 and k=2. L0 pairs
(d_P,d_Q) are (0,1),(1,0),(1,1),(1,2), with no cancellation, so D>=2. At N, v(S_max) is in {-49,-63,-77} (odd powers of f^3u, <=-38).
At E3 (h_3=4) the N bound forces in_E3 P in f^12u^4 C[f^5u], so m_E3=f^6u^2 phi(f^5u) with phi(0)!=0 (the f^12u^4 coefficient).
If phi is not a square, m_E3 is not a proper power, and E3-L0* gives 5D<=8, contradicting D>=2: EXCLUDED. If phi=psi^2, then
m_E3=(f^3u psi(f^5u))^2 and the case stays OPEN.
h=19 (data (0,4,0),(1,2,1),(2,0,2); m_N=u): the pair (d_P,d_Q)=(2,3) can cancel. For example (P0,Q0)=(u^2,u^3+eu), e!=0, is an
immersion with P0^3-Q0^2=-2eP0^2-e^2P0 in span{P0,P0^2}, so D=0. L0* is silent here, and this is the graded control's R0(0,u)=0.
Summary of the h<=30 table (check_hn8.log, check_e3.log): OPEN data at h=14, 19, 21, 22, 24-26, 28-30. Every other datum is excluded.

## 5. Computations (timeout 120, all exit 0)
check_hn8.py/.log: twig recursion plus brute-force monomial windows; the h<=30 table; the h=8,9 PASS lines; the TD-free p_N=16 statement.
oracle_hn8.py/.log (no shared code): poles by solving the intersection system over Q; a closed-form window checked against a direct search
for p_3<=19; the gcd proper-power test and Lemma PP; random GF(1000003) L0-degree test of D=max(3d_P,2d_Q); the nodal-cubic escape;
the J weight shift and the kernel of J(m^2,.) = powers of the primitive root; Morrow and graded-control lines.
check_e3.py/.log (sympy): E3 leading monomials at h=14, m_E3=f^6u^2 phi(f^5u), and the phi-square dichotomy.
sha256 prefixes: check_e3.py d42fc3eaeaa6379d, check_hn8.py 12dd99e0cf6d61a0, oracle_hn8.py 7b526346f14e2624.
