# Row 8c (b1), first checkpoint h_N=7: the next key root R=P^3-lambda Q^2 has no admissible N-value, so h_N=7 has no Keller realisation (bl2)

MECHANISM (one line): refine the TARGET valuative tree past v_c along T_lambda through the next target key polynomial phi=X^3-lambda Y^2 and its successors; locate F_*w for twig w via w(R), R=P^3-lambda Q^2; apply (V) a(D)=o_D a(D') and delta(w)=a(w)-w(P)-w(Q)>=0 at the next target divisor, with TD's twig pole bounds; aim: strict descent in h_N or a violated (V).

- CLAIM (Proposition K7). No Keller realisation of the (N) leaf (o,k,c)=(3,7,4) has h_N=7, i.e. (p_N,q_N)=(14,21). Proof: (a) NQ(ii) leaves
  one twig datum, z=(0,2,0), z'=(0,3,0), with P constant and Q of degree 1 on L0={f=0}. (b) The E3 pole bound forces in_N P=c f^6u^2, in_N Q=c' f^9u^3.
  (c) J(P,R)=-2 lambda kappa Q gives v_N(R)=-22 or v_N(R) in {-28,-35}; (d) the L0 monomial u^2 of R gives -42<v_N(R)<=-38. (c) and (d) are disjoint.
  (Lemma L0, conditional, general h) If in_N P=c m^2 with m not a proper power, D:=deg_u R(0,u) and 19D>5h_N, the realisation does not exist.
  Level-2 target reading: the key-root step is consistent at every candidate. F_*v_N would be the (7,20) monomial divisor in (e, y-g(e)), o=1,
  a=-15=a(N). So (V) and delta>=0 at the level-2 divisor are SILENT; the exclusion comes from source-side input at L0.
- STATUS: AUTHOR-PROOF (unreviewed) on IPWS inputs, plus EXACT-COMPUTATION-SCOPED check (check_hn7.py, check_hn7.log, exit 0). Lemma L0 is
  CONDITIONAL on its displayed hypotheses. No review, no promotion. h_N>=8 stays OPEN (the residual floor becomes h_N>=8 if K7 passes review).
- BASE: 0e45682c7cd22def94ad3639b283b066cdb3e710. Only this directory is written.
- CELL: FA/08 row 8c, (N) leaf (3,7,4), AM-stuck (b1): the (2:3)-proportional Morrow-shaped residual left by Theorem TD, off chart, h_N=7.
- DEPENDS-ON: TD (ii)-(iii) (Opus IPWS): v_N(P^3-lambda Q^2)>3v_N(P), 3z_i=2z'_i, in_N P=c m^2, in_N Q=c' m^3, c^3=lambda c'^2, lambda=A0(0)^3!=0.
  NQ (i)-(iii) (Opus IPWS): v_N=(4,-19), v_E3=(1,-5) monomial on C[f,u], L0={f=0} an affine line in X, the twig pole recursion, and (Q1) F does not contract L0.
  J_(f,u)(P,Q)=kappa, a nonzero constant ((f,u) are coordinates on X=A^2). No chart hypothesis (v_E2=-deg_u) is used, and neither is Thm OC.
- CONTROLS (line where each fails):
  - Graded C x C* pair P0=u^2, Q0=u^3+lam f/u (J=-2lam): no node N of weight (4,-19) and no E3 bound, so it fails at s.1 step (a).
    There P0(0,u)=u^2 is nonconstant, and R0(0,u)=0 identically, so it has no L0 monomial u^2 (check F). Its v_c extension (-4,-1) is not an N.
  - Morrow P=g^2, Q=g^3: J=0, so step (c) fails: J(P,R)=-2 lambda Q becomes 0, and in R need not be dependent in a controlled way. Also Q(0,u)=0, so (Q1) fails.
  - Fold W=(z^3+wz,w): JF is not constant, so step (c) fails; there is no twig either. Briancon: no mate Q, so step (c) is void.
  - Danielewski A^2->Y_(l+1) (review-luna): no target coordinates, so there is no R; void at s.1. RK maps and C* x C pairs: the source is not A^2,
    so there is no affine line L0 on which (Q1) holds; they fail at step (a).
  - 3D control (docs/control-normalization.md): no boundary twig, no node weight, no line L0 over the node point; fails at step (a).
    Step (d) is a dimension-two fact: L0 is the X-part of E5, over the same point as N (NQ s.1).
- FIRST GAP: general h_N. Lemma L0 needs (i) m not a proper power (at h=7 this is forced by the E3 bound) and (ii) enough L0-degree:
  D=deg_u(P(0,u)^3-lambda Q(0,u)^2) with 19D>5h. Both can fail for larger h (for example cancellation when 3d_P=2d_Q, or small d_Q).
- NON-CLAIMS: no exclusion of h_N>=8, of the (N) leaf, or of row 8c; no JC2 statement. The level-2 target analysis is a consistency
  computation, not an obstruction.

## 1. Setting
X=A^2_(f,u), and P,Q are in C[f,u] with J_(f,u)(P,Q)=kappa in C*. v_N(f^i u^j)=4i-19j and v_E3(f^i u^j)=i-5j (NQ(i)). Both are monomial,
so v(G) is the minimum over the monomials of G, and in_N G is the sum of the monomials of minimal weight. On the (4,-19) grading, J maps weights
(w1,w2) to w1+w2+15. The lowest-weight part of J(G,H) is J(in G, in H) when that is nonzero. R:=P^3-lambda Q^2. Then J(P,R)=-2 lambda kappa Q
and J(Q,R)=3 kappa P^2.
Target: e=P/Q, x=P^3/Q^2, y=x-lambda. dP^dQ=x e^-6 de^dx. For nu in T_lambda: A_T(nu)=A_loc(nu)-6nu(e), where A_loc is the log
discrepancy at the point (e,y)=(0,0) of E_c. So delta_T(nu)=A_loc(nu)-nu(e)>=nu(y), with equality iff nu is (e,y)-monomial (Jonsson-Mustata retraction).
(V) in homogeneous form: a(w)=A_T(F_*w) for divisorial w, since 1+ord_D(dP^dQ)=e(1+ord_D'(dX^dY)) for etale F with constant J.

## 2. Proof of Proposition K7
(a) Twig datum. By TD(iii), z_i=2m_i and z'_i=3m_i. p_N=6+7z1+4z2+z3=14 gives 7m1+4m2+m3=4, so m is (0,1,0) or (0,0,4) (check A).
If P(0,u) has degree d>=1, it contains u^d, so p_3>=5d and p_N>=19d (NQ(Q2)); the same holds for Q. The datum m=(0,0,4) has (p_3,q_3)=(2,3),
so P and Q are both constant on L0, which contradicts (Q1). For m=(0,1,0): (p_3,p_N)=(4,14), so P(0,u)=p0 is constant. (q_3,q_N)=(6,21),
so deg Q(0,u)<=1, and by (Q1) Q(0,u)=a+bu with b!=0.
(b) Leading forms. in_N P=c m^2 with m of weight -7. The weight -7 monomials are f^3u t^k, t=f^19u^4 (weight 0), and v_E3(f^3u t^k)=-2-k.
Every monomial of in_N P is a monomial of P, so its v_E3-value is >=-p_3=-4. The monomial of m^2 with the largest t-power (2K, K the largest in m)
therefore gives -4-2K>=-4, so K=0 and m=gamma f^3u. That is not a proper power. So in_N P=c f^6u^2 and in_N Q=c' f^9u^3 (check B).
(c) The Jacobian of the key root. rho:=v_N(R). The right side J(P,R)=-2 lambda kappa Q has v_N=-21, and J(in P,in R) sits at weight rho+1.
 - If rho>-22, every weight of J(P,R) is >-21. That is impossible.
 - If rho<-22, then J(in P,in R)=0. The Hamiltonian of f^6u^2 sends f^iu^j to (6j-2i)f^(i+5)u^(j+1), so in R=r(f^3u)^j and rho=-7j.
 - If rho=-22, then J(in P,in R)=-2 lambda kappa c' f^9u^3, which forces in R=-(lambda kappa c'/2c) f^4u^2 (check D).
 Hence rho is -22, or a multiple of 7 in (-42,-22), that is -28 or -35 (check C, two independent computations).
(d) The L0 monomial. R(0,u)=p0^3-lambda(a+bu)^2 has the u^2-coefficient -lambda b^2, which is nonzero (lambda=A0(0)^3!=0 and b!=0).
So u^2 is a monomial of R and rho<=v_N(u^2)=-38. TD(ii) gives rho>3v_N(P)=-42. The window {-41,...,-38} contains neither -22 nor a multiple of 7
(check E). This contradicts (c). QED.
The contradiction uses exactly: the node weight (4,-19) of u (source A^2 via the structure lemma), quasi-finiteness on L0 (Q1), the E3 twig pole
bound, TD's direction T_lambda (the lower end of the window), and the Keller identity J(P,R)=-2 lambda kappa Q.

## 3. What the target key-root refinement says (the assigned mechanism), and why it is silent at level 2
F_*v_N has nu(e)=h_N=7, nu(y)=rho+42, and A_loc=a(N)+6h_N=27 (a(N)=-15, cr1/TD). delta_T>=nu(y) gives rho<=a(N)-h_N=-22. This is the same
bound as the source Jacobian in (c): the two are one inequality.
 - rho=-22: nu is the (e,y)-monomial valuation (7,20), with equality in Jonsson-Mustata.
 - rho=-35 or -28: nu leaves the (e,y) segment at slope 1 or 2 along the next key polynomial phi_1=X^3-lambda Y^2-mu1 XY, or phi_2=...-mu2 X^2.
   Repeating (c) on R-mu1 PQ, then R-mu2 P^2 (these do not change J(P,.) at weight -21), each step ends at weight -22. So
   nu=(7,20)-monomial in (e, y-g(e)), g=mu1 e+mu2 e^2.
In every case F_*v_N=ord_D' with o=gcd(7,20)=1 and a(D')=7+20-42=-15=a(N), and delta=20>0. So (V) and delta>=0 hold at the level-2 divisor
for all three candidates: the target refinement by itself cannot exclude. This agrees with the cr1 no-go for node-wise (V), now at level 2 along T_lambda.
The exclusion comes from the SOURCE: the L0 monomial u^2 forces F_*v_N below every level-2 candidate (nu(y)=rho+42<=4), where the needed
dependent leading form does not exist. In target terms, nu(y)/nu(e)<=4/7 would need a key root of slope 4/7 < 1, i.e. y-mu e^(4/7). That is
not a leading form available from in_N P=c(f^3u)^2, since the radical weight is -7.

## 4. Lemma L0 (general h, CONDITIONAL) and the retirement statement
Lemma L0. Assume the residual data at h=h_N. Suppose the radical of in_N P has weight -h (m is not a proper power), and D:=deg_u R(0,u) satisfies
19D>5h. Then no Keller realisation exists. Proof: rho<=-19D<-5h (the monomial u^D), and rho>-6h (TD). Also 19D>5h>=h+15 for h>=4, so
rho<-h-15, and by (c) (with weight -3h for J(P,R)) in R is a power of m, so rho=-jh. But no multiple of h lies in (-6h,-5h).
Scope: at h=7, D=2 and 38>35. For general h, D<=max(3d_P,2d_Q)<=6h/19. The hypothesis 19D>5h needs nearly maximal L0-degree without
cancellation (3d_P!=2d_Q, or no top cancellation). Open sub-cases: a proper-power m, and small or cancelling L0-degree.
Retired (exact implication): "(V) plus delta>=0 at the level-2 target divisor along T_lambda (phi=X^3-lambda Y^2 and its successors),
with the source a-values, excludes the residual". It is false at h_N=7: all three candidates satisfy it (s.3), so target-side (V) at level 2
is equivalent to the leading-form Jacobian at N and adds nothing. NOT retired: the key root combined with source L0-monomials (Lemma L0).
Next checkpoint: h_N=8 ((p_N,q_N)=(16,24)), enumerate the data via (a), test m-primitivity via the E3 bound, and test Lemma L0's D.
