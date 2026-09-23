# Fresh independent review (Opus): bb7 Theorem C_cop and Theorem T

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE. C_cop and its prime-degree corollary are unconditional (general plane).
  T is valid only in the exact bb2 chart with p1=2; chart universality is still OPEN. s.5 is not reviewed as a theorem.
- FROZEN INPUT: base 68f61227 (clean HEAD); untracked packet: proof.md sha256 4c860ea1...cfa00365,
  oracle.py 8b4d434b...5dae05c01, seed logs 36335adb.../8e6231d1.... The reviewer did not author either theorem.
- FIRST BAD BRIDGE: none within this scope. The remarks below are minor: none changes a stated claim.
- DEPENDENCIES: C_cop uses no input. T uses Lemma S (reconstructed here), HEIT90-T223 (QUOTED-CHECKED) and
  C_20260923_ROW8C_E1_POLE_DEGREE_TRANSFER (Luna IPWS, chart scope, measured in normalized chart coordinates).
- CONTROLS: the C*xC control satisfies s.3(a)-(b) exactly and fails only at the plane section s.3(c) (checked below).
- ORACLES/CONSUMER: own sympy/Q path, 59/59 coprime tame forms, Lemma S 180/180; the author's seed 2 reproduces.
  For FA/14 s.3(b)(b2) the chart's residual u-degrees are {8,10,12,14,15,16,...}; d=9 and prime d are closed.

## 1. C_cop, reconstructed step by step
(2i) The u^(n+d-1) coefficient of J is n A'q - d A q', so (q^d/A^n)'=0. Reduction by c'P^(n/d) is valid because a
  rational function with a constant d-th power is constant. n_Q=0 is impossible: J=-P_u q0' is 0 or has u-degree d-1.
  (d/g)ord A=(n/g)ord q gives (d/g)|ord_r A. At g=1, A=a^d. PASS.
(2ii) v=au+b removes v^(d-1) and J_(f,v)=k/a. Root v(tau) in C(f)((1/tau)) by Hensel. Differentiating P(v(tau))=tau^d
  gives d/df Q(v(tau)) = -J_(f,v)(P,Q)/P_v = -(k/a)(1/d)tau^(1-d)(1+O(tau^-2)). So the tau^m coefficients are in
  ker(d/df)=C for m>=2-d, which includes all m>=0. Faber: Phi_m(v(tau))=tau^m+O(tau^-1) (principal branch of P^(m/d)),
  and a nonzero polynomial in v of degree e has leading tau^e, so R=0 and Q=sum kappa_m Phi_m with kappa_m in C. PASS.
(3a,b) If every p_i is regular at a root r of a, then J is regular, but J=k/a. Pole weight: Phi_m's v^j coefficient
  has pole order <=(m-j)mu (weighted homogeneity), so the top forms are x^(-d mu)g0(W) and x^(-n mu)kappa_n Phi_n(W;p_0).
  I rederived (L) from F=x^al phi(x^mu v). If J_+=0, then psi^d=c g0^n; gcd=1 forces g0=(W-w)^d, and depressed forces
  g0=W^d, a contradiction. Because the top form of k/a is c x^(-e), the W-part is a constant K!=0. That gives (K_d) and
  (d+n-1)mu+1=e. PASS.
(3c) u=0 gives v=b. The pole comparison gives -ord b<=mu. Then the x^(-d mu) coefficient of P(f,0) is g0(b0)=0,
  including when b0=0 (non-integral mu), and Q~(f,0)=x^(-n mu)(psi(b0)+o(1)) with psi(b0)!=0 by (K_d). This is a pole,
  but Q~(f,0) is a polynomial. (The E(D) detour is unnecessary: Q~ lies in C[f,u].) PASS; this is the plane input.
(3d) At f=infinity, top forms have weight (d+n-1)mu-1=0 and mu>=1/d, so n=1 and mu=1/d. Then p_i is constant for
  i<d and deg p_d=1, and the inverse is explicit. PASS.
  Corollary: if d is prime and d does not divide n, then gcd(d,n)=1. Swapping to (Q,-P) handles prime deg_u Q. After a
  generic linear change this recovers the known result that JC2 holds when the total degree is prime, which is consistent.

## 2. Lemma S and Theorem T
Lemma S. deg_f P>=1 (else J=-P'(u)Q_f forces d=1). For w>=0, w!=0: w(P)+w(Q~) >= (d w2 or w1)+(n w2 or w1)
  > w1+w2, provided d>=2 and deg_f Q~>=1. So J(P_w,Q~_w)=0. At irrational slope the forms are monomials with
  proportional exponents, so rho is rational. At rational slope rho is trivially rational (integer weights), so the
  power relation cited in the proof is not needed. A continuous Q-valued rho on an interval is constant. PASS. The only
  use of noninvertibility is deg_f Q~>=1, and the lemma really needs it: my oracle finds a tame pair with deg_f Q~=0,
  w=(5,2), w(P)+w(Q~)=w1+w2, where the ratio fails.
T. deg P=rG and deg Q~=sG with G=gcd. r>=2 because d does not divide n. H16 applies to (P,Q~) (Keller, noninvertible,
  and a polynomial automorphism of the same source). The transfer gives deg P<=2+4d in the normalized chart coordinates,
  the same coordinates in which d is measured. Hence 16r<=2+4rg, so g>=4 and G<=4g+1. d>=2 is implicit, and d<=7 is
  already excluded by the transfer itself. I brute-forced d<=40 over (g,r,G) independently of the closed form. Residual
  d: 8,10,12,14,15,16,18,20,21,22,24,25,26,27,28,30,32,... For d=8 this gives g=4, r=2, G in {16,17} and deg P in
  {32,34}. For d=12 it gives (4,3,G=16) and (6,2,G<=25). Every case has g>=4 and G<=4g+1. d=9 and all primes are
  absent. A=c alpha^r follows from (2i). PASS, chart-scoped. New content over the transfer: d=9, prime d>=11, and the
  (g,G) structure.

## 3. Controls
- C*xC: P=f^6u^3+c/f, Q=sf^2u gives J=-cs (Keller on C[f,1/f,u]), d=3, n=1, a=f^2, mu=1/3, g0=W^3+c, psi=sW,
  K_d=-3cs!=0 and (d+n-1)mu+1=2=e. So s.3(a)-(b) survive. P(f,0)=c/f is not a polynomial, so s.3(c) is the exact
  failing step. Lemma S also needs polynomial support.
- Danielewski: J=P^l is not constant, so the derivation in s.2(ii) fails. Fold cusp: J is not constant.
  Briancon: no mate.
- 3D control (docs/control-normalization.md): it has no source of the form C[f][u] with a one-variable Faber
  expansion, no section u=0, and no irrational-slope monomial step. C_cop and T are therefore dimension-2 specific.

## 4. Oracles and remarks
- Mine (review-opus/oracle_opus.py, seeds 11-13, logs oracle_opus_seed*.log, exit 0): 59 coprime cases (d in {2,3},
  n=1), all of the predicted form, and 17 gcd>1 cases that fail the form. So the hypothesis is used.
  check_T_and_control.py/.log hold the T arithmetic and the control. These are finite checks, not proof.
- The author's O1 negatives are weak: known low-degree JC2 already predicts no mate. In O2 deg=deg_f in every sample,
  so the two identities coincide. My random-weight test covers the rest.
- s.5 (composite d outside the chart does not reduce) is a planning no-go, not a theorem. Its claim "outside every
  quoted degree bound" was not checked against the literature. No evidence status is attached.
- Novelty is not asserted. The Magnus, Nagata and Appelgate-Onishi comparison is RECALLED only. d=8 (g=4) and every
  other residual composite d stay OPEN, as does chart universality.
