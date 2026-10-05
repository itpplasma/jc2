# Branch singularities obstruct incidence reduction in every polynomial coordinate system

2026-10-05. AUTHOR ARGUMENT; independent mathematical review NOT RUN.
Read base: `8e972910f2abcd6c358fd32dbd1217781224a97a`, `itpplasma/jc2`.
No JC2 proof, counterexample to JC2, historical-priority claim, or mathematical
acceptance promotion. No shared strategy, instructions or proof graph is changed.

## 0. The exact attempted bridge and result

The previous rational-incidence packet excludes nontrivial rational roots of
relations affine in the two outputs of an actual Keller map. To finish using
that theorem one would need a source-forced incidence presentation. Its earlier
finite quadratic control obstructed such a presentation only in the displayed
target coordinates, and an elementary target shear repairs that control.

Here the test allows EVERY polynomial target automorphism, EVERY rational
primitive element in the unchanged source field, and EVERY polynomial source
automorphism. The claimed reduction from a smooth rational finite free cover,
a polynomial-plane source, constant units and a rational branch curve still fails.
A local singularity invariant supplies the obstruction, not the degree in the
particular target coordinates selected for the example.

More strongly, even at the FIXED field degree three, these weaker hypotheses do
not give any uniform bound on the target-coefficient degree of a primitive
polynomial equation, after all those changes. This is not an assertion about
families of actual Keller maps. The explicit controls have retained ramification.

**Disposition:** the generic rational-cover-to-incidence reduction is REFUTED,
including its polynomial-coordinate repair. A reduction using the actual absence
of retained ramification, or specific omitted-divisor information, is UNSUPPORTED
here, not refuted. No further incidence machinery is justified by this result.

## 1. A coordinate-independent obstruction to a bounded-degree presentation

Let R=C[U,V], K=Frac(R), and let L/K be a finite separable extension of degree
`d>=2`. Let A be the full integral closure of R in L. For an irreducible component
B of the branch locus of Spec(A)->Spec(R), and a point q on B, define

    tau_q(B)=dim_C C[[u,v]]/(b,b_u,b_v),                    (1)

where b is a reduced local equation and u,v are local coordinates at q. We use
only finite values, i.e. isolated curve singularities. This is the Tjurina number.
Multiplying b by a unit leaves the ideal modulo (b) unchanged. An invertible
coordinate change transforms its gradient by an invertible matrix. Thus (1)
is invariant under local analytic coordinate isomorphisms, in particular under
EVERY polynomial automorphism of the target plane.

Suppose a primitive element r, L=K(r), has a nonzero irreducible equation

    H(U,V,T)=h_d(U,V) T^d+...+h_0(U,V),
    h_d != 0,       max_i deg_(U,V)(h_i) <= c.           (2)

The coefficients are polynomials; monicity is NOT required. Any rational
minimal polynomial can be cleared of denominators and content to obtain (2),
although its resulting c is not asserted to be small.

**Lemma.** At these hypotheses, with `M=(2d-2)c`,

    tau_q(B) <= M(M-1).                                 (3)

In particular, the same bound is necessary in every polynomial target coordinate
system in which an equation (2) of that coefficient degree exists.

### Proof: retain the leading-coefficient divisor

The discriminant D_H of a degree-d polynomial is homogeneous of degree 2d-2 in
its coefficients. Therefore

    deg D_H <= (2d-2)c.                                 (4)

It is nonzero because H is irreducible and separable over K. The standard root
expression h_d^(2d-2) product_(i<j)(r_i-r_j)^2 gives its scaling degree; symmetry,
or the Sylvester determinant divided by h_d, makes it a polynomial in the
coefficients. No root bounds or compactness theorem is used.

On the target open where h_d D_H is invertible, H/h_d is monic and its
root algebra is finite etale, of fraction field L. It is normal since the
base is regular and the algebra is etale. It is consequently the full integral
closure of that localized base in L. Thus every branch component satisfies

    B subset V(h_d) union V(D_H).                       (5)

This explicitly keeps the possible branch at a nonmonic root's infinity.
An irreducible B must divide one of these polynomials, so its reduced global
equation b has degree D <= max(c,(2d-2)c)=M. Repeated factors in D_H or extra
discriminant components do not alter this bound for a fixed reduced component.

### Proof: the local singularity cannot exceed the plane degree budget

For an irreducible polynomial b of degree D with an isolated singularity at q,
choose a nonzero polar g=alpha b_U+beta b_V. It has degree E<=D-1 and has no
common factor with b. The local quotient by (b,g) maps onto the quotient in (1),
so

    tau_q(B) <= I_q(b,g) <= D E <= D(D-1).              (6)

The middle inequality is the plane Bezout length bound. One direct algebraic
justification is to homogenize b,g. Their coprime homogeneous forms are a regular
sequence of degrees D,E in C[X,Y,Z]. The Koszul resolution gives Hilbert series

    (1-z^D)(1-z^E)/(1-z)^3.

Its eventually constant Hilbert function is DE, the length of their projective
zero-dimensional intersection. Each affine local intersection length is at most
that total. This includes intersections at infinity in the budget rather than
silently discarding them. A linear B is smooth and has tau=0. Equations (4)--(6)
prove (3). No branch classification or source smoothness is required for the lemma.

The finite-etale discriminant criterion is the standard one (Stacks 0BJF);
the proof above supplies the actual monogenic and normalization adapter.

## 2. A fixed-degree family defeats every bounded target-coefficient reduction

For every odd integer k>=5, on the ORIGINAL source S=C[x,y], put

    F_k=(P,Q)=(x, y^3+x^k y),
    R=C[P,Q], K=C(P,Q), L=C(x,y).                       (7)

Then S is the full finite normalization of R in L, free of rank three with
basis 1,y,y^2. Indeed the presentation is

    S = C[U,V,T]/(T^3+U^k T-V),
    x=U, y=T, V=T^3+U^k T.                             (8)

The equation is monic in T, and its quotient is the polynomial domain C[U,T].
It is therefore irreducible; Gauss's lemma gives field degree three. Normality
of S and its finiteness over R make it the entire integral closure. This is a
surjective finite map of smooth affine planes, not an abstract field model.

The source units are C*, and the source Jacobian is

    J(P,Q)=3y^2+x^k.                                   (9)

It is explicitly NONCONSTANT, with retained critical curves. There is no omitted
source boundary in this finite control. In particular it cannot be used against
an inference whose hypotheses already include actual omitted-prime geometry.

Its full trace-discriminant is, up to sign,

    B_k(U,V)=4U^(3k)+27V^2.                            (10)

The finite free discriminant criterion shows that V(B_k) is exactly the branch
locus. Since k is odd, gcd(3k,2)=1: B_k is irreducible, with a single affine
singularity at the origin. Its normalization is A1, via

    U=t^2, V=gamma t^(3k),       gamma^2=-4/27.          (11)

Thus its branch curve is irreducible, rational, and polynomially parametrized,
not a positive-genus replacement. At the origin,

    (B_k, partial_U B_k, partial_V B_k)=(U^(3k-1), V),
    tau_0(B_k)=3k-1.                                   (12)

Let Phi be ANY polynomial target automorphism. It maps this branch curve to
Phi(B_k), with exactly the same local Tjurina number at Phi(0). The target field
is unchanged because Phi has a polynomial inverse. Let r be ANY element of
L\K. The prime degree [L:K]=3 forces K(r)=L. Applying (3) to an irreducible
primitive equation of r with target-coefficient degree at most c gives

    3k-1 <= 4c(4c-1).                                  (13)

This holds regardless of the degrees or coefficients of Phi and regardless of
which rational primitive element r is chosen. A polynomial SOURCE automorphism
just gives an isomorphic extension over this target, so it does not change the
obstruction either.

For any prescribed c, choose odd k with 3k-1>4c(4c-1). This refutes a bound on
target-coefficient degree depending only on field degree and the displayed
finite/rational/whole-plane properties, even after arbitrary polynomial source
and target coordinate changes. It does not refute a bound using extra hypotheses.

### The smallest example needed to stop the affine-incidence proposal

Take k=5. Then the branch cusp has tau=14. A cubic equation with coefficients
affine in U,V has c=1, so (13) would require

    14 <= 12,

which is impossible. In particular, for EVERY polynomial source and target
coordinate change, this extension admits no nontrivial r satisfying

    a(r) P_new+b(r) Q_new+c0(r)=0,
    a,b,c0 in C[T], gcd(a,b,c0)=1.                      (14)

To check the degree point in (14), the polynomial a(T)U+b(T)V+c0(T) is primitive
as a polynomial in U,V over C[T] and linear over C(T). It is irreducible by
Gauss's lemma whenever it depends on U or V. A degree-zero relation contradicts
dominance. A relation depending only on T cannot hold for r in L\K. Its T-degree
must therefore equal [K(r):K]=3, giving precisely the forbidden c=1 case.
This is not an assumption that an arbitrary displayed relation is minimal.

## 3. Optional all-prime version of the same exact control

For any odd prime p>=3 use

    (P,Q)=(x, y^p+x^(2p-1)y).

The same presentation is monic of field degree p and full normalization S. Its
reduced discriminant curve is

    p^p V^(p-1)+(p-1)^(p-1) U^(p(2p-1))=0.

The two exponents are coprime, so this is a rational irreducible cusp. Its
Tjurina number is (p-2)(p(2p-1)-1). For c=1 the necessary bound from (3) is
(2p-2)(2p-3). Writing p=n+3, their difference is

    2n^3+9n^2+11n+2 > 0.

Again every r outside K generates L by prime degree. This supplies unbounded
field-degree controls, but the fixed cubic family in Section 2 already refutes
the proposed generic reduction and all uniform coefficient caps. No case census
or increase of a computational cutoff carries this argument.

## 4. Controls, exact scope, and the unfinished JC2 step

Positive incidence control: (P,Q)=(x,y^3+xy) has r=y and equation
T^3+PT-Q=0. Its branch cusp has tau=2, consistent with (3). Thus the theorem
is not a blanket exclusion of finite rational cubic maps or all line families.

Mutation: replacing U by U^k would make the coefficients in (8) affine in the
new symbols, but (U,V)->(U^k,V) has Jacobian k U^(k-1). It is NOT an allowed
polynomial coordinate change and does not preserve the original target field.

Actual Keller automorphisms have L=K and no nontrivial r in L\K, so the exclusion
is vacuous there. Punctured constant-Jacobian models are not needed for this
particular falsifier; source localization would only change its exact question.
No higher-dimensional Keller claim is used in this proof.

The previous rational-incidence rigidity theorem was a restriction on every
ACTUAL polynomial Keller pair. Nothing here contradicts it. The hoped-for new
step was that rationality of the full normalization/source, prime field degree,
and rational boundary or branch parametrizations should furnish an incidence
presentation after coordinate changes. Sections 1--2 prove these generic data
do not suffice: the local branch algebra can retain arbitrarily large complexity
in fixed field degree.

The full Keller identity is absent from the countercontrol, precisely in (9).
Its ramification is RETAINED; an actual Keller map has none on the original
source. No argument is supplied here that uses that absence to produce (14),
to lower coefficient complexity, or to prove A=R=S. No new constraint excluding
an actual noninvertible Keller pair has been established by this packet.

Therefore the unrestricted proof has NOT been completed. The exact incidence
presentation arrow has been rejected at its generic scope; the genuine Keller
source reduction remains unsupported. No conditional finite-etale inverse suffix
is reconstructed and no proof architecture or acceptance status is promoted.

## 5. Provenance and verification

Previous packet: `research/experiments/source-first/rational-incidence-rigidity-20261005/`,
resolved from the pinned commit. The present argument does not import its theorem:
it tests that theorem's missing
presentation step independently. The preceding chat's quadratic finite control
could be repaired by a target shear; (12) prevents such a repair here.

Selective repository searches for `incidence discriminant Milnor` and related
source/normalization terms did not locate this particular coefficient-complexity
obstruction. This is not an exhaustive novelty or priority audit. Classical
input: discriminants, elementary normality of finite etale algebras, the plane
Bezout length bound, and invariance of the local Tjurina algebra. They are not
claimed discoveries. The written proof gives the degree and local-algebra adapters.

The complete statement of Stacks Lemma 49.3.1, tag 0BJF, was checked on the
primary page https://stacks.math.columbia.edu/tag/0BJF . No unrelated search
abstract was used as a mathematical premise. No new external PDF was required.

`verify.py` was executed successfully. It checks discriminants for p=3,5,7,
the critical image and source equations, local Tjurina quotient lengths, two
explicit target shears, a positive incidence control and a noninvertible-target
mutation. All arithmetic is exact over Q. The unrestricted coordinate quantifier
is proved by the invariant argument, not by sampling transformations. The
quantified cubic family and prime inequalities are proved symbolically above.
The recorded checks do not replace independent mathematical reconstruction.

Independent review, formal kernel, and repository-wide CI: NOT RUN. The packet
has a separate freeze manifest; no review was invented or acceptance modified.
