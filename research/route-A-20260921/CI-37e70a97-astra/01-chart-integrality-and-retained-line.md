# Chart integrality from the full Jacobian, and retained-line exclusion

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; fresh independent review required.
Initial dossier: jc2@37e70a97c72720780363a3719c66e5f0ed0cac3f.
This is an all-degree theorem on an explicitly restricted chart class. It is NOT a proof of unrestricted JC2, not an exclusion of all one-prime charts, and not a claim of worldwide novelty.

## 0. Source, delta, and notation

The current A problem is to use BOTH original whole-plane polynomiality and the pointwise Keller equation, rather than their already-falsified weakenings. W16 supplies the literal Laurent substitution

    theta(c,u) = (x,y) = (u^(-q), u^n(c-beta(u^(-1)))),
    q>=1, n>=1, beta in C[w].

For P,Q in the ORIGINAL B0=C[x,y], set A=P o theta, B=Q o theta. When A,B are polynomial in c,u, the chain rule is

    J_(c,u)(A,B)=q u^(n-q-1) (J_(x,y)(P,Q) o theta).       (0.1)

The substitution is Laurent/rational, NOT a polynomial map of two whole planes. No etaleness of a cyclic cover is assumed. The retained-line theorem below consumes only this explicit injective substitution and original polynomiality; it does not consume W16's unreviewed geometric chart-production implications.

The positive result concerns charts with no genuine affine deformation in their c-polynomial. It derives u INTEGRAL over C[A,B]. Since u^q=1/x, this is incompatible with both chart functions coming from the whole polynomial source. It is not another conditional trace test.

Revision note: the first version misstated beta_1 for the displayed sufficient form (SEP) as (f'-alpha*f)/h. The correct coefficient is f'/h, as direct differentiation shows. The main proof starts from (AD) and does not use that erroneous sufficient-form coefficient. It is corrected here before independent review; the checker explicitly separates the two formulas.

## 1. An exact, checkable restricted hypothesis

Let A,B in C[c,u] satisfy

    J_(c,u)(A,B)=rho(u),   0!=rho in C[u].                 (1.1)

For d=deg_c A>=2, impose

    A_u = (alpha(u)c+beta_1(u)) A_c + gamma(u),
    alpha,beta_1,gamma in C(u).                           (AD)

This is an EXACT polynomial identity, not a finite jet, leading-form condition, or approximate root. It can be tested by coefficient comparison in c. An explicit sufficient form is

    A=F(h(u)c+f(u))+g(u),
    F in C[T], deg F>=2, h,f,g in C(u), h!=0.             (SEP)

Direct differentiation gives alpha=h'/h, beta_1=f'/h, gamma=g'. Conversely, (AD) initially gives such a form over a finite algebraic extension of C(u); the mate B and equation (1.1) will force the needed descent.

All c-degrees 0,1,2 are covered below. Nothing here says that an arbitrary candidate of c-degree at least 3 satisfies (AD).

## 2. The chart-integrality theorem

**Theorem CI.** Under (1.1), if either deg_c A<=1 or A satisfies (AD), then u is integral over C[A,B]. For d>=2 there exist h,f,g in C[u], h!=0, g nonconstant, and F,L,H in C[T], deg F=d, L!=0, such that

    Z=h(u)c+f(u),
    A=F(Z)+g(u),
    B=H(A)+Phi(A,Z),
    Phi(T,Z)=integral_0^Z L(T-F(s)) ds,
    -h(u) g'(u) L(g(u))=rho(u).                          (2.1)

The integral denotes the coefficientwise POLYNOMIAL antiderivative with value zero at Z=0. Moreover Z is integral over C[A,B], and C[u,Z] is finite over C[A,B]. No claim that c is integral is made when h is nonconstant.

### Step 1: differential constants and the affine frame

Write A=sum_(j=0)^d a_j(u)c^j, a_d!=0, and set

    b=-a_(d-1)/(d a_d),       g=A(b,u).

The top two coefficient equations in (AD) give

    a_d'=d alpha a_d,         b'=-alpha b-beta_1.

Adjoin h with h^d=a_d, in the finite extension E=C(u)(h), and extend d/du uniquely. Then h'/h=alpha. For Z=h(c-b), differentiation at fixed c gives Z_u=h(alpha c+beta_1). Thus

    (partial_u A)|_Z=gamma,        g'=gamma.

Every coefficient of A-g in the variable Z is a differential constant of E. Those constants are exactly C: a nonconstant constant z would make E finite separable over C(z), so the zero derivation on C(z) would extend only as zero, contradicting (d/du)(u)=1. Elements algebraic over the algebraically closed field C already lie in C.

Consequently A=F(Z)+g with F in C[Z], monic of degree d, centered, and F(0)=0. This is a temporary algebraic frame, not a claimed polynomial source automorphism.

### Step 2: use the COMPLETE Jacobian equation

Express B=sum_(j=0)^N q_j(u)Z^j over E. Since J_(c,u)(Z,u)=h, equation (1.1) becomes

    F'(Z) B_u - g'(u) B_Z = rho(u)/h(u).                 (2.2)

If g'=0, the left side is divisible by nonconstant F', whereas the right side is nonzero and independent of Z. Hence g is nonconstant.

Write F'=sum_(k=0)^(d-1) f_k Z^k. Descending from j=N to 0, the coefficient of Z^(j+d-1), which is positive because d>=2, gives

    f_(d-1) q_j'
      +sum_(k=0)^(d-2) f_k q_(j+d-1-k)'
      -(j+d) g' q_(j+d)=0.                             (2.3)

Coefficients above N are zero; all indices other than j exceed j. Starting with q_N'=0, induction proves q_j in C[g] for every j: its derivative is g' times a polynomial in g, whose polynomial antiderivative differs from q_j by a constant in C.

The constant coefficient of (2.2) now implies rho/(h g') in C[g]. Define the nonzero polynomial L by

    -g' L(g)=rho/h.                                    (2.4)

Since rho, g and g' belong to C(u), this ALSO proves h in C(u). It is the required descent of the algebraic root. Thus Z=h(c-b) lies in C(c,u).

### Step 3: derive a LEGAL polynomial target subtraction

Write B=Qhat(g,Z), Qhat in C[v,Z]. The substitution v=g(u) is injective because g is nonconstant. Equation (2.2), divided by g', gives

    F'(Z) Qhat_v-Qhat_Z=-L(v).

The polynomial change T=F(Z)+v turns this into

    partial_Z Qhat(T-F(Z),Z)=L(T-F(Z)).

Polynomial integration yields Qhat(T-F(Z),Z)=H(T)+Phi(T,Z) for H in C[T]. This proves (2.1). The subtraction B->B-H(A) is therefore a POLYNOMIAL TARGET SHEAR, with explicit polynomial inverse. It is not a subtraction by a rational u-function or an approximate root whose target membership is unknown.

### Step 4: derive monic equations

Let k=deg L, with leading coefficient ell_k, and let f_d be the leading coefficient of F. As a polynomial in Z over C[T], Phi has degree dk+1 and leading coefficient

    ell_k (-f_d)^k/(dk+1) in C*.                        (2.5)

The relation Phi(A,Z)-(B-H(A))=0 is therefore monic after a nonzero constant scaling. Hence Z is integral over C[A,B]. It is rational in c,u and integral over a subring of the normal ring C[c,u], so Z belongs to C[c,u]. Its c-linear coefficients h,f are consequently polynomials in u. Then g=A-F(Z) is in C[c,u] intersect C(u)=C[u].

The nonconstant polynomial equation g(u)=A-F(Z) becomes monic in u after constant scaling. Transitivity of integrality gives u integral over C[A,B]; the two monic equations also show C[u,Z] finite over C[A,B].

### Step 5: low-degree boundaries

For deg_c A=0, A=A(u) is nonconstant by (1.1), and its polynomial equation directly proves u integral.

For deg_c A=1, write A=a(u)c+b(u). Express B as a polynomial in A over C(u). The equation is a(u)(partial_u B)|_A=rho(u). Every positive-power coefficient of A is constant, so B=H(A)+g(u), H in C[T]. Polynomiality makes g a polynomial in u, and rho!=0 makes it nonconstant. This again proves u integral.

For deg_c A=2, the three polynomials c A_c, A_c and 1 span all c-polynomials of degree at most two over C(u). Thus (AD) always holds, with no bound on u-degree.

## 3. Whole-plane retained-line exclusion

**Theorem RL.** Let q,n>=1 and beta in C[w]. There are no P,Q in C[x,y] whose pullbacks A=P o theta, B=Q o theta lie in C[c,u], have nonzero Jacobian rho(u), and meet any hypothesis of CI (with A,B interchangeable).

The substitution theta is injective: the highest y coefficient of a nonzero polynomial gives a nonzero highest c coefficient. Let B'=theta(C[x,y]), a normal domain isomorphic to C[x,y]. Its fraction field contains u^q=theta(1/x), even though u itself need not belong to that field when q>1.

CI makes u integral over C[A,B] subset B', and therefore makes u^q integral over B'. Since u^q also lies in Frac(B'), normality would give u^q in B', or 1/x in C[x,y], a contradiction. This proves RL.

Equivalently, after c=u^(-n)y+beta(u^(-1)), polynomials in x=u^(-q),y are regular at u=infinity with y transcendental, whereas u has negative valuation. The ring proof avoids identifying the degree-q chart field with the original field.

For a polynomial Keller source, (0.1) gives rho=q kappa u^(n-q-1). Thus RL applies at the exact W16 polynomial-chart contract, including contracted and non-contracted u=0 charts, beta=0, and q>1. It does not assume global etaleness of a cyclic cover or transfer source Euler data to that cover.

## 4. Monomial-Jacobian classification within (AD)

If rho=lambda u^(e-1), e>=1, equation (2.1) is a product of nonzero polynomials equal to a monomial. Therefore

    h=h0 u^r,        g=alpha0 u^v+beta0,
    L(T)=b0(T-beta0)^k,
    r>=0, v>=1, k>=0,
    e=r+v(k+1),      lambda=-h0 v b0 alpha0^(k+1).       (4.1)

Every root of h and g' must be zero, proving the first two formulas. A root of L other than beta0 would give a nonzero root of L(g), which is impossible. Comparing degrees gives the exponent identity.

Conversely all pairs

    A=F(Z)+alpha0 u^v+beta0,
    B=H(A)+b0 integral_0^Z (A-beta0-F(s))^k ds,
    Z=h0 u^r c+f(u),                                  (4.2)

with the stated constants, arbitrary F of degree d>=2, and polynomials f,H, have Jacobian (4.1). This is a classification WITH (AD), not of every monomial-Jacobian map.

The line u=0 is non-contracted exactly when r=0. If r>0, Z=f(0) there and A,B are constant; if r=0, A varies. In the latter case h is constant, the map is finite, and

    mu_chart=v(dk+1).                                 (4.3)

Indeed (Z,u)->(Z,A) is finite of degree v and (Z,A)->(A,B) is finite of degree dk+1 by (2.5). This is a CHART degree, not an unqualified identification with original Keller degree for a degree-q chart.

## 5. Single-critical-point and exact-variation tests

If A_c has exactly one distinct root over the algebraic closure of C(u), then

    A=a(u)(c-b(u))^d+g(u),   a,b,g in C(u), a!=0.

The root b is rational because it is the centroid of A_c. Direct differentiation verifies (AD), with alpha=a'/(d a), beta_1=-b'-alpha*b and gamma=g'. Hence RL excludes this arbitrary-degree class.

It does not suffice for A(c,0) to have one critical point. The hypothesis concerns the exact polynomial over C(u). For example, for a monic depressed cubic A=c^3+p(u)c+r(u), (AD) is equivalent to p'=0. The family A=c^3+u^M c+u agrees with a separated polynomial to any prescribed finite order as M grows, but fails (AD). Taking B=-c gives J=1+M u^(M-1)c, not a univariate rho; this is a finite-prefix control, NOT a Keller counterexample.

A polynomial TARGET automorphism preserves both retained-source polynomiality and the form J=rho(u), up to a nonzero constant. If it puts either component in (AD), RL applies. Universal existence of such a target transformation is not proved.

## 6. Cross-lane use and the remaining implication

W16 supplies the exact chart-ring substitution, not universal chart coverage. R24's approximate-root work warns that an approximate root need not lie in the target ring. Here Step 3 proves H in C[T], making its target subtraction legal. R24 supplies neither (AD) nor an exact separated form.

The incoming R1 rank-zero family is a positive calibration:

    A=c^2+u^v, B=c^3+(3/2)c u^v,
    J=-(3v/2)u^(2v-1).

It is (4.2) with F=Z^2, h=1, f=0, g=u^v, L(T)=(3/2)T, and mu_chart=3v. CI proves u integral, so this complete polynomial chart cannot also satisfy RL's retained polynomial substitution. An analytic normal form or finite jet of an arbitrary rank-zero germ is NOT this global equality.

This excludes an explicit all-degree chart class without assuming trace regularity. It does not prove Tr(W) regular universally. Surviving candidates may have genuinely varying transverse polynomials after every available legal target transformation, or lack a proved global chart adapter. Multiple primes, singular partial normalizers, and arbitrary RNS geometry remain outside the classification. Unrestricted Route A and JC2 stay OPEN.

## 7. References and review contract

Primary algebra checked 21 September 2026: Stacks Project 10.36, tag 00GH (integral subalgebras, transitivity, finiteness); 10.50, tag 00I8 (valuation rings); 15.24.18, tag 0AVB (normal height-one intersections). URLs: https://stacks.math.columbia.edu/tag/00GH ; https://stacks.math.columbia.edu/tag/00I8 ; https://stacks.math.columbia.edu/tag/0AVB . The argument above proves the needed specializations.

Separation of variables, polynomial Jacobian equations and low-degree Keller results have substantial classical literature. No novelty claim is made for those ingredients or the low-degree cases. Novelty of this exact current-chart application remains UNRESOLVED; a theorem-level literature comparison is still required.

Fresh review must check centering under (AD), algebraic differential constants, recursion (2.3), descent of h, polynomiality and constant leading coefficient of Phi, integrality and the q>1 subfield distinction, contracted charts, and exact separation versus approximate roots. Author finite controls are not independent proof review or universal source coverage.
