# A common odd centre forces a marked ambient presentation

22 September 2026. AUTHOR-PROOF, independent review required. The controller
supplied base `4bf6992e`; no authoritative state or Git state was changed.

The joint quadratic theorem leaves an embedded pair of coprime almost-square
polynomials on its actual branch line. Large degrees alone do not obstruct
such an embedding. The theorem below excludes the entire class in which
both branch polynomials are odd after subtracting their values at one common
centre. Its conclusion is an actual presentation of a marked component in
the original plane. A common odd centre is an additional hypothesis; it is
not supplied by the joint quadratic theorem or by the Keller source.

## The marked statement

Let `B=C[x,y]`, let `v=y^2`, and suppose

    C[c1,c2] = C[x,v]  inside B.

Thus `(c1,c2)` is a coordinate pair on the quotient plane. On the original
fixed line put `b_i(z)=c_i(z,0)`. Assume

    C[b1,b2]=C[z],       gcd(b1,b2)=1,
    b_i(z)=lambda_i (z-a_i) h_i(z)^2,

where `lambda_i!=0`, `h_i` is squarefree, and `h_i(a_i)!=0`. Constant `h_i`
are allowed in the algebraic statement. Suppose there is `z0 in C` such
that, for both indices,

    b_i(z0+z)-b_i(z0) is odd in z.                         (1)

Then, for at least one of the two original marked equations `c_i=0`,
there are polynomial coordinates `X,Y` of the original plane in which

    c_i=0  is  Y^2=X H(X)^2,                              (2)

with `H` squarefree and `H(0)!=0`. In particular `X` has restriction
degree two on the normalization of this component.

More precisely, the conclusion holds for any index `i` for which the
polynomial in (1) is odd and `b_i(z0)!=0`; no parity condition on the other
branch polynomial is then necessary. Coprimality guarantees at least one
such index under the common-centre hypothesis.

For the immersed nodal degree-six source profile, both components have
intrinsic nodes. If the selected component is `C1`, its degree-two ambient
projection contradicts the reviewed Lemma T. If it is `C2`, (2) supplies
the exact hypothesis of the reviewed all-genus section consumer. Therefore
the actual degree-six profile has no common odd centre (1).

## An odd almost-square with nonzero central value is Chebyshev

Translate `z0` to zero and write one of the selected polynomials as

    b(z)=A(z)+c=lambda (z-a)h(z)^2,
    A(-z)=-A(z),       c=b(0)!=0.

In particular `a!=0`. Reflection of the displayed factorization gives

    A(z)-c=lambda (z+a)h(-z)^2.

Consequently, with `K=lambda h(z)h(-z)`,

    A(z)^2-(z^2-a^2)K(z)^2=c^2.                          (3)

The quadratic algebra

    C[z,w]/(w^2-z^2+a^2)

is `C[u,u^-1]`, under

    z=(a/2)(u+u^-1),  w=(a/2)(u-u^-1).

Equation (3) makes `A+Kw` a unit. The units of this Laurent polynomial
ring are `eta*u^N`, where `eta!=0` and `N` is an integer. The involution
`w -> -w` sends `u -> u^-1`; comparison with the norm (3) gives
`eta^2=c^2`. Hence

    A(z)=(eta/2)(u^N+u^-N)=eta T_n(z/a),  n=abs(N)>0,     (4)

where the Chebyshev polynomial is defined by
`T_n((u+u^-1)/2)=(u^n+u^-n)/2`. Here `n=deg b` is odd. Thus `b` is an
affine change of a Chebyshev polynomial, on both its source and target.
The proof uses the exact quadratic norm, not a finite Pell search.

## Every embedding partner of a Chebyshev polynomial has an affine remainder

Let `T=T_n(z)`, `n>1`, and let `q in C[z]` satisfy

    C[T,q]=C[z].

Then there is `Q in C[Z]` such that

    q(z)-Q(T(z))=alpha*z+beta,  alpha!=0.                 (5)

The same assertion holds after affine changes of the input or output of
`T`. The degree-one case is immediate.

We use the exact Abhyankar--Moh degree theorem: the degrees of two
nonconstant polynomials generating `C[z]` divide one another. The primary
statement and its proof were read in Garcia Barroso--Ploski,
*An approach to plane algebroid branches*,
[arXiv:1208.0913v1](https://arxiv.org/pdf/1208.0913v1), Theorem 6.9,
PDF page 24 / printed page 24. Its characteristic condition is automatic
over `C`; its embedding hypothesis is the displayed ring equality.

First assume `0<d=deg q<n`. Then `d` divides `n`; put `k=n/d>=2`.
Repeated leading-term cancellation of `T` by powers of `q` terminates with

    T=P(q)+r,     deg r<d,     deg P=k.                  (6)

At each intermediate stage the two polynomials still generate `C[z]`.
Whenever the remainder has degree at least `d`, its degree is a multiple
of `d`, so the next cancellation is lawful. If a constant remainder were
reached with `d>1`, the ring equality would already fail.

Normalize `q` to be monic. If `L_n` is the leading coefficient of `T_n`,
(6) gives

    deg(T_n/L_n-q^k)<=n-d.                              (7)

There is at most one monic degree-`d` polynomial satisfying (7), modulo an
additive constant. Indeed, if monic `q1,q2` differed first in degree
`e` with `1<=e<d`, then

    deg(q1^k-q2^k)=(k-1)d+e>n-d,

contradicting (7). The polynomial `T_d/L_d` satisfies (7), because

    T_n=T_k(T_d),

as follows directly from the defining Laurent identity. Thus
`q=A*T_d+B`. This makes `T_n` a polynomial in `q`, so the ring equality
forces `d=1`.

For arbitrary `q`, cancel powers of `T` until a remainder of degree below
`n` is reached. Abhyankar--Moh again supplies each required divisibility.
The remainder cannot be constant, and the preceding paragraph makes it
affine. This proves (5). No bound on `n` or on `deg q` was used.

## The rectifier preserves the branch equation and lifts

Select the index from (4), and write `i` for it and `j` for the other
index. Formula (5), including affine changes, gives

    b_j-Q(b_i)=ell(z),   ell(z)=alpha*z+beta, alpha!=0.

These equations refer to the original marked polynomials. In their
quotient ring define

    U=c_j-Q(c_i),
    H0(U)=b_i((U-beta)/alpha),
    V=c_i-H0(U).

The pair `(U,V)` is a polynomial coordinate pair of `C[c1,c2]=C[x,v]`:
first use the triangular change `(c_i,c_j)->(c_i,U)`, exchange the entries,
and subtract `H0(U)` from the second entry. Its restriction to `v=0` is

    U=ell(x),   V=0.

Since `V` is a coordinate polynomial, it is irreducible. Since `V(x,0)=0`,
the prime polynomial `v` divides it. Therefore

    V=gamma*v,   gamma in C*.                           (8)

The automorphism `(U,V)` now implies `C[U,v]=C[x,v]`. Its Jacobian is
constant, so `U_x` is a nonzero constant; equivalently

    U=alpha*x+E(v)

for a polynomial `E`. Consequently

    X=U(x,y^2),   Y=sqrt(gamma)*y                        (9)

is an actual polynomial automorphism of the original plane. Its inverse
is obtained by scaling `Y` and then subtracting `E(y^2)` from `X`.
In these coordinates the selected original equation is

    c_i=H0(X)+Y^2.

The factorization of `b_i` is preserved by the affine substitution defining
`H0`. Translate its one simple root to zero and scale `Y`; this gives
(2), with the required squarefreeness and nonzero value at zero.

The preliminary quotient shears were algebraic steps for constructing
`U,V`. The lift is justified by (8), and (9) displays it. At no point was
an arbitrary quotient shear treated as an original-plane automorphism,
nor was an axis label exchanged in the source consumer.

## Original-source application and boundary

The geometric entrance is the joint quadratic packet
`../mu6-joint-quadratic/proof.md`, frozen at SHA256
`a5a660541fbb4f13fbc3ae3cb150dd15429bedff8af919e7b2760b28abd1c0f1`.
The present algebraic theorem starts from its literal reflection-coordinate
ring and joint branch-polynomial conditions. It does not require a lift of
the reflection to the degree-six source or its finite normalization.

For an actual source, postcompose that same Keller map with (9) and the
final affine coordinate changes. The degree, constant Jacobian, component
labels, nodal geometry, and mutual intersections transport. If the selected
component is `C1`, its projection degree two contradicts the reviewed
profile-specific lower bound of six. If it is `C2`, apply
`../mu6-hyperelliptic-sections/proof.md`, SHA256
`4c88514a96c92f8c37b5493c41a98c6bf9f18ec733dd6bdb9d6ba4de8b6d32cf`,
at the scope of its `review-luna/review.md`, SHA256
`599fcffda1de2a6c5c837197bd310f65b6bb743a1ed34bf4c1adf1748aff311c`.
That consumer covers every positive node count in the actual presentation
(2). It supplies the contradiction in the second case.

Thus common-centre odd constructions cannot produce a surviving marked
degree-six target configuration, regardless of the degrees of their Pell
polynomials or quotient automorphism. The remaining joint problem permits
branch polynomials without this common centre. The theorem does not force
that symmetry, bound arbitrary Jung words, or exclude the full profile.

## Exact controls

The companion checker uses exact arithmetic over `Q(sqrt(3))` and `Q`.
It checks the original marked `(6,9)` control against the displayed lift,
exhibits a nonembedding mutation with explicit colliding parameters, and
checks actual polynomial inverses for positive Chebyshev embedding pairs.
These checks are independent examples, not a proof of the universal claim.

The reviewed control has

    R(x)=4x^3-4x,  P(u)=u^3-2u,  k=8/(3sqrt(3)),
    v=y^2-R(x),   c1=x-P(v),   c2=v-k.

Here `b1` is odd with central value zero, whereas

    b2=-k*(T_3(z/(2/sqrt(3)))+1).

The theorem selects `C2` and recovers its standard nodal cubic. It leaves
the nonstandard `(6,9)` embedding of `C1` intact. In particular, the
condition that the selected central value be nonzero cannot be removed:
`b1` is odd, but the reviewed ambient control proves that no coordinate has
restriction degree below six on `C1`.

For the embedding mutation take

    b1=T_9(z)+1,   b2=T_3(z)-1.

Both have the required coprime almost-square factorizations and a common
odd centre. However, both factor through `T_3`; at `z=0` and
`z=sqrt(3)/2` they have the identical value `(1,-1)`. Their ring is
`C[T_3]`, so this mutation is outside the embedding hypothesis. It does
not become admissible merely because the degrees divide.

Independent review should reconstruct the quadratic-unit classification,
the affine-remainder lemma including composite `n`, the irreducibility
step (8), and the transport of the original marked component. There is no
claim of an independent review in this packet.
