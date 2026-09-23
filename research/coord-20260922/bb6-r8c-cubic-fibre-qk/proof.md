# Cubic one-coordinate Keller classification (Theorem C3) and the row-8c deg_u P=3 AM-stuck slice (bb6)

- CLAIM. (C3) If P=Au^3+Bu^2+Cu+D in C[f,u] (A!=0) and Q in C[f,u] satisfy J_(f,u)(P,Q)=k in C*, then A=a^3 is CONSTANT, and with
  v=au+B/(3a^2): P=v^3+c1 v+lam f+c0, Q=E(P)+s v, a lam s=k (a,lam,s in C*): (P,Q) is an automorphism. (R8c) Hence in the marked
  bb2 chart every (N)-leaf realisation with deg_u P=3 (or deg_u Q=3) is excluded; this holds the AM-stuck checkpoint m=u, p_N=38, z=(1,6,1).
- STATUS: AUTHOR-PROOF (s.2-4). EXACT-COMPUTATION-SCOPED oracles: faber_check.py/.log (sympy), mate_oracle.py/.log (GF(32003) linear solve
  of J=1, independent of the proof). No review. Remark s.5 (prime u-degree) is AUTHOR-PROOF at reading level, no separate oracle.
- BASE: beb26c00e0b1911935051a48c3199b0c7bcf2c78 (clean). CELL: FA/08 row 8c, (N)/(1,9) leaf, AM-stuck sub-cell, FA/13 s.3(b), attack 2.
- MECHANISM: Faber lemma: over t=P, tau=t^(1/3), Q=sum kappa_m Phi_m(v;p,q) with CONSTANT kappa_m. At a root of a the weighted leading forms
  give n g0' psi-3 g0 psi'=K!=0 (psi!=0 at roots of g0), while the plane section u=0 puts a root of g0 under Q(f,0): pole. Same count at infinity.
- DEPENDS-ON: (C3) nothing (no chart, no mate-degree bound); (R8c) v_N(f,u)=(4,-19), twig p_2=p_1+m0+z1 (IPWS, bb5 and (14,21) cells).
- CONTROLS: C*xC P=f^6u^3+c/f, Q=sf^2u (J=-cs): passes s.2, s.3(a)-(b) (e=2,n=1,mu=1/3), FAILS s.3(c): P(f,0)=c/f not regular. Danielewski
  A^2->Y_n={P^nW=V(V-a)}: J(P,V)=P^n, J(P,W)=2V-a (their (6)-(7)): hypothesis fails. Fold cusp (z^3+wz,w): J=3z^2+w, fails s.2(ii). Briancon: no mate, empty.
  3D control: a=h^3z+.. (deg_z a=1, h^3 nonconstant) but s.2 never starts (2-dim fibres, 3x3 J, no one-variable dQ=-(k/a)dv/dt).
  RK maps: source not C[f,u], s.3(c) (P,Q regular on the section u=0 at f=r) unavailable.
- FIRST GAP: AM-stuck with composite u-degree: z=(2,4,2) (p_2=4) and z=(4,0,4) (p_2=6); plus marked-chart universality (inherited).

## 1. Setting and notation
P=Au^3+Bu^2+Cu+D, A!=0, Q in C[f,u], J=P_fQ_u-P_uQ_f=k in C*. n_Q:=deg_u Q, q_n its leading coefficient.
Weights for a Laurent ring C((x))[v] (x=f-r): deg(x^i v^j)=-i+mu j (pole-degree). J(x^{i1}v^{j1},x^{i2}v^{j2})=(i1j2-i2j1)x^{i1+i2-1}v^{j1+j2-1},
so J of homogeneous forms is homogeneous of degree deg F+deg G+1-mu, and for F=x^al phi(W), G=x^be psi(W), W=x^mu v:
   J_(x,v)(F,G) = x^(al+be+mu-1) (al phi psi' - be phi' psi)            (L)     [faber_check (3), symbolic, residual 0]

## 2. A=a^3 and the Faber lemma
(i) The u^(n+2) coefficient of J is n A' q_n-3A q_n' (n=n_Q>=1), so q_n^3=cA^n. If 3|n, q_n=c'A^(n/3) and Q-c'P^(n/3) lowers n. n=0 is
  impossible (J(P,q0(f))=-P_u q0' has positive u-degree or is 0). So some n with 3 not dividing n is reached; then every multiplicity of A is
  divisible by 3: A=a^3 (constant absorbed into a). Put b=B/(3a^2), v=au+b. Then P=v^3+pv+q with p=C/a-3b^2, q=D-b^3-pb in C[f,1/a],
  and J_(f,v)(P,Q)=k/a.
(ii) Faber lemma. Let t=P, tau^3=t. In C(f)((1/tau)) the depressed cubic has the root v(tau)=tau-(p/3)tau^-1-(q/3)tau^-2+..., coefficients
  in Q[p,q]; C(f)(v) embeds by v->v(tau) (t-(v^3+pv+q) is irreducible). The coefficientwise derivation delta=d/df kills tau and restricts to
  the unique extension of d/df killing t, so with P_f=p'v+q', P_v=3v^2+p:
     delta Q = Q_f - Q_v (p'v+q')/(3v^2+p) = -J_(f,v)(P,Q)/(3v^2+p) = -(k/a) dv/dt,   dv/dt = tau^-2/3 + p tau^-4/9 + 2q tau^-5/9 + ...
  [faber_check (2)]. Hence every coefficient of tau^m, m>=-1, in Q(v(tau)) is a constant kappa_m. Let Phi_m(v;p,q) be the Faber polynomial
  (polynomial part in v of tau^m=v^m(1+pv^-2+qv^-3)^(m/3)); it is monic of degree m, weighted homogeneous of weight m (p:2, q:3, v:1),
  Phi_m(v(tau))=tau^m+O(tau^-1), and Phi_3i=t^i exactly [faber_check (1), m<=7]. Then R=Q-sum_{m<=n_Q} kappa_m Phi_m in C(f)[v] has only
  negative tau-powers; a nonzero element of C(f)[v] of v-degree d>=0 has leading tau^d. So R=0:
     Q = sum_m kappa_m Phi_m(v;p,q),  kappa_m in C.                                   (F)
  Put Q~=sum_{3 not| m} kappa_m Phi_m = Q-E(P), E(t)=sum kappa_3i t^i; J(P,Q~)=J(P,Q). Let n=max{m: 3 not| m, kappa_m!=0}; it exists,
  since Q~=0 would give J=0.

## 3. Every root of a is impossible (so A is constant)
Let r be a root of a, x=f-r, e=ord_r a>=1, a=a0 x^e(1+O(x)). Then k/a has top form (k/a0)x^-e of degree e.
(a) mu>0. If p,q are regular at r, then by (F) Q~ has coefficients in C[[x]], so J_(x,v)(P,Q~) is regular, but it equals k/a: contradiction.
  So mu:=max(-ord_r p/2, -ord_r q/3)>0. Let p0, q0 be the coefficients of x^(-2mu), x^(-3mu) (zero if not attained); (p0,q0)!=(0,0).
(b) Leading forms. P_+=x^(-3mu) g0(W), g0=W^3+p0W+q0. By (F), the v^j coefficient of kappa_m Phi_m is weighted of weight m-j in (p,q),
  so has pole <=(m-j)mu with x^(-(m-j)mu)-coefficient read off at (p0,q0): Q~_+=x^(-n mu) psi(W), psi=kappa_n Phi_n(W;p0,q0), deg psi=n.
  If J(P_+,Q~_+)=0, (L) gives n g0' psi=3 g0 psi', i.e. psi^3=c g0^n; as 3 does not divide n, all multiplicities of g0 are divisible by 3,
  g0=(W-w)^3, and depressedness gives w=0, p0=q0=0: contradiction. So J(P_+,Q~_+)!=0 is the top form of J(P,Q~)=k/a, hence
     (n+2)mu+1=e   and   n g0'(W) psi(W) - 3 g0(W) psi'(W) = K := k/(mu a0) != 0  identically in W.        (K)
  At every root w0 of g0, (K) gives n g0'(w0) psi(w0)=K: all roots of g0 are simple and psi(w0)!=0.
(c) Plane section u=0 (the plane-specific input). There v=b, and D=P(f,0)=b^3+pb+q and Q(f,0) are polynomials, regular at r.
  If -ord b>mu then b^3 dominates D (pole 3(-ord b) > poles of pb, q): impossible. So b=x^(-mu)(b0+beta), beta->0, and the x^(-3mu)
  coefficient of D is g0(b0)=0: b0 is a root of g0. Every monomial x^-i v^j of degree d' contributes order >=-d' to Q~(x,b), and the
  degree-n mu part contributes x^(-n mu)(psi(b0)+o(1)). Since Q(f,0)=Q~(x,b)+E(D) and E(D) is regular, psi(b0)=0, contradicting (b).
So a has no root: A=a^3 is a nonzero constant, and b, p, q are polynomials. QED(root exclusion).

## 4. Constant A: the pair is an automorphism
Now use weights at f=infinity: deg(f^i v^j)=i+mu j, mu:=max(deg p/2, deg q/3). If mu=0, P=g(v) and J_(f,v)=-g'(v)Q_f is not a nonzero
constant. So mu>=1/3 (mu lies in (1/2)Z or (1/3)Z). As in 3(b), P_+=v^3+p0 f^(2mu)v+q0 f^(3mu), Q~_+=kappa_n f^(n mu)Phi_n(W;p0,q0),
W=f^(-mu)v, and J(P_+,Q~_+)!=0 (same divisibility argument). Its degree (n+2)mu-1 must equal deg k=0, and (n+2)mu>=3/3=1 with equality
iff n=1, mu=1/3. So deg q=1, deg p<=2/3, i.e. p=c1 constant, q=lam f+c0 (lam!=0), and Q~=kappa_1 Phi_1=s v (Phi_1=v). Then
J_(f,u)(P,Q)=a J_(f,v)(P,s v)=a lam s=k. Inverse (four identities): for targets (x,y) put V=(y-E(x))/s, U=(x-V^3-c1V-c0)/lam,
then u=(V-b(U))/a; substituting (x,y)=(P,Q) gives U=f, V=v, hence u; and P(U,(V-b(U))/a)=x, Q(...)=y by construction. QED(C3).

## 5. Row 8c consequences and scope
(R8c) (1,6,1) checkpoint: z1=1, m0=0 gives p_2=p_1+m0+z1=3=deg_u P. in_N P=alpha u^2 with v_N(f,u)=(4,-19) and v_N(P)=-38 forces every
  monomial f^i u^3 to have 4i-57>=-38, i.e. ord_0 A>=5, so A is nonconstant: impossible by C3. More generally any marked-chart
  realisation (P,Q polynomial Keller on C[f,u]) with deg_u P=3 or deg_u Q=3 is an automorphism (C3 applied to (P,Q) or (Q,-P)),
  which has no non-properness set: excluded. The E1 face (deg A<=10) and the mate degree are not needed.
Status of the stuck family z=(z1,8-2z1,z1), p_2=2+z1: z1=0 (bb5 QK/(B), IPWS), z1=1 (this, AUTHOR-PROOF), z1=3 (p_2=5: Remark, reading),
  z1=2,4 (p_2=4,6) OPEN.
Remark (prime u-degree, AUTHOR-PROOF reading level). The proof uses 3 only in: A=a^d from q_n^d=cA^n with d not| n (true for d prime);
  g0 not a d-th power unless depressed-zero; (K) evaluated at roots; mu>=1/d at infinity with (d+n-1)mu=1 forcing n=1, deg p_d=1,
  lower p_i constant. So for d prime: every Keller pair with deg_u P=d is an automorphism. d=2 recovers the Luna-PASS quadratic
  classification. For composite d the step "psi^d=c g0^n => contradiction" fails (e.g. d=4, n=2, g0 a square): that is the AM-stuck
  mechanism, and z1=2,4 remain.
Literature (RECALLED, not quote-checked): JC2 is classical when deg P is prime (gcd(deg P, deg Q) prime; Appelgate-Onishi, Nagata).
  C3 concerns the u-degree in one fixed coordinate, which may be smaller than deg P; no historical novelty is asserted.

## 6. Oracles (independent behavioural checks, finite; evidence, not proof)
faber_check.log: Phi_m for m<=7 have only tau^(<=-1) tails, Phi_3=t, Phi_6=t^2; 1/(3v^2+p)=tau^-2/3+...; (L) residual 0; C*xC control
  J=-cs with P(f,0)=c/f; positive control (f+u)^3+u, Q=f+u gives J=-1.
mate_oracle.log (GF(32003), all Q with deg_u<=7,deg_f<=30 (seed 1) and deg_u<=10,deg_f<=40 (seed 2), direct linear solve of J=1):
  positive controls (f+u)^3+u and (u+f^2)^3+2(u+f^2)+5f+1: mate found. Predicted no mate, none found: cell shapes A=c f^6, c f^9 with
  random B,C,D; (f^2u+f)^3+u^2+f; u^3+(f^2+1)u+f (A constant, p nonconstant); (fu)^3+f (no critical points, A=f^3).
Non-claims: no JC2 statement; row 8c stays OPEN at composite u-degree and outside the marked chart; no review yet.
Next: fresh independent review of s.2(ii) (Faber lemma) and s.3(c); then attack p_2=4 via (K) plus the square-root reduction of s.5.
