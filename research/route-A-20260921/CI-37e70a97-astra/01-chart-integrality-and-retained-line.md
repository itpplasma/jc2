# Chart integrality from the full Jacobian, and retained-line exclusion

21 September 2026. GPT-6 Astra Pro. AUTHOR-PROOF; fresh independent review required.
Initial dossier: jc2@37e70a97c72720780363a3719c66e5f0ed0cac3f.
This is an all-degree theorem on an explicitly restricted chart class. It is NOT a proof of unrestricted JC2, not an exclusion of all one-prime charts, and not a claim of worldwide novelty.

## 0. Source, delta, and notation

The current A problem is to use BOTH the original whole-plane polynomiality and the pointwise Keller equation, rather than one of their already-falsified weakenings. W16 supplies the literal Laurent substitution

    theta(c,u) = (x,y) = (u^(-q), u^n(c-beta(u^(-1)))),
    q>=1, n>=1, beta in C[w].

For P,Q in the ORIGINAL B0=C[x,y], set A=P o theta, B=Q o theta. When A,B are polynomial in c,u, the chain rule is

    J_(c,u)(A,B)=q u^(n-q-1) (J_(x,y)(P,Q) o theta).       (0.1)

The substitution is Laurent/rational, NOT a polynomial map of two whole planes. No etaleness of a cyclic cover is assumed. Theorem 3 below only consumes this explicit injective substitution and original polynomiality; it does not consume W16's unreviewed geometric chart-production implications.

The positive result is a source-forcing theorem on charts with no genuine affine deformation in their c-polynomial. It derives u INTEGRAL over C[A,B]. Since u^q=1/x, this is incompatible with both A and B coming from the whole polynomial source. This is stronger than supplying another conditional trace test.

## 1. An exact, checkable restricted hypothesis

Work first with A,B in C[c,u] and

    J_(c,u)(A,B)=rho(u),   0!=rho in C[u].                 (1.1)

For d=deg_c A>=2, the restricted hypothesis is

    A_u = (alpha(u)c+beta_1(u)) A_c + gamma(u),
    alpha,beta_1,gamma in C(u).                           (AD)

This is an EXACT identity, not a finite jet, leading-form condition, or approximate root. It can be tested by coefficient comparison in c. It means that the dependence on u is an affine change in c plus addition of a function of u.

An explicit sufficient form is

    A=F(h(u)c+f(u))+g(u),
    F in C[T], deg F>=2, h,f,g in C(u), h!=0.             (SEP)

Indeed (AD) then holds with alpha=h'/h, beta_1=(f'-alpha f)/h and gamma=g'. The coefficient beta_1 includes the division by h. Conversely, (AD) gives such a form initially over a finite algebraic extension of C(u); the mate B and (1.1) will force it to descend to C(u).

All c-degrees 0,1,2 will be covered separately or automatically. No theorem says that an arbitrary candidate with c-degree at least 3 satisfies (AD).

## 2. The chart-integrality theorem

**Theorem CI.** Under (1.1), if either deg_c A<=1 or A satisfies (AD), then u is integral over C[A,B]. For d>=2 there exist

    h,f,g in C[u], h!=0, g nonconstant,
    F,L,H in C[T], deg F=d, L!=0,
    Z=h(u)c+f(u),

such that

    A=F(Z)+g(u),
    B=H(A)+Phi(A,Z),
    Phi(T,Z)=integral_0^Z L(T-F(s)) ds,
    -h(u) g'(u) L(g(u))=rho(u).                          (2.1)

The integral is the coefficientwise POLYNOMIAL antiderivative with zero value at Z=0; it is not an analytic path integral. In particular Z is integral over C[A,B], and C[u,Z] is finite over C[A,B]. The theorem does not assert c integral when h is nonconstant.

### Step 1: differential constants and the affine frame

Write A=sum_(j=0)^d a_j(u)c^j, a_d!=0, and put

    b(u)=-a_(d-1)/(d a_d),   g(u)=A(b(u),u).

Comparing the two highest c-coefficients in (AD) gives

    a_d'=d alpha a_d,    b'=-alpha b-beta_1.

Choose h with h^d=a_d in the finite extension E=C(u)(h). Extend d/du uniquely to E; characteristic zero makes this legitimate. Then h'/h=alpha. For Z=h(c-b), differentiation with c fixed gives Z_u=h(alpha c+beta_1). The identity (AD) therefore becomes

    (partial_u A)|_Z=gamma,
    g'=gamma.

Hence A-g, expressed as a polynomial in Z, has differential-constant coefficients. The constant field of E with this derivation is C. Here is a direct justification: if a nonconstant z in E were killed by the derivation, E would be a finite separable extension of C(z); the zero derivation on C(z) would have only the zero extension, contradicting (d/du)(u)=1. An element algebraic over the algebraically closed field C is in C.

Thus

    A=F(Z)+g(u),   F in C[Z], deg F=d,

with F monic, no degree-(d-1) coefficient, and F(0)=0 for this choice. The centering and root are an algebraic calculation over E, not an asserted legal polynomial source change.

### Step 2: use the complete Jacobian equation

Express B as a polynomial in Z over E:

    B=sum_(j=0)^N q_j(u) Z^j.

Since J_(c,u)(Z,u)=h, the complete equation (1.1) is

    F'(Z) B_u - g'(u) B_Z = rho(u)/h(u).                 (2.2)

If g'=0, the left side is divisible by the nonconstant polynomial F'(Z), while the right side is nonzero and independent of Z. This is impossible. Therefore g is nonconstant.

Write F'(Z)=sum_(k=0)^(d-1) f_k Z^k, f_(d-1)!=0. Descend from q_N to q_0. For j=N,N-1,...,0, the coefficient of Z^(j+d-1) in (2.2) is zero, because d>=2. It gives

    f_(d-1) q_j'
      +sum_(k=0)^(d-2) f_k q_(j+d-1-k)'
      -(j+d) g' q_(j+d)=0,                             (2.3)

where coefficients above N are zero. All other indices in this equation exceed j. Starting with q_N'=0, induction shows

    q_j in C[g] for every j.

Indeed the right side determining q_j' is g' times a polynomial in g; its polynomial antiderivative in g differs from q_j by a differential constant, hence by an element of C. There is no logarithmic primitive or rational-in-A target subtraction hidden here.

The constant coefficient of (2.2) now shows that rho/(h g') is a polynomial in g. Define the nonzero polynomial L by

    -g' L(g)=rho/h.                                    (2.4)

Because rho, g and g' are already in C(u), (2.4) ALSO proves h in C(u). This is the exact descent of the algebraic root introduced in Step 1. Consequently Z=h(c-b) belongs to C(c,u).

### Step 3: the target subtraction is polynomial and legitimate

We have B=Qhat(g,Z), Qhat in C[v,Z]. The substitution v=g(u) is injective because g is nonconstant. Dividing (2.2) by g' gives the polynomial identity

    F'(Z) Qhat_v-Qhat_Z=-L(v).

Set T=F(Z)+v. The change (v,Z)<->(T,Z) is a polynomial automorphism. At fixed T the last equation reads

    partial_Z Qhat(T-F(Z),Z)=L(T-F(Z)).

It follows that

    Qhat(T-F(Z),Z)=H(T)+Phi(T,Z),   H in C[T],

with Phi as in (2.1). This proves the displayed formula for B. In particular B->B-H(A) is an actual POLYNOMIAL TARGET SHEAR with inverse (A,B0)->(A,B0+H(A)). It is not a subtraction by a rational function of u, nor by an approximate root whose target membership is unknown.

### Step 4: a monic relation, not an assumed regularity statement

Let k=deg L, let ell_k!=0 be its leading coefficient, and let f_d!=0 be the leading coefficient of F. As a polynomial in Z over C[T], Phi has degree dk+1 and leading coefficient

    ell_k (-f_d)^k/(dk+1) in C*.                        (2.5)

Thus Phi(A,Z)-(B-H(A))=0 becomes a MONIC equation for Z over C[A,B] after division by this nonzero constant. Therefore Z is integral over C[A,B].

Since Z lies in C(c,u), is integral over a subring of C[c,u], and C[c,u] is normal, Z is in C[c,u]. Reading its c-linear coefficients gives h,f in C[u]. Then g=A-F(Z) is in C[c,u] intersect C(u)=C[u]. It remains nonconstant.

The equation g(u)=A-F(Z), divided by the nonzero constant leading coefficient of g, is monic in u over C[A,B,Z]. Transitivity of integrality proves u integral over C[A,B]. The two monic equations also prove that C[u,Z] is finite over C[A,B]. This completes the proof for d>=2.

### Step 5: the low-degree boundaries

If d=0, then A=A(u) is nonconstant by (1.1), so A(u)-A is directly a monic equation after a constant scaling.

If d=1, write A=a(u)c+b(u). Over C(u), express B as a polynomial in A. Equation (1.1) says

    a(u) (partial_u B)|_A=rho(u).

All positive A-power coefficients have zero derivative and are constants. Thus B=H(A)+g(u), H in C[T]. Since A,B are polynomial, g is polynomial in u; since rho!=0, g is nonconstant. Again u is integral over C[A,B]. No assumptions about simple roots of a are needed.

For d=2, (AD) always holds: the three polynomials c A_c, A_c and 1 span the c-polynomials of degree at most two over C(u). Therefore CI covers every quadratic first chart component, without a total-degree cutoff.

## 3. Whole-plane retained-line exclusion

**Theorem RL.** Let q,n>=1 and beta in C[w]. There do not exist P,Q in C[x,y] whose pullbacks A=P o theta, B=Q o theta lie in C[c,u], have nonzero Jacobian rho(u), and satisfy any one of the hypotheses of Theorem CI (with A and B interchangeable).

Proof. The substitution theta is injective: the highest y coefficient of any nonzero polynomial gives a nonzero highest c coefficient after substitution. Let B'=theta(C[x,y]), a normal domain isomorphic to C[x,y]. Its fraction field contains u^q=theta(1/x), although u itself need not belong to that fraction field when q>1.

By CI, u is integral over C[A,B] subset B'. Its power u^q is also integral over B'. But u^q is in Frac(B'), and normality of B' would give u^q in B'. Pulling back by the isomorphism implies 1/x in C[x,y], contradiction. QED.

Equivalently, under the inverse expression c=u^(-n)y+beta(u^(-1)), every polynomial P(x,y) with x=u^(-q) is regular at the valuation u=infinity with y transcendental. A monic equation for u over these polynomial functions contradicts its negative valuation there. The ring proof above avoids treating a branch choice as an isomorphism when q>1.

For an original polynomial Keller pair, (0.1) has rho=q kappa u^(n-q-1); if it is polynomial and nonzero then n-q>=1. RL therefore applies directly at the exact W16 polynomial-chart contract. It covers contracted and non-contracted u=0 charts within this restricted class, beta=0, and higher q; it does not assume a global free cyclic cover or any source Euler data on that cover.

## 4. An exact all-degree monomial-Jacobian classification

Under CI with d>=2 and rho=lambda u^(e-1), e>=1, (2.1) is a product of nonzero polynomials equal to a monomial. Consequently

    h=h0 u^r,       g=alpha0 u^v+beta0,
    L(T)=b0(T-beta0)^k,
    r>=0, v>=1, k>=0,
    e=r+v(k+1),
    lambda=-h0 v b0 alpha0^(k+1).                       (4.1)

To justify every factor: each root of h or g' must be zero, giving the first two formulas; if L had a root different from beta0, its composition with g would have a nonzero root. Degrees give the equality for e. No sign or root choice is discarded.

Thus all such chart pairs have the form

    A=F(Z)+alpha0 u^v+beta0,
    B=H(A)+b0 integral_0^Z (A-beta0-F(s))^k ds,
    Z=h0 u^r c+f(u).                                   (4.2)

The displayed integral and identity can be checked directly by differentiation. Conversely every choice in (4.1)--(4.2) has the stated Jacobian. This is a classification at the hypothesis (AD), not of arbitrary monomial-Jacobian maps.

If the line u=0 is not contracted, r=0, because otherwise Z=f(0) there and A,B are both constant. Conversely r=0 gives a nonconstant restriction. In that case h is constant, the map is finite, and its generic degree is

    mu_chart=v(dk+1).                                  (4.3)

The tower proof is explicit: (Z,u)->(Z,A) has degree v and is finite; (Z,A)->(A,B) has degree dk+1 and is finite by (2.5). Characteristic zero gives generic separability. This is a chart degree, not automatically the original Keller degree when a cyclic chart cover has been used.

## 5. Arbitrary-degree single-critical-point corollary

Suppose d>=2 and A_c, over the algebraic closure of C(u), has exactly one distinct root. Then

    A=a(u)(c-b(u))^d+g(u),
    a,b,g in C(u), a!=0.

The root b is rational because it is the centroid of A_c. Direct differentiation puts A_u in the span of c A_c,A_c,1, so (AD) holds. RL therefore excludes this entire all-degree class. It does not suffice for the specialized polynomial A(c,0) to have one critical point: the condition concerns the exact polynomial over C(u).

More generally, any candidate obtained by a legal polynomial TARGET automorphism is still polynomial on the retained original source and still has Jacobian a nonzero scalar times rho(u). If one transformed component satisfies (AD), RL excludes it. The existence of such a target transformation for all candidates is NOT proved.

## 6. Cross-lane use and the first remaining implication

W16's exact chart-ring regularity system is the source adapter for RL. No additional BGV chart-existence theorem is imported. R24's global approximate-root work warns that an approximate root is not a legal target shear. Here the equation itself produces H in C[T], which is exactly why Step 3 is legal. R24 does NOT establish (AD), exact separation, or a target transformation into this class.

The new R1 rank-zero control is a positive calibration of (4.2):

    A=c^2+u^v,
    B=c^3+(3/2)c u^v,
    J=-(3v/2)u^(2v-1).

It has d=2, k=1, h=1, g=u^v, L(T)=(3/2)T, and mu_chart=3v. CI proves u integral for this complete polynomial chart, so it cannot also arise by the retained polynomial substitution in RL. This does NOT prove that an arbitrary rank-zero missing germ is globally this polynomial chart; analytic normal forms and finite jets cannot be used as that global equality.

This result does not force Tr(W) regular on every Keller source. It instead excludes one explicit all-degree class without assuming trace regularity. Remaining candidates may have a genuinely varying transverse polynomial, meaning (AD) fails for every available legal target coordinate, or may lack a proved global chart adapter. Multiple missing primes, singular partial normalizers and arbitrary RNS geometry are not classified by this proof. Unrestricted Route A and JC2 stay OPEN.

## 7. References, novelty and review contract

The proof is self-contained apart from elementary characteristic-zero field/derivation facts and normality/integrality. Primary algebra checked on 21 September 2026: Stacks Project 10.36, tag 00GH, especially integral subalgebras and transitivity (10.36.6--7); 10.50, tag 00I8, valuation rings; 15.24.18, tag 0AVB, normal height-one intersections. URLs: https://stacks.math.columbia.edu/tag/00GH ; https://stacks.math.columbia.edu/tag/00I8 ; https://stacks.math.columbia.edu/tag/0AVB . No existing theorem from a search abstract is imported.

Separation of variables, coefficient descent, polynomial Jacobian equations and low-degree Keller results have substantial classical literature. No claim of novelty for these ingredients or the low-degree consequences is made. Novelty of the exact current-chart integrality application remains UNRESOLVED; primary theorem-level literature comparison is still required.

Fresh review must reconstruct (AD) centering, the algebraic differential-constant argument, coefficient recursion (2.3), descent of h by (2.4), polynomiality and nonzero leading coefficient of Phi, integrality at finite and retained valuations, the q>1 subfield distinction, contracted charts, and the difference between an exact separated polynomial and an approximate root. Author tests are not an independent review or a universal coverage certificate.
