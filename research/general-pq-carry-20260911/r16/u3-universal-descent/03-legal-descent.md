# Positive weights admit an ordinary-degree descent invariant

Date: 2026-09-16. Status: AUTHOR-PROOF; independent review pending. No historical-priority claim. Universal divisibility remains OPEN.

This supplements, and does not replace, 03-legal-descent-and-termination.md from the concurrent U3 return at 37655a543d261b321dd391a0781c17f41e774f79.

## Theorem PW

Let P,Q in C[x,y], J(P,Q)=kappa!=0, and deg(P)+deg(Q)>2. Let omega=(a,b) have BOTH entries strictly positive. Suppose

    in_omega(Q)=c in_omega(P)^m, c!=0, m>=1 an integer.

Then the SAME triangular target move satisfies

    deg(Q-c P^m)<deg(Q)

in ORDINARY TOTAL DEGREE. The symmetric assertion holds with P,Q exchanged. No source-coordinate change is required.

Thus successful positive-weight cancellations, even chosen with different positive weights at different steps, strictly decrease the single integer deg(P)+deg(Q). This does not assert existence of a successful cancellation.

## Proof

Use the finite common normal fan of the two Newton polygons restricted to the positive quadrant. In every open cone, both initial forms are single monomials. Write their exponent vectors v and w. If det(v,w)!=0, their bracket is nonzero and is the unique highest-weight Jacobian term. Since the Jacobian is a nonzero constant, v+w=(1,1). The initial monomials are therefore x and y, in some order.

Take a weight in that open cone with unequal entries. If a>b, the coordinate whose initial monomial is y is beta*y+constant: no x monomial or higher y power has weight at most b. The other coordinate is alpha*x+f(y). For a<b the roles reverse. Hence existence of such a cone makes the ORIGINAL pair triangular in the coordinate axes (allowing exchanges and constants).

For such a triangular pair, say (alpha*x+f(y),beta*y+gamma), the non-affine assumption means d=deg(f)>=2. A common-power cancellation in a positive weight is possible only by cancelling the y^d leading term of the nonlinear coordinate against the d-th power of the linear coordinate. Its coefficient is the same ordinary-leading coefficient. The remaining total degree is smaller. This proves the triangular case.

Otherwise det(v,w)=0 in every open cone. Because neither leading monomial is constant at a positive weight, the support-function ratio

    deg_omega(Q)/deg_omega(P)

is constant on each cone. The support functions are continuous and strictly positive. Their ratios agree on adjacent walls, so this ratio is constant on the entire positive quadrant. The given power identity makes this constant m, also at weight (1,1).

On every wall the leading Jacobian vanishes. Indeed, if it did not, M+N=a+b for M=deg_omega(P), N=deg_omega(Q). Assume a<=b. Some coordinate contains y and thus has weight at least b; the other has weight at most a and is a nonconstant linear polynomial in x (if a=b both coordinates are affine). The first then has weight exactly b and is beta*y+f(x). This is the triangular case already excluded. This also shows directly why no wall exception is being suppressed.

Let A,B be the initial forms at any such wall, of weights M,mM. Weighted Euler's identity, together with J(A,B)=0, gives in C(x,y)

    A dB=m B dA.

For example, contract the proportional differentials dA,dB with a*x*d/dx+b*y*d/dy; the contractions are M*A and m*M*B. Consequently d(B/A^m)=0, and B=c_omega A^m for a nonzero COMPLEX CONSTANT c_omega.

The coefficient c_omega is constant across the fan: refine a wall identity to either adjacent open cone. The corresponding vertex coefficient of B is c_omega times the m-th power of the vertex coefficient of A on each side. Thus adjacent cone constants agree. Starting at the weight in the hypothesis propagates its given c to weight (1,1). Hence

    in_total(Q)=c in_total(P)^m.

Cancellation strictly lowers ordinary total degree, as claimed. QED.

## Essential boundaries, with exact falsifiers

An affine pair is already terminal and is excluded from PW: P=x+y,Q=y and weight (1,2) allow cancellation without lowering degree below one.

Strict positivity is essential. The GENUINE Keller pair

    P=y+x^2, Q=x+P^2, J(P,Q)=-1

has maximal weights (-2,-1) for omega=(-1,-3). Cancelling P-Q^2 lowers its weight to -3, but raises its ordinary degree from 2 to 8. Thus signed-weight improvement is not automatically a well-founded descent.

The Keller hypothesis is essential. For P=x^3+y,Q=y^2+x and weight (1,4), the same cancellation Q-P^2 lowers weighted degree but raises ordinary degree from 2 to 6; its Jacobian is 6*x^2*y-1, not a unit.

No conclusion is made for arbitrary rational valuations, signed weights, or a sequence inserting nonlinear source automorphisms between cancellations. Their degree costs are not controlled by PW.

## Exact evidence

The continuation checker independently differentiates ten polynomial-automorphism controls and tests all successful cancellations at weights (a,b) with 1<=a,b<=5. There are 216 such non-affine cancellations; all strictly decrease ordinary degree and preserve the exact Jacobian. The affine, signed-weight and non-Keller exceptions above are retained separately. These finite tests are regressions; the all-weight proof is the normal-fan argument above.
