# Independent audit: all-positive triangular classification

2 October 2026. VERDICT: PASS within the stated coordinate-preserving class.
This is a fresh reconstruction of another worker's theorem. It does not
review the reviewer's own local-repeat packet. Controller promotion only.

## Exact frozen scope

Reviewed input: `sol-20261002-euler-global-repeat-continuation.md`, SHA-256
`9371db876a39336c9358ae72a4c65439623bd03e6eeae884769b3842b7cd39bc`.
Base: `1c31b4fefc97e258b4545d3ac71fca91ccdaab61`.
Full `git diff --binary HEAD` at review freeze had zero bytes and SHA-256
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
The untracked candidate hash above was independently measured before review.

The reviewed theorem quantifies over EVERY polynomial A,C of arbitrary
degrees in

    E=A(x) partial_x+((c-A'(x))y+C(x)) partial_y,
    c=r+s,  1<r<s,  gcd(r,s)=1.

The hypotheses are a nonconstant rational invariant, a finite nonempty
zero set, and eigenvalues exactly r,s at EVERY zero. The conclusion is
polynomial conjugacy to the weighted Euler field, exactly one zero, and,
for any primitive rational invariant, precisely two whole multiple members
of multiplicities r,s and no partially repeated member. Preserving a
polynomial coordinate is explicit EXTRA source structure.

FIRST BAD BRIDGE: none in this scope. The missing arbitrary-field adapter
remains unproved and is not implied by this verdict.

## 1. Root exhaustiveness, including an invisible root

I reconstruct the zero calculation first. If A is a nonzero constant,
there are no zeros. If A is identically zero, E vanishes on the infinite
graph cy+C(x)=0. Both are excluded by the literal nonempty finite condition.

At a root a, the restriction is

    E|_(x=a)=((c-A'(a))y+C(a)) partial_y.

A multiple root therefore gives exactly one zero with eigenvalues 0,c,
because c is nonzero. This is excluded. Every root is simple.

Write alpha=A'(a) and beta=c-alpha. If beta is nonzero, the unique zero
is (a,-C(a)/beta); its derivative matrix is lower triangular with diagonal
alpha,beta. Thus alpha belongs to {r,s}. This uses the ALL-zero condition.

If beta=0 and C(a)=0, every point of x=a is a zero, excluded. The genuinely
nontrivial case is beta=0, C(a) nonzero: this root gives no zero, so positivity
alone would not exclude it. The rational-integrability argument is valid.

Indeed the embedding C(x,y) into C(y)((u)), u=x-a, writes any nonzero
invariant as H=u^n h_n(y)+higher terms, n an integer, h_n a nonzero
rational function. The degree-n part of E(H) is exactly

    c n h_n+C(a) h_n'=0.

The terms (c-A')y partial_y beyond the constant part and the remaining
terms of C and A raise the u-order, so none is omitted in this coefficient.
For n nonzero, h_n'/h_n would be a nonzero constant. Every rational
logarithmic derivative tends to zero at y=infinity, contradiction.
For n=0, h_0 is constant. If H-h_0 is nonzero, its next Laurent order is
strictly positive and gives the same contradiction. Injectivity of the
Laurent embedding excludes an invisible remainder. Thus no nonconstant
rational invariant exists near this invisible root. This closes the only
gap in transferring all finite roots of A to actual zeros.

## 2. Infinity residue and the linear polynomial conclusion

For squarefree A of degree d>=2, partial fractions give

    1/A(x)=sum_(A(a)=0) 1/(A'(a)(x-a)).

The left side has no x^(-1) term at infinity. Therefore

    sum_a 1/A'(a)=0.

All roots have already been shown to be visible, and each derivative is
r or s, so every summand is a positive real number. Contradiction.
Complex locations of the roots do not alter this sign: it is the actual
derivative/eigenvalue, not the root location, entering each residue.
The residue at infinity is explicitly accounted for; no boundary term
has been silently discarded. Consequently A=alpha(x-a), alpha in {r,s},
and beta=c-alpha is the other eigenvalue.

## 3. Polynomial removal of the additive term

Set u=x-a and expand C(a+u)=sum C_k u^k. The diagonal operator

    alpha u d/du-beta

acts on u^k by alpha k-beta. Each eigenvalue is nonzero: beta/alpha is
positive and nonintegral, using coprimality and r>1. Hence the polynomial

    p(u)=sum C_k/(alpha k-beta) u^k

exists for EVERY polynomial C, without a degree bound. The polynomial
automorphism v=y-p(u) has Jacobian one, and direct substitution gives
E(u)=alpha u and E(v)=beta v. Its unique zero maps to the original unique
zero. The operator sign and the constant coefficient k=0 are both correct.

As an independent exact calibration, take alpha=2, beta=3,
C=1+x+x^4 and p=-1/3-x+x^4/5. Symbolic differentiation gives
E(y-p)=3(y-p), E((y-p)^2/x^3)=0 and div(E)=5. The only zero is
(0,-1/3). This tests the additive-term sign and the invariant independently;
the general-degree assertion is the diagonal-operator proof above.

## 4. Invariant field, primitivity, and all complete members

For the diagonal field choose integers i,j with alpha i+beta j=1 and set

    T=v^alpha/u^beta,       U=u^i v^j.

The exponent matrix has determinant -1, so the Laurent monomial change
is unimodular and C(u,v)=C(T,U). Moreover E(T)=0 and E(U)=U. The constants
of U partial_U on C(T)(U) are exactly C(T) in characteristic zero.
Thus EVERY rational invariant is H=phi(T), with phi rational in one
variable; no analytic invariant has been mistaken for a rational one.

If phi has degree k>1, choose a generic target value away from branch
values and phi(0),phi(infinity). Its k distinct preimages z_j are finite
and nonzero. The complete member consists exactly of the k curves

    v^alpha-z_j u^beta=0.

Their irreducibility follows from the primitive exponent vector
(-beta,alpha): a unimodular Laurent change identifies their equations
with T-z_j, and no coordinate-axis factor occurs in the polynomial
equation. Distinct curves intersect only at u=v=0. Removing that base
point leaves k disjoint nonempty components, contradicting connected
generic fibers. Hence a primitive H has degree-one phi, a Mobius map.

For such phi the pencil spans v^alpha and u^beta, with no common factor.
Its base is exactly the origin. The members at phi(0) and phi(infinity)
are respectively v^alpha and u^beta; their multiplicities are alpha,beta.
Every other member is a reduced irreducible binomial. Thus all complete
affine components and both marked special values, including an infinity
value when appropriate, are retained. This proves the precise fiber
conclusion, rather than only the unique-zero statement.

## Surviving residual and non-claims

The candidate's complete reduced-fiber regularity statement and primitive
polynomial control do not claim an arbitrary all-positive exclusion, and
their stated exceptions are consistent. Its elementary triangular theorem
passes the independent audit above. It is an unbounded subclass theorem,
not a finite-profile extrapolation.

The exact next source obligation is to prove preservation of a polynomial
coordinate for the arbitrary all-positive rationally integrable field,
or provide a distinct global argument for that remaining class. No such
preservation theorem, infinity inequality for arbitrary E, completeness,
or Keller-source classification follows from this review. No shared state
has been edited, and this PASS is evidence for controller consideration.
