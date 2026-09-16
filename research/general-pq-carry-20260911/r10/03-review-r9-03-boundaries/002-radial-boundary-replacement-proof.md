# R10-03: radial replacement of the H9 boundary theorem

2026-09-15. GPT-6 Astra Pro, independent R9-03 reviewer and repair worker.
Status: **AUTHOR PROOF (new repair), independent controller review pending**.
The source pin and previously committed interface gap are in `001-gap-and-frozen-theorem.md`.
Decision: **FOLLOW THROUGH**. This is a mathematical replacement, not an assertion that the two old adapter classes are equal.

## 1. Quantified theorem and exact scope

Let P,Q in C[x,y] carry an actual complete H6 marked source record and satisfy J(P,Q)=kappa!=0. All original support/rectangle, leading-face, normalization, zero-coefficient, inverse-polynomial, deck and U1 opposite-end equations are retained. The H6 front-end/coverage theorem itself is not reproved or enlarged here.

Start in x=c+u*t^rho, y=t^(-h), with rho>h>=1, gcd(rho,h)=1, c the recorded translation (0 or 1 in the two atlas conventions). Put p=rho-h-1>=0. Suppose the actual finite Laurent pullbacks have top rows

    F=lambda*M(u)^m*t^(mW)+lower_t,
    G=mu*M(u)^n*t^(nW)+lower_t,
    J_(u,t)(F,G)=C*t^p, C=-h*kappa!=0,

where W>=1, lambda*mu!=0, and 1<m<n are coprime integers. The actual H6 face is

    M=u^r0 product_i(u^h-lambda_i)^e_i,
    W=rho*r0-h*s0,
    0<=s0<r0, e_i>=1, lambda_i!=0,

with at least one nonzero factor. Coincident factors, if present in a redundant presentation, are combined with their full multiplicities. A translated chart has the same positive leading face, with its translated image marks retained.

Then, from ANY selected initial root, there exists a finite chain consisting of: at most one initial root switch; downward lower-vertex slides without changing the pair; and radial adapters

    u_old=alpha+v*tau^(-a),  t_old=tau^b,
    a,b>=1, gcd(a,b)=1,                              (R)

with selection of a coefficient root for the next step. The chain ends in complete actual radial source contact

    F_fin=h_*(v)*tau^(mD)+lower_tau,
    G_fin=k_*(v)*tau^(nD)+lower_tau,
    deg h_*=mE, deg k_*=nE,
    D>0, E>0,
    D(n*h_*'*k_*-m*h_*k_*')=C_fin!=0.                (TC)

The whole finite pair, not just these faces, is an exact pullback of the original P,Q. Its complete chart is

    x=A(tau)+v*tau^R, y=tau^(-H),
    A in C[tau], R>H>=1,
    R-H=(m+n)D,
    J(F_fin,G_fin)=-H*kappa*tau^((m+n)D-1).          (PC)

Every nonconstant exponent actually present in A is greater than R. All original marks are retained by the explicit inverse given below. Thus this is the radial polynomial-center interface of R9-02, not merely an unspecified contact in a completion.

After a possible root switch, every STRICT transition decreases the positive integer EW. This covers Z<=0, all positive-face slopes <=1 including equality, arbitrary zero rows and repeated/nonprimitive effective roots. No first-event existence, genericity, squarefreeness or primitive effective-root hypothesis is assumed.

The conclusion is a boundary-to-contact theorem. It does not exclude (TC), construct UniversalCollapse, or prove unrestricted JC2.

## 2. Independent complete-source extraction

We prove the needed input, including the polynomial angular-source case.
Let F=A(v)*tau^s+lower, A in C[v] nonconstant, s>0, and let the WHOLE G lie in C(v)((tau^-1)). Suppose its exact leading Jacobian row is nonzero polynomial C_0(v)*tau^(T-1), T>0. Overall signs below are absorbed into C_0.

Put g=gcd(s, all finite root multiplicities of A), choose B in C[v] with B^g=A, and take the complete binomial Laurent series U=F^(1/g), whose leading row is B*tau^(s/g). Every integer power of U commutes with F. If a remainder of G has leading phi(v)*tau^q above q*=T-s, its top bracket vanishes, so

    s*A*phi'-q*A'*phi=0.

A nonzero rational solution has phi=c*A^(q/s). Root orders give s|q*ord_beta(A) for every beta, hence (s/g)|q by Bezout. Subtract the COMPLETE commuting power c*U^(q/(s/g)), including every negative mode. Its upper integer degree drops. Finitely many such subtractions reach q*: falling below q* cannot supply the nonzero source. Thus a rational phi satisfies

    s*A*phi'-(T-s)*A'*phi=C_0.                     (S1)

At a pole of phi outside A=0 the derivative term has an uncancelled pole. At a root of A of order e, a pole of phi of order j>=e has nonzero leading multiplier s(e-j)-Te<0 and negative resulting order; it also cannot occur. Hence V=A*phi is polynomial and divisible by rad(A). Equation (S1) becomes

    s*V'-T*(A'/A)*V=C_0.                          (S2)

For A=lambda*h^m and s=mD, divide by m to obtain

    D*V'-T*(h'/h)*V=C_1(v), rad(h)|V.             (S3)

This proof needs only rational coefficients, finite upper integer degree and a polynomial source. It does not claim the subtracted G retains source-image marks. The marked pair is never replaced by this auxiliary remainder.

## 3. Initial positive-defect root exists, with no quotient

Apply (S3) to the original top M and constant source. With K=p+1>0 obtain

    W*V'-K*(M'/M)*V=C_0!=0, rad(M)|V.

Assume K*e_alpha<=W at every root. The genuine rational function Psi=V^W/M^K has no finite pole. Since M has at least two distinct roots, N=deg V>=2. The coefficient of degree N-1 forces W*N=K*deg M, so Psi has no pole at infinity either. Over C a rational function with no poles on P^1 is constant (write a reduced quotient: no finite pole makes its denominator constant, and no pole at infinity then makes its numerator constant). But

    Psi'/Psi=C_0/V!=0,

a contradiction. Therefore some root has Z=K*E-W>0.
At u=0, Z=h(s0-r0)<0. The chosen positive root is consequently nonzero. Its entire root orbit and multiplicity are retained; selecting a place is not averaging or quotienting. Replacing a selected bad root by this root changes neither F,G nor their source. All inverse marks and the opposite-end record still concern the same original pair.

## 4. Exact induction state; slides do not pretend to lower total support

A state consists of finite F,G in C[u][t,t^-1], exact J(F,G)=C*t^p with C!=0 and p>=0, a selected place alpha, delta=u-alpha, and an exposed common vertex

    (t exponent, delta exponent)=(mW,mE),(nW,nE),
    E,W>=1, Z=(p+1)E-W>0,
    B0=(m+n)W-p-1>0.

The vertex is uniquely exposed on a nonempty downward slope interval; every t exponent on the next downward face is at most mW (respectively nW). Original higher rows remain present after a slide, but cannot re-enter that downward interval. This is part of the state geometry, proved below, not a false global top-row assertion.

Initially these properties hold for all sufficiently large slopes. The actual top common-power bracket cancels, so its nonzero source has p<=(m+n)W-2 and B0>=1. A radial root successor again has genuine top spectral rows; the slide case will preserve an explicit exposing interval.

## 5. Contact slope, every sign, and first event

Write L=m+n and w_c=(L*E-1)/B0. Then, by expansion,

    W*w_c-E=Z/B0>0,
    (L*(bW-aE)-((p+1)b-a))/a=B0*(b/a-w_c).       (5.1)

Thus w_c>E/W>0. For ANY positive normal (-a,b) with D=bW-aE>0,

    b/a>E/W>1/(p+1),
    T=(p+1)b-a>0.                                (5.2)

This includes b<=a. For b=a=1, D=W-E>0 and Z>0 imply p>=1, so T=p>0. There is no division by b-a or Z.

All supports are finite because the replacement (R), unlike the angular continuation, sends a monomial u^i*t^j to (alpha+v*tau^-a)^i*tau^(bj), a finite Laurent polynomial with polynomial v-coefficients. Hence every relevant break slope is a ratio of integers in a finite set. Cancellations are performed FIRST: only actual nonzero terms determine the support, and zero strata are never inverted.

Decrease the slope from the current exposing interval towards w_c. After a slide, if a retained higher row (j,eta), j>W, was below/tied at the crossed slope w0, its gap from the NEW vertex is

    (eta-E)-(j-W)w,

which strictly increases when w decreases; it cannot re-enter. The two-component version uses mW,mE or nW,nE. Since the crossed strict gap also gives w0>w_c for the new state, the interval contains directions towards w_c. Finite support gives a nonempty interval immediately below the crossed slope.

There must be an attained first event w>=w_c. Otherwise at w_c both complete initial forms would be singleton proportional monomials with zero bracket. Every other bracket term would have weight strictly below L*D+a-b=p*b, whereas the exact source C*t^p has that weight and nonzero coefficient. This is impossible. A coefficient cancellation does not evade the argument: the faces use the actual polynomial, and lower-weight terms cannot supply the missing top source coefficient.

At w=w_c, retaining ALL tied terms gives exactly

    J_(delta,t)(H,K)=C*t^p, L*D=T, D,T>0.          (5.3)

At w>w_c, put Delta=L*D-T>0. The full initial bracket has weight above the source and vanishes.

## 6. Strict faces have one actual polynomial common root

The complete faces H,K are polynomials in delta,t: a positive-weight monomial with nonnegative delta exponent has strictly positive t exponent. They have weights mD,nD and contain the incoming endpoint as their maximum t exponent.

Contract dH wedge dK=0 with the weighted Euler field -a*delta*d_delta+b*t*d_t. It gives m*H*dK-n*K*dH=0, hence K^m/H^n is constant. UFD in C[delta,t] and gcd(m,n)=1 give

    H=lambda_1*Q^m, K=mu_1*Q^n

for an ACTUAL polynomial Q, weighted homogeneous of degree D. Its maximum endpoint is (W,E); a genuine break makes it nonmonomial. The primitive face lattice then gives

    Q=delta^k*t^l*psi(delta^b*t^a),
    psi(0)!=0, R0=deg psi>=1,
    W=l+aR0, E=k+bR0,
    k>=0, l>=1, D=bl-ak>0.                      (6.1)

This uses both faces and both coprime exponents. It does not extract a primitive root when Q=B^g and never alters the source by an effective-root quotient.

## 7. Independent all-normal next-choice proof

For this section ONLY use the auxiliary angular substitution delta=sigma^-a, t=sigma^b*v. The full pair remains in C(v)[sigma,sigma^-1], and its exact source is a nonzero constant times v^p*sigma^(T-1). The top common root is

    h(v)=v^l*psi(v^a), deg h=W.

By section 2 there is polynomial V divisible by rad(h) with

    D*V'-T*(h'/h)*V=C_1*v^p, C_1!=0.             (7.1)

Define Z0=(p+1)k-l. We prove that either Z0>0, or some nonzero root gamma of h, with its FULL multiplicity r, has Tr-D>0.

Assume neither. Psi=V^D/h^T is a rational function with integer exponents. At a nonzero r-fold root, let q=ord_gamma V>=1. If q>1, Dq-Tr>=D(q-1)>0 under Tr<=D, and the left side of (7.1) vanishes there, contradicting its nonzero right side. If q=1 and D-Tr=0, its constant term likewise vanishes. Therefore q=1 and D-Tr>0, so Psi has positive order there.

At zero, write q0=ord_0 V>=1. If q0<=p the lower-order term must cancel, giving D*q0=T*l and ord_0 Psi=0. If q0=p+1, its order is

    D(p+1)-Tl=-a*Z0>=0.

If q0>p+1 no term can produce the source of order p. These exhaust the possibilities, including all resonances and Z0=0.

At other roots of V there is no denominator zero, so no pole. If N=deg V, polynomiality of the left side gives N>=p+1. For N=p+1,

    ord_infinity Psi=T*W-D(p+1)=a*Z>0.

For N>p+1, cancellation of the coefficient of degree N-1 gives DN=TW and order zero at infinity. Hence Psi has no poles anywhere and is constant. But (7.1) gives Psi'/Psi=C_1*v^p/V!=0, a contradiction. This proves the next-choice assertion for every a,b, including all repeated factors.

## 8. Repair: realize every root choice in the RADIAL chart

The angular chart in section 7 is AUXILIARY only. The actual continuing chart is (R): delta=v*tau^-a, t=tau^b. It sends Q to

    tau^D*q(v), q(v)=v^k*psi(v^b), deg q=E.       (8.1)

If section 7 supplied gamma!=0 with psi(gamma^a)=0 of multiplicity r, choose any beta with beta^b=gamma^a. Over C such a nonzero beta exists. The maps v->v^a at gamma and v->v^b at beta have nonzero derivatives, so BOTH preserve the exact repeated multiplicity of that root of psi. Thus beta is an r-fold root of q. This is a correspondence through a root of psi, NOT an identification of the two covering maps.

The radial determinant in coordinate order (v,tau) is

    det D(u_old,t_old)/D(v,tau)=b*tau^(b-a-1).

Consequently the complete source is EXACTLY b*C*tau^(T-1), with constant coefficient; there is no angular unit and no lower source remainder. Select beta as the next coefficient place without prematurely absorbing its translation into the chart map. The next state is

    (W',E',p',C')=(D,r,T-1,b*C).

It has Z'=Tr-D>0 and B0'=L*D-T=Delta>0. Since r<=R0<=E/b and D=bW-aE<bW,

    E'W'=rD <= (E/b)D < EW.                       (8.2)

Repeated roots obey r<=R0 because they are repeated roots of the SAME degree-R0 psi, not r distinct roots. Equality r=R0 is allowed and the final inequality is still strict. No assumption on a/b or on primitive content was used.

If Z0>0 instead, keep the coordinates and slide to the lower vertex (l,k). Then k>=1 (k=0 would give Z0=-l<0), l>=1, k<E and l<W. Thus kl<EW. Also

    Delta=b*(Ll-p-1)-a*(Lk-1)>0

with Lk-1>0 implies B0_new=Ll-p-1>0 and w0>w_c_new. Section 5 proves its next exposing interval. Source and every row remain unchanged. A case l=0 is impossible already from D>0 and k>=0; R0=1 still yields strict decrease of both endpoint coordinates.

## 9. Termination and the precise radial contact

Choose the lower slide whenever Z0>0; otherwise choose a nonzero radial root furnished by sections 7--8. At every strict event all state hypotheses persist and the positive integer EW drops. There are at most EW_initial-1 strict transitions after the one-time root switch. Section 5 supplies an event at every nonterminal state, so the process must reach (5.3).

Apply the final radial adapter (R) to that contact. Its faces are tau^(mD)h_*(v), tau^(nD)k_*(v), with degrees mE,nE because the incoming endpoint is their maximum t exponent and hence their maximum delta exponent. The radial Jacobian identity reads

    D(n*h_*'*k_*-m*h_*k_*')=b*C=C_fin!=0.

This is (TC), with no missing factor a/b or sign reversal. The polynomials h_*,k_* are squarefree and coprime: a common root or a repeated root of either annihilates the displayed constant at that root.

## 10. Complete polynomial-center map, inverse image and deck ledger

Index only the actual radial adapters (slides change no coordinates). Initialize A_0=c, R_0=rho, H_0=h. For an adapter with selected coefficient center alpha_i and positive a_i,b_i set

    A_i(t)=A_(i-1)(t^b_i)+alpha_i*t^(b_i*R_(i-1)),
    R_i=b_i*R_(i-1)-a_i, H_i=b_i*H_(i-1).

Induction by direct substitution gives x=A_i(t)+v*t^R_i, y=t^-H_i. Its source parameter is R_i-H_i=T_i>0, hence R_i>H_i>0. Each old nonconstant exponent j>R_(i-1) becomes b_i*j>R_i, and the new center exponent b_i*R_(i-1)>R_i. At the initial stage A_0 is constant. Zero centers and cancellations merely delete terms; no center is divided by. Root selection is stored as a place until the NEXT adapter, so this strict exponent assertion is not spoiled by absorbing a last center prematurely.

The exact full determinant is -H_i*t^(R_i-H_i-1), yielding (PC) at contact. All current polynomials equal the original P,Q evaluated in this explicit map, not faces of unrelated formal germs.

For an original finite support S, the coefficient matrix is, directly from the binomial theorem,

    [v^a t^k] Phi(sum c_ij x^i y^j)
      =sum c_ij binom(i,a)[t^(k-Ra+Hj)] A(t)^(i-a).

Every column is finite. The exact inverse on the image is v=(x-A(t))*t^-R. Membership in C[x,y] is equivalent to obtaining only powers t^-Hj, j>=0, with polynomial x-coefficients; the recovered coefficients must satisfy EVERY original support/face/zero/normalization equation. This proves more than deck invariance and preserves every original U1 endpoint equation without guessing a new endpoint type. In particular source and chart all-row Jacobian ideals agree: the chart residual is -H*t^(R-H-1) times the source residual after Phi, and the explicit inverse recovers every source coefficient. No row or generic rank stratum is removed.

The composite field degree is H: C(v,t)=C(x,t) and t^(-H)=y. The polynomial s^H-y is Eisenstein over C(x)[y], so the degree is exactly H even when H is nonprimitive. The full deck action for zeta^H=1 is

    t -> zeta*t,
    v -> zeta^-R*v + zeta^-R*t^-R*(A(t)-A(zeta*t)).

It fixes x,y exactly. Multiplicities and all conjugate places are retained. There is no averaging, character projection or quotient. The source monomial and coordinate determinant transform compatibly and cannot be annihilated.

Actual endpoint inversion t=s^-1 gives J_(u,s)=-C*s^(-p-2), not a positive source exponent or reciprocal positive slope. It is not used anywhere in the proof.

## 11. Line-by-line R9-02 contact datum

The exact complete output matches `r9/02-h9-contact/002-adapter-transport.md` at pinned head 90b413c3fbcad576d95563d969e427add228a574:

- Its section 2 adapters, polynomial-center formula, degree H and source recurrence are proved in sections 8--10 here.
- Its section 3 complete finite image and inverse-polynomial/zero marks are proved in section 10 here, over all centers without generic localization.
- Its section 4 uses MAXIMUM radial degree; (TC) has exactly that convention, with incoming angular degrees mE,nE and R-H=(m+n)D.
- Its section 5 requires the WHOLE source identity and all-row coefficient constraints; these persist by the exact inverse in section 10, not by support feasibility alone.

For completeness, set Lambda=lc(k_*)^m/lc(h_*)^n and B=k_*^m-Lambda*h_*^n. The same scalar ratio is carried from the initial top scalars through every strict common face, slide and selected-root leading coefficient. No new assertion that an unprovided chain connects H6 to the original upper source vertex is made; any such original chain is retained as an original mark/input.

The contact equation gives, by the product rule,

    n*h_*'*B-h_*B'=(C_fin/D)*k_*^(m-1).

B is nonzero (otherwise the source bracket vanishes). Its leading top degree mnE cancels by Lambda, so comparing degrees gives

    deg B=(mn-m-n)E+1,
    lc(B)=C_fin*lc(k_*)^(m-1)/
          (D*lc(h_*)*((m+n)E-1)).

Every term of the COMPLETE G_fin^m-Lambda*F_fin^n containing a lower radial row has degree below mnD. Thus this full defect has radial degree mnD and precisely B as its leading coefficient. This is the actual selected contact datum used in R9-02, not a factorization of the whole pair or a claim that B is outside the global marked image.

## 12. Review boundary and next checks

FIRST GAP for the ORIGINAL proof's claimed R9-02 radial interface was recorded before repair in 001. The replacement removes it by changing the actual continuation, not by declaring angular and radial maps equivalent.

FIRST GAP in the WRITTEN replacement proof: none identified after the present derivation; independent review of this new repair remains pending. Its only imported scope is the supplied actual H6 marked-pair input. Source extraction and all transition/transport statements used here were rederived above.

Predictions for independent exact regressions are frozen here before computation: (i) the displayed determinant and contact-slope identities; (ii) strict EW decrease with all equalities retained; (iii) radial/angle repeated-root correspondence; (iv) source-soluble strict face h=v^g(v^a-1)^g, W=(a+1)g,E=g,p=a+1,D=g,T=2 with V=v^(a+2)(v^a-1) has source -a*g*v^(a+1); (v) the slide-required ODE h=v^5(v-1), D=3,T=2,p=2,V=v^3(v-1) has source v^2, lower defect 1 and nonzero-root defect -1; (vi) actual local contacts F=delta^2*t^(2a+2)+t^2, G=delta^3*t^(3a+3)+(3/2)delta*t^(a+3) have J=-3*t^(a+4), including slope 1 and 1/a; they must be routed, NOT excluded; (vii) full coefficient inverse and Jacobian transport survive zero centers; (viii) a lower negative-row perturbation can preserve contact faces but must fail the complete source identity; (ix) the Abhyankar control fails the constant angular source hypothesis. Finite tests do not prove universality.
