# R7 bridge: a constant polar endpoint without a corner-only assumption

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; not independently reviewed.**
Base reviewed main: `fffe81c42990494ba9bfc780da13f3b6f2531c8b`.

## Frozen scope

**TERMINAL CLAIM:** repair the universal opposite-endpoint interface by an explicit polynomial source translation, retaining the original marks as exact inverse-image equations. This is not a claim that the translated pair has the unmodified H5 polygon.

**HYPOTHESES:** a polynomial pair P,Q over C with the H6 source rectangles, pure highest-y rows, and a common-power leading face of primitive normal (rho,-h), rho>h>=1. The source Jacobian is the constant kappa; kappa is required nonzero for a Keller application. The statement about support and endpoints also holds when kappa=0. Integers 1<m<n are coprime in the application, but the endpoint lemma itself needs no gcd(m,n) assumption.

**ESTABLISHED INPUT:** H6 sections 1--3 at their reviewed scope. In particular, its strict upper successor makes the highest-y row a single monomial. U1 sections 2--5 give the exact high/low projection and moment identities; their effective indices are not identified with the torus-cover degree.

**FIRST GAP AFTER THIS LEMMA:** prove the complete two-projection and simultaneous-mark equivalence for this translated interface, then audit the exact H9/H10 consumer boundary. Universal emptiness and adapted collapse are not conclusions of this lemma.

**FALSIFIER:** a translation changing the starting face, a nonconstant lowest t coefficient, loss of an original support/face equation, or an incorrect chain-rule multiplier.

## 1. Constant-polar-endpoint theorem

Write P_m=P and P_n=Q. Suppose for r=m,n that

    supp(P_r) subset [0,rU] x [0,rV],   U,V>0,
    [y^(rV)] P_r = tau_r x^(rU),      tau_r != 0,
    in_(rho,-h)(P_r) = a_r R(x,y)^r, a_r != 0,
    R=x^r0 y^s0 product_i(x^h y^rho-lambda_i)^e_i,
    W=rho*r0-h*s0>0.

The lambda_i are distinct and nonzero; e_i>0. Put

    M(u)=u^r0 product_i(u^h-lambda_i)^e_i,
    F_r(u,t)=P_r(1+u*t^rho,t^(-h)).                       (1)

Then the following assertions hold simultaneously, for the same global pair F_m,F_n:

    deg_t F_r=rW,
    [t^(rW)] F_r=a_r M(u)^r,
    ord_t F_r=-h*rV,
    [t^(-h*rV)] F_r=tau_r,                              (2)
    J_(u,t)(F_m,F_n)=-h*kappa*t^(rho-h-1).               (3)

There is no generic-translation condition: the one fixed translation x -> x+1 works for every pair under these hypotheses.

**Proof.** Set Ptilde_r(x,y)=P_r(x+1,y). Every source monomial x^i y^j expands as sum_{k=0}^i binom(i,k)x^k y^j. Its k=i term is unchanged; every k<i term has strictly smaller (rho,-h) weight, because rho>0. Thus the entire prescribed leading face, including internal zero coefficients, is unchanged by the translation. Substitution x=u t^rho,y=t^-h sends its weight to t degree and sends R to M(u)t^W. This proves the first two assertions in (2).

The translated support still lies in the same rectangle. For a monomial u^k t^ell obtained from x^k y^j,

    ell=rho*k-h*j >= -h*rV.

Equality requires k=0 and j=rV. The coefficient there is P_r's highest-y coefficient evaluated at x=1, namely tau_r, which is nonzero. This proves the last two assertions in (2). In particular BOTH actual Laurent polynomials have a negative endpoint, fixed by the source rectangle, with nonzero constant angular coefficient.

The Jacobian of (x,y)=(1+u t^rho,t^-h) is -h t^(rho-h-1). Source translation has determinant one, so the chain rule gives (3). No division by a possibly zero face coefficient other than the stated nonzero normalizations occurs. QED.

## 2. Every original mark survives as an explicit equation

The translation does NOT preserve the original strict diagonal strip as a literal support inequality. Treating it as preserved would invalidate the argument. Instead retain its full inverse image, as follows.

For r=m,n let

    b_(k,ell)=[u^k t^ell] F_r.

The unshifted rectangle for Ptilde_r is exactly

    0<=k<=rU,
    rho*k-h*rV <= ell <= rho*k,
    ell congruent rho*k modulo h.                       (4)

It reconstructs a unique polynomial Ptilde_r through j=(rho*k-ell)/h. The original source coefficient is then exactly

    c_(i,j)=[x^i y^j] P_r
      =sum_{k=i}^{rU} (-1)^(k-i) binom(k,i)
          b_(k,rho*k-h*j).                              (5)

This follows by P_r(x,y)=Ptilde_r(x-1,y). Thus every original zero coefficient, every strict-strip exclusion, every specified face coefficient, and every additional finite coefficient relation is an explicit equation in the SAME b's. The inverse binomial transform is triangular with diagonal one. It loses no parameter or zero stratum, and imposes no new hypothesis. The source inequalities are not dropped: they are the zero equations (5) outside the original allowed support.

Conversely, a finite Laurent pair satisfying (4), (5) for all prescribed original marks, and (3) reconstructs uniquely to polynomials P,Q satisfying those marks and J(P,Q)=kappa. Indeed, (4) reconstructs Ptilde,Qtilde, inverse translation reconstructs P,Q, and the injective substitution and nonzero monomial multiplier give the original constant Jacobian.

The full highest-y face is also prescribed after translation, not merely its bottom coefficient:

    [y^(rV)] Ptilde_r=tau_r (x+1)^(rU),
    b_(k,rho*k-h*rV)=tau_r binom(rU,k), 0<=k<=rU.        (6)

The starting face and (6) are equations on one global polynomial. Their intersection, when nonempty, is not assigned independently.

## 3. Why the hypotheses come from the reviewed standard-pair preparation

H6 section 1 records a rectangle [0,rU]x[0,rV], a nonzero top vertex coefficient, and the strict successor inequality with normal (-s,1), s>1:

    j-s*i <= r(V-sU).

At j=rV, this implies i>=rU; the rectangle implies i<=rU. Hence the entire highest-y row is tau_r x^(rU). This proves the exact additional premise of Theorem 1 from the existing reviewed marks, without using any classification of the opposite endpoint.

The source translation is performed AFTER the standard corner has been frozen. It leaves that positive-rho starting face unchanged, but the output is not called a standard pair in the old coordinates. Equations (5), rather than an untracked re-standardization, carry the old marks. Nonautomorphy is preserved by this explicit polynomial automorphism and by nonzero target scalings.

## 4. Effective indices already determined by the lemma

With S=mW and A_+=a_m M^m, define

    gamma=gcd(W,r0,e_1,...,e_l), D_+=m*gamma,
    v_+=W/gamma, a=h*mV, b=h*nV.

The divisor definition of the high root index gives D_+: nonzero roots of u^h-lambda_i are simple and distinct, and the orders of A_+ are m*r0 and m*e_i, with the infinity order their negative sum. The constant a_m contributes no divisor order. Thus D_+ is not the cover degree h.

At the translated opposite endpoint A_-=tau_m is constant. The divisor-based index is therefore

    D_-=gcd(a, all ord_xi(tau_m))=a, v_-=a/D_-=1.        (7)

A choice of the a-th root of tau_m fixes the local branch at t=0. Its branch is not identified with the independent root branch at t=infinity. Their nonzero scalar leading constants will be fixed separately in the endpoint projection coefficients.

## 5. Initial exact check and scope boundary

Prediction before the initial check: the auxiliary equation for the d=4 corner vanishes for p(X)=(X-1)^3 and f(X)=(-4X^2+9X-5)/5; translating each of K1=x(xy^4-1)^3+y^4 and K2=x(xy^4-1)^3+xy^8 by x -> x+1 gives, for F=K_i^2, top coefficient [u(u-1)^3]^2 at t^8 and bottom coefficient 1 at t^-24.

Exact SymPy expansion confirmed these predictions. The all-integer theorem above is proved by the exponent inequalities and invertible binomial transform, not by extrapolating these two examples. A standalone checker will record broader definition-based oracles in the next checkpoint.

This lemma repairs the missing opposite-endpoint specification by changing the marked interface explicitly. It does not prove that the original unshifted pair has a constant bottom, nor that any corner has the fixed H5 polygon or H5's second face K_c. Applying an H5-specific bound after this translation without transporting its marks is forbidden.
