# The whole positive fan has one coherent polynomial root

Date: 2026-09-16. Status: AUTHOR-PROOF; independent review pending. This extends the structural part of U3, not its universal coverage. No historical-priority claim. Terminal status OPEN.

## Inputs and normalization

Read U3 03-legal-descent.md at 4124e21cec7d236416f79dc260760e45a7baed4d, independently passed by C0 terminal-status.md at ac3fb702850ee72de56b0bdd9f344ddfc7868883. Use its proved fan dichotomy at exactly its scope:

For an actual non-affine Keller pair P,Q, either the ORIGINAL pair is triangular in the coordinate axes (up to exchanges and constants), or on every strictly positive weight the leading Jacobian vanishes and the ratio deg_w(Q)/deg_w(P) is independent of w. The latter ratio equals e/d, where d=deg P and e=deg Q.

In the triangular case one component has ordinary degree one and ordinary leading cancellation exists. Work henceforth in the other case. Write g=gcd(d,e), r=d/g, s=e/g. The genuine no-cancellation case has r,s>1; exchange P,Q to arrange s>r. Their coprimality does NOT make either one equal to one.

## 1. One scalar relation on the whole fan

For a weight w let A_w=in_w(P), B_w=in_w(Q). Then

    B_w^r = C A_w^s                                      (1)

for one C in C*, independent of w.

Proof. On an open cone the initial forms are monomials, and the exponent vectors are proportional with the fixed ratio s/r. Their coefficient ratio defines C on that cone. On a wall, the leading Jacobian is zero. The weighted Euler vector field gives

    r A_w dB_w = s B_w dA_w,

hence d(B_w^r/A_w^s)=0 in C(x,y). A rational function with both partial derivatives zero over C is constant. Refining (1) on that wall to either adjacent cone shows that its C is the same as both neighboring cone constants. The positive fan is finite and connected; propagation proves the assertion for every wall and open cone. Rational weights suffice to verify the polynomial wall identities; an irrational weight in an open cone has the same monomials. No valuation or source substitution is introduced.

## 2. The local roots glue without a root-of-unity ambiguity

Fix beta in C* with beta^r=C. There is a UNIQUE polynomial H_w such that

    A_w=H_w^r, B_w=beta H_w^s.                          (2)

Indeed UFD applied to (1), with gcd(r,s)=1, makes each irreducible multiplicity in A_w divisible by r and the corresponding multiplicity in B_w divisible by s. Choose an r-th root of the scalar of A_w and adjust it by an r-th root of unity to achieve the second equality; this is possible since exponentiation by s permutes the r-th roots of unity. Uniqueness follows because a ratio satisfying both its r-th and s-th powers equal to one equals one.

For every face and every refinement to a neighboring vertex, (2) and uniqueness imply that the initial part of H_w is the corresponding vertex root. Thus coefficients agree at shared vertices. In two variables distinct positive exposed edges meet only at such vertices, so the local roots have consistent coefficients on their overlaps.

Let H_+ be the polynomial whose support is the union of the supports of these finitely many H_w, using each coefficient once. Then

    in_w(P)=in_w(H_+)^r,
    in_w(Q)=beta in_w(H_+)^s                            (3)

for EVERY strictly positive weight w, and deg H_+=g.

Here is the support check. Newton polytopes of a nonzero polynomial power satisfy NP(H_w^r)=r NP(H_w). Hence NP(H_w)=(1/r) NP(A_w), contained in (1/r) NP(P). No term contributed from another face can exceed the required support value deg_w(P)/r. Any term on the same supporting line belongs to that exposed face; the matching coefficient is fixed by (2) and the overlap compatibility. Therefore in_w(H_+)=H_w. This proves (3), including the total-degree wall or cone.

This constructs a polynomial boundary root, NOT a polynomial coordinate, NOT a mate for H_+, and NOT an allowed operation extracting roots of P.

## 3. All remaining data lie strictly below every positive face

Define actual polynomials

    U=P-H_+^r, V=Q-beta H_+^s.

For every w>0,

    deg_w U < r deg_w H_+,
    deg_w V < s deg_w H_+;                              (4)

the zero polynomial is permitted with degree minus infinity. These inequalities are literal finite support constraints, not just a single-face approximation.

With H=H_+, direct bilinearity gives the EXACT identity

    J(P,Q)=H^(r-1) J(H, r V-beta s H^(s-r) U)+J(U,V).   (5)

Thus the original Keller equation is equivalent, in these data, to

    H^(r-1) J(H, r V-beta s H^(s-r) U)+J(U,V)=kappa.    (6)

In particular J(U,V)=kappa modulo H^(r-1). The mixed bracket J(U,V) cannot be discarded. Its being a unit modulo H does not make it constant in C[x,y].

## 4. Exact control against boundary-only divisibility

Take H=x^2*y^3, r=2, s=3, beta=1,

    P=H^2+x,
    Q=H^3+(3/2)H*x.

Every positive weight has initial pair (H^2,H^3), since the displayed top exponents strictly dominate all lower exponents. Thus (1)-(4) hold on the ENTIRE positive fan and there is no cancellable power relation at ANY positive weight. Here 2V-3HU=0, so (5) reduces to

    J(P,Q)=J(x,(3/2)H*x)=(9/2)x^3*y^2,

which is not a nonzero constant. This is NOT a Keller falsifier. It proves that coherent common roots, compatible wall constants, strict lower supports, and the first linear cancellation can all coexist with r=2,s=3. The missing information is precisely the remaining full nonlinear equation (6).

The prediction was committed in 00-frontier.md before exact computation. The forthcoming checker compares (5) with direct native differentiation; finite controls do not prove universal existence.
