# One-node polynomial curves admit target-coordinate degree descent

22 September 2026. AUTHOR-PROOF; independent review pending. Worker-owned
theorem, not an authoritative status change.

## Claim and source

Let C be an irreducible affine plane curve over C whose normalization is
A1 and whose only affine singularity is one ordinary node. There is a
polynomial automorphism of the ambient plane after which the normalization
has coordinate degrees (2,3). In particular a genuine plane coordinate,
not merely an element of C[C], restricts with degree two.

Consequently the one-node C1 class of
C_20260922_MU6_NONGRAPH_PROFILE_REDUCTION is impossible for its actual
degree-six Keller source. This includes the proposed (6,12)+(2,4) minimum,
without a bound on the original degrees or an embedding-classification
assumption. The conclusion does not exclude C1 with two or more nodes.

External input: E. R. García Barroso and A. Płoski, *An approach to plane
algebroid branches*, [arXiv:1208.0913v1](https://arxiv.org/pdf/1208.0913v1),
Theorem 6.4 and Corollary 6.5, printed pages 22–23 (PDF pages 22–23).
Read depth: the definitions immediately before Theorem 6.4, both statements
and proofs, and the adjacent coordinate-degree application in Theorem 6.9;
also the statement and proof of their approximate-root Theorem 6.2. This
paper gives its own proof, rather than only citing the inequality.

The precise imported consequence is: for a degree-n projective curve with
one branch at infinity of multiplicity n', if the characteristic does not
divide d=gcd(n,n'), the conductor c of that branch satisfies

    c <= (n-1)^2 - (n/d-1)(n-n').                    (AM)

We work in characteristic zero, so permissibility is automatic. No
smoothness assumption on the affine part occurs in this result. We do not
apply its separate embedding-line theorem to a nodal curve.

Project source/review consumed, relative to the controller's starting
main revision 6c96fd02:

- research/unblock-round-20260920/torsion/workers-20260921/RED-mu6-profile/02-result.md,
  SHA256 bab5c1350c7091362e000f73c393491cb8286b9a3c086589efc2765275ea095d;
- the sibling review-luna-20260922/review.md,
  SHA256 9bf96649704cfe3365bd5a7a5e9589c4d61f78554617411ccac24227c718f549.

The relevant reviewed consumer is Lemma T's profile-specific bound on C1
projection degree, with its local tangent-node repair and actual-source
scope. The recalled semigroup classification in that source is not used.

## Degree dichotomy

Write the normalization as t -> (p(t),q(t)), and suppose
0<m=deg(p)<n=deg(q). The parametrization is birational. Its projective
closure has degree n and normalization P1, with exactly one branch at
infinity. To see the last two assertions directly, a generic linear
combination of p,q has n zeros and the normalization is birational; the
only parameter that can map to the line at infinity is t=infinity.

At the point at infinity, local coordinates are p/q and 1/q. Their orders
are n-m and n, respectively, so the multiplicity of the branch is n'=n-m.
Thus d=gcd(n,n')=gcd(m,n).

The genus formula and the conductor formula for a plane branch give

    c = 2 delta_infinity = (n-1)(n-2) - 2,

because the normalization has genus zero and the sole finite node has
delta invariant one. Substitution in (AM) yields

    (n/d-1)m <= n+1.                                (1)

Put m=da and n=db, where gcd(a,b)=1 and 1<=a<b. Equation (1) is

    d(ab-a-b) <= 1.                                 (2)

If a=1, m divides n. Otherwise a>=2 and b>=3. Since
ab-a-b=(a-1)(b-1)-1>=1, (2) forces d=1 and
(a-1)(b-1)=2, hence (a,b)=(2,3). Therefore

    m divides n, or (m,n)=(2,3).                    (3)

This is the entire new arithmetic bridge. In particular (6,9) is
impossible: (AM) gives c<=52, whereas a degree-nine rational curve with
one finite node would have c=54.

## Actual ambient descent

Neither coordinate can be constant: an irreducible reduced plane curve
contained in a coordinate line is that line, and is smooth. Neither can
have degree one: then the other coordinate is a polynomial in that
coordinate, so the curve is a smooth graph. These conclusions remain true
after every polynomial automorphism because the ordinary node persists.

If the two degrees agree, subtract an appropriate nonzero scalar multiple
of one coordinate from the other. This is an invertible linear target
map and strictly lowers their sum. Reorder coordinates as necessary.

For unequal degrees m<n, if (m,n)!=(2,3), equation (3) says n=km. Let A,B
be the leading coefficients of p,q. The triangular target automorphism

    (X,Y) -> (X, Y - (B/A^k) X^k)

has inverse (X,Y)->(X,Y+(B/A^k)X^k), and reduces deg(q) strictly. It fixes
the first coordinate and has determinant one. Reordering and iterating
strictly decreases the positive integer deg(p)+deg(q). The process cannot
reach degree zero or one by the preceding paragraph, so it must terminate
at (2,3). Every step is defined on the whole original target plane.

This argument does not lift a degree-two ring element by assertion. It
constructs a composition of linear and triangular ambient automorphisms;
one of the resulting coordinates has degree two on the original curve.

## Exact first shear for the minimal pair

The (2,4) one-node C2 also gives a direct cheap checkpoint. An affine
change of its normalization parameter and an affine change of X put its
first coordinate at s^2. Its second coordinate has the unique form

    A(s^2) + s(B1 s^2+B0),  deg(A)=2.

Here B1 is nonzero: otherwise B0 nonzero gives a smooth graph in the
second coordinate, and B0=0 fails birationality. The node assumption gives
B0 nonzero as well (otherwise the curve is cuspidal). The actual target
shear and scaling Y -> (Y-A(X))/B1 therefore put C2 in the form

    X=s^2, Y=s(s^2-r), r=-B0/B1 != 0,
    c2(X,Y)=Y^2-X(X-r)^2.

For C1, the first coordinate still has degree six. The finite intersection
number two is invariant under this target automorphism, so c2 restricted
to C1 has degree two. Consequently the new second coordinate has degree
exactly nine: its square must cancel the degree-eighteen leading term of
X(X-r)^2. The resulting (6,9) one-node curve contradicts the preceding
degree dichotomy. Thus the entire minimal target configuration is already
impossible, without assuming it is a nonproper divisor of a Keller map.

## Same-source Keller application

Let F=(P,Q) be the hypothetical original degree-six polynomial Keller map,
and let alpha be the ambient automorphism constructed using C1. Replace F
by alpha o F on the identical source A2. Its Jacobian is still a nonzero
constant. Its field degree is still six because alpha induces an
automorphism of the target function field. Its complete nonproper divisor
is alpha(D): properness over a neighborhood is invariant under a target
isomorphism. The target isomorphism transports the finite normalization,
all retained/missing primes, normal indices and residue degrees. Hence the
profile remains ((2,1),(1,1)). It also preserves ordinary nodes,
immersion, all component incidences, and transverse mutual intersections.

Apply the reviewed profile-specific Lemma T anew to this polynomial Keller
pair and its degree-two coordinate on alpha(C1). Its conclusion is
N1>=6+g in that linear direction, with g>=0. Here N1=2, a contradiction.
The proof does not retain an old pencil genus or pole partition across a
nonlinear target change; it invokes the universal actual-pair consumer on
the new pair. The original source, not a cyclic cover or modified affine
surface, is retained throughout.

## Controls, scope, and review obligations

An explicit one-node positive control is u=t^2, v=t^3-t. The ambient
automorphism (u,v)->(u+v^2, v+(u+v^2)^2) gives a one-node curve of degrees
(6,12). Its inverse shears recover (2,3). Thus high degrees alone do not
exclude a one-node curve; the descent is essential.

The closest hostile control is the reviewed four-node example in the
source packet with degrees (6,9). It is not covered by the theorem: its
finite delta sum is four, and its infinity conductor is 56-8=48, compatible
with (AM)'s bound 52. Dropping the one-node hypothesis changes (1) to
(n/d-1)m<=n-1+2 delta_fin, so the contradiction disappears there.

This is a proof using an exact published inequality, not a bounded search.
Independent review must check the imported inequality and its precise
one-branch/characteristic hypotheses; the projective degree and conductor
adapter; the terminating ambient descent; and the same-source invocation
of Lemma T. No all-genus-zero Keller statement, all-fibres irreducibility
claim, or general nodal-embedding classification is assumed. The whole
mu=6 profile and unrestricted JC2 remain open outside this one-node class.
