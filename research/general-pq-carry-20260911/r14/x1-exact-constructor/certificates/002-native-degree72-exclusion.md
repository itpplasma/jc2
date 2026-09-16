# Exact native degree-72 sparse-source exclusion

Evidence: AUTHOR-PROOF, independently checked arithmetic implementations,
NOT an independent-author review or controller promotion.
Sources/initial compiler: commit 0a30b67dedfc14a4693a735e9e3bb09c83c3ce8e.

## Precisely quantified sector

Let lambda,mu be arbitrary complex numbers and set

    P=x+lambda*x^16*y^56+mu*x^8*y^20.

Let Q be ANY polynomial supported in [0,24]x[0,84], with all 2125
coefficients q_ij retained. No Q coefficient, source point, endpoint,
or leading coefficient is normalized. The assertion is:

> J(P,Q)=1 implies lambda=mu=0 and Q=y+g(x), deg(g)<=24.

Consequently there is no Keller collision in this entire sector, and all
its Keller points have the four polynomial inverse identities. This is
NOT exclusion of all maps of degree (72,108), nor a claim that these sparse
P-data are a complete/admissible H6 corner record. It is a raw native
fallback sector, which needs no reduction theorem for its validity.

Native degree P is 72 when lambda!=0, 28 when lambda=0,mu!=0, and 1 when
both vanish. Q has native degree CAP 108, not necessarily degree 108.
The first term lies at the (16,56) corner of the measured (8,28) rectangle;
the second lies strictly below it. Neither is an R13 rational seed.

## Literal coefficient ideal and two exact certificates

Work first over Q[lambda,mu,(q_ij)]. Put

    E_ab = [x^a y^b](J(P,Q)-1),
    I = (ALL E_ab).

Every q outside the stated support is identically zero. Direct coefficient
multiplication gives the following identities in this literal polynomial ring:

    E_30,112 - (24/19)lambda E_15,56
      + (3264/703)lambda*mu E_8,36
      - (22272/703)lambda*mu^2 E_1,16
      + (384/19)lambda^2 E_0,0
        = -(384/19)lambda^2.                         (1)

    E_28,80 - (68/61)mu E_21,60
      + (3264/2501)mu^2 E_14,40
      + (328/25)lambda E_13,24
      - (4352/2501)mu^3 E_7,20
      + (233088/1525)lambda*mu E_6,4
      + (34816/2501)mu^4 E_0,0
        = -(34816/2501)mu^4.                         (2)

Thus lambda^2 and mu^4 belong to I, WITHOUT inverting either parameter.
These identities retain nilpotents and survive every Q-algebra base change.
The independent verifier checks each identity against ALL 2125 columns,
not just a selected row prefix. A certificate supported on five/seven rows
is valid because every omitted row has zero cofactor, not because any
Jacobian constraint was dropped from the incidence system.

At complex points, (1)-(2) force lambda=mu=0. Then P=x and the full Jacobian
identity is Q_y=1, whence Q=y+g(x), deg(g)<=24. The free coefficients of g
remain arbitrary. For target variables r,s the inverse is

    g1(r,s)=r,  g2(r,s)=s-g(r).

The four compositions are respectively x, y, r, s. Thus this component
cannot have a collision. In particular no illicit affine normalization of
collision points was used. The full family is empty after adding
P(a)=P(b), Q(a)=Q(b), u(a1-b1)+v(a2-b2)=1.

Only this last point-set inference uses that the coefficients lie in C;
the literal polynomial identities (1)-(2) do not replace a module by its
fibres. A scheme-level unit certificate for the collision extension can
also be transported through the finite nilpotent parameter ideal; that
additional construction is not needed for the displayed complex theorem.

## Complete linear elimination and reconstruction

On a monomial x^k y^l, each source term c*x^i*y^j contributes

    c*(i*l-j*k)*x^(i+k-1)*y^(j+l-1).

The source term x gives the rational derivative pivot l on q_kl in row
(k,l-1). All other source terms have x exponent at least two and therefore
involve strictly smaller Q x exponents in that row. In increasing k,
solve every q_kl with l>=1 by its nonzero INTEGER pivot, substituting into
EVERY later equation. Every q_k0 is retained. This is a polynomial graph
isomorphism, not elimination over a parameter fraction field.

For this input, the full matrix has 4341 rows and 6324 nonzero entries.
There are 2100 derivative pivots, 25 retained constant modes, 2241 remaining
coefficient rows (including 2168 identically zero rows), and 73 nonzero
remaining equations. Their parameter/constant degrees are:

    degree 2:23, degree 3:31, degree 4:18, degree 5:1.

Including the two parameters and six collision variables, the count drops
from 2133 variables to 33. There are 4344 original equations, or 2244 after
the graph substitutions when all zero rows are retained. The two transformed
rows (30,112) and (28,80) are precisely the scalar right sides of (1)-(2).
No guessed minor, coefficient-generic branch, or source prefix is used.

`compiler/degree72-mate-compiled.json` is generated reproducibly and records
EVERY reconstructed coefficient and EVERY remaining Jacobian row, including
zeros. Its sha256 and all executable input digests are in run-002.json.

## Reproduction and next mathematical step

    python verifier/test_mate.py
    python verifier/dual_independent.py certificates/degree72-duals.json

Both commands exit 0. The second needs only Python's standard library.
The zero-parameter component is tested at an exact Q(sqrt(2)) point by both
native evaluators, including all four inverse identities.

The observed coefficient recurrence suggests an unbounded exclusion for
P=x+x^a f(y), and more generally for a uniquely dominant Newton slope among
x^r f_r(y). That proposed extension requires a proof; finite certificates
(1)-(2) alone do not prove it. Nor does such an extension cover an arbitrary
native P, which can contain x^0 and further x^1 terms.
