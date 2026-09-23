# Independent Luna review: G44 upper-root shear and polynomial inversion

**Verdict: INDEPENDENT-PASS-WITH-SCOPE (IPWS)** for the stated conditional
polynomial reduction. I found no invalid bridge in the eta-initial-form
transfer, the Corollary 7.4 propagation, or the reciprocal substitution. The
result remains conditional on the separately frozen G44 original-edge
theorem and its exact common TD/T chart hypotheses. It is a necessary
polynomial presentation, not an exclusion or a Keller pair on the new plane.

## Frozen inputs and provenance

I reviewed `proof.md` at SHA-256
`0233b4666d06241cae4d8bb55ec81e361bb4afd2c87a1e573f58cc981a7958cb`, against
base commit `9a1d5c937df1c6ef7fab93ac37c5d21e8663d9d5` and patch SHA-256
`0047d3b960d2618c7e071caac67a704e156de3994148c707f7e6fc085c629b08`.
The proof-file, candidate-patch, and original-frame dependency digests match
the consumer freeze manifest. The original-frame proof and its freeze
manifest also match the dependency hashes listed there. I checked GGV
arXiv:1401.1784v3 Theorem 2.6 and Corollary 7.4 directly, and GGHV
arXiv:2204.14178v1 Theorem 5.1 / Corollary 5.7 for the stated consumer
scope.

## Eta initial forms and auxiliary transfer

For eta=(-1,4), the weights of X and Y are -1 and 4, whereas the shear
correction beta X^-2 has weight 2. In a Laurent polynomial, replacing each
Y by Y+beta X^-2 therefore changes every monomial only by terms of strictly
lower eta-weight. Thus the eta initial form is preserved for every nonzero
element of C[X,X^-1,Y], even when distinct initial monomials occur. The
shear is an automorphism of L(1), with Jacobian one, so it also preserves
the constant bracket.

The original-edge packet supplies the polynomial auxiliary F and certificate
G0 in C[P,Q]. Applying the shear to that certificate preserves the eta
initial forms of P and G0 and their bracket, so the quotient expression in
GGV Theorem 2.6(2.7) yields the same F for the sheared pair. This closes the
otherwise invalid shortcut of inferring polynomiality from an arbitrary
Laurent solution. The original packet's stated endpoint (9,3) gives the
Corollary 7.4 factor 3/11 of (33,11), as required.

The transformed pair retains the ordinary and Y-degree ratios 2:3: the
correction has ordinary degree -2, strictly below that of Y. It remains in
L(1), with nonnegative Y-exponents, and has nonzero constant bracket.
The eta direction is a genuine direction of the transformed P, its value
there is positive, and the divided start condition is unchanged. These are
the needed Corollary 7.4 entrances.

## Positive interval and impossible intermediate root

The transformed upper face at nu=(1,-2) is c X^66 Y^22. Its eta-value is
22. If v_(1,-3)(H)>0, the finite support must leave its nu-maximizing
vertex before omega=(1,-3); a first intervening support edge has a normal
theta=(rho,sigma) strictly between those directions. The support value at
T=(66,22) is positive at both eta and theta, hence positive throughout
the intervening angular interval. In particular theta lies in the
positive-valuation part used to define the interval in Proposition 7.3.
That proposition's continued directions are in V and are controlled by
positive valuation; they need not themselves lie in V>0 (which is the
separate condition rho+sigma>0 used for the initial Theorem 2.6 entrance).
This distinction validates use of Corollary 7.4 at a theta with negative
coordinate sum.

Corollary 7.4 gives ell_theta(H)=K^22 for a theta-homogeneous Laurent K.
The endpoint T of H corresponds to (3,1) for K. Since rho>0, a fixed
Y-degree permits only one X exponent; since the edge has another endpoint,
K=aX^3Y+bX^k with ab nonzero and integer k. Equal theta-weights give
k=3+sigma/rho. The strict slope range -3<sigma/rho<-2 forces 0<k<1,
impossible for integral k. The contradiction proves v_(1,-3)(H)=0.
For Q the endpoint is (99,33), the propagated power is 33, and the same
argument yields the same contradiction. The use of the unique maximizing
vertex, rather than an assumed source-axis monomial, is sound here.

## Reciprocal polynomiality, bracket, and leading forms

For every monomial X^aY^b in either sheared output, b>=0 and the proved
valuation equality gives a-3b<=0. Under psi, it becomes
x^(3b-a)y^b, so both exponents are nonnegative. Distinct exponent pairs
remain distinct under this injective exponent map; no cancellation can
alter the degree computation. The Jacobian determinant of
(psi(X),psi(Y))=(x^-1,x^3y) is -x, and therefore the new bracket is
-kappa*x, with kappa the nonzero original constant (up to the coordinate
swap sign already absorbed in its notation). This is explicitly not a
constant-Jacobian pair on the new affine plane.

The new total degree of x^(3b-a)y^b is 4b-a, exactly its eta-value before
psi. Hence the eta values give degrees 22 and 33. Applying psi to the
displayed lower faces gives
x^16 y^6 (x^-1 y-alpha)^16 = y^6(y-alpha*x)^16,
and its cube analogue y^9(y-alpha*x)^24. The stated ordinary top forms
follow from the original lower-edge terms; their coefficients are nonzero.

## Consumer and scope limits

Theorem 5.1 requires four specified face endpoints in its two directions,
including the vertical segments ending at (0,18) and (0,27). The present
ordinary top forms and their further shear do not establish those full
Newton support conditions. Corollary 5.7 likewise cannot be inferred from
the displayed faces. The packet correctly leaves the exclusion consumer
open and does not claim a further normalization theorem.

The reviewed implication is therefore only: conditional on the original
G44 edge packet and its carrier, both outputs admit the asserted polynomial
presentation with bracket proportional to x and the stated degrees and top
forms. It supplies no unrestricted row-8c result, no admission of that
carrier for arbitrary sources, and no dimension-free argument; it does not
prove the hostile three-dimensional control invertible.
