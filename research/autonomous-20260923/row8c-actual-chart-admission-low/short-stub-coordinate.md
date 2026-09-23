# A global coordinate and E1 degree bound from the short boundary stub

23 September 2026. AUTHOR-PROOF; fresh independent review required.
Owner: row8c_actual_chart_admission_low. This extends neither the frozen
singleton proof nor its review inputs by alteration; it is a separate claim.

## Statement and source

Let S be a smooth projective completion of the ORIGINAL plane X=A2,
obtained by boundary blowups of P2, with full reduced SNC boundary D.
Suppose D contains M,E1,E2 such that M and E1 are (-1)-curves,
M has only the neighbour E1, and E1 has exactly the neighbours M,E2.
Every other boundary component is retained, with arbitrary branching.

**Statement A (coordinate).** There is a global polynomial coordinate f on X such that the
morphism q:S->P1 defined by |M+E1| restricts to f:X->A1, with
q^-1(infinity)=M+E1 as a reduced divisor. E2 is its unique horizontal
boundary component and is a section. In particular v_E1(f)=-1.

**Statement B (degree transfer).** Suppose also that omega is the original nonzero constant affine volume
form and ord_M(omega)=2 (the reviewed e=3 missing-prime input).
There is a complementary GLOBAL polynomial coordinate u, obtained from
any complement to f by a polynomial shear, and constants a,b in C, such
that the rational function

    lambda = f^3 u - a f^2 - b f

has valuation zero and transcendental residue at E1. In these actual
coordinates, for every nonzero S0 in C[f,u], r=deg_u(S0), and p>=0,

    v_E1(S0)>=-p  implies  deg(S0)<=p+4r.

No E3 or N hypothesis, removal of a side branch, target-node adjacency,
or monomial claim v_E1(u)=3 is required. When p_E1(P)=2, this gives
the same input deg P<=2+4 deg_u P used by the reviewed degree-transfer
consumer. It does not produce the short stub from an abstract row-8c
cover, and does not supply the N-specific pole inequalities.

## The pencil on the same surface

Put Z=M+E1. Its degrees on M,E1 are both zero and Z²=0. Since Z is a
nodal union of two projective lines in a tree, O_Z(Z) is trivial: a
degree-zero line bundle on each line can be trivialized compatibly at
their unique node. Rationality of S gives H1(S,O_S)=0. The exact sequence

    0 -> O_S -> O_S(Z) -> O_Z(Z) -> 0

therefore gives h0(O_S(Z))=2 and a section restricting to the constant
one on Z. Together with the section whose zero divisor is Z, it has
no common zero, on Z or off Z. This proves that |Z| is a basepoint-free
pencil and defines q with q^-1(infinity)=Z scheme-theoretically.

The fibres of q are connected. In its Stein factorization, a finite
map of degree d>1 would have either multiple points above infinity,
giving disjoint nonempty pieces of Z, or one point with ramification
degree d, making the whole fibre divisible by d. Connectedness and
reducedness of Z exclude both cases. Thus d=1. Generic smoothness and
adjunction, using K_S.Z=-2, give a smooth connected general fibre of
genus zero, hence P1 over C.

The intersection Z.E2 is one, and Z.C is zero for every other boundary
component C. Thus E2 maps with degree one to P1 and is a section, while
every other boundary component lies in a fibre. This uses full boundary
valence at M,E1 only; all branches at E2 and beyond survive.

## Applying Abhyankar-Moh-Suzuki to the parameter

Because Z is contained in D, the restriction of q to X avoids infinity;
its affine parameter f is therefore an element of O(X)=C[x,y]. Choose
one finite complex value c outside the finitely many vertical boundary
values and outside the singular-fibre locus. The fibre in S is a smooth
P1 and meets D exactly once, at its section E2. Its affine part is
therefore a closed embedded A1 in the ORIGINAL X. This affine fibre is
scheme-theoretically reduced and irreducible, so its ideal is (f-c).

The characteristic-zero Abhyankar-Moh-Suzuki embedding theorem, in the
same scope used by the reviewed NQ reconstruction, makes this embedded
line a coordinate line. Hence its ideal is also (g) for a polynomial
coordinate g of C[x,y]. Equality of the two principal ideals implies
f-c=t g for a unit t in C[x,y], necessarily a nonzero complex constant.
Thus f itself is a polynomial coordinate. This argument uses ONE general
closed complex fibre; it does not assume that every fibre was A1, nor
apply an embedding theorem over C(f). Afterward, all finite affine
fibres are indeed coordinate lines.

No contraction or replacement of X has occurred. Choose a polynomial
complement u0 with C[x,y]=C[f,u0]. The forms df wedge du0 and omega differ
by a nonzero constant, since polynomial coordinate changes have constant
nonzero Jacobian.

## The E1 valuation with arbitrary lower coefficients

The divisor of omega has support on D. Adjunction at M, whose unique
neighbour is E1, gives -2+ord_E1(omega)=-1. Thus ord_E1(omega)=1.
Set z=1/f. The reduced infinity fibre gives v_E1(z)=1, so z is a
uniformizer at the generic point of E1. Choose a rational parameter w
on E1 and a local lift. In the completed discrete valuation field,
u0 has a Laurent expansion

    u0 = sum_(j>=j0) c_j(w) z^j,  c_j(w) in C(w).

The pair z,w gives local parameters at the generic point. Consequently

    df wedge du0 = -z^-2 (partial_w u0) dz wedge dw.

Its order is one. Hence the first nonconstant coefficient c_j(w) occurs
exactly at j=3: every coefficient with j<3 is constant, and c_3(w) is
nonconstant. Here characteristic zero ensures that a rational function
with zero derivative is constant.

Subtract the finite polynomial sum of terms c_j f^(-j) with j<=0
from u0, obtaining a GLOBAL complementary coordinate u. Put a=c_1 and
b=c_2, taking absent coefficients as zero. The exact rational function
lambda=f^3u-a f^2-b f has residue c_3(w), which is transcendental over C.
Thus its valuation is zero. In particular no numerical value is imposed
on v_E1(u), which can be one, two, or three according to a,b.

For a Laurent polynomial in f and lambda, different powers of the
transcendental residue cannot cancel its leading z coefficient. This
justifies computing E1 order from its coefficients without asserting
any special initial ray for the original coordinate u0.

## Degree transfer

Substitute the EXACT rational identity

    u = f^-3 lambda + a f^-1 + b f^-2

into S0, giving sum_(j=0)^r b_j(f) lambda^j with Laurent-polynomial
coefficients b_j. The hypothesis v_E1(S0)>=-p and residue independence
imply that the largest f exponent of each b_j is at most p. Substitute
back lambda=f^3u-a f^2-b f. For Laurent monomials assign total weight
i+k to f^i u^k, allowing negative i. Each resulting summand has weight
at most p+4j, hence at most p+4r. Since the final expression S0 is
polynomial, this is its ordinary total-degree bound. The degree is
measured in the normalized global coordinates f,u, not in a prior frame.

## Scope and controls

The reviewed actual-source interface supplies S,D but not this short
stub. The theorem is a new conditional source admission, not an
unrestricted row-8c or JC2 exclusion. The original polynomial Keller
pair remains the same morphism on X, expressed in global coordinates;
there is no target descent to verify because S was not modified.

The bb2 Jacobian-zero model has the short stub and is compatible with
the coordinate conclusion. Its dependent outputs supply no Keller
exclusion. The earlier free boundary blowup at E2 also preserves the
short stub and is allowed here. The argument uses a rational pencil on
a smooth SURFACE, adjunction on boundary curves, and the plane A1
embedding theorem. It gives no invertibility assertion for the
three-dimensional normalization control.

Source dependencies: C/201 actual Keller source interface and C/202
review; bb3-r8c-keller-leading-forms/review-opus/review.md section 2 for
the AMS input; row8c-pole-degree-transfer/proof.md section 1 for the
consumer, whose conclusion is re-derived here on the shorter entrance.
The proof is mathematical; the following exact calculation is only a
model calibration. Independent mathematical review is owed.

## Exact blowup-model calibration

Use the explicit bb2 compactification of the original plane, with
y'=f^5 u0+beta(f), where
beta=f^8+f^4+2f^3+3f^2+4f+5. Its E1 chart is f=z^-1,
u0=z^3 lambda-z^5 beta(z^-1). The polynomial shear u=u0+f^3 gives

    u=-z-2z^2+(lambda-3)z^3-4z^4-5z^5.

Direct coordinate differentiation gives df wedge du=-z dz wedge dlambda.
Blowing up the free point z=0,lambda=7, with lambda=7+zt, gives
df wedge du=-z^2 dz wedge dt, so the new M has order two. This is the
actual free blowup producing M in bb2, not an invented weighted ray.
The normalized rational parameter is exactly
f^3u+f^2+2f=lambda-3-4z-5z^2, with transcendental residue lambda-3.

The accompanying `check_short_stub_model.py` directly substitutes these
arcs and differentiates both volume forms, independently of the abstract
pencil construction. It passed six exact polynomial cases in 0.13 seconds
(exit zero; internal 120-second limit). In particular
S0=f^2(f^3u+f^2+2f)^3 has E1 valuation -2, u-degree three and total degree
14, attaining the bound 2+4*3. The calculation tests the positive-power
shear, the nonzero a,b terms and a sharp degree example. It is not evidence
that an arbitrary actual row-8c source supplies the short stub.
