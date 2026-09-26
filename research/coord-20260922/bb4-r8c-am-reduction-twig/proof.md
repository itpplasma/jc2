# Row 8c, (N) leaf: every nonconstant function on Y has a pole on N, so primitive N-forms are impossible (bb4)

- CLAIM (Theorem AM1). Keep the (N) leaf (o,k,c)=(3,7,4) in the scope of Theorem NQ (bb3, IPWS). (a) Lemma P: every nonconstant S in O(Y) has v_N(S)<0.
  (b) In a Keller realisation (P,Q), in_N P and in_N Q (weight (4,-19) forms in C[f,u]) are each a scalar times a PROPER power. In particular the
  checkpoint z=(0,3,1), p_N=19, p_3=5, deg P|L0=1 is EXCLUDED, for every z'. More generally every realisation with deg P|L0=1 and p_N=19, or
  deg Q|L0=1 and q_N=19, is excluded. (c) Reduced form: for tau in Aut(A^2), minimise a_N+b_N over the pairs (A,B)=tau o F.
  At the minimum in_N A=alpha m^a and in_N B=beta m^c with a,c>=2, a not dividing c and c not dividing a (AM-stuck at N).
- STATUS: AUTHOR-PROOF (s.2-4), on the IPWS inputs of NQ. EXACT-COMPUTATION-SCOPED chart oracle for Lemma P (check_twig.py/.log, GF(p), 3 seeds). No review.
- BASE: ba41d089 (HEAD at writing; task base 1e5f3526). Only this directory written.
- CELL: FA/08 row 8c (o=1, e_j | k_j), (N)/(1,9)-type leaf with o=3, the non-extremal (N) sub-cell (FA/11 s.3 (b), attack 1).
- MECHANISM: Abhyankar-Moh-type elimination at v_N by target automorphisms q -> q-g(p), with Lemma P as the terminal obstruction.
  Lemma P turns "the elimination reaches a component without N-pole" into a contradiction. No E1 bookkeeping is needed.
- DEPENDS-ON: NQ s.2(i) (v_N, v_E3 monomial on C[f,u]; IPWS), NQ s.3 twig relations (IPWS), NQ (Q2) (the monomial u^d survives in in_N P; IPWS).
  The bb2 s.3 structure lemma (reconstructed in the NQ review) and the w9r3 corner inputs (p_1,q_1)=(2,3) with ord_Mbar=0 are used only through NQ.
- CONTROLS (line where each fails). Morrow/Ramanujam model P=g^2, Q=g^3 (bb2): in_N P=(f^4u)^2 and in_N Q=(f^4u)^3 are proper powers.
  It fails (H) in s.3, and J=0 fails the Keller step s.3(2). It sits exactly in the AM-stuck residual (a,c)=(2,3) of (c).
  Lemma P holds for it: g has N-pole 3. C*xC pairs: the source is not A^2, so the (f,u) chart and the twig of s.1 do not exist; fails at s.1.
  Danielewski A^2->Y_(l+1) (review-luna): the target is not A^2, so there is no target coordinate q-g(p); fails at s.3(3).
  Fold cusp W=(z^3+wz,w): proper, hM=0, no Mbar, so it is void at s.1. Briancon: no mate Q; fails at s.3(1) (S=Q-g(P) is undefined).
  3D control (docs/control-normalization.md): no boundary curve twig and no 2-form weight count, so Lemma P (s.2) and s.3(2) do not start.
  RK maps: the source is not A^2; fails at s.1.
- FIRST GAP: the AM-stuck residual (c). Here in_N P=alpha m^a and in_N Q=beta m^c with a,c>=2 and no divisibility, and it survives every
  elimination step. It is the v_N-analogue of the degree-divisibility statement, whose degree-valuation version is equivalent to JC2 (RECALLED, standard).

## 1. Setting (NQ scope, restated)
X=A^2_(f,u). Coordinates x'=f and y'=c f^5 u+beta(f), with beta(0)=0 and c!=0. Y=X u M, with M=Mbar-pt. The twig is Mbar(-1)-E1(-1)-E2(-2)-E3(-4)-N,
and E1, E2, E3 have boundary valence 2. For S in C[f,u] write s_D=-v_D(S). Then v_E2=-deg_y' on C[x'^(+-1)][y'] (monomial, blow-up of L n Gamma'),
so s_2=deg_u S. v_E3=ord_x' and v_N=(4,-19) are monomial in (f,u) (NQ s.2(i)), and v_E1=-(1,2)-weighted degree in (x',y').
O(Y)={S in C[f,u] : ord_Mbar S>=0}. P, Q are in O(Y), and J_(f,u)(P,Q) is a nonzero constant.

## 2. Lemma P (every nonconstant regular function on Y has a pole on N)
Let S in O(Y), S!=0, m0=ord_Mbar S>=0, and z_i=H_S.E_i>=0, where H_S is the closure of div_Y S minus its M-part.
The relations (div S).E_i=0 for i=1,2,3 (NQ s.3, now with m0 kept) give three identities:
  s_2 = s_1 + m0 + z1,   s_3 - s_2 = (s_2 - s_1) + z2,   s_N - 3 s_3 = (s_3 - s_2) + z3.
Hence s_1 <= s_2 <= s_3 and s_N >= 3 s_3 (explicitly s_N = 3 s_1 + 7 m0 + 7 z1 + 4 z2 + z3).
Suppose v_N(S)>=0, that is s_N<=0. Then s_3<=0, so s_2<=0. But s_2=deg_u S>=0, so s_2=0 and S is in C[f].
Then s_1<=s_2=0. Since v_E1(f^k)=-k is monomial, the E1 pole of a nonzero S in C[f] is deg S. So deg S<=0 and S is constant.
Hence v_N(S)<0 for every nonconstant S in O(Y). QED.
Oracle (check_twig.py, independent path). It uses no intersection numbers: the valuations are ord_z in explicit blow-up charts over (x',y'),
with random beta (degree 4, beta(0)=0), c, l0 in GF(1000003), on the 65 monomials f^i u^j with i<=12 and j<=4.
Three seeds give the same result. {S : v_N>=1} has dimension 23 in the span, so the test is not vacuous.
{S in O(Y) : v_N>=0} has dimension 1 (the constants), and {S in O(Y) : v_N>=1} has dimension 0. The full inequality
s_N >= 3 s_1 + 7 m0 had 0 violations on random elements of O(Y). The checkpoint box meets O(Y) with the exact orders
(v_E1, v_E3, v_N, ord_Mbar)=(-2,-5,-19,0) and a nonzero u-coefficient. So the excluded class is non-vacuous on the source side, and only the Keller condition removes it.

## 3. Theorem AM1(b): a primitive N-form is impossible
(H) in_N P is not a scalar times a proper power in C[f,u], i.e. the gcd of the multiplicities of its prime factors is 1.
(1) Put Sigma={S=Q-g(P) : g in C[t]}. Every S in Sigma is in O(Y), and J(P,S)=J(P,Q)!=0, so S is nonconstant.
By Lemma P, s_N>=1 for all S in Sigma, and also p_N>=1.
(2) Keller at N (NQ Lemma N(a), now for every such pair). J_(f,u) maps v_N-weights (a,b) to a+b+15, and J=const has weight 0.
If p_N+s_N<15, the whole of J(P,S) has positive weight. That is impossible.
If p_N+s_N=15, then J(in P,in S) is the nonzero constant. A monomial pair contributes a constant only for {f^1 u^0, f^0 u^1}.
So one of the two forms has weight v_N(f)=+4, which contradicts s_N, p_N>=1. Hence p_N+s_N>15, and J(in P,in S)=0.
Therefore in_N P and in_N S are algebraically dependent (two variables, characteristic 0).
(3) Dependence gives a power. An irreducible relation Phi(in P,in S)=0 can be taken quasi-homogeneous for the positive weights (p_N,s_N).
So in_N P^(s/g)=lambda in_N S^(p/g), with g=gcd(p_N,s_N), p=p_N and s=s_N. Compare the multiplicities of each prime of in_N P in the UFD C[f,u].
Then p/g divides every multiplicity, so under (H) p/g=1. Thus in_N S=kappa (in_N P)^n, where n=s_N/p_N is a positive integer (s_N>=1).
(4) Choose S in Sigma with s_N minimal (a positive integer, by (1)). By (3), S'=S-kappa P^n is in Sigma, and its N-form cancels, so s'_N<s_N.
This contradicts minimality. Hence no Keller realisation satisfies (H). The same argument with P and Q swapped
(Sigma'={P-h(Q)}) excludes a primitive in_N Q. QED.
Checkpoint. deg_u P=p_2=p_1+z1=2<5, so the only weight -19 monomial in P is u. Also (Q2) gives u in P, so in_N P=a1 u.
The prime u has multiplicity 1, so (H) holds, and z=(0,3,1), p_N=19, deg P|L0=1 is excluded for every z' and every b=q_N/19.
In general, if deg P|L0=1 and p_N=19, then in_N P=u phi(f^19 u^4) with phi(0)!=0, which is primitive. So all such realisations are excluded (either side).

## 4. Theorem AM1(c): what survives is AM-stuck
For tau in Aut(A^2), write (A,B)=tau o F. Both components are nonconstant elements of O(Y), so a_N,b_N>=1 (Lemma P) and a_N+b_N>15 (s.3(2)).
Pick tau with a_N+b_N minimal. By s.3(3), both forms are powers of one element m that is not a proper power: in_N A=alpha m^a and in_N B=beta m^c.
If a|c, then B-kappa A^(c/a) lowers b_N, contradicting minimality. The case c|a is symmetric. So a,c>=2 with a not dividing c and c not dividing a.
By s.3, a and c are also both >=2 at tau=id: a Keller realisation has proper-power N-forms from the start.

## 5. What this retires, and why the elimination stops at (c) (no-go for the mechanism)
- Retired (new exclusion): every Keller realisation of the (N) leaf with a primitive in_N P or in_N Q. This includes the FA/11 checkpoint and every
  realisation with (deg P|L0, p_N)=(1,19) or (deg Q|L0, q_N)=(1,19). Lemma P also shows that, in this leaf, the "extremal case" and a "smaller leaf"
  are never reached by elimination. No target coordinate of F loses its N-pole, so the run ends in a contradiction or in the stuck state.
- No-go for the pure AM mechanism. Elimination by target automorphisms cannot exclude the stuck state (c). Lemma P, the twig relations, NQ (Q1)-(Q3)
  and the E1-form identity P_E1^3 ~ Q_E1^2 are all compatible with it. The bb2 model realises the stuck shape (a,c)=(2,3) with every source-side
  hypothesis, and fails only at J!=0. The implication "Keller + (N) leaf => some tau o F has a divisible N-form pair" is therefore not provable
  from source data plus the elimination step alone. Its degree-valuation analogue (deg P | deg Q or conversely, for every Keller pair) is
  equivalent to JC2 (RECALLED: Abhyankar; van den Essen, Polynomial Automorphisms; not quote-checked, no chapter claimed). This does not prove that the v_N version is equivalent to JC2.
- Next checkpoint (not attempted): in the stuck state use (Q1)-(Q2) on L0. deg A|L0=d forces u^d in A, and a_N>=19d. If a_N=19d, then in_N A=u^d phi,
  with a | gcd(d, multiplicities of phi). So the smallest open stuck instance has deg A|L0>=2 or a_N>19 deg A|L0. Test whether a | d, c | d' together
  with the E3-form dependence (weights (1,-5), J weight shift +4) force a|c.
- NON-CLAIMS: no JC2 statement; no review; row 8c remains OPEN (the (N) leaf is open only in the stuck sub-cell (c), plus FA/11 s.3 (a),(c),(d),(e)).
  The oracle checks Lemma P on a bounded span only. It is not a proof, and it does not test Keller pairs.
