# Primitive-projection descent: exact divisor criterion and a whole-source falsifier

27 September 2026. AUTHOR ARGUMENT / SCOPED MECHANISM NO-GO.
Independent mathematical review pending. W16 and JC2 are NOT proved here.
Read base: c9e49635c9af3da050d10cbda992b5d16b9c8fe5.
Consumer: W16_SCOPE_ASSEMBLY. Universal target: U3.
Existing job: W16_GLOBAL/algebra/global-obstruction-descent.

## 0. The attempted closure and the exact outcome

The proposed closure would make the derivative of a primitive polynomial
relation descend to the literal target ring. That consequence would indeed
force the original map to be invertible. The missing premise cannot be
replaced by normality of a different ring, regularity of the source,
constant Jacobian, or a count of checks.

This packet does three things:

* states and proves the precise multiplicity-balanced divisor descent
  criterion on an arbitrary unchanged plane Keller source;
* distinguishes singularities of a primitive projection from ramification
  of the actual Keller map;
* gives a complete polynomial AFFINE THREE-SPACE Keller control, with a
  primitive SOURCE COORDINATE, where that descent fails. In contrast to the
  earlier punctured-plane control, the full source and target here have
  polynomial coordinate rings, only constant units, and no deleted source
  divisor. The dimension is three, not two.

The map in the control is the already published Alpoge example, reproduced
in Tao's exposition [T]. Neither that map nor its noninvertibility is a new
claim of this packet. The primitive-coordinate relation, factorization and
rational fibre below explicitly test the proposed W16 descent inference.
No literature-priority claim is made for these calculations.

The result does NOT refute a plane-specific descent theorem. It rules out
an argument whose premises do not use dimension two. In particular it is
not a plane counterexample, an exclusion of R or B, or a universal source
quantifier removed. No graph, queue, or theorem status is promoted.

Globality contract:
- kind: theorem
- claim: Identify the exact complete-divisor hypothesis sufficient for primitive-relation descent, and falsify its automatic dimension-free production by a complete polynomial Keller source.
- quantifiers: The criterion treats every plane Keller pair and primitive polynomial element with all source factors retained; the falsifier is one exact three-dimensional polynomial map, not a finite-jet model.
- gain: Eliminate an unjustified descent step and distinguish projection self-identification from actual map ramification. The missing dimension-two producer remains explicit.
- failure: A discarded pullback factor or multiplicity, failed irreducibility or field adapter, or transfer of a three-dimensional example to A2 invalidates the stated scope.

## 1. The complete plane source and the primitive derivative

Work over C with

    S=C[x,y], R=C[P,Q] subset S, J(P,Q)=kappa in C*,
    K=Frac R, L=Frac S.

Choose t in S such that L=K(t). A generic constant linear combination of
x and y is possible by the primitive element theorem for the finite
separable extension L/K. No claim about the degree or integrality of t
is made. Let

    H(T,U,V) in C[T,U,V]

be a primitive irreducible relation with H(t,P,Q)=0. Its T-degree is [L:K].
The kernel of C[T,U,V] -> S is the principal prime (H), since its image
R[t] has transcendence degree two. Put

    Delta=H_T(t,P,Q) in S, Delta != 0.

Nonvanishing follows from characteristic-zero separability and minimality.
Differentiating the COMPLETE source identity gives

    H_U(t,P,Q) = -Delta*J(t,Q)/kappa,
    H_V(t,P,Q) = -Delta*J(P,t)/kappa.                (1)

Thus the preimage of Sing(Spec R[t]) under (t,P,Q) is exactly V(Delta).
This is a statement about the primitive HYPERSURFACE. It is not a statement
that the original Keller map has ramification on V(Delta): that map is
etale everywhere on the source.

## 2. Multiplicity balance, including the zero entries

For each irreducible factor h of Delta, let Gamma_h be the closure of its
image under F=(P,Q). Since F is quasi-finite, Gamma_h is an irreducible
curve, with irreducible equation g_h(U,V). Group these curves without
repeating the same target curve.

For each target curve Gamma=g=0 in this list, factor the COMPLETE pullback

    g(P,Q)=c_g product_(j=1..s_g) h_(g,j), c_g in C*.

Every factor occurs once. Indeed at its generic point F is etale and the
generic point of Gamma is regular; the pullback of its reduced local
uniformizer has order one. No retained source factor may be discarded.
Define

    n_(g,j)=ord_(h_(g,j))(Delta),

putting n_(g,j)=0 on every factor not dividing Delta. The criterion is

    (BAL) For each g in this finite list, all n_(g,j) are equal.

PROPOSITION 1. Under the unchanged plane hypotheses,

    (BAL) <=> Delta belongs to R.

Proof. If (BAL) holds, write the common nonnegative multiplicity m_g.
UFD factorization in S gives

    Delta = c product_g g(P,Q)^(m_g), c in C*;        (2)

there are no other factors of Delta by the construction of the list.
This is literal R-membership, without localization, trace, or cover-field
substitution. Conversely factor a target polynomial giving Delta in R;
etaleness makes every corresponding pullback squarefree, so all factors
above each target curve inherit the same exponent. This proves (BAL).
If Delta is already a unit, the empty list satisfies both statements.

PROPOSITION 2. If (BAL) holds, F is a polynomial automorphism.

Proof. Write Delta=G(P,Q) using Proposition 1. Equation (1) is not needed
for this last algebra step: the relation

    H_T(t,P,Q)-G(P,Q)=0

implies H divides H_T-G(U,V). The latter polynomial has strictly smaller
T-degree than H, so it is zero. In characteristic zero H_T independent
of T forces deg_T H=1. Hence L=K.

For completeness, the birational etale suffix is as follows. Zariski's
Main Theorem factors a quasi-finite birational map from the normal source
through the normalization of the normal target in the same field; it is
therefore an open immersion X -> A2. Its image cannot omit a divisor:
the equation of an omitted irreducible divisor would pull back to a unit
of S, hence a constant, contradicting injectivity on coordinate rings.
The omitted locus consequently has codimension at least two. Regular
functions on this open are C[U,V] by normality and the height-one
intersection criterion. Since the open is X=Spec S, the original inclusion
R -> S is an isomorphism. Its inverse images of x,y give polynomial g1,g2;
both inverse compositions are identities of these coordinate rings. QED.

This is a conditional inverse criterion, not a proof that (BAL) holds.
Borisov--Gabber--Vasiu [BGV, Proposition 27.5] use the related stronger
componentwise saturation condition in their weak-type-one theorem. The
argument above spells out the multiplicities that the descent actually
consumes; it does not claim the inverse criterion as new literature.

If EACH irreducible divisor E of Delta individually satisfies
F^(-1)(F(E))=E, its target curve has only that source pullback component,
so (BAL) holds. Saturation of the UNION of the zero sets alone is weaker:
it does not equate positive multiplicities on distinct source components.
For example, on the weaker etale Gm cover U=z^3, the polynomial
(z-1)(z^2+z+1)^2 has the complete saturated zero set U=1 but unequal
multiplicities. This example explains the need for exponents; it is not
a plane Keller example.

## 3. Why normality of the intermediate hypersurface would suffice

Let B=R[t], not the normal finite closure A of R in L. The map
X -> Spec B is quasi-finite and birational. If B is normal, V(Delta)
maps into a locus of codimension at least two by (1). A nonempty divisor
on X cannot do so under a quasi-finite map. Thus Delta has no zeros and
is a nonzero constant. Proposition 2 applies.

This is another conditional suffix. It neither proves B normal nor
identifies B with A. The explicit control below has a normal polynomial
source but a nonnormal B: two etale source points acquire the same
primitive-coordinate value.

## 4. Whole affine-source control and its attribution

Use new source coordinates x,y,z and target coordinates U,V,W. Define the
KNOWN polynomial map of [T]

    A=(1+x*y)^3*z + y^2*(1+x*y)*(4+3*x*y),
    B=y + 3*x*(1+x*y)^2*z + 3*x*y^2*(4+3*x*y),
    C=2*x - 3*x^2*y - x^3*z.                           (3)

The complete determinant is

    det d(A,B,C)/d(x,y,z)=-2.                         (4)

It is a morphism on ALL of A3, not on a localization. Its source ring is
C[x,y,z], regular, factorial and normal, with unit group C*. Tao's
published collision can also be checked directly:

    (0,0,-1/4), (1,-3/2,13/2), (-1,3/2,13/2)
                  all map to (-1/4,0,0).

We do not infer any plane result from this established three-dimensional
map. Its purpose here is to test the allegedly dimension-free step from
full polynomial Keller source to primitive-derivative descent.

## 5. A primitive SOURCE COORDINATE and its exact relation

Define target polynomials

    D=27*U^2*W^2 -18*U*V*W +16*U +V^3*W -V^2,
    N=27*U*W^2 -9*V*W +8,
    H(T)=D*T^3 +(4-3*V*W)*T -2*W.                    (5)

Direct substitution gives H(x,A,B,C)=0. We now justify minimality and the
source-field adapter, rather than treating a polynomial identity as a
primitive-element theorem.

On the function field set v=y+1/x. It satisfies

    f(v)=W*v^3-2*v^2+V*v-2*U=0, f_v(v)=2/x.          (6)

The polynomial f is irreducible over C(U,V,W): it is primitive as a
polynomial in v, and its defining equation is linear in U with coefficient
-2, so its ideal in C[U,V,W,v] is prime. The outputs are algebraically
independent by (4). The original field is exactly K(v), K=C(U,V,W), since

    x=2/f_v(v), y=v-1/x,
    z=2/x^2-3*y/x-W/x^3.                              (7)

These are function-field identities; their denominators are not silently
removed in the source ring. The reverse substitution into (3) is verified
modulo f, so no different cubic extension is substituted for the source.

Thus [L:K]=3. If x were in K, equation f_v(v)=2/x would give a nonzero
quadratic equation over K for the cubic element v, impossible. The tower
law then gives K(x)=L. In particular x is a primitive POLYNOMIAL SOURCE
COORDINATE. The relation H in (5) is its primitive irreducible relation,
up to a nonzero constant: its coefficient content is one and its T-degree
is three. One further exact check is

    Res_v(f, T*f_v-2)=4*W*H(T).                       (8)

No generic-polynomial degree or finite-sample argument replaces this field
proof.

## 6. The derivative divisor fails balance on this full source

Put

    S0=3*x^3*y*z+9*x^2*y^2+3*x^2*z+3*x*y-4,

    E=9*x^6*y^2*z^2+54*x^5*y^3*z+18*x^5*y*z^2
      +81*x^4*y^4+72*x^4*y^2*z+9*x^4*z^2
      +54*x^3*y^3-6*x^3*y*z-63*x^2*y^2-15*x^2*z+3*x*y-2.

The COMPLETE source factorizations are

    N(A,B,C)=S0*E,
    Delta=H_T(x,A,B,C)=-2*E.                          (9)

Both source factors are irreducible over C. For S0, the coefficient of z
and the constant coefficient are coprime, and S0 has z-degree one. For E,
its content as a polynomial in z is one and its z-discriminant is

    27*x^4*(8*x*y+11),

which is not a square in C(x,y). This proves quadratic irreducibility.
The target N is likewise primitive and linear in U. Etaleness of (3)
also checks that its pullback in (9) is reduced. Both source divisors
map dominantly to the same irreducible target hypersurface N=0 by
quasi-finiteness and dimension.

Their derivative multiplicities are therefore

    n_E=1, n_S0=0.                                    (10)

This is precisely the zero entry that an invalid descent would omit.
In particular Delta does not belong to C[A,B,C]. This failure retains the
actual complete polynomial map, all finite source points and the original
field; it is not assembled from unrelated local records.

The implicit differentiation identities also hold on this same source.
Writing J for the full 3x3 Jacobian matrix in (4),

    (H_U,H_V,H_W)(x,A,B,C)=-Delta*(first row of J^(-1)). (11)

Thus (11), regularity, polynomiality and trivial source units coexist
with the failure (10). A purported proof of automatic descent using only
those dimension-free premises is false.

## 7. Exact finite-source collision, with no ramification hidden at infinity

The following three DISTINCT rational source points have the SAME target:

    a=(1,-4/3,5), b=(1,2/3,-1), c=(-2,7/6,19/8),
    F(a)=F(b)=F(c)=(-5/27,1/3,1).                     (12)

At this target,

    D=-1, N=0, H(T)=-(T-1)^2*(T+2),
    Delta(a)=Delta(b)=0, Delta(c)=-9.                 (13)

The v-cubic instead factors as

    f(v)=(v+1/3)*(v-2/3)*(v-5/3),

with discriminant 4. In general the exact two discriminants are

    disc_v(f)=-4*D, disc_T(H)=-4*D*N^2.              (14)

The factor N^2 is a singularity of the monogenic PROJECTION, not a
ramification of F on these retained source points. At all three points
its differential is invertible by (4).

One can check the finite-normalization statement locally as well. On
W*D!=0, W!=0 forces x!=0, and the cubic f is monic up to a unit with
invertible derivative. Its etale algebra over R_(W*D) equals
S_(C*D(A,B,C)) by (6)-(7). The intermediate ring R[x] localized there
has this normal algebra as its finite birational normalization, but it
identifies a and b under (x,F). Hence it is not normal. Normality of the
source or of the normalization cannot replace normality of R[x].

The fibre C=1 does NOT give a plane counterexample. Its coordinate ring is

    C[x,y,z]/(2*x-3*x^2*y-x^3*z-1)
       = C[x,x^(-1),y],

where z=(2*x-3*x^2*y-1)/x^3. Its nonconstant unit x rules out an
isomorphism with A2. Cutting the source dimension without this check
would reintroduce exactly the false source transfer the diagnostic is
meant to prevent.

## 8. What is still required to close W16

For a plane Keller source, producing ONE primitive polynomial t satisfying
(BAL) would suffice. This packet does not produce such a t. In particular:

* the actual ramified-prime selector does not say that a primitive
  projection's singular-source divisors are individually saturated;
* regularity of a source coordinate at one selected boundary prime is
  not regularity at every boundary prime;
* normality of the finite closure A is not normality of R[t];
* the three-dimensional control is not a disproof of a dimension-two
  assertion and is not licensed as a W16 source.

The available generic-primitive-element theorem supplies field generation,
not divisor balance. No degree bound, extra agent, or repeat of (1) proves
that balance. The direct R/B exclusion route remains a different option;
neither universal terminal is discharged here.

This closes only the validity question for the dimension-free descent
inference: it is false, at the exact globally polynomial source level.
A replacement must use a new plane-specific source implication. No new
universal W16 source quantifier has been eliminated.

## 9. Validation and provenance

verify.py checks (3)-(14) in exact rational polynomial arithmetic, including
both directions of the field reconstruction, irreducibility ingredients,
all original source derivatives, the complete rational fibre and its
hypersurface relation, the non-A2 slice, and mutations of the proposed
identities. Seven local worker processes are computation processes, NOT
AI agents or independent reviewers. The proof of the conditional criterion
is sections 1-3; finite checks do not prove its missing hypothesis.

Primary sources read:

[T] Terence Tao, "A digestion of the Jacobian conjecture counterexample",
21 July 2026. Equations (1) and the following Jacobian and collision check
provide the already-known map. The affine-source construction is explained
in the post. Read depth: map, explicit collision, and source construction;
not a claim of an independent formal verification.
https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/

[BGV] Alexander Borisov, Ofer Gabber and Adrian Vasiu, "On endomorphisms
of affine spaces and the Jacobian problem", arXiv:2609.05746v1, Proposition
27.5, printed p.125. Primary page image and argument read; the polynomial
divisibility step is explicitly reconstructed above. It is a CONDITIONAL
weak-type-one inverse theorem, not the missing type-one producer.
https://arxiv.org/pdf/2609.05746v1

No claim of novelty for the published inverse criterion or counterexample,
no independent-review receipt, and no claim of a complete JC2 proof.
