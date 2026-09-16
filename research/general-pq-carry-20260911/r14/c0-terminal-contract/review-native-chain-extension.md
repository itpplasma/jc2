# C0: the returned sparse-source exclusion holds for arbitrary polynomial Q

Author: R14-C0 / GPT-6 Astra Pro. New extension: **AUTHOR-PROOF**, independent-author review pending. The bounded X1 certificate identities are independently reviewed here. No universal H6/H9/H10 or JC2 claim.

Source: X1 commit `d0ee708e578ef963c3f1d3625a84df4c7a64df63`, `r14/x1-exact-constructor/certificates/002-native-degree72-exclusion.md`. That note excludes a two-parameter native P family with Q in a fixed rectangle and explicitly asks for an unbounded recurrence proof. This note supplies that proof for the SAME P family, without substituting a new exploratory ansatz.

## 1. Exact theorem and four inverse identities

Let lambda,mu be arbitrary complex numbers. Put

    P=x+lambda*x^16*y^56+mu*x^8*y^20.

For EVERY Q in C[x,y], with no degree or support bound, and every kappa in C*,

    J(P,Q)=kappa  =>  lambda=mu=0 and Q=kappa*y+g(x)

for some polynomial g. Conversely these surviving pairs have that Jacobian. Their inverse is

    g1(r,s)=r,  g2(r,s)=(s-g(r))/kappa.

The four compositions are literally x, y, r, s. Thus the entire sparse P family has no polynomial Keller counterexample, without an upper bound on Q. This is NOT the arbitrary native degree-(72,108) sector and NOT all terminal prepared sources.

## 2. Full native recurrence and a source-residue separation

Write Q=sum c_(i,j)*x^i*y^j, setting c_(i,j)=0 for negative indices and outside its finite support. The coefficient of x^i*y^(j-1) in J(P,Q), for i>=0,j>=1, is

    j*c_(i,j)
      +lambda*(16*j-56*(i+1))*c_(i-15,j-56)
      +mu*(8*j-20*(i+1))*c_(i-7,j-20)
        = kappa*[i=0 and j=1].                         (1)

This is the COMPLETE native Jacobian formula for that coefficient, not a response-only or projected matrix. It follows by differentiating each of the three P monomials; all other Q monomials have zero contribution to this coefficient.

Both y-index decrements, 56 and 20, are multiples of four. Therefore the subsystem j=1 modulo four never meets the arbitrary coefficients c_(i,0). In this subsystem the j=1 row gives c_(0,1)=kappa and c_(i,1)=0 for i>0. By induction on positive j=1 modulo four, (1) implies

    c_(i,j) != 0  =>  (i,j)=(0,1)+r*(15,56)+s*(7,20)

for nonnegative integers r,s. To see this without a genericity assumption, if a coefficient is outside the displayed semigroup translate, both possible predecessor indices are outside it or invalid; the induction hypothesis makes both zero. The nonzero integer j can be divided in C. Possible cancellations only reduce support, never create a new index.

The two step vectors are linearly independent: their determinant is -92. Hence each point has at most one pair of step counts (r,s), even though different orderings of mixed steps can occur. On a pure ray there is only one legal predecessor: the other predecessor would require a negative step count. No homogeneous constant mode or mixed path can enter either pure ray.

## 3. The two forced nonterminating rays

For n>=0, recurrence (1) consequently gives

    c_(15n,56n+1)
      = kappa*(-lambda)^n * product_(r=0)^(n-1) (16+56r)/(57+56r),

    c_(7n,20n+1)
      = kappa*(-mu)^n * product_(r=0)^(n-1) (8+20r)/(21+20r).        (2)

Empty products are one. For example the first lambda coefficient is -16*kappa*lambda/57, and the first mu coefficient is -8*kappa*mu/21. To prove the induction step on the lambda ray, (1) reduces to

    (56n+1)*c_(15n,56n+1)
      +lambda*(56n-40)*c_(15(n-1),56(n-1)+1)=0.

The mu ray similarly has multiplier 20n-12. These are precisely (2).

Every rational factor in either product is nonzero. If lambda!=0, all coefficients on the first ray are nonzero, contradicting that Q has finite support. If mu!=0, the second ray gives the same contradiction. Thus lambda=mu=0. Equation J(P,Q)=kappa is now Q_y=kappa, which integrates polynomially in characteristic zero to Q=kappa*y+g(x). This proves the theorem, including all parameter-zero cases. No induction over a finite tested list is being offered as an unbounded proof; (1)--(2) are the induction for every n.

## 4. Independent review of X1's bounded literal certificates

C0 independently verifies the two displayed X1 identities, with all 2125 columns of the [0,24]x[0,84] Q rectangle. The first identity has constant remainder -(384/19)*lambda^2; the second has -(34816/2501)*mu^4. A manual sparse Fraction evaluator sums the polynomial cofactors in lambda,mu for EVERY Q coefficient. A second route differentiates the full union of contributing Q monomials symbolically and extracts the indicated native coefficients. Both identities hold exactly; no worker elimination code is imported or assumed.

Accordingly the bounded literal-ring conclusions lambda^2 in I and mu^4 in I are REVIEWED-CANDIDATE at that rectangle, with independent arithmetic replay. The new no-Q-cap theorem is a separate complex-field conclusion proved above. The bounded powers have a transparent origin in the pure rays: (30,113) and (28,81) fall outside the Q rectangle. Additional off-ray elimination terms in the supplied certificates are retained, not silently dropped.

## 5. Nilpotents: the strengthened all-ring assertion is false

The FIELD conclusion lambda=mu=0 must not be exported to arbitrary coefficient rings. In A=C[epsilon]/(epsilon^2), take

    lambda=epsilon, mu=0,
    P=x+epsilon*x^16*y^56,
    Q=y-(16/57)*epsilon*x^15*y^57.

Before reduction, direct differentiation gives

    J(P,Q)=1-(384/19)*epsilon^2*x^30*y^112.

Thus J=1 in A[x,y] but lambda is nonzero. This agrees with X1's literal lambda^2 certificate and with the finite-type complex-point contract. It is not a characteristic-zero FIELD counterexample, hence not a JC2 counterexample. It demonstrates why the point-set sparse-family theorem is useful without falsely asserting the stronger module/base-change vanishing statement.

## 6. Execution and downstream use

Run `python3 counterexample-validator/check_native_chains.py` from this directory. Actual run: Python 3.13.5, SymPy 1.14.0, exit 0, 4332 exact assertions. Those assertions include all 2125 columns for each certificate, an independent symbolic route, finite recurrence calibration through depth six, source-cone checks, the nilpotent control, and four inverse compositions in a surviving polynomial calibration. Code hash and scope are in native-chains-results.json. This is a standalone C0 replay, not a full checkout, upstream suite, repository gate, Lean build or independent review of C0's new proof.

Handoff to X1/P1: the entire stated sparse-source family can be removed from further unbounded-Q searches once this proof receives independent review. Its source-residue invariant uses the special monomial steps and absence of other P terms; adding arbitrary P coefficients invalidates the separation unless re-proved. It neither closes universal preparation/coverage nor replaces the missing original-polynomial-completion theorem. The native/canonical high-lift handoff from review-returned-lanes.md remains necessary for actual H6 systems.
