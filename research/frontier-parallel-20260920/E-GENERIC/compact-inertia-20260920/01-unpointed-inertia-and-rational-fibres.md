# E: unpointed compact isotriviality and rational special fibres

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Initial live main: `4a2b9c28b473045db1c44fd8c84fbe2d22e4cfbd`.
Strategy refresh: `1df83282c8a4e15b1c0f15926ff6be70e578666c`.
Pre-write main: `e7d86783088310b8e2f827641163b6192e43af68`.
The intervening changes affect review/strategy and a C0 control, not the
curve or polarization inputs; no shared file is changed.
No mathematical CAS, repository gate, Lean or independent review is claimed.
This file is confined to the authorized E-GENERIC write scope.

## 1. Changed mechanism and exact theorem

The previous E consumers require a pointed lift, a polarized lift, or a
bounded infinity repair. This note instead studies **unpointed** compact
isotriviality and uses a feature of the whole polynomial plane: a pencil
resolution outside A2 has only rational boundary curves. No finite-pole
stability or weighted-moment annihilation is assumed.

Let P in C[x,y] be nonconstant and assume P-c is an irreducible polynomial
for EVERY c in C. In particular every affine fibre divisor is reduced and
irreducible. Put k=C(t), t=P, L=C(x,y). Assume the smooth projective generic
curve C/k is geometrically integral, with g(C)=g>=2. Its field is the
ORIGINAL L. Let g_c be the geometric genus of the normalization of the
projective closure of the actual affine fibre P=c.

Assume that C becomes a constant complex curve after a finite separable
extension of k. No boundary point or polar line bundle is required to become
constant. Let

    K/k, G=Gal(K/k) subset Aut_C(C0), Gamma -> P1_t

be the faithful minimal trivializing cover constructed in Section 2. For
c in P1(C), let I_c be an inertia group, determined up to conjugacy, and
m_c=|I_c|. Unramified values have m_c=1.

**Theorem UI (unpointed inertia).** For every FINITE c:

    m_c=1  =>  g_c=g;
    m_c>1  =>  C0/I_c has genus zero and g_c=0.          (UI)

Thus the rational finite fibres are EXACTLY the finite branch values of
Gamma -> P1. There are no intermediate-genus finite fibres under these
hypotheses. The group G is nontrivial, and at least one finite fibre is
rational.

The theorem does not say the affine rational fibre is A1 or C*. It can have
several punctures, and without a submersion hypothesis it can be singular.
It does not assert constant affine topology or finite pointed monodromy.

The Keller application adds J(P,Q)=1, after the legally recorded target
reduction. It makes the actual affine fibres smooth, but not necessarily
complete or affine lines. Theorem UI alone is not a Keller contradiction.

## 2. Faithful descent and the three different degrees

Choose an isomorphism C_K0 ~= (C0)_K0 over a finite Galois extension K0/k.
Since g>=2, the complex automorphism group of C0 is finite and reduced.
Indeed its tangent space is H0(C0,T_C0)=0 because deg(T_C0)=2-2g<0; the
characteristic-zero automorphism group scheme is smooth and finite type.
All of its points over any algebraically closed extension are already
complex. Thus every K0-automorphism of (C0)_K0 is constant.

Transport the actual descent of C to this trivialization. The descent
cocycle is a homomorphism

    rho: Gal(K0/k) -> Aut_C(C0),

because Galois acts trivially on the constant automorphism group. Replacing
K0 by the fixed field of ker(rho) descends the trivialization and makes rho
faithful. Write K for this field and G for its Galois group/image. Changing
the trivialization conjugates the image but does not change the ramification
indices or fibre conclusions. This is the minimal splitting field of this
form of C0, not an arbitrarily enlarged splitting field containing extra
branch points.

Let Gamma be the smooth projective curve with function field K. Then
Gamma/G=P1_t. The diagonal quotient

    Y=(C0 x Gamma)/G -> P1_t                           (2.1)

has function field L and generic fibre C. It is a normal projective surface.
The action convention can be inverted when transporting the cocycle; all
statements use the actual descent action consistently.

The degree |G| of this base cover is NOT the degree mu=[C(x,y):C(P,Q)] of a
Keller map. Also m_c is not a q-ramification index e_b at a boundary point
of C. These quantities must not be identified. All residue fields of the
closed base points here are C. Over generic divisors, the residue extension
is retained separately below.

## 3. The central quotient fibre and its multiplicity

Fix c in P1(C), a point s in Gamma above c, and I=I_c. The reduced fibre of
Y has one central irreducible component with normalization C0/I: the G
translates of C0 x {s} form one orbit, and its decomposition group is I.

Its multiplicity in the fibre divisor is m=|I|, not one. To prove this,
choose a uniformizer u at s. The base map has

    t-c = u^m * unit                                  (3.1)

for finite c (use 1/t at infinity). At the generic point of C0 x {s},
I acts faithfully on its residue field C(C0). No nonidentity finite
constant automorphism of C0 fixes its generic point pointwise. Hence the
inertia subgroup for the PRODUCT-TO-QUOTIENT extension of this divisorial
valuation is trivial. That quotient has normal ramification index one;
its residue field extension is

    C(C0) / C(C0)^I, of degree m.                      (3.2)

Consequently the restriction of the product valuation to L has value
group Z, and (3.1) has valuation m on the central component of Y. Equivalently,
its fibre multiplicity is m. This uses the distinction between decomposition
and inertia for a surface valuation; using only the base inertia would give
the wrong quotient multiplicity.

## 4. Resolving the quotient adds only rational components

Every stabilizer of a point (p,s) in C0 x Gamma is a subgroup of the cyclic
group I_c. A finite subgroup fixing a point of a smooth complex curve is
cyclic and its tangent action is faithful: a finite-order local automorphism
with derivative one is the identity, as its first nonidentity power-series
coefficient would multiply by the order. Averaging a parameter gives an
eigenparameter. Apply this separately on the two curve factors.

The completed local surface quotient is therefore a cyclic diagonal quotient
of C[[u,v]]. Its invariant monomials form the rank-two lattice semigroup in
a rational cone. Subdivide this cone into regular cones by the Euclidean
algorithm on its primitive rays. The resulting toric resolution has one
exceptional curve for each interior ray; its complete one-dimensional fan
has two rays, so that curve is P1. This constructs a resolution with only
rational exceptional components. Smooth points need no resolution.

It follows that a smooth projective resolution Ytilde -> Y has, over c,
only the strict transform of the central component and rational exceptional
curves. The central component has geometric genus g(C0/I_c), and its
multiplicity is still m_c. No arbitrary claim about the genus of an
exceptional divisor over a general normal surface is being used: the cyclic
quotient description is essential.

## 5. Compare with a compactification of the ORIGINAL plane

Resolve the polynomial pencil P:P2 -->> P1 by point blowups outside the
original A2. Resolve its boundary, also outside A2, as needed. We obtain a
smooth projective rational surface W and p:W->P1 whose restriction to the
unchanged A2 is P. Every irreducible component of W minus A2 is rational:
it is a strict transform of the line at infinity or a point-blowup
exceptional P1. Arbitrary additional boundary blowups preserve this fact.

For a finite c, exactly one component of p^*(c) meets the original A2. It is
the closure of P=c. Its multiplicity is one, because P-c is an irreducible
polynomial, not a power. All other components lie in the rational boundary.
The closure can be singular; only its geometric genus is used.

The surfaces W and Ytilde are birational OVER P1, since their generic
function fields agree with L over C(t). Factor this birational equivalence
through a common sequence of point blowups of smooth proper surfaces over
P1. Every curve introduced or contracted in that sequence is rational.
Therefore a fibre component of positive geometric genus cannot disappear;
its normalization genus and its multiplicity v(t-c) persist on both models.
Conversely a fibre all of whose components are rational stays of that type
through these operations.

The exact factorization input is Stacks, Lemma 54.17.2 (tag 0C5S): proper
integral regular surfaces over a Noetherian base that are birational over
that base admit this common point-blowup diagram. Here the base is P1_C,
and W,Ytilde satisfy every hypothesis. This is not a comparison of two
unrelated compactifications or a claim that all models have identical
boundary dual graphs.

## 6. Proof of UI at every finite value

If m_c=1, the central component has genus g>0. It persists on W. It cannot
lie in the rational boundary; hence it is the closure of the unique affine
fibre, giving g_c=g.

If m_c>1 and g(C0/I_c)>0, the central component persists on W with
multiplicity m_c. It can neither be a rational boundary curve nor the unique
source-fibre component of multiplicity one. This contradiction forces

    g(C0/I_c)=0.

Then the entire resolved quotient fibre is rational component by component.
The common point-blowup comparison makes every component of W_c rational,
including the closure of the actual affine fibre. Thus g_c=0. This proves
UI, with every finite value included.

No extension of a horizontal vector field across a bad value is claimed.
The affine punctures may move and collide. Such motion does not change the
component-genus and multiplicity comparison above, but it DOES prevent
replacing this proof by a constant-affine-topology argument.

## 7. The splitting group is nontrivial and finite ramification exists

If G were trivial, C0 would already be constant over k. Its function field
C(C0) would embed in L=C(x,y). This gives a dominant rational map A2 -->> C0.
A nonconstant rational function pulled back from C0 varies on some affine
line (choose a direction with nonzero directional derivative). Restrict the
map to such a line and extend it from P1 to the proper smooth curve C0.
Riemann--Hurwitz prohibits a nonconstant P1->C0 when g>=1. Hence G is
nontrivial.

A nontrivial finite Galois cover Gamma->P1 cannot be branched only at
infinity: if n=|G|>1 and m_infinity is its infinity index, Riemann--Hurwitz
would give

    2g(Gamma)-2 = -2n+n(1-1/m_infinity) < -2,

which is impossible. Thus at least one finite m_c exceeds one. By UI,
at least one actual finite fibre is rational.

This proves a new source restriction under unpointed isotriviality, not
that an arbitrary generic curve is isotrivial. Genus-zero/one generic
curves are outside the proof because the finite automorphism argument is
not available there in this form.

## 8. Controls and exact limits

For odd n>=5, the polynomial-plane control already constructed in
`../06-isotrivial-polynomial-control-and-polar-motion.md` has

    x=u z-1, v=((u z-1)^n+1)/u,
    P=(u-v)/2, y=(u+v)/2,
    y^2=x^n+t^2+1, t=P.

All P-c are irreducible. Its compact generic curve becomes Y^2=X^n+1 after
adjoining a with a^(2n)=t^2+1 and setting X=x/a^2, Y=y/a^n. The group
mu_(2n) acts faithfully on C0 because n is odd. This Kummer extension has
degree 2n (t^2+1 has simple zeros), so it is the faithful minimal cover.
Finite inertia has order 2n at t=+i and -i, and no other finite ramification.
Exactly these fibres have rational normalizations, as y^2=x^n there.
The original fibre retains its singular point: x=0,y=0 corresponds to
u=t,z=1/t. They are the two actual affine critical points recorded in the
control. Hence this example tests UI but is NOT a polynomial Keller source.
It also demonstrates why rational cannot be replaced by smooth A1 or C*.

The mandatory localized family y^2=q^n+t has minimal cover a^(2n)=t,
Gamma=P1, with one finite ramification value and rational punctured central
fibre. It is compatible with UI; its affine source is not the whole plane,
and its extra unit y prevents later unit-group arguments. For the family
y^2=q^n+q+t, the already required control is failure of full generic lifting.
That failure alone is not used to infer failure of unpointed isotriviality;
UI is not applied to this control without its separate compact hypothesis.

Removing the hypothesis that each P-c is irreducible/reduced permits a
central positive-genus component of multiplicity m_c>1, or additional
source components. Removing the original-plane rational-boundary model
permits positive-genus boundary components. Both are exact failure points
of Section 6, not cosmetic source assumptions.

## 9. Dependencies and finite Luna obligations

This proof does not use E's scalar velocity criterion, finite-lattice
stability, E15's old density formula, or a boundary-normalization identity.
The only cross-lane use is the explicit control in Section 8; the positive
theorem is proved independently of it. A regular unpointed delta-lift on
the complete generic curve gives the isotrivial input by the previously
reviewed compact-flow/algebraization argument in E-GENERIC/04--05. That
implication is a separate sufficient source input, not asserted here from
the affine Keller fields.

Primary inputs checked in this continuation:
- Stacks 109.7, tag 0DST: finite-type separated automorphism scheme and
  characteristic-zero smoothness; combine with H0(T_C0)=0.
- Stacks Lemma 54.17.2, tag 0C5S: common point-blowup factorization over
  the base, with the exact surface hypotheses checked above.
- Stacks 53.12, tag 0C1B: characteristic-zero Riemann--Hurwitz and
  residue-degree bookkeeping. The base points here are complex rational.
The quotient multiplicity and rational-exceptional arguments are written
above. No historical novelty claim is made.

Luna should reconstruct: faithful minimal descent (do not use an enlarged
cover); the distinction between base inertia and divisorial inertia in
(3.2); cyclic-quotient rational resolution; source-boundary rationality;
positive-genus component persistence with multiplicity; EVERY finite value;
and the Kummer control including its retained singular fibres. No finite
CAS replay can substitute for these geometric adapters.

The first remaining E implication is still a source-forced isotriviality,
polarized lift, bounded repair, or another contradiction. This packet proves
only the exact necessary inertia/rational-fibre profile in the unpointed
isotrivial sector.
