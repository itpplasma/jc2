# Three bigger-picture candidates, with checked adapters and stop tests

9 September 2026. Research intake: jc2@d58438407bf9c0f4a9fa9857e8f446f271953d05.
Author arguments and exact computations, not independent review. ORIGINAL JC2
REMAINS OPEN. These are proposed general theorems/approaches, not three proofs.
The canonical PLAN.md and other workers' allocations are not overwritten.

## A1. Factorial simply-connected surface rigidity (FSR)

### Proposed general statement -- REFUTED

Let X,Y be smooth connected rational affine COMPLEX SURFACES, with only
constant units, trivial divisor class groups, and trivial topological
fundamental groups. Is every dominant etale morphism X -> Y an isomorphism?

This is a statement about surfaces and morphisms, not selected polynomial
coefficients or a particular boundary normal form. It includes JC2 by taking
X=Y=A2. Trivial class group is an INTEGRAL condition, not rational cohomology.
No theorem that these hypotheses suffice is claimed. Rationality and the
surface dimension are retained; no analogous higher-dimensional statement
is proposed.

Since Pic(Y)=0, its canonical line bundle is trivial; choose a nowhere-zero
algebraic two-form omega_Y. Similarly choose omega_X. Etaleness and the unit
hypothesis imply f*omega_Y=c omega_X, c in C*. Thus volume preservation is
already present without assuming a polynomial coordinate pair. Exactness of
these forms is NOT asserted for all surfaces in this larger class.

### Exact counterexample to FSR — 9 September 2026

Independent Sol screening and controller source inspection identify the
Kulikov surface as a counterexample to the statement above. Adjamagbo,
[arXiv:1210.5281v1](https://arxiv.org/pdf/1210.5281), Theorem 1 on printed
page 4 and the preceding construction, supplies a smooth rational affine
factorial simply-connected surface S with only constant units and an
unramified map S -> A2 of degree three. Between smooth complex surfaces
this map is etale. Factoriality gives Cl(S)=0; the target plane satisfies
the same hypotheses. Degree three excludes an isomorphism. Thus FSR is
false as stated. No acyclicity or contractibility of S is assumed or inferred.
This is not a JC2 counterexample: S is not the source plane.

The conditional Galois/inertia adapter below is preserved. Its hypotheses
cannot be deduced from FSR's listed assumptions. The former A1 pilot is
retired; adding a new premise would define a different conjecture requiring
its own justification and source check.

### Completed adapter: divisor visibility plus uniform inertia

Here is a general conditional theorem, rederived using standard Zariski-main
and purity inputs [ZM,P]. It is not claimed as a new Galois case of JC.

Let X,Y be smooth connected affine complex varieties of the same dimension;
assume O(X)^*=C*, Y factorial, and pi_1^et(Y)=1. Let f:X->Y be dominant etale.
If C(X)/C(Y) is Galois, f is an isomorphism. More generally it suffices that
inertia acts semiregularly on the generic sheets: each nonidentity element
of each divisorial inertia image has no fixed sheet.

Proof. The image is open. No target prime divisor D can be completely omitted:
write D=div(g) using factoriality. Then g composed with f would be a nonzero
unit, hence constant, contrary to dominance. Since the image is open, meeting
D meets its generic point. Thus the complement of the image has codimension
at least two. This does NOT say that all sheets over D are retained.

Normalize Y in C(X), obtaining finite Z->Y. Zariski's main theorem identifies
X with an open subscheme of this SAME normalization. Over every target prime
D, at least one prime of Z lies in X and has ramification index one. For a
Galois extension all primes above D have the same index, so all have index
one. Residue extensions are separable in characteristic zero. Purity of the
branch locus then makes Z->Y finite etale everywhere. A connected finite
etale cover of Y is trivial by pi_1^et(Y)=1. Consequently X is an open subset
of Y with complement of codimension at least two. Normality gives
Gamma(X,O)=Gamma(Y,O); both schemes are affine, so this open immersion is an
isomorphism.

For the stated inertia variant, an index-one retained prime gives a fixed
sheet for a generator of the cyclic inertia image. Semiregularity forces
that image to be trivial. The same purity argument follows. QED.

### Deeper negative checks

Dubouloz--Palka [DP, Theorem B and Corollary 1.2] give nonproper etale
endomorphisms of rational simply-connected affine surfaces

    X_(k,r)={x^r y=z^k-1},  k,r>=2.

These DO NOT satisfy the factorial hypothesis. In fact

    Cl(X_(k,r)) = Z^k / Z(1,...,1) = Z^(k-1).

To see this, invert x: the coordinate ring becomes C[x,x^-1,z], a UFD.
The removed prime divisors are D_i={x=0,z=zeta_i}, for the k distinct roots
zeta_i of 1. Localization of divisor groups says they generate Cl. The only
relations come from units c*x^n of the localized ring; div(x)=sum D_i, with
multiplicity one at each generic point. This proves the displayed group.
Thus simple connectivity, rationality, and a volume form alone are insufficient.

The repository's separate quotient W, B^2=A^2 D+A/4, has instead a nontrivial
2-torsion divisor class. Its known etale map A2->W therefore also fails FSR's
target factoriality. These are two distinct integral obstructions, not an
argument from equal rational Betti numbers.

The literature also says that a Z-homology plane of NEGATIVE logarithmic
Kodaira dimension is A2 [DP, Introduction]. Accordingly, proposing only a
self-map theorem in that smaller class would not truly enlarge the hard case.
FSR does not impose negative logarithmic Kodaira dimension or restrict to
endomorphisms. Those choices do not exclude the Kulikov counterexample above.

A transposition in S3 fixes one sheet and exchanges two others. Hence the
visibility lemma plus transitivity of monodromy does not imply semiregularity.
No claim of normality of the generic extension follows from factoriality.

### Next task and stop condition

Work on the Galois closure with all retained and missing primes present.
Try to prove that mixed inertia (fixed sheets together with moving sheets)
creates a nonzero integral divisor class or a nontrivial finite cover of X
or Y. The completed adapter then finishes. Construct the proposed class as
an ACTUAL Cartier/Weil divisor or torsor; numerical ramification counts do not
supply one. In particular its nontriviality, not merely its definition, must
be proved. An example of nontrivial mixed inertia satisfying every FSR
hypothesis kills FSR, even when X or Y is not A2. Such an example is not
itself a JC2 counterexample unless both are affine planes.

## A2. Globally presented Hamiltonian equivalence relations (HG)

### Proposed general statement -- REFUTED

Let V=A2 with its constant symplectic form. Put W=V x V with the difference
symplectic form. Let H=(H1,H2):W->A2 be a polynomial map such that:

1. {H1,H2}=0 as an identity on ALL W;
2. dH has rank two at EVERY point of W, not only on the zero fiber;
3. the SCHEME R=H^-1(0) is an equivalence relation on V; both projections
   are etale and quasi-finite, so classes are finite, but projections are
   NOT assumed finite/proper.

Does it follow that R is the diagonal? Composition, inverse, and the identity
arrows must be retained as actual morphisms, not just suggested by a drawing.
The statement allows H_i to depend arbitrarily on both endpoints; it does not
assume H_i are differences of single-point functions.

For an actual plane pair F=(P,Q), det DF=c!=0, set

    H1=P(X)-P(Z), H2=Q(X)-Q(Z).

Then {H1,H2}=c-c=0, and the X-block of dH is invertible at every point.
R is exactly the full fiber relation, with etale projections by base change.
Thus HG would imply injectivity and then polynomial inversion of F. It is
strictly a proposed generalized theorem; no assertion of HG is made here.
This is not a claim that coisotropicity alone suffices.

### A new precise failure of the integrable-system-only theorem

In Darboux coordinates (q1,q2,p1,p2), put

    P=q1+q1^2*q2,
    K=-q1^2*p1+(1+2*q1*q2)*p2.

Their Poisson bracket is zero. They define a globally nonsingular polynomial
map A4->A2: dP never vanishes since

    (1-2*q1*q2)*P_q1 + 4*q2^2*P_q2 = 1,

and the p-block of dK is (-P_q2,P_q1), nonzero everywhere, whereas dP has
zero p-block. Every fiber is therefore a smooth Lagrangian surface.
Nevertheless the zero fiber is the DISJOINT union

    {q1=0,p2=0}                    isomorphic to A2,
    {1+q1*q2=0,p2=-q1^2*p1}       isomorphic to Gm x A1.

The linear symplectic coordinates

    q1=x-u, q2=(x+u)/2, p1=(y+v)/2, p2=y-v

identify the first component with the diagonal in the symplectic pair space.
The extra component has x^2-u^2=-2 and is not invariant under swapping
endpoints. For example ((0,0),(sqrt(2),0)) lies on it but the reversed pair
does not. Thus condition 3 fails. This is an exact four-dimensional control:
no singular fibers, no analytic/formal replacement, and no high-dimensional
counterexample are used. It rules out the entire stated claim without
composition, not HG with composition.

### Deeper test against the existing genuine groupoid control

The existing relation is Delta disjoint union graph(sigma), where

    sigma(x,y)=(-x,-y+x^-2) on D(x).

It is a genuine closed etale finite-class symplectic equivalence relation,
and cannot be rejected merely because it has missing affine endpoints. We
checked its equations of total degree at most 2, 3, and 4 by exact coefficient
linear algebra, imposing vanishing on BOTH complete components.

The dimensions of these equation spaces are 2,9,27. Their first-jet ranks at
the origin of the diagonal are respectively 0,0,2. In particular NO global
submersion presentation of this relation can use only equations of degree
at most three. A basis in degree at most three consists of

    (x^2-u^2), (x+u)(y-v),
    u(x^2-u^2), u(x+u)(y-v), v(x^2-u^2), v(x+u)(y-v),
    y(x^2-u^2), x(x^2-u^2), (x+u)(y-v)(y+v).

Every member has zero differential at the origin. Completeness of this basis
is the finite rational linear-system computation; it remains valid over C.
This is a degree-three obstruction, NOT a proof of no presentation at all.

The natural quartic invariant differences from

    B=x^3*y-x/2, D=x^2*y^2-y

have independent first jets, but fail global Poisson commutation:

    {B,D}=4*x^4*y^2-4*x^2*y+1/2.

For their endpoint differences, the bracket is this polynomial at X minus
its value at Z, nonzero on W (although zero on the relation). They also are
not assumed to generate the entire relation ideal. These computations do not
exclude other quartic or higher-degree generators.

A complementary repair DOES give globally commuting polynomials:

    C1=x^2-u^2,
    C2=x*u*(u*y-x*v)+(u-x)/2,
    {C1,C2}_split=0.

But their zero fiber contains the spurious plane x=u=0 with y,v arbitrary,
not just the diagonal there; their Jacobian rank at the origin is only one.
Thus producing commuting equations which vanish on R is not enough: the
ENTIRE zero scheme and global nonsingularity must survive the repair.

### Completed falsifier and scope

The independently reviewed [quartic counterexample](../hg-quartic-groupoid-counterexample-20260909.md)
settles this test negatively. In the Darboux coordinates above, put
k=q²p-2, A=ks+qr(1-s²), B=qk-q²rs. These commute globally, their Jacobian
minors generate the unit ideal, and (A,B)=(q,s) intersection (r,k).
Their entire zero scheme is the diagonal plus the closed involution graph,
with all equivalence-groupoid maps retained. Thus HG as stated is REFUTED.
The endpoint-difference hypothesis of an actual Keller pair is not supplied
by these generalized assumptions. The earlier fixed-generator obstruction
remains valid, but changing both generators succeeds in constructing the
counterexample. No claim about JC2 follows.

## A3. Marked cubic stabilization and reversible polynomial circuits (MC)

This route changes unbounded degree into many variables while retaining TWO
active inputs. Ordinary stable degree reduction and Yagzhev-style algebra
reformulations are established methodology [BCW,Y]. No novelty is claimed for
that methodology. The proposed experiment is to retain the information those
unmarked enlargements discard, and seek a relative structural theorem on it.

### Completed elementary degree-lowering adapter

For F=(G+a*b,F2,...,Fn), adjoin two identity coordinates u,v. Define

    S(X,u,v)=(X,u+a(X),v+b(X)),
    T(Y,U,V)=(Y1-U*V,Y2,...,Yn,U,V).

Both are explicit polynomial automorphisms with determinant one. Then

    H=T composed (F x id_2) composed S
     =(G-u*v-a*v-b*u,F2,...,Fn,u+a,v+b).

If a*b is a selected monomial of degree d>=4, factor it with
2<=deg a,deg b<=d-2. Its replacement and both added coordinates have degree
at most d-1. No other old output changes. Repeating terminates at degree
at most three: first the number of monomials of the maximal degree decreases,
then the maximal degree decreases. New lower-degree terms never increase a
higher-degree count. This is a finite well-founded reduction, not an inverse
construction or a reduction to cubic HOMOGENEOUS maps.

Every step keeps determinant, generic degree and collisions by its explicit
source and target automorphisms. An inverse G_H, IF obtained, gives

    (F x id_2)^-1 = S composed G_H composed T.

Restricting the last target coordinates to zero recovers both inverse
compositions of F, hence all four plane identities when n=2. There is no
reverse implication from a conjecture in a lower dimension.

### The mark that must survive

Record the source and target auxiliary coordinate tuples alpha,beta, each
extendable to a full polynomial coordinate system, with

    H* beta_i = alpha_i,       i=1,...,N-2.

The quotient source and quotient target by those coordinate ideals are both
polynomial rings in two variables. Such marks are transported EXACTLY through
every S,T. The proposed relative theorem is: a cubic constant-Jacobian map
with this co-rank-two coordinate marking has a polynomial inverse.
This is OPEN. Merely recording an entire history does not establish a useful
intrinsic invariant; the next proof must use the mark rather than undoing all
steps and returning to the original unsolved pair.

The complexity did not disappear: the auxiliary count and the degrees of the
mark can grow. Neither is silently bounded. This is a candidate for a
relative polynomial-algebra/circuit theorem, not a solved universal nilpotence
claim. Formal invertibility and pointwise Cayley-Hamilton identities alone
remain insufficient.

### A full negative run on the three-variable control

The exact three-variable polynomial retained in control-normalization.md was
normalized to determinant one and run through this reduction. After 22
product-split gates it is a map in 47 variables of total degree three. Its
two distinct source points still have the same values in ALL 47 outputs.
The initial determinant was expanded; determinant preservation thereafter is
through the verified determinant-one elementary operations, not a claimed
expansion of a 47 by 47 determinant.

This is an actual cubic countercontrol to unmarked all-dimensional inversion.
Its retained mark has active arity THREE, not two. We do NOT claim that no
alternative two-active-variable marking can exist: that would require a
separate theorem and might itself decide JC2. The syntactic three-variable
mark is the exact first failure of the proposed MC hypothesis on this run.

### Next task and stop condition

Translate the mark into an intrinsic co-rank-two filtration of the auxiliary
coordinate algebra, then test local circuit rewrites against the determinant
identity with all auxiliary equations retained. A positive result must give a
well-founded inverse-producing rewrite, or an explicit algebraic invariant
which excludes nontrivial collision factors. Ancilla erasure cannot be assumed:
it is precisely where an inverse would otherwise be smuggled in.
Stop if the proposed invariant also accepts the marked-three-input control,
if it merely repeats the original inverse obligation, or if a degree bound on
alpha,beta is invoked without proof. Do not launch unmarked cubic case tables.

## Proposed pilot order; not an overwrite of PLAN.md

A1 (retired): Kulikov refutes the stated surface-rigidity hypotheses.
A2 (retired): the reviewed quartic presentation refutes HG with all hypotheses.
Third A3 (20%): intrinsic co-rank-two marked cubic invariant and inverse rewrites.
These are allocation suggestions, not success probabilities. The original pilot had no independent review; the subsequent A1 correction
and A2 counterexample have now received independent review. A completed screen is not a completed JC2 branch.
