# R10-08: independent proof and hostile review of radial H9 boundary routing

2026-09-15. Reviewer: GPT-6 Astra Pro, independent R10-08 run.
Decision: FOLLOW THROUGH. Mathematical review verdict: **PASS at the exact supplied H6-input scope**. This is not a project-status promotion.

Candidate: R10-03 `002-radial-boundary-replacement-proof.md`, Git blob `c7a7f60fe0ddfe2211d13542033ff86bde3df93b`, at reviewed head `caef39b6ac4d2396df687e8a8c4f7517368bc409` (the proof is unchanged from `0887bafab0f6a8d536e7f62e4aebf99c4dbde33c`). Source pins and predictions are in 001. All four files of the reviewed branch's delivery at that head were read. The older angular theorem is not used as a lemma.

No counterexample or mathematical gap in the repaired routing theorem was found. In particular, the all-support exposing invariant below is derived, not assumed as an additional H6 hypothesis. It supplies the detailed justification for the candidate's compressed slide argument. No gap was invented merely to label this a repair. The independent proof follows.

## 1. Exact theorem and boundary of the verdict

Work over C with J(f,g)=f_u g_t-f_t g_u. Let P,Q be the SAME actual polynomial pair with J(P,Q)=kappa!=0 and its complete supplied H6 marks. In its recorded chart

    x=c+u*t^rho, y=t^(-h), rho>h>=1, gcd(rho,h)=1,

write F=P(x,y), G=Q(x,y). Suppose the supplied H6 top rows are

    F=lambda*M(u)^m*t^(mW)+lower_t,
    G=mu*M(u)^n*t^(nW)+lower_t,
    1<m<n, gcd(m,n)=1, lambda*mu!=0, W>=1,
    J(F,G)=C*t^p, C=-h*kappa, p=rho-h-1>=0,

and the H6 face record is

    M=u^r0 product_i(u^h-lambda_i)^e_i,
    W=rho*r0-h*s0, 0<=s0<r0,
    e_i>=1, lambda_i!=0,

with at least one nonzero factor. Combine coincident factors with their full multiplicities. The constant c includes both the unshifted and translated atlas conventions. This is precisely the candidate's explicit input class; H6 coverage of the original counterexample class is not reproved here.

For ANY initially selected root, there is an exact finite chain consisting of at most one initial root switch, lower-vertex slides, and actual radial adapters

    u_old=alpha+v*tau^(-a), t_old=tau^b,
    a,b>=1, gcd(a,b)=1.

Only root selection and exposure are changed by a slide; neither original polynomial is replaced. After the possible initial switch, each nonterminal strict event decreases a positive integer EW. The output is the complete actual pair in a chart

    x=A(tau)+v*tau^R, y=tau^(-H),
    A in C[tau], R>H>=1,

with all nonconstant exponents actually present in A greater than R, and

    F_fin=h_*(v)*tau^(mD)+lower_tau,
    G_fin=k_*(v)*tau^(nD)+lower_tau,
    D,E>=1, deg h_*=mE, deg k_*=nE,
    R-H=(m+n)D,
    J(F_fin,G_fin)=-H*kappa*tau^((m+n)D-1),
    D*(n*h_*'*k_*-m*h_*k_*')=-H*kappa!=0.              (1)

Every original support, zero, normalization, deck, source and opposite-end equation is retained by an exact recoverable dictionary. Inverse-polynomial marks mean inverse of the CHART on its image, not an already constructed inverse of the Keller map.

This is the R9-02 radial positive-contact interface. It is not positive-contact emptiness, UniversalCollapse, unrestricted JC2, a uniform algebraic choice of roots over a parameter scheme, or termination for arbitrary bad successor choices. The existence theorem over C covers every specialization satisfying its premises, with no generic or nonvanishing-coefficient exclusions beyond the stated nonzero source/top coefficients.

## 2. Audit A: signed complete-source extraction

Let the complete F,G lie in C(v)((sigma^-1)), with

    F=A(v)*sigma^s+lower, s>0, A nonconstant polynomial,
    J_(v,sigma)(F,G)=C0(v)*sigma^(T-1)+lower,
    T>0, C0 nonzero polynomial.

Put g=gcd(s, all finite root multiplicities of A). Choose B in C[v] with B^g=A, and form the complete binomial Laurent series U=F^(1/g), leading B*sigma^(s/g). Its coefficients are rational functions of v and its spectral exponents are integers. All integer powers of U commute with F, including negative ones.

If the current auxiliary remainder of G has top phi(v)*sigma^q with q>T-s, its top bracket must vanish:

    s*A*phi'-q*A'*phi=0.

For each root beta of A of multiplicity e_beta, rationality implies s divides q*e_beta. Bezout applied to s and all e_beta gives s/g divides q. The rational solution is a scalar times B^(q/(s/g)): the quotient has zero logarithmic derivative. Subtract that scalar times the COMPLETE power U^(q/(s/g)). The integer upper degree strictly drops. There are finitely many integer degrees above T-s. It cannot drop below T-s, since then every remaining bracket term has degree below T-1, contradicting the unchanged source. Therefore a rational phi satisfies, with the sign fixed by the displayed Jacobian convention,

    s*A*phi'-(T-s)*A'*phi=-C0.                      (2)

At a pole of phi outside A=0, the derivative term has a strictly worse pole than the other term, impossible. At an e-fold root of A, a pole of phi of order j>=e has leading multiplier

    -s*j-(T-s)*e = s*(e-j)-T*e < 0

and resulting order e-j-1<0, also impossible. Thus V=A*phi is a polynomial divisible by rad(A). Equation (2) becomes

    s*V'-T*(A'/A)*V=-C0.

For A=lambda*h0^m and s=mD this is

    D*V'-T*(h0'/h0)*V=-C0/m, rad(h0) divides V.     (3)

No squarefreeness was used. This proof permits polynomial angular source, rational coefficients and repeated roots. Its auxiliary subtractions are NEVER performed on the marked continuing G. They only prove existence of V from the whole original identity.

## 3. Audit B: initial root switch, including Z=0

Apply (3) to the initial spectral rows. Set K=p+1=rho-h>0. There is a polynomial V, divisible by rad(M), such that

    W*V'-K*(M'/M)*V=C1, C1=-C/m!=0.                (4)

Suppose K*ord_beta(M)<=W at every root. The rational function

    Psi=V^W/M^K

has no finite pole: at a root its order is at least W-K*ord_beta(M)>=0, and elsewhere the denominator has no zero. There are at least two distinct roots, since r0>=1 and a nonzero factor is present. Therefore N=deg V>=2. The coefficient of degree N-1 in (4) forces

    W*N=K*deg M.

Thus Psi also has no pole at infinity. A rational function without finite poles is a polynomial, and no pole at infinity makes that polynomial constant. But

    Psi'/Psi=C1/V!=0,

a contradiction. Hence some root has E=ord_beta(M) with Z=K*E-W>0.

At zero the defect is

    K*r0-W=h*(s0-r0)<0.

Consequently a positive-defect root is nonzero. Replace the initial place by such a root only if needed. This does not alter the pair or a single mark.

For completeness, the N=0,1 alternatives are excluded by rad(M)|V and the two-distinct-roots premise, not by an implicit degree assumption. The premise is essential: M=v, W=2, K=1, V=v satisfies (4) with C1=1 but has no positive-defect root. It is outside the supplied H6 face class.

There is also a direct resonance check. At any root of M, (4) forces ord V=1 and

    (W-K*E)*V'(beta)=C1.

Thus an initial Z=0 root cannot occur with nonzero constant source at all. In particular no division by Z or generic deletion of the Z=0 stratum is being used. Translation by c changes none of these leading-face identities; all translated source marks remain attached.

## 4. Audits C and D: precise state and the entire support

A state retains finite F,G in C[u][t,t^-1], the exact identity J=C*t^p with C!=0 and p>=0, a selected place alpha, and delta=u-alpha as an auxiliary expansion variable. Its common incoming vertices are

    (t exponent, delta exponent)=(mW,mE),(nW,nE),
    W,E>=1, Z=(p+1)*E-W>0,
    B0=L*W-p-1>0, L=m+n.

Each vertex coefficient is nonzero. Define phi_w(j,eta)=w*j-eta for the complete support after actual cancellations. The state carries a COMMON upper slope bound U, finite or infinity, with both incoming vertices uniquely maximal for slopes just below U. For every component s=m,n, every support point with j>sW remains strictly below the incoming vertex for every 0<w<U. This last property is vacuous at a genuine spectral-top state. The initial state and every radial root successor are such top states; a sufficiently large common slope interval exists by finite support.

Initially B0>=1: the two highest spectral rows commute, so the nonzero source must use at least one lower integer row and p<=LW-2. We will prove B0 positivity after each successor without pretending that a slid vertex is the global t-top.

The proposed contact threshold is

    w_c=(L*E-1)/B0.

Direct expansion gives the exact identities

    W*w_c-E=Z/B0>0,
    (L*D-T)/a=B0*(b/a-w_c),
    D=bW-aE, T=(p+1)*b-a.                           (5)

In particular w_c>E/W>1/(p+1). Every positive D at a positive normal therefore gives T>0, also for b<=a. If a=b=1, the inequalities force p>=1; nothing divides by b-a.

### Every support monomial after a slide

Suppose the crossed face at w0 has the common lower vertices (s*l,s*k). For an ARBITRARY retained monomial (j,eta), including a formerly non-face higher row, define its deficit from the new component vertex by

    g(w)=(eta-s*k)-(j-s*l)*w.

Because the lower vertex is actually on the complete exposed face, g(w0)>=0 for every support point.

1. If j>s*l, then g(w)=g(w0)+(j-s*l)*(w0-w)>0 for EVERY w<w0. This includes all previously higher rows and all other tied points of the crossed face. They cannot re-enter the downward sweep.
2. If j=s*l, the gap is constant. The only tied point in that row is the vertex itself, so every other point stays strictly below.
3. If j<s*l, then g(w0)>0: equality would contradict minimality of s*l on the crossed face. Finite support gives epsilon>0 for which every such gap remains positive on (w0-epsilon,w0).

Take the minimum epsilon over BOTH components. This produces a common exposing interval, sets U_new=w0, and proves the entire invariant. It does not assert that retained higher t-rows disappeared. A fake slide to a point not on the supporting face need not have g(w0)>=0; the checker explicitly rejects that weakened rule.

### Attainment of the first event

The old U is greater than w_c initially. For slides that inequality will follow from the strict-gap algebra in section 7; for radial successors U=infinity. Between the current exposing interval and w_c there are only finitely many possible ties, since the entire support is finite. A point with smaller j ties at (sE-eta)/(sW-j), a rational number. Higher and equal-j points cannot create an unrecorded re-entry, by the invariant.

If no first event existed at or above w_c, both complete initial forms at w_c would be singleton proportional monomials. Choose positive coprime a,b with w_c=b/a. Their bracket is zero. Every bracket involving a lower-weight term has weight strictly below

    L*D+a-b = p*b,

whereas the exact source C*t^p has that weight and nonzero coefficient. Contradiction. Hence an attained first event w>=w_c exists. At equality, all tied terms must be retained.

At that event let Hf,Kf denote the complete faces. Weighted differentiation shows their possible bracket weight exceeds the source weight by Delta=L*D-T. Thus

    w=w_c: J(Hf,Kf)=C*t^p, LD=T>0;
    w>w_c: J(Hf,Kf)=0, Delta>0.                    (6)

This derivation uses every actual support term. Zero coefficients only remove terms after cancellation; no zero stratum is inverted.

## 5. Audit E: polynomial common-power lift on a strict face

At a strict event each monomial on the faces has eta>=0 and positive weight b*j-a*eta, hence j>0. Thus Hf,Kf lie in C[delta,t], not just a Laurent ring. They are nonzero, with weights mD,nD, and have maximum-t endpoints (mW,mE),(nW,nE) by the exposing invariant.

Contract dHf wedge dKf=0 with the weighted Euler vector field -a*delta*partial_delta+b*t*partial_t. This gives

    m*Hf*dKf-n*Kf*dHf=0.

Consequently both partial derivatives of Kf^m/Hf^n vanish. A rational function in characteristic zero with both derivatives zero is constant, so Kf^m=c*Hf^n, c!=0. Unique factorization and gcd(m,n)=1 give

    Hf=lambda1*Q^m, Kf=mu1*Q^n, Q in C[delta,t].   (7)

Indeed, at each irreducible factor m*ord(Kf)=n*ord(Hf), so the exponents are n*r and m*r for an integer r>=0. Nonzero constants are absorbed into lambda1,mu1.

Q is weighted homogeneous of weight D: otherwise its distinct lowest and highest weight components would produce distinct lowest and highest components in Q^m, impossible for Hf. A genuine break makes Q nonmonomial. The primitive lattice equation b*j-a*eta=D then gives

    Q=delta^k*t^l*psi(delta^b*t^a),
    psi(0)!=0, R0=deg psi>=1,
    W=l+a*R0, E=k+b*R0,
    k>=0, l>=1, D=b*l-a*k>0.                      (8)

The endpoints follow either directly from the lattice or by taking the maximum t-degree of Q^m. No primitive-root quotient is taken when Q itself is a proper power. Vanishing intermediate coefficients merely give missing terms of psi.

## 6. Audits A and F: auxiliary angular choice, actual radial realization

For this proof step ONLY, substitute delta=sigma^(-a), t=sigma^b*v. The full pair has rational v-coefficients and finite upper sigma-degree. In coordinate order (v,sigma), the determinant is +a*sigma^(b-a-1), so the COMPLETE source is

    a*C*v^p*sigma^(T-1).

The common top root is

    h0(v)=v^l*psi(v^a), deg h0=W.

By section 2 there is polynomial V with rad(h0)|V and

    D*V'-T*(h0'/h0)*V=C2*v^p, C2=-a*C/m!=0.       (9)

Put Z0=(p+1)*k-l. Suppose Z0<=0 and every nonzero r-fold root of h0 satisfies Tr<=D. Consider the actual rational function Psi=V^D/h0^T.

At a nonzero root gamma, let q=ord_gamma V>=1. If q>1, the left side of (9) vanishes there, whereas its right side does not; hence q=1. If D-Tr=0 the constant term also vanishes, impossible. Therefore D-Tr>0, and Psi has positive order at every nonzero denominator root.

At zero write q0=ord_0 V>=1. If q0<=p, cancellation of the coefficient of v^(q0-1) forces D*q0=T*l, giving order zero for Psi. If q0=p+1,

    ord_0 Psi=D*(p+1)-T*l=-a*Z0>=0.

If q0>p+1, the left side cannot supply order p. These cases exhaust all possibilities, including resonances and Z0=0.

Since the left side of (9) has degree at most N-1 for N=deg V, N>=p+1. If N=p+1,

    ord_infinity Psi=T*W-D*(p+1)=a*Z>0.

If N>p+1, cancellation of degree N-1 forces DN=TW, giving order zero at infinity. Other roots of V are not poles. Thus Psi has no poles anywhere and must be constant, contradicting Psi'/Psi=C2*v^p/V!=0.

It follows that EITHER Z0>0, OR a nonzero root gamma of h0 has full multiplicity r with Tr-D>0. This includes repeated factors and every positive a,b.

The ANGULAR chart above is not carried forward. The actual radial adapter is

    u_old=alpha+v*tau^(-a), t_old=tau^b.

It sends the common root Q to

    tau^D*q0(v), q0(v)=v^k*psi(v^b), deg q0=E.     (10)

For a nonzero angular root gamma put c0=gamma^a. Choose beta with beta^b=c0, which exists over C and is nonzero. At gamma and beta, the maps v->v^a and v->v^b have nonzero derivatives. Hence composition with either map preserves the EXACT multiplicity of the root c0 of psi. In particular beta is an r-fold root of q0. This is a correspondence through psi, not an identification of two covers. It also holds when the entire psi is (v-c0)^r.

In coordinate order (v,tau), the ACTUAL radial determinant is

    b*tau^(b-a-1),

and its COMPLETE source is exactly b*C*tau^(T-1), with constant angular coefficient. In the reversed angular order (sigma,v) the determinant would be negative; no sign from that convention enters this radial formula.

## 7. Audit G: strict decrease and all equality limits

If Z0>0, take the slide (W',E')=(l,k), with p,C unchanged. Since k=0 would give Z0=-l<0, both k,l are positive. Equation (8) gives k<E and l<W. Thus

    0<k*l<E*W.

Moreover

    Delta=b*(L*l-p-1)-a*(L*k-1)>0.

Since L*k-1>0, B0_new=L*l-p-1>0 and

    w0=b/a > (L*k-1)/B0_new = w_c_new.

Section 4 proves the common exposing interval for the SAME complete pair, so every state hypothesis survives.

Otherwise choose the nonzero radial root beta from section 6. The complete transformed pair has actual highest rows lambda1*q0^m*tau^(mD), mu1*q0^n*tau^(nD). Select beta as a place for the next expansion, without absorbing its translation prematurely into the composite chart. Its state is

    (W',E',p',C')=(D,r,T-1,b*C),
    Z'=Tr-D>0, B0'=L*D-T=Delta>0.

Here T is a positive integer, so p'>=0. A full root multiplicity of psi obeys r<=R0<=E/b, while D=bW-aE<bW. Therefore

    0<rD <= (E/b)*D < EW.                           (11)

This remains strict at r=R0, R0=1, a=1, b=1 and a=b=1. No squarefree hypothesis, division by a-b, or decrease of the effective-root content was used. Each successor again has genuine top spectral rows, so the state begins with a common large-slope exposing interval.

## 8. Termination and exact contact degrees

Take the slide whenever Z0>0; otherwise take a radial root guaranteed above. After the possible initial root switch, every strict event decreases the positive integer EW. There can be at most E_start*W_start-1 such events. Section 4 supplies an event at every nonterminal state, so a contact event must be reached.

Apply its final radial adapter. The incoming endpoints are maximum t endpoints of the two complete faces. On a face b*j-a*eta=sD, eta is strictly increasing with j. Thus their largest v-exponents after radial substitution are EXACTLY mE and nE, not just upper bounds. Lower-weight monomials remain strictly lower radial rows. Equation (6) and the radial determinant give

    D*(n*h_*'*k_*-m*h_*k_*')=b*C!=0.

There is no missing factor a/b. Common or repeated roots of h_* or k_* would annihilate this constant, so terminal h_*,k_* are coprime and squarefree; that is a consequence at contact, not an assumption on earlier faces.

A useful smallest-complexity control is

    F=delta^2*t^2+t,
    G=delta^3*t^3+(3/2)*delta*t^2,
    J=-(3/2)*t^2.

It has W=E=1, p=2, w_c=2, normal (a,b)=(1,2), and D=1,T=5. It reaches contact without a strict transition, exactly as the integer bound requires. It tests the local induction interface, not an asserted H6 polynomial descent of this control.

## 9. Audit H: whole-pair, source, inverse and character transport

For any actual radial adapter, u^i*t^j maps to (alpha+v*tau^-a)^i*tau^(bj), with i>=0 and integer j. This is a finite Laurent polynomial with polynomial v-coefficients. Actual support is recomputed after cancellations. Thus finiteness used in section 4 survives every step, including zero rows and centers.

Index only radial adapters; slides change no chart. Initialize A0=c,R0=rho,H0=h. Direct substitution gives

    A_i(t)=A_(i-1)(t^b_i)+alpha_i*t^(b_i*R_(i-1)),
    R_i=b_i*R_(i-1)-a_i, H_i=b_i*H_(i-1),
    x=A_i(t)+v*t^R_i, y=t^(-H_i).

At each step R_i-H_i=T_i>0. Hence R_i>H_i>=1, and A_i is polynomial. An old nonconstant exponent j>R_(i-1) becomes b_i*j>R_i; the new center exponent b_i*R_(i-1) is also greater than R_i. Zero centers and cancellations simply delete terms. Selected roots are kept as places until the next adapter; a bare recentering of equal exponent R_i is not silently counted as part of A_i.

The composite determinant is exactly -H*t^(R-H-1), independent of A'. For a fixed original support, the coefficient map is the finite binomial matrix

    [v^a t^k] Phi(sum c_ij x^i y^j)
      = sum c_ij binom(i,a) [t^(k-Ra+Hj)] A(t)^(i-a).

The inverse on the image is v=(x-A(t))*t^-R. Polynomial source-image membership is precisely that this inverse has only powers t^(-Hj), j>=0, with polynomial x-coefficients. Their coefficients must satisfy EVERY prescribed original support, top-face, zero and normalization equation. Both directions are polynomial in all center coefficients: no center, discriminant or generic minor is inverted.

Every original opposite-end equation is preserved in its ORIGINAL dictionary: recover P,Q by this inverse, then reapply the original recorded H6/translated chart and its endpoint functionals. This does not invent a new current-bottom type or identify endpoints by t inversion.

For any coefficient ring containing C, including specialized or nonreduced center rings, the complete chain rule reads

    J(Phi(P),Phi(Q))+H*kappa*t^(R-H-1)
      =-H*t^(R-H-1)*Phi(J(P,Q)-kappa).              (12)

The coefficient ideal on the left equals the original all-row source ideal. One inclusion follows by the binomial coefficient map. For the other, divide by the scalar -H and Laurent monomial, apply the inverse, and extract x^i*t^(-Hj). These are linear coefficient combinations over the same center ring. Add all original marked equations on both sides. No row, including negative rows, is dropped.

Also C(v,t)=C(x,t), and s=1/t satisfies s^H=y. The polynomial s^H-y is Eisenstein at y over C(x)[y], so the composite field degree is exactly H, including nonprimitive H. For zeta^H=1 the full deck action is

    t -> zeta*t,
    v -> zeta^(-R)*v + zeta^(-R)*t^(-R)*(A(t)-A(zeta*t)).

It fixes x,y and hence the whole F,G exactly. Its coordinate determinant is zeta^(1-R), while the source coefficient function transforms by zeta^(R-H-1); their product is zeta^(-H)=1. Thus the Jacobian two-form and all inherited characters are retained. No averaging, character projection, or choice of only one equation on a cover occurs. Selecting a root chooses a place, not a quotient of the original pair.

## 10. Audit I: exact R9-02 consumer, not a moral equivalence

R9-02 `002-adapter-transport.md` is unchanged between its original pin and inspected head `7faefa21ac7f823ac82b38911da2a33fc925cd85`.

- Its section 2 radial adapter class and polynomial-center map are exactly section 9 above, with field degree H, R>H and the exact monomial source.
- Its section 3 finite complete image and inverse marks are the displayed binomial map and inverse, over all center and zero strata.
- Its section 4 MAXIMUM radial convention has top degrees (mD,nD) and coefficient degrees (mE,nE), proved in section 8; R-H=(m+n)D follows from LD=T at the final contact.
- Its section 5 full source ideal is exactly (12), not just its contact row. Original endpoint data are retained in the inverse dictionary, not guessed anew.

To verify the selected defect as well, put h0=lc(h_*), k0=lc(k_*), Lambda=k0^m/h0^n and B=k_*^m-Lambda*h_*^n. The incoming scalar ratio mu^m/lambda^n persists across every common face, shared vertex and selected-root coefficient: common coefficient factors appear with powers m,n and cancel from that ratio. A further chain to the original standard upper vertex, when needed elsewhere, remains its ORIGINAL supplied mark; this proof does not infer its existence from numerical endpoint labels.

The nonzero contact identity implies B!=0. The product rule gives

    n*h_*'*B-h_*B'=(C_fin/D)*k_*^(m-1),
    C_fin=-H*kappa.

Since deg B<mnE, comparison of the nonzero leading terms gives

    deg B=(mn-m-n)*E+1,
    lc(B)=C_fin*k0^(m-1)/(D*h0*((m+n)*E-1)).

All products using a lower radial row have radial degree below mnD. Therefore the COMPLETE defect G_fin^m-Lambda*F_fin^n has top radial degree mnD and coefficient exactly B. This is precisely the consumer datum. Nothing asserts that B lies outside the marked image.

## 11. Hostile controls and evidence boundary

The independently written checker, not the reviewed author's checker, tests actual complete support inequalities, common slide intervals for both components, fake unsupported slides, zero rows, full repeated multiplicity at nontrivial roots, exact signs, all stated equality limits, original and translated centers, inverse source monomials, deck actions and complete residual transport.

It also accepts genuine local contacts at slope 1 and 1/a:

    F=delta^2*t^(2a+2)+t^2,
    G=delta^3*t^(3a+3)+(3/2)*delta*t^(a+3),
    J=-3*t^(a+4).

These MUST be routed, not excluded. A negative-row perturbation leaves their contact faces unchanged but fails the full source, and is rejected as a theorem input.

R9-02's descended source-contact control is checked independently using q,y coordinates and BOTH roots of 54*beta^2-36*beta+5. Its actual original Jacobian is -beta*e*x*y^4, not constant. In the translated radial chart its full source is 4*beta*e*(t^6+z*t+t^-10); the extra positive and negative rows survive. This does not falsify a theorem assuming the whole J=kappa identity, and this routing proof never upgrades that control to a Keller pair.

The final independent run passes 24402 exact checks under Python 3.13.5 and SymPy 1.14.0. These are regressions/falsifiers, not a universal proof. The universal proof is sections 2--10, with its explicit original H6-input scope. The original author's checker was read completely but is not represented as an independently executed oracle here. No repository-wide gate, Lean verification or main registration is claimed.

## 12. Review disposition

A: PASS, signed whole-source extraction and repeated-root pole analysis.
B: PASS, two-root premise explicit, all degree cases, zero and translated roots.
C: PASS, exact threshold and inherited B0 positivity.
D: PASS, all-support common exposing interval, no higher-row re-entry, attained first event.
E: PASS, both coprime powers, UFD, actual polynomiality and maximum endpoint.
F: PASS, auxiliary angular root transferred to actual radial root with exact full multiplicity and determinant.
G: PASS, strict positive-integer descent at every equality limit.
H: PASS, same complete pair, source, inverse, deck and original endpoint equations.
I: PASS, exact current R9-02 radial consumer.

**No remaining boundary-routing gap identified at this scope.** No repair or replacement theorem is needed beyond making the candidate's derived state invariant explicit. The result is ready for controller registration/review integration, not self-promoted to PROVED HERE. The separate universal positive-contact emptiness problem remains open and is not weakened or solved by this verdict.
