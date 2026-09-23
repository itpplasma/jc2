# bn3: crossing weight bounded by dicritical data; sharp local realiser; no-go NG-W

| card | |
|---|---|
| claim | (W) At a crossing x in Z_i over s in C: w_x := nu d_x - beta_x <= (m_i-1)(pi^*C . Z_i)_x = (m_i-1) delta_x (C . D_x)_s; globally sum_x w_x <= sum_h (m_h-1) delta_h (C . pi(E_h))_aff. The task's form without (m_h-1) is FALSE. (L) generic-level RH: sum_i (m_i-1) N_i^k = mu + r_k + 2g_k - 2 with N_i^k=deg(k o pi on Z_i), and r_k + sum_i N_i^k <= deg k. (NG-W) (W) is sharp: the polynomial germ W_n=(z^n+wz,w) realises equality with d_x=n, m=2, delta_x=1, beta=1; the refined model M''_d passes (W), (L) with g>=2 at fixed coordinates, (B), Theorem A, E1-E4, D, R; pi(Z_1) needs a node (registry l.117) |
| status | W, L, NG-W: AUTHOR-PROOF, unreviewed. Local model facts EXACT-COMPUTATION-SCOPED (sympy 24/24, PARI/GP 30/30, numeric monodromy oracle 28/28). Dependence on bn1 Props D, E and bn2 Prop R: CONDITIONAL (AP, unreviewed). Nodal exclusion: OPEN |
| base commit | 21e466b8 (HEAD = task base); origin/main at d23f3842 touches none of the dependencies. check.py sha256 d3194002ddf6dd9c..., oracle.gp 341b713b60dffc88... |
| cell | FA/08 row 8c (b1), nodal normal form F\|L0=(u^2,u^3+eta u), eta!=0, D2 (deg P,deg Q)=(2G,3G); consumer: NQ nodal contract at every h_N |
| mechanism | local fundamental group of the branch germ D_x=pi(Z_i germ at x); subadditivity of the permutation weight w(sigma)=n-#cycles; projection formula; Riemann-Hurwitz on generic level curves |
| depends-on | Theorem A and (B) (IPWS, registry l.202; genus-drop-attack s.2-3); E3/E4 of bn1 (AP); genus 0/1 generic fibres excluded (QC, registry l.210, Razar 1979 Thm 3); E=0 iff branches smooth (registry l.183, AP) only as a remark |
| control M'_d | silent: M'_d leaves pi(Z_1) unspecified; (W) needs delta_x*(C.D)_s >= d-2 and M''_d (s.4) supplies it. Line "sum_x w_x <= total" in s.2 is met with equality |
| control M_d | passes (W): unit weights, w=1=(m-1)(C.D) at transverse crossings of smooth branches |
| control fold W=(z^3+wz,w) | IS the local germ of M''_4 at x*, equality in (W). Fails globally at "Z outside the source": its fold J=3z^2+w=0 lies in the source (not etale) |
| controls C x C*, Luna C* x A1, Danielewski | (W) is local and holds. C x C* fails at "H in C[f,u]" (bn1 s.1) and eta=0. Luna fails at (L) "r_k + sum delta n <= deg k" and at (B)/Theorem A (source not A^2). Danielewski: target Y_(l+1) not A^2, no nodal cubic g, no (L) |
| controls h19, 3D, RK, Briancon | formal h19: H not polynomial, no E4 demand (bn1 s.1); 3D control: fails at "g o F = fH" (line image codim 2), so E3/E4 are undefined; RK: (B), Theorem A fail (registry l.217); Briancon: no mate |
| dimension-two property | (W) uses that the branch locus of pi is a CURVE germ D in a plane target, so a curve C through s meets it in an isolated point with a loop equal to a product of (C.D)_s meridians; E4 needs C to be a divisor (plane). The 3D control dies before either |
| retired | (NG-W) excluding M'_d by any bound of the crossing weight by dicritical data (delta_h, m_h, local contact (C.pi(E_h))_x, degrees of pi(E_h)) combined with J=kappa, Theorem A, (B), E1-E4, D, R, generic-level RH with g>=2 |
| first gap | a GLOBAL bound on the contact (C.pi(Z_i))_s at a singular point s of pi(Z_i), i.e. on the singularity order of the asymptotic curve at a point of C. No local argument exists (W_n). The NQ carrier does not determine delta_h, m_h, pi(E_h) or mu (s.5) |

## 1. Setting and a notational warning

F=(P,Q) Keller on C[f,u], J=kappa, generic degree mu (called d in bn1/bn2 and in M_d, M'_d); X=C^2 u Z the normalizer, pi finite, Z_i ~ A^1 unibranch (Theorem A), m_i the generic ramification along Z_i, d_x the local degree, (B): mu-1 = sum m_i + sum_x (d_x-m_i). C=F(L0)=V(g), g o F=fH, V=V(H), beta_x the number of branches of the closure of V at x, nu=nu(s).
- WARNING. In the NQ carrier, "d=24" is the chart parameter d=2+2m1 (nq-e1-chart-transport (4.1)), with (deg P,deg Q)=(2G,3G), G in {42,48} open at d=24. It is not mu. Nothing in the NQ packets fixes mu.
- Dicriticals. Let Y -> Xbar' -> P^2 be a resolution of F composed with the Stein factorisation (Xbar' normal, finite over P^2, Xbar' contains X). Y -> Xbar' is birational with connected fibres, so each Zbar_i has exactly one strict-transform divisor E_h, the dicritical over pi(Z_i); E_h -> Zbar_i is birational. Hence delta_h := deg(F|E_h) = delta_i := deg(Z_i -> pi(Z_i)), and m_h := ord_{E_h} psi^*(pi(Z_i)) = m_i. J=kappa puts every dicritical at infinity of the source (Z disjoint from C^2).
- Also note: M'_d needs weight d-2 at x* (d_x*=d-1, beta=1). A total "< d-1" is <= d-2 and does NOT kill M'_d; killing it needs total <= d-3.

## 2. Lemma W: the crossing weight is bounded by the dicritical data (first checkpoint)

**Lemma W.** Let x in Z_i with s=pi(x) in C, and C not a component of pi(Z). Let D_x=pi(germ of Z_i at x) and delta_x the local degree of Z_i -> D_x at x. Then
  nu d_x - beta_x <= (m_i-1) delta_x (C . D_x)_s = (m_i-1) (pi^*C . Z_i)_x.
If D_x is smooth, then d_x=m_i, delta_x=1, X is smooth at x, and the weight of a branch of C with contact k is exactly m_i-gcd(m_i,k).
Globally: sum_x (nu d_x - beta_x) <= sum_i (m_i-1) delta_i (C . pi(Z_i))_aff = sum_h (m_h-1) delta_h (C . pi(E_h))_aff.

Proof.
- Local cover. Let B be a small Milnor ball at s and U_x the component of pi^{-1}(B) through x. X is normal, so U_x is irreducible and pi:U_x->B is finite of degree d_x. It is etale off Z (J=kappa), and Z meets U_x only in the germ of Z_i (Theorem A: the Z_j are disjoint and unibranch). So U_x minus pi^{-1}(D_x) is a connected unramified cover of B minus D_x. It is a transitive action rho of G=pi_1(B-D_x) on d_x sheets, and D_x is an irreducible germ.
- Meridian. Over a general point of D_x near s, the fibre in U_x consists of delta_x points of Z_i, each of local degree m_i, and d_x-delta_x m_i source points. So rho(meridian) has delta_x cycles of length m_i and weight w=delta_x(m_i-1), where w(sigma)=n-#cycles(sigma). The meridians of an irreducible germ are all conjugate.
- Loop of C. Let gamma be a branch of C at s, a disc with gamma ∩ D_x={s}. In coordinates with gamma={y=0}, the discs {y=tau eps}, 0<=tau<=1, have boundaries off D_x. For generic eps, {y=eps} meets D_x transversally in k=(gamma.D_x)_s points. Hence the boundary of gamma is a product of k conjugates of the meridian in G.
- Weight. w is subadditive, w(sigma tau)<=w(sigma)+w(tau), because w is the minimal number of transpositions. So w(rho(boundary of gamma)) <= k delta_x (m_i-1). The left side equals d_x minus the number of branches over gamma at x. Those branches lie in the closure of V, since L0 is closed in X (bn1 E3). Summing over the nu branches of C gives the inequality.
- Intersection form. The local projection formula pi_*[Z_i germ]=delta_x[D_x] gives (pi^*C.Z_i)_x=delta_x(C.D_x)_s.
- Smooth D_x. Then G=Z, and a transitive cyclic cover of degree d_x has one ramified point, so d_x=m_i and delta_x=1; this is the known E=0 fact, registry l.183. The cover is z1^m, and rho(boundary)=rho(mu)^k.
- Global. Sum over the x in Z_i over C. The sum of (pi^*C.Z_i)_x equals pi^*C.Z_i restricted to C^2, which is delta_i (C.pi(Z_i))_aff. The identification delta_h=delta_i, m_h=m_i is in s.1. QED.

**The task's form is false.** Take the cyclic germ pi=(z1^3,z2) (smooth D={y1=0}, m=3, delta=1) and gamma={y1=y2}, so k=1. The preimage is z1^3=z2, one branch of index 3, weight 2, and 2 > delta(C.D)=1. The factor (m_h-1) is necessary. This is a local model only; no Keller map is claimed.

**Sharpness (exact).** Take W_n=(z^n+wz,w), n>=3. Its discriminant D is the (n-1,n) cusp ((1-n)t^n,-nt^(n-1)), which is irreducible because gcd(n-1,n)=1. The fold is a smooth curve mapping birationally onto D (delta=1). A general point of D has one double root and n-2 simple roots, so m=2. For C={w=0}, (C.D)_0=n-1 and the preimage z^n=x is one branch of index n. So the weight is n-1=(m-1)delta(C.D): equality with d_x=n. For C={x=0}, tangent to D, (C.D)=n and the weight is n-2. Checks: check.py (sympy, 24/24 exact) and oracle.gp (PARI/GP, 30/30), n=3..8. The independent behavioural oracle is numeric root tracking of the monodromy along a loop in seven smooth germs C, n=3..6. It gives 28/28 within the bound, with equality exactly for C transverse to the cusp tangent (check.log).

## 3. Lemma L: generic level curves pay the dicritical ramification

**Lemma L.** Let phi be a target automorphism, k a coordinate of phi o F (a Keller component), and N_i^k=deg of the polynomial k o pi on Z_i ~ A^1 (=delta_i times the degree of the coordinate on pi(Z_i)). Let g_k be the genus and r_k the number of places over infinity of a generic level curve {k=c}. Then
  sum_i (m_i-1) N_i^k = mu + r_k + 2g_k - 2,   and   r_k + sum_i N_i^k <= deg_source(k).
Since noninvertible Keller pairs have g_k>=2 (genus 0 and 1 excluded, QC, registry l.210), the left side is >= mu+3 for every phi and k.

Proof.
- The level curve {k=c} is irreducible (a Keller component is not composite) and smooth. Its closure Gamma in X is finite of degree mu over the line {x_1=c}.
- Gamma is etale except at the N_i^k points of Z_i. For generic c these are general points of Z_i with a transverse line, so the preimage is one smooth branch of index m_i (cyclic model).
- Riemann-Hurwitz on the compactification gives 2-2g=2mu-sum(m_i-1)N_i-(mu-r_k).
- The source places at infinity of {k=c} are the r_k places over infinity plus the sum of the N_i^k points of Z. Each meets the source line at infinity, and Bezout bounds their number by deg k. QED.

D2 consequence. Take phi=id and k=P (deg 2G). If every m_i=2, then sum N_i^P=mu+r+2g-2<=2G-r, so mu<=2G-4.

## 4. M'_d against Lemma W, and the refined model M''_d (no-go NG-W)

Which line lets M'_d through? At x* the model needs weight d-2 with m_1=2. By Lemma W it therefore needs delta_x* (C.D)_s >= d-2. M'_d does not specify pi(Z_1), so the global inequality of s.2 is not violated; M'_d is merely silent. Fill in the data:

**M''_d** (d=mu>=5, n=d-1). Start from M'_d (bn2 s.4) and add:
- the germ of pi at x* is W_n; D=pi(Z_1) has an (n-1,n)=(d-2,d-1) cusp at s;
- C is smooth at s and transverse to the cusp tangent, so (C.D)_s=d-2;
- delta_1=1 and m_1=2;
- pi(Z_1) has at least one node, i.e. two smooth branches from distinct points of Z_1. This is needed because a complete unibranch A^1-image is already excluded (registry l.117, R1_NODE_FREE_EXCLUSION, IPWS);
- every other affine meeting of C with pi(Z_1) has even contact at a smooth branch (weight 2-gcd(2,k)=0), or the meeting lies at infinity;
- deg pi(Z_1) >= mu+3 in every target coordinate system, and mu <= 2G-4.

Checks:
- (W) at x*: weight d-2 = 1*1*(d-2). This is equality (s.2, exact on W_n).
- (B): d-1 = 2+(d_x*-2) = 2+(d-3). The nodes and the other points of Z_1 have smooth branches, so d_x=m=2 there; the cusp at s is the only excess, as registry l.183 requires.
- Theorem A: Z_1 at x* is the smooth fold curve of W_n and X is smooth at x*, so Z_1 is unibranch.
- E1-E4, N(i)-(iv), D, R and T: unchanged from M'_d (V irreducible of genus 0, n=d-1, r=1, B={b}, e_b=d-1).
- (L): with m=2 and delta=1, the condition reads N_1^k=mu+r_k+2g_k-2>=mu+3 for every phi and k. For phi=id and k=P it gives mu<=2G-4. Bezout for C and pi(Z_1): 3 deg pi(Z_1) >= d-2 affine contact holds.

Conclusion. The dicritical total sum_h (m_h-1) delta_h (C.pi(E_h))_aff equals d-2 on M''_d, which is exactly the demand. "Total < d-1" holds but excludes nothing. "Total <= d-3" is false on M''_d. The retirement NG-W is stated in the card.

What M''_d does not show:
- It is a numerical and local model, not a Keller map. W_n is a genuine polynomial germ, but its fold lies in the source.
- It is not certified that a nodal A^1-curve with a (d-2,d-1) cusp has automorphism-minimal coordinate degree >= mu+3. This is the one global item of (L) that M''_d assumes rather than verifies.
- No equivalence with JC2 is claimed.

Side result (AUTHOR-PROOF, with QC Lin-Zaidenberg, registry l.122). Suppose pi(Z_1) is unibranch everywhere with delta_1=1. Then it is homeomorphic to C, and Lin-Zaidenberg gives phi with phi(pi(Z_1))={x^n=y^(n-1)}. Then N_1^x=n-1=mu-2<mu+3, which contradicts (L). This reproves registry l.117 in this instance through (L), and it shows that (L) is the right global tool. The node in M''_d is exactly what blocks the reduction to x^a=y^b.

## 5. Evaluation on the NQ carrier at h_N>=80, and next step

The task asks for the dicritical data of the actual NQ carrier at d=24 (chart parameter, h_N>=80). The carrier packets (nq-e1-chart-transport; row8c-nq-e2-adapter-low; row8c-h19-first-survivor-low; row8c-nq-e1-transport-h19-low) fix the following:
- a SOURCE compactification S->P^2 with x'=f and y'=cf^5u+beta, the twig Mbar-E1-E2-E3-N, and pole orders (2,3) on E1;
- ord_E2 R=-deg_u R;
- the TD relations d=2+2m1, h_N=3+7m1+4m2+m3, and the degrees (2G,3G) with G in {42,48}.
E1 carries poles, so it is not dicritical. No packet computes a dicritical divisor of F, so delta_h, m_h, pi(E_h) and mu are all undetermined. Lemma W therefore cannot be evaluated numerically on the carrier.

The only D2 consequences obtainable now come from Lemma L with k=P:
- r_P + sum_i N_i^P <= 2G, so sum_i N_i^P <= 83 (G=42) or 95 (G=48);
- if every m_i=2, then mu <= 80 (G=42) or 92 (G=48).
These cap the configuration but do not contradict weight mu-2.

First gap (see card). The next decisive test is a global inequality for an A^1-curve Gamma=pi(Z_i) with delta_i=1 and one node or more. Let mult_s be the multiplicity of Gamma at a cusp s. A bound min over phi and k of N^k <= mult_s(Gamma)+4 would exclude M''_d: there mult_s=mu-2, while (L) needs min N^k >= mu+3. A form weighted by (C.Gamma)_s would cover tangent C. The Lin-Zaidenberg side result gives min N^k = mult_s when Gamma has no nodes. The nodal extension is the open step, for instance through the Zaidenberg-Orevkov/Borodzik-Zoladek bounds for rational cuspidal curves with one place at infinity; these are not checked here.

## Files
- check.py, check.log: sympy exact checks (24/24) and the numeric monodromy oracle (28/28); under 60 s with timeout 120.
- oracle.gp, oracle.log: PARI/GP exact checks, 30/30.
