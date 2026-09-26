# Coprime u-degree Keller classification (Theorem C_cop) and the in-chart gcd floor g>=4 (Theorem T) (bb7)

- CLAIM. (C_cop) P,Q in C[f,u], J_(f,u)(P,Q)=k in C*, d=deg_u P>=2, Q~=Q-E(P) of least u-degree n (E in C[t]; so d not| n).
  If gcd(d,n)=1 then P=h(au+b(f))+lam f, Q=E(P)+s(au+b(f)) with a,lam,s in C*: an automorphism. d PRIME always has gcd=1.
  (T) In the exact bb2 chart with E1 pole p1=2 (pole-degree transfer, deg P<=2+4d), every noninvertible pair has
  g:=gcd(d,n)>=4, r:=d/g>=2, G:=gcd(deg P,deg Q~)=deg P/r with 16<=G<=4g+1. Smallest in-chart u-degree: d=8, g=4,
  n=4 mod 8, deg P in {32,34}, A=c*alpha(f)^2. Composite d does NOT reduce to known total-degree cases outside the chart (s.5).
- STATUS: AUTHOR-PROOF (C_cop: s.2-3, a line-by-line review of bb6 C3 s.5; T: s.4). EXACT-COMPUTATION-SCOPED oracle
  oracle.py (GF(32003) linear mate solve, d=5,7; tame-automorphism similarity check), logs oracle_seed1/2.log. No review.
- BASE: 68f612279c4bf1f2d3d88b394b55695a2fae2da5 (clean). CELL: FA/08 row 8c (b), (N) leaf (3,7,4), AM-stuck in-chart tail
  (FA/14 s.3(b)(b2), s.5 attack 1, Claude part).
- MECHANISM: C_cop: Faber lemma over t=P, tau^d=t (constant Faber coefficients), leading forms at a root of A plus the
  plane section u=0; at f=infinity (d+n-1)mu=1. T: Newton-polygon similarity (LANG91-SIM, self-proved as Lemma S)
  converts the u-degree ratio into the total-degree ratio; H16 (HEIT90-T223) and deg P<=2+4d then force g>=4.
- DEPENDS-ON: C_cop: nothing. T: pole-degree transfer (C_20260923_ROW8C_E1_POLE_DEGREE_TRANSFER, Luna IPWS, chart scope),
  HEIT90-T223 (QUOTED-CHECKED), GGV17-B16 optional. Chart universality (inherited, OPEN).
- CONTROLS: C*xC P=f^6u^3+c/f, Q=sf^2u: not in C[f,u]; fails s.3(c) (P(f,0)=c/f) and Lemma S (Laurent support, s.4(i)).
  Danielewski A^2->Y_(l+1) (review-luna): J(P,V)=P^l nonconstant, fails the hypothesis at s.2(ii) (DQ=-J/P_v needs J const).
  Fold cusp (z^3+wz,w): J=3z^2+w, fails s.2(ii). Briancon: no mate, empty. 3D control: s.2 has no one-variable fibre,
  Lemma S's irrational-weight monomial step (s.4(i)) and H16 are plane-only. RK maps: source not C[f,u], s.3(c) void.
- FIRST GAP: in-chart d=8, g=4 (A=c alpha^2, G in {16,17}); chart-free composite u-degree (s.5: at least JC2 at deg P=d).

## 1. Notation (as bb6 C3 s.1)
P=Au^d+Bu^(d-1)+..., A!=0; n_Q=deg_u Q, q its leading coefficient. For Laurent weights deg(x^i v^j)=-i+mu j (x=f-r)
the Jacobian of weighted forms is weighted of degree degF+degG+1-mu, and for F=x^al phi(W), G=x^be psi(W), W=x^mu v:
J_(x,v)(F,G)=x^(al+be+mu-1)(al phi psi'-be phi' psi)  (L). (L) is linear algebra, valid for every d.

## 2. Review of C3 s.2 at general d (step by step; 3 -> d)
(i) The u^(n_Q+d-1) coefficient of J is n_Q A'q-dAq', so q^d=cA^(n_Q). If d|n_Q, q/A^(n_Q/d) has constant d-th power, hence is
  constant, and Q-c'P^(n_Q/d) lowers n_Q. n_Q=0 is impossible for d>=2 (J(P,q0)=-P_u q0' has u-degree d-1 or is 0). So the
  reduction stops at Q~ with n:=deg_u Q~, d not| n; J(P,Q~)=k. Then d*ord_r q=n*ord_r A gives (d/g)|ord_r A, g=gcd(d,n).
  If g=1: A=a^d (constant absorbed). [C3 used this with d=3; correct; the needed hypothesis is gcd(d,n)=1, not d prime.]
(ii) With g=1 put b=B/(d a^(d-1)), v=au+b: P=v^d+p_2v^(d-2)+...+p_d, p_i in C[f,1/a], J_(f,v)(P,Q)=k/a. In C(f)((1/tau)),
  tau^d=t, the root v(tau)=tau-(p_2/d)tau^(-1)-... embeds C(f)(v) (v(tau) is transcendental over C(f)). The coefficientwise
  d/df kills tau, and on the image it is D=d_f-(P_f/P_v)d_v (differentiate P(v(tau))=tau^d). So DQ=-J_(f,v)(P,Q)/P_v
  =-(k/a)dv/dt with dv/dt=1/P_v=(1/d)tau^(1-d)(1+O(tau^-2)). Hence the tau^m coefficients of Q(v(tau)) are constants for
  m>=2-d, in particular for all m>=0 (d>=2). Faber polynomials Phi_m:=polynomial part in v of v^m(1+p_2v^-2+...+p_dv^-d)^(m/d):
  monic of degree m, weighted homogeneous of weight m (p_i weight i), Phi_m(v(tau))=tau^m+O(tau^-1), Phi_(dj)=P^j.
  R=Q-sum_(m<=n_Q) kappa_m Phi_m has only negative tau powers; a nonzero element of C(f)[v] of v-degree e>=0 has leading
  tau^e; so R=0: Q=sum kappa_m Phi_m, kappa_m in C  (F). Q~=sum_(d not| m) kappa_m Phi_m, n=max{m: d not| m, kappa_m!=0}.
  [C3 s.2(ii) verbatim with 3->d; the only d-dependence is m>=2-d, which covers m>=0 for d>=2. PASS at reading level.]

## 3. Theorem C_cop: roots of a, then f=infinity
(a) Let r be a root of a, e=ord_r a>=1. If all p_i are regular at r, (F) makes J_(x,v)(P,Q~) regular, but it is k/a: so
  mu:=max_i(-ord_r p_i/i)>0; p_i0 := coefficient of x^(-i mu) (0 if not attained), not all zero.
(b) P_+=x^(-d mu)g0(W), g0=W^d+p_20W^(d-2)+...+p_d0 (depressed, !=W^d). Each v^j coefficient of Phi_m has pole <=(m-j)mu,
  so Q~_+=x^(-n mu)psi(W), psi=kappa_n Phi_n(W;p_0), deg psi=n (Phi_n monic). If J(P_+,Q~_+)=0, (L) gives psi^d=c g0^n; at
  each root w of g0, d*mult_w(psi)=n*mult_w(g0), and gcd(d,n)=1 gives d|mult_w(g0), so g0=(W-w)^d, depressed => w=0 => g0=W^d:
  contradiction. So J(P_+,Q~_+) is the top form of k/a=(k/a0)x^-e(1+O(x)): (d+n-1)mu+1=e and
     n g0'(W)psi(W)-d g0(W)psi'(W)=K!=0 identically; hence at every root w0 of g0: g0'(w0)!=0, psi(w0)!=0.   (K_d)
(c) Section u=0 (plane-specific): v=b there, D=P(f,0)=b^d+sum p_i b^(d-i) and Q(f,0) are polynomials. If -ord b>mu, b^d has
  pole d(-ord b) > i mu+(d-i)(-ord b) >= pole of p_i b^(d-i): impossible. So b=x^(-mu)(b0+o(1)) (b0=0 allowed) and the
  x^(-d mu) coefficient of D is g0(b0)=0: b0 is a root of g0. Every monomial x^(-i)v^j of Q~ has weight i+mu j<=n mu, so
  Q~(x,b)=x^(-n mu)(psi(b0)+o(1)), and Q(f,0)=Q~(x,b)+E(D) with E(D) regular forces psi(b0)=0 (n mu>0): contradicts (K_d).
  So a is constant; b,p_i in C[f].
(d) f=infinity, weight deg(f^i v^j)=i+mu j, mu=max deg p_i/i. mu=0 gives P=h(v), J_(f,v)=-h'(v)Q_f constant => d=1: no.
  Else mu>=1/i>=1/d. As in (b) J(P_+,Q~_+)!=0 (same gcd step), of weight (d+n-1)mu-1, which must be 0=weight(k/a). So
  (d+n-1)/d<=1: n=1, mu=1/d; deg p_i<=i/d<1 for i<d (constant), deg p_d=1; Q~=kappa_1 Phi_1=kappa_1 v. Hence
  P=h(v)+lam f, Q=E(P)+s v, a lam s=k; inverse: V=(y-E(x))/s, U=(x-h(V))/lam, u=(V-b(U))/a. QED(C_cop).
Corollary (prime d). d prime and d not| n give gcd=1: every plane Keller pair with deg_u P prime (or deg_u Q prime, via
  (Q,-P)) is P=h(au+b(f))+lam f. This confirms bb6 C3 s.5 (its list of 3-uses is complete; one refinement: the
  hypothesis needed is gcd(d,n)=1, and (b) reads (d+n-1)mu+1=e). d=2 is the Luna quadratic case, d=3 is C3.

## 4. Theorem T: similarity plus H16 inside the chart
(i) Lemma S (= LANG91-SIM, QUOTED-CHECKED; self-contained proof). Let (P,Q~) be Keller, noninvertible, d>=2, d not| n.
  Then deg_f P, deg_f Q~>=1 (deg_f Q~=0 gives Q~=su+c, P=(k/s)f+h(u), invertible). For w=(w1,w2)>=0, w!=0, write
  w(S) for the w-degree. w(P)+w(Q~)>=max(d w2,w1)+max(n w2,w1)>w1+w2, so the w-leading forms satisfy J(P_w,Q~_w)=0
  (for w1=0 this is s.2(i): q^d=cA^n). For w of irrational slope P_w, Q~_w are monomials, and J=0 makes their exponents
  proportional: rho(w)=w(P)/w(Q~) is rational. rho is continuous and positive on the connected set {w>=0, w!=0}, and
  rational on a dense subset; by the power relation it is rational at every point, hence constant (a continuous
  Q-valued map on a connected set). So d/n=rho(0,1)=rho(1,1)=deg P/deg Q~=deg_f P/deg_f Q~.
  [Rationality at rational-slope interior points: J(P_w,Q~_w)=0 gives P_w^s'=cQ~_w^r' for weighted forms; at the
  endpoints the ratios d/n and deg_f P/deg_f Q~ are integer ratios.] oracle O2 checks the identity on 24 tame pairs.
(ii) Degree bookkeeping. Put g=gcd(d,n), r=d/g, s=n/g (coprime). Lemma S gives deg P=rG, deg Q~=sG, G=gcd(deg P,deg Q~).
  r>=2 since d not| n. (P,Q~) generates C[P,Q], so it is noninvertible and HEIT90-T223 gives G>=16.
(iii) Chart input: for the lawful bb2 chart with E1 pole p1 (=2 at the (N) leaf), the transfer gives deg P<=p1+4d. Then
     16r <= rG = deg P <= p1+4rg,  i.e.  g >= 4-p1/(4r),  G <= 4g+p1/r.
  At p1=2, r>=2: g>=4 (4g>=15.5) and 16<=G<=4g+1. The Faber theorem is the g=1 case; in-chart it is also implied by (iii).
  Consequences at p1=2: d must have a divisor g>=4 with d/g>=2. Excluded: every prime d, d<=7, d=9. Residual u-degrees
  d=8 (g=4,r=2: n=4 mod 8, G in {16,17}, deg P in {32,34}), d=10 (g=5: G in 16..21), d=12 (g=4,r=3: G=16, deg P=48;
  or g=6,r=2: G in 16..25, G!=22 by GGV17-B16), d=14,15,16,... In every residual case A=c*alpha^r (s.2(i)).
  Combined with the twig (pN>=7d-8): the chart tail starts at pN>=48 exactly as FA/14, but only for these d.

## 5. Composite d outside the chart: why it does not reduce (no-go)
(a) Where Faber stops. For g>1, A is only an r-th power (not a d-th), no depressed v in C[f,1/a] exists, and even over a
  d-th root the leading step (b) admits psi^(d/g)=c g0^(n/g) with g0=h^(d/g), deg h=g, h depressed and nonzero, e.g.
  d=4, n=2: g0=(W^2+c)^2, psi=W^2+c. The contradiction must come from subleading (approximate-root) terms: this is the
  Abhyankar-Moh AM-stuck step, not a missing lemma of C3.
(b) Equivalence bound. Let U(d) be: every Keller pair with deg_u P=d is invertible. A generic linear source change makes
  deg_u P=deg P, so U(d) implies JC2 for all pairs with deg P=d and deg Q arbitrary. Conversely Lemma S+H16 alone give
  only deg P=rG>=16r, with no upper bound on deg P in terms of d (the u-height g of the primitive polygon can be small
  while G>=16). So chart-free U(d) for composite d is at least JC2 at total degree d, and for d>=32 with a divisor >=16
  that includes cases outside every quoted degree bound (HEIT90-T223, GGHV22-125 need max(deg P,deg Q)<125).
  Retired implication: "C3/Faber + known degree results => all composite u-degrees" (false as a reduction; only the
  chart's deg P<=p1+4d closes the gap, giving T).
(c) F-filters. F5 (2^a-power) is the Danielewski-surface analogue of s.2(i) (q^d=cA^n); it does not transfer to C[f,u]
  and gives nothing beyond A=c alpha^r. F1, F2, F3, F6 are monodromy/rho filters: no rho search occurs here, not used.
  F4 (no missing prime with v(x)>=0>v(y), both initial forms surviving) is a possible replacement for s.3 at a root of A
  (valuation x->0, v->infinity); not used, not checked.

## 6. Oracles, literature, non-claims
oracle.py (own GF(32003) code; independent of the proof): O1 solves J(P,Q)=1 linearly for Q in a box (d=5: deg_u<=8,
  deg_f<=14; d=7: deg_u<=8, deg_f<=10). Positive controls g(u+b(f))+3f+1 (A=1): mate found. Predicted none, none found:
  v^d+v^2+f with v=(f+2)u+b (A=(f+2)^d, a d-th power, so only s.3 excludes it), A=f^2 with random lower coefficients,
  u^d+f^2u+f (A=1, p_(d-1) nonconstant; excluded by s.3(d)), u^d+f^2. O2: 24 random tame automorphisms with a final
  source shear u->u+f^m: deg_u P*deg Q~=deg P*deg_u Q~ and the deg_f identity hold in 24/24. Seeds 1,2 exit 0.
  Finite boxes: evidence, not proof. The positive and negative verdicts match C_cop in all 20 O1 cases.
Literature: Lemma S is LANG91-SIM/HEIT90-P114 (quoted-checked); H16 is HEIT90-T223. The u-degree statement C_cop was not
  located in docs/literature-statements.yaml; it is Magnus-type (RECALLED, not quote-checked: Magnus 1955 gcd(deg P,deg Q)=1;
  Appelgate-Onishi, Nagata gcd prime). No novelty is asserted; we see no direct derivation of C_cop from them (u-degree, nonmonic A).
Non-claims: no JC2; chart universality OPEN; T is chart-scoped and inherits the transfer's contract; d=8 (g=4) and all
  residual composite d in s.4(iii) stay OPEN; no independent review of C_cop or T.
Next: fresh review of s.3(c) at general d and of s.4(i); then attack d=8, g=4 via A=c alpha^2, the root step (b) with
  g0=h^2 (deg h=4) at second order, and G in {16,17} (G=17 prime: quote-check Appelgate-Onishi/Nagata 'gcd prime').
