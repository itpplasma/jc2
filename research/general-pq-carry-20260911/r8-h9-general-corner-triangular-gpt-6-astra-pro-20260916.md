# R8-5: rational-triangular completion exclusion at EVERY positive normal

**Hypotheses and status.** Characteristic zero over an algebraically closed field k. Let H(delta,T),K(delta,T) be polynomial source-contact faces with positive weights mD,nD for wt(delta,T)=(-a,b), a,b positive coprime, D=bW-aE>0, highest monomials nonzero multiples of delta^(mE)T^(mW), delta^(nE)T^(nW), E,W positive integers, 1<m<n coprime, and J(H,K)=C*T^p, C!=0, p>=0 integral. Thus (m+n)D=(p+1)b-a. NO assumption a<b or b>=2 is made. All new results are **AUTHOR PROOF, unreviewed**. The theorem excludes a specified class of whole completions, not every actual marked completion. The target in docs/target.md is unchanged.

Companions: r8-h9-general-corner-gpt-6-astra-pro-20260916.md (exact descent and windows); r8-h9-general-corner-contact-cut-gpt-6-astra-pro-20260916.md (separated case). Base main 5d318ba7f4a2e9122596464bc1573449ae78a9a3. The additional input is the ALL-NORMAL Theorem 1 in r7-h9-contact-index-gpt-6-astra-pro-20260915.md, at its AUTHOR PROOF scope; the plural contact-indices note alone does not cover the unit normal.

## 1. Stronger all-normal inequality

R7's contact-index theorem gives b|m or b|n, D>=1, and

    b*((p+1)E-W)=D*((m+n)E-1).

**Lemma 8 (AUTHOR PROOF).** At every positive normal,

    Z=(p+1)E-W > E.                                      (1)

Indeed b<=n, so Z>=((m+n)E-1)/n>E because mE>1. This is the inequality needed for a pole of a rational angular coordinate. It is NOT the assertion Z>W: that assertion in the previous note assumed a<b and need not hold here.

## 2. A contact cannot become regular at infinity on both components

**Lemma 9 (AUTHOR PROOF).** For every B(T) in T^(-1)k[T^(-1)], including B=0, at least one of H(B(T),T),K(B(T),T) has a nonzero POSITIVE T power.

Proof. Write H=delta^r*T^i*f(X), K=delta^s*T^j*g(X), X=delta^b*T^a, f(0)g(0)!=0. Positive contact weights give i,j>=1. The nonzero angular-constant source forces r+s<=1: otherwise the whole bracket is divisible by delta. For B=0 at least one component therefore has a nonzero positive monomial.

For B!=0 let B(T)=beta*T^(-q)+lower at T=infinity, beta!=0, q>=1, and put lambda=a-bq.
If lambda>0, highest delta terms dominate: their T degrees are m(W-qE),n(W-qE), both positive since b(W-qE)=D+lambda*E>0.
If lambda<0, X tends to zero. A component with angular order zero has leading term f(0)T^i or g(0)T^j, hence positive degree.
If lambda=0, primitivity forces b=1,a=q. Write X=delta*T^a and H=T^(mD)*f0(X), K=T^(nD)*g0(X). The complete contact equation, differentiated directly, says

    nD*f0'*g0-mD*f0*g0'=C.                               (2)

Thus f0,g0 have no common root. Since X tends to beta, at least one component has nonzero leading coefficient and positive degree mD or nD. This also retains the stratum where the other component is identically zero on the curve. QED.

## 3. The rational-triangular completion theorem

**Theorem 10 (AUTHOR PROOF).** Let V(u)!=0 and L(u,v) be rational functions, and define the SAME two whole functions

    Fbar=H(L(u,v),V(u)*v), Gbar=K(L(u,v),V(u)*v).          (3)

Assume Fbar,Gbar are finite Laurent polynomials in v with polynomial u-coefficients, have top v degrees mW,nW, and satisfy

    J_uv(Fbar,Gbar)=Cbar*v^p, Cbar!=0.                    (4)

Then they cannot both descend through x=u*v^rho,y=v^(-h), for any positive coprime rho>h. In an H6 application the SAME source order is p=rho-h-1. Every zero coefficient, both orientations, b=1, and every finite negative angular shear is retained.

Proof, step 1: exact normal form forced by the source. Put T=V(u)v and write Ltilde(u,T)=L(u,T/V(u)). The chain rule gives

    dLtilde/du = (Cbar/C)*V(u)^(-p-1).                    (5)

A rational function with this derivative has the form U(u)+B(T): evaluate at one admissible constant T to obtain U in k(u), and use that the kernel of d/du in k(u,T) is k(T). The top-degree assumption forces deg_v L=0. If that degree is positive, the unique highest delta term of H has degree mW+mE*deg_v L>mW; if negative, every term has degree <mW. Consequently B has a finite limit at infinity. Absorb that limit into U, so B(infinity)=0, and

    L=U(u)+B(V(u)v), U' V^(p+1)=Cbar/C.                  (6)

If B had a pole at any nonzero finite T, the unique highest delta coefficient of H, a nonzero constant times T^(mW), would make H(U+B(T),T) have a pole there. This contradicts whole Laurent polynomiality. Thus B belongs to T^(-1)k[T^(-1)]. This proves rather than assumes that all such negative shears are retained.

Step 2: V has no finite pole. At a pole of V, (6) forces U' to vanish, so U is regular there. The top coefficient of Fbar is a nonzero constant times U^(mE)*V^(mW); its regularity forces U to vanish at that point. By Lemma 9 choose a positive j and a component, say H, with [T^j]H(B(T),T)!=0. The corresponding row of Fbar is

    V(u)^j*A_j(U(u)), A_j(U)=[T^j]H(U+B(T),T) in k[U],
    A_j(0)!=0.                                           (7)

It therefore has a pole at the chosen point, contradiction. The same argument uses K if that is the component supplied by Lemma 9. Hence V is polynomial.

Step 3: U has no finite pole. If U has a pole of order k>=1, (6) forces V to have a zero of order ell>=1 with (p+1)ell=k+1. Regularity of the top row requires

    ell*W-k*E=E-ell*((p+1)E-W)=E-ell*Z>=0,

contrary to (1). Thus U is polynomial. Identity (6) now forces V constant and U affine with nonzero derivative.

Step 4: contradiction at the ORIGINAL toric origin. Since mW>0, descent of the top row requires U(0)=0. At u=0, Lemma 9 and (6) then give a positive v power in at least one whole component. But for a descended polynomial P,

    P(u*v^rho,v^(-h))|_(u=0)=P(0,v^(-h))

has only nonpositive v powers. This contradiction proves the theorem. It does not impose toric divisibility after merely recentering an unrelated local root. QED.

No polynomial automorphism of the target pair repairs this failure: its polynomial inverse operates inside the descent subalgebra. Constant polar endpoint data may be retained as additional hypotheses, but are not needed for this restricted-class exclusion.

## 4. Calibrations, falsification and remaining producer

The d=4 chart rho=4,h=1,p=2 is a literal instance whenever (3)-(4) hold; the control (m,n,E,W)=(3,10,2,1) in the companion note is covered. This is not another proof of all d=4 collapse. The H5 chart's source-window thresholds are recovered exactly by the first companion note. Transporting an H5 contact to this theorem additionally requires transporting its source and descent coordinates; a constant polar coefficient is NOT assumed invariant under a chart change.

The unit-normal R7 control H=T^2*(Z0^2+1), K=T^3*(Z0^3+3Z0/2), Z0=delta*T^a+1, has (m,n,D,E,W,p)=(2,3,1,1,a+1,a+4) and source -3*T^(a+4). At a=10, Z=4<W=11, while Z>E=1, showing why the repaired inequality is necessary. Along B=-T^(-a), K vanishes identically but H=T^2; along B=(-1+i)T^(-a), H vanishes but K=(i/2)T^3. The resonance proof keeps both zero strata.

FIRST GAP: R7 contact termination does not provide the global identity (3), with L rational and the radial coordinate EXACTLY V(u)v, for every actual marked pair. A pair may have genuinely new lower rows, algebraic rather than rational conjugacy, mixed radial corrections, or a transported nonconstant angular source. Nothing here converts those into (3). A constant E_- or the endpoint-window theorem alone does not supply that producer. Thus universal adapted collapse and the full R8-5 terminal exclusion remain OPEN.

Checker: check_r8_h9_general_corner_triangular_gpt_6_astra_pro.py. The independent source differentiations, rational-pole tests and unit-normal zero strata are regressions for the written all-parameter proofs, not a finite extrapolation. The complete three-checker chain passed 1393 exact audits in 5.047 seconds. It also replays the completion, finite-row, (32,48), and extreme-row controls from the defining inputs in check_r3_h9_gpt_6_astra_pro.py; automorphism, composition and Abhyankar controls are in the first checker. Integration gate and independent referee PASS remain pending.
