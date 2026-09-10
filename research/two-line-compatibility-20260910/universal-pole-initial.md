# Universal pole-initial algebra for coprime vertical degrees

10 September 2026. Author proof, independent review pending. This is an all-degree finite-algebra producer for COPRIME vertical degrees. It is not unrestricted JC2. The noncoprime initial variety is classified explicitly below and is positive-dimensional. No novelty claim.

## 1. The fixed initial object

Fix integers m>n>=2. In R=Q[k,u_2,...,u_n], give k weight 1 and u_j weight j. Put

 A(t)=t^n+Σ_(j=2)^n u_j t^(n−j),
 B(t)=(A(t)^(m/n))_+,
 h_l(α)=[z^l](1+Σ_(j=2)^n u_j z^j)^α.

The subscript + means nonnegative t powers in the unique Laurent expansion at infinity. Define the homogeneous ideal

 I_init=( A(k), B(k), h_(m+1)(m/n),...,h_(m+n−2)(m/n) ).       (1)

For n=2 the tail list is empty. There are exactly n equations in n variables, of weights

 n, m, m+1,...,m+n−2.

All formulas have rational coefficients and retain every depressed coefficient u_j.

## 2. Exact classification of the initial variety

Let g=gcd(n,m). Over C, the common zero set of (1) consists EXACTLY of

 A(t)=D(t)^(n/g),        B(t)=D(t)^(m/g),        D(k)=0,       (2)

where D is an arbitrary monic depressed polynomial of degree g.

Proof. The tail equations say

 B(t)−A(t)^(m/n)=O(t^(1−n)).

Therefore the polynomial

 W(t)=nA(t)B'(t)−mA'(t)B(t)

has degree at most zero. Indeed substitute the displayed remainder; the fractional-power contribution cancels, and the remaining terms have largest possible degree n+(1−n)−1=0. Since A(k)=B(k)=0, evaluating W at k gives W=0. Thus the rational derivative of B^n/A^m vanishes, so B^n=A^m by monicity. Unique factorization and gcd(n/g,m/g)=1 give (2) with D monic of degree g. The missing t^(n−1) coefficient in A forces D to be depressed. Conversely every (2) makes B the exact fractional power, all tails zero, and both evaluation equations zero.

For g=1, D=t, hence k=u_2=...=u_n=0. Thus I_init has radical (k,u_2,...,u_n) for EVERY coprime m,n. For g>1 the reduced initial variety has dimension g−1: the depressed degree-g D has g−1 coefficients and k satisfies its monic equation. In particular D=t^g−1,k=1 gives an explicit nonzero point. The finite-algebra premise genuinely fails in these same variables for every noncoprime pair; it is not an unproved origin-only conjecture.

## 3. Uniform finite bounds and a rational certificate algorithm

When g=1, the n homogeneous generators in (1) form a homogeneous system of parameters in the n-variable weighted polynomial ring, hence a regular sequence. The standard complete-intersection Hilbert-series calculation gives

 Hilb(R/I_init;z)
 = (1−z^n)(1−z^m)...(1−z^(m+n−2)) / ∏_(j=1)^n(1−z^j).

Its largest nonzero weight is

 S=(n−1)(m−1),

and its total Q-vector-space dimension is binom(m+n−2,n−1). In particular

 k^(S+1)∈I_init,
 u_j^(floor(S/j)+1)∈I_init,           2<=j<=n.                (3)

These are existence statements with a terminating exact compiler: for a target monomial of weight >S, enumerate the finitely many monomials of each complementary weight, put unknown rational coefficients on their multiples of the generators in (1), and solve the resulting rational linear system. Surjectivity in that weight is proved by the Hilbert cutoff. No successful search is presumed. The complete-intersection step is a standard commutative-algebra input; no formal verification is claimed here.

For n=3,m=4, S=6 and (3) gives k^7, matching the exponent in the separately derived explicit identity. The vector-space dimension is 10. For n=2,m=3 the quotient has dimension 3 and the k exponent is 3.

## 4. The full all-parameter finite algebra

Let E be ANY commutative Q-algebra. Allow constants ν_i∈E for 0<=i<=m+n−2, ν_0=1, and C_0,D_0∈E. Define

 S_ν(t)=Σ_(i=0)^(m+n−2) ν_i A(t)^((m−i)/n),
 B_ν=(S_ν)_+,
 T_l=Σ_(i=0)^(m+n−2)ν_i h_(m−i+l)((m−i)/n).

Consider the algebra defined by

 A(k)=C_0,       B_ν(k)=D_0,       T_l=0 (1<=l<=n−2).        (4)

Its fixed highest weighted parts are exactly (1): each i>0 contribution loses weight i, while C_0,D_0 have weight zero. No lower Magnus parameter has been set to zero. The weighted finite-algebra descent lemma therefore makes this algebra a FINITE E-module when gcd(n,m)=1. One may use homogeneous representatives of R/I_init to obtain binom(m+n−2,n−1) module generators. This is a bound on generators, not a claim of freeness over arbitrary E.

If E is a normal domain and rational elements k,u_j in Frac(E) satisfy (4), they belong to E by integrality. In particular, for E=C[x], all these rational normalization coefficients are polynomials. This conclusion preserves nilpotents in the abstract finite-module assertion; normality is used only in the separate rational-point descent.

## 5. Exact adapter from an actual vertical-degree Keller pair

Assume P,Q∈C[x,y], deg_y P=n, deg_y Q=m, gcd(n,m)=1, and [P,Q]=c≠0. Let their leading y coefficients be L(x),M(x). The highest bracket row gives mL'M−nLM'=0. Factorization and constant target rescalings yield

 L=h^n,                      M=h^m,

for a nonzero polynomial h. Define the rational shift

 k=[y^(n−1)]P/(n h^(n−1)),       t=hy+k.

Then P=A(t)=t^n+Σu_j t^(n−j) with all u_j∈C(x), and Q is monic of t-degree m over C(x). The original bracket is h times the bracket with x differentiation holding t fixed; therefore [A,Q]_(x,t)=c/h.

Let C=A^(1/n)=t+O(t^-1). In C(x)((t^-1)), repeatedly subtract the leading constant multiple of C^r from Q. At a step with remainder leading a_r(x)t^r and r>1−n, the coefficient of t^(n+r−1)>0 in its bracket with A is −n a_r'(x), so a_r is a COMPLEX constant. Every subtraction commutes with A. This finite descent retains all exponents r=m,m−1,...,2−n, giving exactly

 Q=Σ_(i=0)^(m+n−2)ν_i C^(m−i)+F,
 ν_i∈C, ν_0=1,              deg_t F<=1−n.

Because Q is polynomial in t, T_l=0 for 1<=l<=n−2 and Q=B_ν. Evaluating at the original y=0 means t=k, so

 A(k)=P(x,0),                B_ν(k)=Q(x,0),

both in C[x]. These are precisely the full equations (4), with no degree bounds in x. Section 4 proves k,u_j∈C[x]. Thus P=A(t) and Q=B_ν(t) are polynomials in x,t. Their bracket in x,t is polynomial and h times that polynomial equals the nonzero constant c. Hence h is itself a nonzero constant. The rational normalization t=hy+k has become an actual polynomial source automorphism with explicit inverse y=(t−k(x))/h.

For completeness, the remaining scalar row is

 n h T_(n−1)'=c.

The sign follows from F_(1−n)=−T_(n−1) and [A,F]_(x,t)=−n F_(1−n)' plus negative t powers. This also gives h constant and T_(n−1) nonconstant linear once descent is known.

Combining this adapter with the already proved full-ν coprime zero-block argument excludes coprime vertical degrees n,m>1. That last argument needs no bounds in x: after affine scaling of x the last tail is −x, and the positive maximal-degree slope argument gives a nontrivial proper leading root of degree gcd(n,m)=1, impossible for a depressed root. This is a recovered classical coprime obstruction, not general JC2.

## 6. Davenport/approximate-root provenance and precise distinction

The Laurent/Magnus system is the same approximate-root construction used by Guccione–Guccione–Valqui, *A system of polynomial equations related to the Jacobian Conjecture*, arXiv:1406.0886v3, Section 1, https://arxiv.org/html/1406.0886. The present adapter derives its required constants directly for rational x coefficients and bracket c/h rather than importing the total-degree normalization from their Theorem 1.9.

The univariate object also has a precise Davenport–Zannier interpretation. Without the two common-root equations, the tail block is equivalent to W being constant. If W is nonzero, A and B are squarefree and coprime, and

 deg(A^m−B^n)=mn−m−n+1.

Thus the powers A^m,B^n attain the familiar extremal difference degree for the corresponding root-multiplicity patterns. The added equations A(k)=B(k)=0 put this object on the common-root boundary and force the constant W to vanish. It is this extra boundary condition, supplied by polynomial constant rows at a normalization pole, that gives the origin-only coprime scheme; ordinary Davenport pairs themselves need not be trivial.

Primary literature checked for this identification: Fedor Pakovich and Alexander K. Zvonkin, *Minimum Degree of the Difference of Two Polynomials over Q. Part II: Davenport–Zannier pairs*, arXiv:1509.07973, https://arxiv.org/abs/1509.07973; author-hosted paper https://www.math.bgu.ac.il/~pakovich/Publications/der2.pdf, Introduction, defines the prescribed-multiplicity extremal pairs. Its introduction attributes the general sharp bound to Umberto Zannier, *On Davenport's bound for the degree of f³−g² and Riemann's Existence Theorem*, Acta Arith. 71 (1995), 107–137, DOI 10.4064/AA-71-2-107-137. No result about the existence or classification of nontrivial Davenport pairs is required for the elementary Wronskian proof in Section 2.

## 7. Exact remaining universal premise

For coprime degrees, the fixed highest ideal is now proved finite, with a uniform weight cutoff; it is no longer a missing premise. For g>1 the same canonical initial algebra has the positive-dimensional degree-g composition locus (2). A proposed universal extension must either use additional FULL Jacobian/differential information to cut or control this locus, or give an admissible polynomial descent along it. Merely applying the finite-algebra lemma to this nonfinite initial algebra is invalid. No such noncoprime control, universal inverse-residual certificate, or unrestricted inversion theorem is supplied here.
