# Row 8c AM-stuck sub-cell: quadratic-u Keller lemma (deg_u P=2 slice excluded) and a no-go for leading-form a|c (bb5)

- CLAIM. (A) Lemma QK: P=Au^2+Bu+C in C[f,u] with a Keller mate forces A=a^2 and 1/a=d/df G(R), G in C[X] nonconstant, R=C-B^2/(4a^2);
  every root of a has odd multiplicity e>=3, e-1=2N(e-ord B). So deg A in {2,4,8} has NO mate (no chart, no M). (B) Row 8c: in the marked
  bb2 chart every (N)-leaf realisation with deg_u P=2 is excluded, all z, all mates; this holds the AM-stuck (2,3) slice p_N=38, in_N P=u^2,
  z=(0,8,0), and supersedes the joint-mate algebraic theorem (same-M regularity of Q unused). (C) No-go: graded Jacobian data at N/E3/E2 see
  only the root m, not (a,c); m=u, (a,c)=(2,3) passes N, E3, (Q1)-(Q2), twig relations. "leading forms => a|c" is FALSE.
- STATUS: AUTHOR-PROOF (s.1-3); EXACT-COMPUTATION-SCOPED oracles mate_search.py/.log (GF(p) solve of J=1), nogo_check.py/.log. No review.
- BASE: 3a5be80d. CELL: FA/08 row 8c, (N)/(1,9) leaf (3,7,4), AM-stuck sub-cell (FA/12 s.3(b), attack 2).
- MECHANISM: joint-mate decomposition Q=E(t)+vS; S is polynomial in t=P, so the t-expansion of the fibre Jacobian equation makes 1/a an exact
  derivative of G(R); pole orders at roots of a finish. (C): J(m^a, m^(1-a)Y)=a J(m,Y).
- DEPENDS-ON: joint-mate s.1-2 (A=a^2; (3),(5); Luna IPWS); for (B) its s.5 step deg_u P=2 => deg A=8 (E1 face, IPWS); NQ s.2-3 (IPWS) for (C).
- CONTROLS: C*xC: S may have poles at f=0 off roots of a, fails s.1(iv). Danielewski: no pair (P,Q) on A^2 with J=const, fails hypothesis of s.1.
  Fold cusp W: J=3z^2+w not const, fails s.1(ii) (5). Briancon: no mate, s.1(ii) empty. 3D control: 2-dim fibres, no one-variable (5), s.1 does not
  start. RK maps: source not A^2, fails s.1(ii). Positive control P=(u+b)^2+f (a=1, G=X) has mate u+b: oracle finds it.
- FIRST GAP: AM-stuck (2,3) with deg_u P>=3 (e.g. m=u, p_N=38, z=(1,6,1)..(4,0,4)); no analogue of s.1 for cubic fibres yet.

## 1. Lemma QK (every quadratic-in-u Keller component)
Setting. P=A u^2+B u+C, A,B,C in C[f], A!=0, Q in C[f,u], J_(f,u)(P,Q)=k in C*.
(i) A=a^2 (joint-mate s.1, IPWS: the top-u Jacobian coefficient gives q_n^2=cA^n, and odd n is reached by Q -> Q-c0 P^m).
(ii) Put v=a u+B/(2a), R=C-B^2/(4a^2) in C[f,1/a], t=P. Then v^2=t-R and Q=E+vS uniquely with E,S in C[f,1/a][t]
  (substitute u=(v-B/(2a))/a in the polynomial Q and reduce v^2; joint-mate (3)). Along P=t, dQ/df=-k/P_u=-k/(2av), which gives
  E_f=0 and (t-R) S_f - R' S/2 = -k/(2a)   (5)   (joint-mate (4)-(5)).
(iii) t-expansion (new). Write S=sum_{j=0}^n s_j(f) t^j, s_j in C[f,1/a], s_n!=0 (S=0 contradicts (5)). (5) is an identity in C(f)[t].
  Coefficient of t^(n+1): s_n'=0, so s_n is a constant. Coefficient of t^j (1<=j<=n): s_(j-1)' = R s_j' + R' s_j/2.
  Induction: if s_j=Phi_j(R) with Phi_j in C[X], then s_(j-1)'=(R Phi_j'(R)+Phi_j(R)/2) R' = d/df Lambda_j(R) with Lambda_j'=X Phi_j'+Phi_j/2,
  so s_(j-1)=Lambda_j(R)+const=Phi_(j-1)(R). Coefficient of t^0: -(R Phi_0'(R)+Phi_0(R)/2) R' = -k/(2a). Hence
      1/a = d/df G(R),   G'=(2/k)(X Phi_0'+Phi_0/2),   N:=deg G = deg Phi_0 + 1 >= 1   (Phi_0=0 would give 1/a=0).
  (Check: nogo_check.py (2) reproduces the recursion symbolically for n=2 with generic R, a.)
(iv) Pole orders (step P). Let r be a root of a of multiplicity e>=1 and b=ord_r B (b=infinity if B=0). 1/a has a pole of exact order e.
  If b>=e, R is regular at r, so G(R) and its derivative are regular: contradiction. So b<e, R has a pole of exact order rho=2(e-b)>=2
  (C is regular), G(R) has a pole of exact order N rho, and its derivative of exact order N rho+1. Therefore e = 2N(e-b)+1: e is odd and >=3.
(v) Consequences. deg a = sum of the multiplicities, each odd and >=3. So deg a in {1,2,4} is impossible, and deg a=3 forces
  a=d(f-r)^3, N=1, ord_r B=2. In particular P quadratic in u with deg A in {2,4,8} never has a Keller mate. QED (A).
Remark. No finite degree bound on Q, no source chart and no regularity at M are used; the argument is exact over C (char 0 enters only
through the integrations in (iii)).

## 2. Theorem (B): the deg_u P=2 slice of the (N) leaf, including the smallest AM-stuck (2,3) instance
Marked chart as in joint-mate s.5: y'=f^5u+beta(f), P,Q polynomial on the same plane, p1=2, q1=3. If deg_u P=2, the E1 face
gives p(lambda)=c(lambda-l)^2 with c!=0; its lambda^2 coefficient is the z^-2 face of A(z^-1)z^6, so deg A=8 (joint-mate s.5, IPWS;
reading, to be confirmed by review: that step uses only deg_u P=2, the E1 face and p1=2, not z=(0,3,1)). By s.1 (v), with deg a=4, there is no mate. QED.
Scope gained over the joint-mate theorem: every z with deg_u P=2 (not only z=(0,3,1)), arbitrary A (the hypotheses ord_0 A>=5,
B(0)!=0 are dropped), and no use of same-M regularity of Q (s.4 there). Without the E1 face, s.1 already leaves only A=const or
A=d^2(f-r)^6 (the E1 pole bound deg A<=8 of joint-mate s.5), and both have no lambda^2 face.
Stuck instance covered. With deg P|L0=2, (Q2) puts u^2 in P; p_N=38 and in_N P=alpha m^2 force m=u phi(f^19 u^4); if phi is constant,
in_N P=A(0)u^2, p_3=10, and the twig relations give z=(z1,8-2z1,z1). The slice z1=0 has p_2=deg_u P=2 and is excluded by (B).
Oracle (mate_search.py, 2 seeds, GF(1000003), deg_u Q<=5, deg_f Q<=36; independent linear solve of J(P,Q)=1):
  positive controls P=(u+b)^2+f and P=u^2+u+f: mate found; deg A=8 families a=(f-r)^4 with B(r)=0, a=f^3(f-r), a=f^4 with B(0)!=0,
  a=(f-r)^2(f-s)^2, random quartic a; and the lemma-permitted shape a=f^3, B=f^2: no mate. Bounded search; evidence, not proof.

## 3. No-go (C): leading-form Jacobian data cannot force a|c
(1) Exponent blindness. For any v-quasi-homogeneous m and any Y in the graded ring localised at m,
  J(m^a, m^(1-a) Y) = a J(m,Y)   (m^(1-a) Y is again in the localised graded ring; nogo_check.py (1)).
  In the stuck state the fractional expansion Q=sum gamma_k P^(k/a)+R stops at the first R with in R not in C m^Z, and then
  J(in P,in R)=k is the only graded constraint. By (1) it holds for (m^a, X) iff it holds for (m, m^(a-1)X). The same for m^c. So at N,
  at E3 (weights (1,-5), shift +4) and at E2 the Jacobian conditions constrain m only; a and c are free.
(2) Explicit model. m=u: in_N P=u^2, in_N Q=u^3, in_E3 P=u^2, in_E3 Q=u^3 (a,c)=(2,3). Y=f: J(u,f)=-1, and the weight checks
  v_N(u)+v_N(f)+15=0, v_E3(u)+v_E3(f)+4=0 hold. (Q1)-(Q2): deg P|L0=2, deg Q|L0=3, 19d<=p_N with equality. Twig relations:
  (p_3,p_N)=(10,38) at z=(z1,8-2z1,z1) and (q_3,q_N)=(15,57) at z'=(z1',12-2z1',z1'), z1,z1' in 0..4, all nonnegative (nogo_check.log).
  Every hypothesis named in the attack holds, and 2 does not divide 3. What remains is global: z1=0 is killed by s.2 through the whole
  fibre of P, not by any leading form.
Retired implication: "(Q1)-(Q2) on L0 + E3-form dependence + graded Jacobian at N (and E3, E2) => a|c". Any exclusion of the stuck
cell must use non-graded (fibre-global) information, as s.1 does for u-degree two. This mirrors the degree-valuation case, where
divisibility is JC2-equivalent (RECALLED, not quote-checked); no v_N equivalence with JC2 is claimed.

## 4. Non-claims and next step
- No JC2 statement. Row 8c stays OPEN; the AM-stuck cell stays OPEN for deg_u P>=3. (B) inherits the marked-chart applicability gap
  of the joint-mate adapter (the actual chart must be produced for each residual source); (A) needs no chart.
- Next checkpoint (not attempted): extend s.1 (iii) to deg_u P=3 (cubic fibre, Q=E+v1 S1+v2 S2 over C(f,t)); test first
  m=u, z=(1,6,1), where p_2=3. A cleaner target: show deg A>=1 is impossible for every quadratic-in-u Keller component
  (s.1 leaves deg a=3,5,6,...; the pole at f=infinity gives deg a = kappa*ell+1 when R is regular there).
