# Fresh independent review: Theorem C3 (cubic u-degree Keller classification) and the row-8c deg_u P=3 slice

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE for C3 (all of s.1-4) and for the R8c consequence inside the marked bb2 chart.
- SCOPE: every P in C[f,u] with deg_u P=3 and Q in C[f,u] with J_(f,u)(P,Q)=k in C* is an automorphism with the stated normal form
  (no chart, no mate-degree bound, no condition at infinity). Row 8c: any realisation that supplies polynomial global source
  coordinates (f,u) (the marked bb2 original-plane chart) with deg_u P=3 or deg_u Q=3 is excluded. Includes m=u, p_N=38, z=(1,6,1).
- NOT IN SCOPE: marked-chart universality (inherited OPEN); the identification p_2=deg_u P=3 at z=(1,6,1) (inherited from the twig
  formula / FA/13, not re-derived here; the ord_0 A>=5 line is redundant since C3 excludes constant A too); s.5 prime-d Remark
  (I concur at reading level, no oracle: stays AUTHOR-PROOF); z1=2,4 (p_2=4,6) OPEN; novelty not assessed (author asserts none).
- FIRST BAD BRIDGE: none found. Minor wording: faber_check (2) prints "min tau-power <= -2" but tests >=2 in T=1/tau (correct).
- INPUTS: base beb26c00 (clean HEAD; bb6 dir untracked). sha256 prefixes proof.md 1ed80650ad35692e, faber_check.py 5374670761b71a92,
  mate_oracle.py 950261bde5c8067e. Author logs replayed: "ALL OK", "seed 1 ALL AS PREDICTED". Reviewer oracle: review-opus/oracle.py/.log.
- Reviewer: fresh agent, not the author. Oracle is pure-Python GF(1000003) linear algebra, no sympy, no tau series (different code path).

## 1. Reconstruction of the decisive steps
(2i) Top u-coefficient u^(n+2) of J is nA'q_n-3Aq_n', so (q_n^3/A^n)'=0. If 3|n subtract c'P^(n/3); n=0 gives J=-P_u q0' with u-degree 2
  or J=0. At 3 not| n, 3 ord q_n = n ord A forces 3|ord A at every root: A=a^3. v=au+B/(3a^2) depresses P; J_(f,v)=J_(f,u)/a=k/a. Correct.
(2ii) Faber lemma. Embedding C(f)[v] -> C(f)((1/tau)), v -> v(tau), is injective (leading tau-power survives). delta=d/df coefficientwise
  kills tau, and differentiating P(f,v(tau))=tau^3 in f gives delta v=-P_f/P_v, so delta(Q(v(tau)))=-J_(f,v)(P,Q)/P_v. Differentiating in
  tau gives 1/P_v=v'(tau)/(3tau^2)=dv/dt with tau-powers <=-2 only. Hence every tau^m coefficient, m>=-1, is a constant (char 0).
  Phi_m(v(tau))=tau^m+O(tau^-1) (substitute the inverse series into tau^m=Phi_m(v)+O(1/v)); R=Q-sum kappa_m Phi_m is O(tau^-1), so R=0.
  Sharper form I checked: {Q: deg_v J(P,Q)<=1} = span_C Phi_m, since v dv/dt already has no tau^(>=0) terms.
(3a) p,q regular at r would make J(P,Q~) regular, but it is k/a. Correct.
(3b) Pole-degree grading: Phi_m is weight-m homogeneous (v:1,p:2,q:3), so its top form is x^(-m mu)Phi_m(W;p0,q0), which is nonzero
  since Phi_m is monic. The top of Q~ comes from m=n only. Formula (L) with al=-3mu, be=-n mu gives mu x^(...)(n g0'psi-3g0psi').
  Vanishing gives psi^3=c g0^n; since 3 not| n, g0=(W-w)^3, and being depressed gives p0=q0=0, a contradiction. So the top form of
  J(P,Q~) is nonzero and must equal (k/a0)x^(-e): it is v-free, which gives (K). At roots of g0: g0'(w0)psi(w0)=K/n != 0. Correct.
(3c) u=0 is v=b. D=b^3+pb+q is regular, so pole(b)<=mu (else b^3 dominates) and the x^(-3mu) coefficient is g0(b0)=0. Q(f,0)=E(D)+Q~(x,b)
  is regular, and Q~(x,b)=x^(-n mu)(psi(b0)+o(1)) (checked column by column in v^j, finitely many j), so psi(b0)=0. Contradiction.
  Fractional mu (b0=0, q0=0) is covered. Valid.
(4) With a constant, p and q are polynomials. mu=0 fails (J=-g'(v)Q_f). At infinity the same top-form argument gives (n+2)mu-1=0,
  mu>=1/3, n>=1, so n=1 and mu=1/3. Hence p is constant, deg q=1, Q~=s v, J=a lam s. The inverse is a composite of triangular maps;
  I rechecked it: U=f, V=v, u=(V-b(U))/a. Correct.

## 2. Applicability and dependency closure
C3 needs only P,Q in C[f,u] with constant nonzero Jacobian, so it applies to an actual plane Keller pair in ANY polynomial coordinate system.
  Registry line 353/354 fixes the marked bb2 chart as the original plane C[f,u], so R8c is a direct instance: automorphism => empty
  non-properness set, contradicting a row-8c realisation. C3 applied to (Q,-P) handles deg_u Q=3. The E1 face and the mate degree are
  unused. Only inherited inputs: chart supply (OPEN universality) and the z -> deg_u P bookkeeping (IPWS per FA/13, not re-reviewed).
  d=2 specialisation agrees with the IPWS quadratic classification (registry l.356); QK (bb5) allowed odd roots e>=3, C3 is stronger, no clash.

## 3. Controls (the argument fails exactly where plane or mate is missing)
- C*xC: P=f^6u^3+c/f, Q=sf^2u. I rechecked: a=f^2, e=2, n=1, mu=1/3, e=(n+2)mu+1; (K): 3W^2*sW-3(W^3+c)s=-3cs=k/(mu a0). It passes
  s.2 and s.3(a)-(b). It fails s.3(c), because D=c/f is not regular: the line f=0 is missing.
- Reviewer near-miss (new, sharper): a=f^4, v=f^4u+b, b=b0/f-(p/(3b0))f+b3f^2+b4f^3, q=c0-b0^3/f^3, p constant. P is a POLYNOMIAL in
  (f,u) with A=f^12. It passes s.2 and s.3(a)-(b) (e=4, n=1, mu=1), and J(P,sv)=3s b0^3: a Laurent mate exists on C*xC, and the
  solver finds it with an f^-1 window. In C[f,u] the solver finds no mate (deg_u<=4, deg_f<=24; 4 random instances). The only
  obstruction is s.3(c): Q must be regular on the section u=0 over f=0.
- 3D control (docs/control-normalization.md): a=h^3z+..., deg_z a=1, h^3 nonconstant, non-invertible Keller. The one-variable
  delta-equation of s.2(ii) has no analogue for 2-dimensional fibres with two mates, so the argument does not start.
  In 2D, deg_u=1 forces A constant; in 3D the control shows it does not. The plane-specific inputs are the scalar Faber equation and the section.
- Danielewski (J=P^n), fold cusp (J=3z^2+w): hypothesis J=const fails. Briancon: no mate. All as the author states.

## 4. Reviewer oracle (review-opus/oracle.py, oracle.log; seeds 7 and 11; exit 0; 0 mismatches of 14 predictions per seed)
O1 Faber lemma, sharp: p has a pole of order 1 at 0 and degree 2; q has a pole of order 2 and degree 3 (Laurent). Kernel of Q -> (v^(>=2) part of J_(f,v)(P,Q))
  over windows up to f^-12..f^14: dim = N+1 exactly (N=4,5,7); v-free J only on C[P] (dim floor(N/3)+1). An extra solution would
  refute the lemma. None appears.
O2 near-miss above: Laurent mate True, polynomial mate False, as predicted.
O3 automorphisms f+(u+f^2)^3 and 2f+5+(u+f^3+f)^3-(u+f^3+f): mate found. O4 A=cf^5, cf^6, cf^9 in the in_N-compatible cell: no mate.
Finite searches are evidence only. The PASS rests on the reconstruction in s.1.
