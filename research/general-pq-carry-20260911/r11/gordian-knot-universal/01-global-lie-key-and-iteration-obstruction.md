# Global Lie/key system, exact iteration growth, and the boundary of the descent strategy

2026-09-16. Author: GPT-6 Astra Pro.
Evidence: AUTHOR PROOF, independent review pending. No H9/H10/JC2 promotion.
Decision: FOLLOW THROUGH on the full polynomial identities; PIVOT away from fixed-Euler cyclic termination and leading-coefficient-only radial exclusion. The next producer must use the whole polynomial Keller frame, not just its Euler combination.

## 0. Pins, immediate correction, and exact scope

Main re-fetched: a193e0c5d630d84994d939c7e5daba4eb4915003. Relevant unsuffixed R11 sibling re-fetched: fb349c93ff97c56adf141b267c0e04a0e4b58c03, unchanged since the comparison in 00e. Its notes 06,06a and checker have now also been read. Its Euler/moment residue bridge differentiates to the already existing moment identity and is not an additional obstruction. Only worker/r11-gordian-knot-universal-20260916-astra-b is written.

Correction to this branch's 00e: the guards D_s=epsilon_s=0 are SUFFICIENT, not necessary, for j_s=-bZ/E. The exact necessary and sufficient cancellation condition in the formula proved there is (m-1/E)D_s-epsilon_s=0. The counterexample and the repaired general identity are unchanged. This wording correction is retained explicitly rather than silently rewriting the earlier commit.

The source assumptions for sections 2--5 are the exact prepared H6 rectangle and terminal R10-07 key interface. They remain stated inputs at their recorded evidence status. The derivations here do not require the sibling's additional pure-right-edge theorem. A hypothetical prepared Keller pair has:

    J(P,Q)=kappa != 0,
    deg_x P=mU, deg_x Q=nU, 0<U<V0,
    [x^(mU)y^(mV0)]P !=0, [x^(nU)y^(nV0)]Q !=0,
    supp(P) subset [0,mU] x [0,mV0], similarly Q,
    m,n positive coprime integers, 1<m<n.

Write Lw=m+n to avoid confusing the weight sum with a function field. At terminal contact the SAME pair has chart

    x=A0(t)+z*t^R, y=t^(-H), R-H=Lw*D, c=H/D>0,
    maxdeg_t F=mD, maxdeg_t G=nD,
    K=(m P Q_x-n Q P_x)/(c*kappa)-y in C[x,y],
    K!=0, d=deg_x K>=1, maxdeg_t K(X,Y)<-H.

No new polynomial inverse or finite stable lattice is assumed.

## 1. Independently reconstructed complete Lie/key identities

Define

    DP=(Q_y*d_x-Q_x*d_y)/kappa,
    DQ=(-P_y*d_x+P_x*d_y)/kappa,
    V=mP*DP+nQ*DQ=B*d_x-A*d_y,
    A=(mP Q_x-nQ P_x)/kappa,
    B=(mP Q_y-nQ P_y)/kappa.

Direct substitution gives DP(P)=1, DP(Q)=0, DQ(P)=0, DQ(Q)=1. The commutator [DP,DQ] annihilates P and Q. A derivation annihilating both is zero because their derivative matrix has determinant kappa, a unit. Thus

    [DP,DQ]=0,
    [V,DP]=-m DP, [V,DQ]=-n DQ,
    V(P)=mP, V(Q)=nQ.

Differentiating A,B and canceling mixed derivatives gives

    B_x-A_y=m+n=Lw.

For any nonzero scalar c define K=A/c-y. The terminal interface additionally gives its strict radial order and d>=1. Globally

    V(y)=-c(y+K), (V+c)y=-cK.

All requested derivatives are explicit:

    K_x=((m-n)P_x Q_x+mP Q_xx-nQ P_xx)/(c*kappa),
    K_y=(mP_y Q_x+mP Q_xy-nQ_y P_x-nQ P_xy)/(c*kappa)-1,

    DP(K)=(Q_y K_x-Q_x K_y)/kappa
         =(V+c+m)(Q_x)/(c*kappa),
    DQ(K)=(-P_y K_x+P_x K_y)/kappa
         =-(V+c+n)(P_x)/(c*kappa),
    V(K)=B K_x-c(y+K)K_y
        =mP*(V+c+m)(Q_x)/(c*kappa)
         -nQ*(V+c+n)(P_x)/(c*kappa).

Here (V+a)(f) means V(f)+a*f, not a new derivation. The shifted signs are PLUS m and n. For all i,j>=0 the commuting-frame identities imply

    (V+c+i*m+j*n) DP^i DQ^j(y)=-c DP^i DQ^j(K).

Proof: commute DP and DQ through (V+c)y=-cK using DP V=V DP+m DP and DQ V=V DQ+n DQ. This is an exact infinite jet identity, not an assertion of local nilpotence.

Finally nQ dP-mP dQ+Lw*kappa*x dy is closed. Integrating its polynomial coefficients gives S in C[x,y], unique modulo a scalar. With Phi=-S/(c*kappa),

    Phi_x=y+K,
    B=Lw*x+c*Phi_y,
    V=Lw*x*d_x+c*(Phi_y*d_x-Phi_x*d_y).

Polynomial integration uses only characteristic-zero division by positive integers. No inverse to (P,Q) is used.

## 2. Leading-x rigidity reconstructed, with all root multiplicities

Write K=k(y)x^d+lower_x, k!=0, d>=1. From Phi_x=y+K, its highest x term is k*x^(d+1)/(d+1). For any eigenpolynomial F=f(y)x^p+lower_x, p>0, V(F)=lambda F, the x^(p+d) coefficient must vanish. It is

    c*(p*k'*f/(d+1)-k*f').

Hence (d+1)k f'=p k'f. The leading Jacobian coefficient of P,Q also gives m f_P f_Q'-n f_P' f_Q=0. Unique factorization, using gcd(m,n)=1, gives

    f_P=a*Rx(y)^m, f_Q=b*Rx(y)^n, deg Rx=V0.

Applying the preceding eigenpolynomial identity yields

    Rx^(d+1)=gamma*k^U, gamma!=0.

Consequently, for EVERY root alpha,

    U*ord_alpha(k)=(d+1)*ord_alpha(Rx),
    e:=deg_y k=(d+1)*V0/U > d+1.

All multiplicities, including repeated roots, remain. This independently recovers the sibling's leading relation without importing a pure-edge hypothesis.

The strict successor additionally gives j-i<=Lw*(V0-U) on K: top-top contributions of mP Q_x-nQ P_x cancel and each other pair of support terms has a positive integral successor deficit. Thus

    (d+1)*V0/U-d <= Lw*(V0-U).

With U=alpha*dT,V0=beta*dT,gcd(alpha,beta)=1 and d+1=alpha*ell, the exact equivalent bound is

    ell*(beta-alpha)+1 <= Lw*dT*(beta-alpha),

so ell<=Lw*dT-1. This is the corrected exact substitution, stronger than the sibling's displayed equation (25).

## 3. The leading-key radial inequality is already forced by the original top degree

This is a new all-parameter non-independence result. Put mu=ord_0 Rx, nu=ord_0 k. The coefficient of z^(mU) in F=P(A0+z*t^R,t^(-H)) is EXACTLY

    a*Rx(t^(-H))^m*t^(mUR).

No lower x term can contribute to that z power. Therefore maxdeg_t F=mD implies

    b_x:=UR-H*mu <= D.                                      (3.1)

The power relation in section 2 gives U*nu=(d+1)*mu. Hence the maximal t degree of the coefficient of z^d in K(X,Y) is

    dR-H*nu=((d+1)/U)*b_x-R.                              (3.2)

There is also the elementary strict bound d+1<Lw*U. Indeed the putative highest x term x^(Lw*U-1) of mP Q_x-nQ P_x cancels with coefficient m*nU-n*mU=0. Thus its x degree is at most Lw*U-2; subtracting y cannot increase it. This also follows from the stronger successor bound above.

Using (3.1), d+1<Lw*U and D>0 in (3.2),

    (d+1)*b_x <= (d+1)*D < Lw*U*D,

which is exactly

    dR-H*nu<-H.

Thus the highest-z coefficient's strict radial inequality, suggested as an independent possible contradiction in the sibling lane, is AUTOMATIC once the original F top-degree bound, the leading-key relation and the elementary degree cancellation are kept. This does not prove the strict order of every lower coefficient of K, nor does it make the multiplicity restrictions vacuous. It rules out using THIS leading inequality alone as the missing independent H9 obstruction.

## 4. Exact growth of the Euler orbit of y

Theorem 4.1. Under the section-0 terminal polynomial assumptions, let k(y)=eta*y^e+lower_y, eta!=0, and theta=(e-d-1)/(d+1)>0. For every N>=0,

    deg_x(V^N y)=N*d,
    a_N(y):=[x^(Nd)]V^N(y),
    deg_y a_N=1+N*(e-1),
    lc_y(a_N)=(-c*eta)^N product_(r=0)^(N-1)(1+r*theta).   (4.1)

Proof. The x^(d+1) coefficient of B is c*k'/(d+1). The x^d coefficient of -A is -c*k. If f has x degree p and leading coefficient a(y), the highest possible new coefficient is

    [x^(p+d)]V(f)=c*(p*k'*a/(d+1)-k*a').

Starting with p=0,a_0=y therefore gives the exact recurrence

    a_(N+1)=c*(N*d*k'*a_N/(d+1)-k*a_N').                (4.2)

If deg a_N=1+N(e-1), its leading multiplier in (4.2) is

    c*eta*(N*d*e/(d+1)-1-N(e-1))
      =-c*eta*(1+N*theta),

which is nonzero in characteristic zero. Lower x terms cannot contribute to x^((N+1)d), and lower y terms cannot cancel this leading multiplier. Induction proves (4.1). QED.

Corollary 4.2. The map C[T]->C[x,y], p(T)->p(V)y, is injective. For nonzero p of degree N, deg_x p(V)y=Nd. In particular V is not locally finite on the polynomial y, and no nonzero element of this cyclic span is a V-eigenfunction: (V-lambda)p(V)y=0 would contradict injectivity.

This is a consequence CONDITIONAL on a hypothetical terminal Keller pair, not a proof that such a pair exists. Proving local finiteness of this V from the full Keller frame would contradict the hypothetical state and close H9; no such producer is asserted here.

### 4.3 What the canonical polynomial correction actually does

Let y_0=y and E_N=(V+c)y_N. Given nonzero E_N of maximal radial degree r_N<-H, the literal polynomial update

    y_(N+1)=y_N-E_N/(c+r_N/D)                            (4.3)

cancels the highest radial row of E_N because V_chart=t/D*d_t+strictly-lowering terms. Thus the new residual's radial degree drops strictly. The scalar denominator is nonzero since r_N<-H=-cD.

However each update multiplies the polynomial in V defining y_N by a NONCONSTANT linear factor. Therefore

    deg_x y_N=N*d,

and E_N never becomes zero at a finite stage, by Corollary 4.2. So fixed-V correction simultaneously lowers the radial residual and INCREASES x degree. It cannot be justified as an x-degree-decreasing or finite cyclic-orbit algorithm.

This does not rule out a different legal source/target-state transformation, a non-cyclic construction, or a global theorem forcing nonexistence of the original state. It also does not infer nonpolynomiality of an arbitrary completed limit merely from growing approximant degrees. The explicit control in section 6 proves a genuine failure of polynomial descent without that fallacy.

## 5. Hamiltonian iterates attain the full linear total-degree upper bound

Theorem 5.1. Let P have unique highest total-degree monomial alpha*x^a*y^b, with b>a>0 and alpha!=0, and put delta=J(P,-)/kappa for any constant kappa!=0. Then for every N>=0 the highest homogeneous term of delta^N(y) is

    (alpha/kappa)^N product_(r=0)^(N-1)(a+r*(b-a))
       *x^(N*(a-1))*y^(1+N*(b-1)).                     (5.1)

In particular

    deg delta^N(y)=1+N*(deg P-2).                       (5.2)

Proof. For the highest Hamiltonian monomial, its action on x^p y^q multiplies by (alpha/kappa)(a*q-b*p) and shifts (p,q) by (a-1,b-1). Starting from (0,1), the Nth multiplier is (alpha/kappa)(a+N(b-a)), nonzero. Every term below the top of P gives a strictly smaller total degree, and a lower-degree term of the previous iterate cannot reach the displayed degree. Induction proves the formula. QED.

For the prepared source, a=mU,b=mV0 and the rectangle/top mark make that highest homogeneous monomial unique. Thus (5.2) is exact on a hypothetical prepared Keller pair. The proposed sublinear orbit-growth criterion from R10-05 cannot be supplied by estimating away these leading terms: they provably do not cancel. Any proof of sublinear growth from the complete source constraints would already have to contradict this prepared class, rather than improve a loose upper estimate on an existing class.

This is not a universal obstruction by itself. Its significance is that both fixed-Euler orbit termination and naive sublinear Hamiltonian growth face an exact, all-depth nonvanishing sequence, not a finite table or a failure to compute enough terms.

## 6. A polynomial Euler/key control whose correction is algebraic and not rational

Consider the explicit polynomial vector field

    V0=(6x+4x^2*y^7)*d_x-(y+x*y^8)*d_y,
    K0=x*y^8, c=1, m=2, n=3.

It has

    div V0=5=m+n,
    (V0+1)y=-K0,
    Phi=x*y+(1/2)*x^2*y^8,
    V0=5x*d_x+(Phi_y*d_x-Phi_x*d_y).

Use the exact polynomial-source Laurent chart x=z*t^6,y=t^(-1), with R=6,H=D=1. Direct chain rule gives

    V0_chart=(t+z)*d_t-2*z^2/t*d_z
             =t*d_t+strictly-lowering terms,
    K0(X,Y)=z*t^(-2), y=t^(-1).

Thus K0 is an ORIGINAL nonzero polynomial depending on x and lies strictly below y; the scalar/divergence/potential/triangular-filtration properties all hold.

Let Z=x*y^7 and b0=1+3Z. Then

    V0(Z)=-Z-3Z^2, V0(b0)=-3Z*b0.

The unique normalized formal correction with leading term y is explicitly

    yhat=y*(1+3x*y^7)^(-1/3)
         =t^(-1)*(1+3z/t)^(-1/3),
    V0(yhat)=-yhat.                                     (6.1)

Indeed V0(log y)=-1-Z and V0(log b0)=-3Z, proving the identity by the product rule in the algebraic extension. The binomial series has infinitely many nonzero rational coefficients.

It is NOT a rational function, hence not a polynomial. Cubing gives

    yhat^3=y^3/(1+3x*y^7).

The irreducible polynomial 1+3x*y^7 is coprime to y, so the right side has valuation -1 at its prime divisor, while a rational cube has valuation divisible by 3.

### 6.2 The control even has a rational Keller frame

Put

    P0=x*y^4, Q0=y^(-3)+3x*y^4, kappa0=-3.

Then direct differentiation gives

    J(P0,Q0)=-3,
    V0(P0)=2P0, V0(Q0)=3Q0,
    V0=2P0*partial_P0+3Q0*partial_Q0.

The key computed from the actual rational pair is exactly K0. The frame is

    partial_P0=(y^(-4)-4x*y^3)*d_x+y^4*d_y,
    partial_Q0=(4/3)*x*y^3*d_x-(1/3)*y^4*d_y.

The second derivation preserves C[x,y]; the first does not. Q0 is rational, NOT a plane polynomial. Hence this is NOT a Keller counterexample, and does not refute a theorem requiring a complete polynomial global frame. It proves that polynomiality of V, K and the potential, the exact Lie algebra over the function field, strict radial lowering and constant divergence are jointly insufficient for polynomial correction descent.

There is a direct Route-C calibration: on the generic P0=p fibre put u=1/y. Then

    q=Q0=3p+u^3,
    normalization N_K=K[u] over K[q], K=C(p),
    partial_Q0=(1/(3u^2))*d_u,
    Diff=Omega_(K[u]/K[q])=K[u]/(u^2)*du.

The finite place q=3p has different length 2. The integral basis (1,u,u^2) has connection diag(0,1/(3(q-3p)),2/(3(q-3p))), trace 1/(q-3p), and discriminant a nonzero scalar times (q-3p)^2. No finite full-rank delta-stable K[q]-lattice can exist, by the exact valuation argument of R10-05, reconstructible here directly from u^(1-3N).

Also yhat^3=1/Q0. Thus the algebraic Euler correction and a nonzero integral different occur in one explicit control, not in unrelated models. Their common cause is the missing polynomial-frame component. A valid universal theorem must use its actual polynomiality, which this control deliberately lacks.

## 7. Anchoring the Euler field identifies the global contradiction precisely

For an actual polynomial Keller pair choose any source point a and translate target coordinates to P'=P-P(a), Q'=Q-Q(a). The leading source data remain. The key changes by

    K'-K=(-mP(a)Q_x+nQ(a)P_x)/(c*kappa).

In the terminal chart Q_x=G_z/t^R has radial degree at most nD-R=-mD-H, and P_x at most -nD-H. Thus the new terms remain strictly below -H; the same terminal leading key and Euler filtration survive.

At a, P',Q' are formal coordinates since their Jacobian is invertible. The elementary degree-by-degree formal inverse construction identifies the completed local ring with C[[P',Q']]. The anchored lift V'=mP' partial_P+nQ' partial_Q acts diagonally there with nonnegative weights mi+nj. Consequently a polynomial f satisfying V'f=-c f for c>0 must vanish: every formal coefficient is multiplied by mi+nj+c!=0, and a polynomial with zero local formal expansion is zero.

Therefore a nonzero descended polynomial negative-weight correction WOULD be a contradiction after anchoring. The missing assertion is its descent, not the final eigenfunction contradiction. Section 6 proves that the scalar Euler/key structure alone cannot supply that assertion; the whole polynomial Keller frame must enter.

## 8. Predictions and exact-checker contract, BEFORE execution

No computation has run in this branch yet. A new independent checker will be committed before execution and will test:

1. Several independently built polynomial automorphisms, including nonunit constant kappa, against every frame, commutator, divergence, explicit K derivative and homological identity in section 1.
2. Repeated-root top-key polynomial coefficients against the recurrence (4.2), degrees and leading multipliers (4.1) for small N. The all-N proof is the induction above, not the finite samples.
3. Actual polynomials with unique unbalanced corner and lower terms against (5.1), including the precise leading coefficient and degree.
4. The full two-variable source of the 00e local place counterexample, its generic-fibre branch and the corrected signed index, with no omitted rows.
5. The section-6 vector field, chart, rational Keller frame, polynomial key, cubic formal correction, connection and different data using rational arithmetic.
6. Genuine automorphisms, the descended R9-02 non-Keller contact control, zero-source composition, repeated roots, and dual-number coefficient rings. Invalid controls must fail the appropriate polynomial/nonzero-source gate rather than be called counterexamples.
7. The orientation repairs in 00a--00c by directly differentiating the relevant forms and source pairs.

PASS supplies finite regression evidence only; FAIL triggers a persisted correction before consumption. No giant elimination, floating point, remote shell networking, source-row truncation as a proof, or all-strata inference from a finite table is authorized.

## 9. Executable pivot

Create and execute the small independent checker, persist its exact result, then attack Route B with exact primary literature on polynomial commuting frames and locally finite/complete derivations. Route C will seek a finite normalization lattice from BOTH polynomial frame components, testing every suggested extension theorem against section 6 and the R10-05 rational-mate controls. Fixed-V termination, an improved loose growth bound, and the bridge-only Euler residue argument are not repeated as if still untested.

Universal H9 positive-contact exclusion: OPEN.
Universal H10 complete all-strata source nonmembership: OPEN.
No stable full-rank lattice or vanishing theorem for Diff(P,Q) has yet been constructed here. This is a structural pivot with proved obstructions to specific shortcuts, not terminal mission success.
