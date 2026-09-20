# E: a forced polar correspondence and dual-type monodromy exclusion

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**
Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**.
Source refresh: `d80a74c7f914d584da54ef97a0065dd7a851839c`.
Note 01 is frozen at commit `773cd541dcb371603c5ef66a045697782a8cec88`,
blob `2f9fa3755089a1287028dbcfc98f833893d2e6bb`.
The arriving whole-plane C0 submersion control was read: its reducible
fibres and nonconstant generic units separate it from this source theorem.
This is a new source-forced correspondence, not an assertion that finite
logarithmic lifting controls infinity. It neither changes a shared dashboard
nor claims CAS, repository gate, Lean or independent-review execution.

## 1. Statement and actual source

Let k=C(t) be relatively algebraically closed in L=C(x,y). Let C/k be the
smooth projective geometrically integral curve with field L, of genus g>=2.
Let U be an affine open of C such that O(U)^*=k^*, and let q be nonconstant,
regular on U, with dq nowhere zero on U. Suppose the COMPACT curve C is
isotrivial after finite extension. No boundary preservation or constant
polarization is assumed.

Use the faithful minimal splitting K/k and diagonal quotient from note 01:

    K=C(Gamma), G=Gal(K/k) subset Aut(C0),
    C_K ~= (C0)_K, (C0 x Gamma)/G has field L.

Let E=(q)_infinity, mu=deg(E), and let Ebar be its horizontal closure on
C0 x Gamma. All its components and pole multiplicities are retained.
Put

    H_C=H0(C0,omega_C0), H_Gamma=H0(Gamma,omega_Gamma).

For left G-representations, use inverse pullback on these differential
spaces. This fixes the convention; using ordinary pullback on both sides
instead gives the equivalent right-module statements.

**Theorem PH (polar-Hodge source constraint).** The ACTUAL pole divisor
forces a nonzero G-equivariant homomorphism

    Phi_E: Jac(Gamma) -> Jac(C0),                       (PH1)

whose pullback on holomorphic differentials is a nonzero linear map

    T_E: H_C -> H_Gamma.                               (PH2)

At the same time rationality of the original total field forces

    (H_C tensor H_Gamma)^G=0.                          (PH3)

Therefore some irreducible complex G-type sigma must satisfy

    sigma occurs in H_C and H_Gamma,
    sigma^dual does NOT occur in H_C.                  (PH4)

In particular, if the SET of irreducible types in H_C is closed under
contragredient duality, the source hypotheses are impossible. Multiplicities
need not be equal. This includes the self-dual representation case, every
elementary-abelian-2 splitting group, and any cyclic action whose occurring
eigenvalue set is closed under inversion.

This is a source exclusion on an infinite compact-isotrivial sector. It does
not assume that an arbitrary Keller source has that monodromy type or that
its compact curve is isotrivial. It is stronger than a numerical dimension
count: (PH1) is produced from the distinguished original pole divisor.

For a polynomial Keller pair, first make the recorded legal target reduction
with every P-c irreducible, and set t=P, q=Q,

    U=Spec((C[P] minus {0})^(-1) C[x,y]).

The UFD factorization gives O(U)^*=k^*. The inverse polynomial Jacobian gives
Omega_(U/k)=O(U)dQ, hence dq has no affine zero. This is the ONLY use of
unit/coframe hypotheses; do not transplant them to a localized control.
The original source field is literally L=C(x,y). Thus PH applies on its
compact-isotrivial high-genus branch.

## 2. One boundary class cannot be constant

Let K_q=div_C(dq). The degree-zero divisor

    D=(2g-2)E-mu K_q                                   (2.1)

is supported on C minus U. It is nonzero: at any q-pole of order m its
coefficient is (2g-2)m+mu(m+1)>0. A principal positive multiple nD would be
the divisor of a unit on U. Such a unit belongs to k^*, so its divisor on
C is zero, a contradiction. Hence [D] has infinite order.

We recall the full constant-class contradiction rather than treating the
positive-degree class [E] as torsion. Let Y0=C0/G. Its function field embeds
in L by the actual descent, so a rational map from A2 dominates Y0.
Restricting to a line on which this map is nonconstant, then applying
Riemann--Hurwitz to its P1 extension, gives Y0=P1.

If O(E)_K were the scalar extension of a complex line bundle L0, its class
would be G-invariant. The class

    T0=L0^(2g-2) tensor omega_C0^(-mu)

would be a G-invariant degree-zero class. Represent it by a divisor A0 on
C0. For pi:C0->Y0, including stabilizer multiplicities at branch points,

    pi^* pi_* A0 = sum_(gamma in G) gamma_* A0.

The divisor pi_*A0 has degree zero on P1 and is principal. Class invariance
then gives T0^|G| trivial. Transferring back to C_K and taking the function
field norm to L makes |G|[K:k]D principal. Since the faithful cover has
[K:k]=|G|, this contradicts the infinite order of [D]. No G-linearization
of L0 is required. This proves that the polar line-bundle class is NONCONSTANT
on the splitting curve, without assuming a connection on that line bundle.

This is the reviewed E-GENERIC/05 norm mechanism with its complete source
hypotheses written out. Its conclusion is about the balanced class D, not
about torsion of the positive-degree E itself.

## 3. Construct the actual polar correspondence

The horizontal closure Ebar is an effective Cartier divisor on the smooth
surface C0 x Gamma and has no vertical component. It is finite over Gamma:
each component dominates the projective curve Gamma with finite fibres.
It is also flat, since its local Cartier equation is not divisible by a
base parameter and its coordinate module is torsion free over each base DVR.
Its degree over Gamma is mu.

Thus its fibre divisors define a morphism

    psi: Gamma -> Pic^mu(C0), s |-> [O(Ebar_s)].         (3.1)

One may rigidify along any complex point of C0 to use the actual Picard
functor; tensoring by a line bundle pulled back from Gamma does not change
(3.1). The representability/properness input is Stacks 44.6, with C0 smooth
projective over the algebraically closed field C. By Section 2, psi is
nonconstant. In particular g(Gamma)>0, because a morphism from P1 to an
abelian variety is constant; the differential proof below also gives this
directly, without separately using that fact.

Choose a complex point s0 of Gamma and translate psi by -psi(s0) into
Jac(C0). The universal property of the Jacobian gives a homomorphism Phi_E
with

    Phi_E([s-s0]) = psi(s)-psi(s0).                     (3.2)

Because psi is nonconstant, Phi_E is nonzero. The choice of s0 changes only
the translated morphism, not the homomorphism. Equivalently, normalize every
component Z_j of Ebar and write its pole multiplicity as n_j, with maps

    alpha_j: Z_j^nu -> C0, beta_j: Z_j^nu -> Gamma.

Then the correspondence homomorphism is

    Phi_E = sum_j n_j (alpha_j)_* beta_j^*.            (3.3)

A constant alpha_j contributes zero on degree-zero divisor classes. This
formula uses the entire polar divisor of the ACTUAL q; arbitrary boundary
points or an auxiliary curve are not substituted.

The diagonal descent preserves Ebar. Therefore

    psi(gamma s) = gamma_* psi(s).

For a degree-zero divisor sum_l a_l s_l on Gamma, summing this identity
kills any reference-point translation and proves that Phi_E is G-equivariant.
It need not arise from a single G-equivariant map Gamma->C0.

The primary Jacobian input is Milne, Jacobian Varieties (2021 author version
of the 1986 chapter), Proposition 6.1 and Corollary 6.3, printed pp.19--20.
Both curves are smooth complete over C and possess complex base points;
these are exactly the hypotheses needed for the correspondence statement.

## 4. An explicit nonzero dual trace, with all multiplicities

The pullback of invariant differential forms along an Abel map identifies
H0(Jac(C0),Omega^1) with H_C. Milne Proposition 2.2, printed p.6, supplies
this precise isomorphism. It is independent of the base point because
translations preserve invariant differentials.

For omega in H_C, the map T_E induced by Phi_E is explicitly

    T_E(omega)=sum_j n_j Tr_(beta_j)(alpha_j^*omega).    (4.1)

The trace here is the trace of DIFFERENTIALS of a finite map between the
normalizations of polar curves and Gamma. It is neither the source-field
trace L/C(P,Q), the finite branch-value trace, nor a normal divisorial
residue. The coefficient n_j is the pole multiplicity; the degree of beta_j
is already included by its trace and is not inserted again.

Formula (4.1) can be verified on the open set where the polar points split:
it is the derivative of the sum of their Abel images with their pole
multiplicities. It extends through EVERY branch or collision value. Locally
for u=z^e, write a regular differential as z^r dz, r>=0. In the u coordinate
this is (1/e)z^(r+1-e)du. Its trace vanishes unless r+1-e is divisible by e;
the first nonzero case is r=e-1, which contributes a regular multiple of du.
All later cases are regular too. This verifies extension and ramification
bookkeeping, without deleting any special value or treating distinct points
with one value as one point.

Because psi is a nonconstant morphism in characteristic zero, its differential
is nonzero. Invariant one-forms span the cotangent space of the abelian variety
at every point, so some such form has nonzero pullback. Hence T_E is nonzero.
The action gamma_* on Picard classes induces ordinary gamma^* on one-forms
under the Abel identification (compose the Abel map and note the constant
translation). Thus T_E intertwines the chosen inverse-pullback G-actions.
This proves PH1--PH2 and g(Gamma)>=1.

## 5. The rational source kills every invariant holomorphic two-form

An invariant tensor in H_C tensor H_Gamma defines an invariant regular
two-form on C0 x Gamma. It descends rationally to Y=(C0 x Gamma)/G and is
regular at every smooth codimension-one point: the faithful diagonal action
has no divisorial fixed locus. A nonidentity element fixes only finitely
many points in each curve, hence only finitely many points of the product.

It extends to a resolution at each quotient singularity. Here is a direct
local check, avoiding an unproved extension claim. The point stabilizer is
cyclic, as in note 01; in linearized parameters (u,v) its invariant regular
two-form is a sum of invariant monomials

    u^i v^j du wedge dv, i,j>=0.

The vector (i+1,j+1) lies in the invariant character lattice. At an exceptional
toric ray w=(w1,w2) of a regular subdivision, its order is

    (i+1)w1+(j+1)w2-1.

The inner product is an INTEGER, because the monomial differential is
invariant, and is strictly positive since the interior ray has w1,w2>0.
It is therefore at least one, and the displayed order is nonnegative. The
axis divisors are also regular. The same bound holds term by term for a
regular convergent/formal expansion, so no pole appears on the resolution.

But a smooth resolution of Y is a rational surface, since C(Y)=L=C(x,y).
It has no regular two-form. For an explicit birational justification, use
a common point-blowup diagram with P2. Blowup pullback does not create new
global two-forms: a form on the blowup descends off the centre and extends
across that codimension-two point in the locally free canonical sheaf on
the smooth base. H0(P2,omega_P2)=H0(P2,O(-3))=0.

Thus the invariant tensor was zero. This proves PH3. The extension argument
uses the actual cyclic quotient singularities; arbitrary rational two-forms
on an arbitrary normal compactification are not asserted to extend.

## 6. The dual-type exclusion

Finite-dimensional complex representations of a finite group are semisimple,
by averaging a splitting. Let sigma be a common irreducible constituent of
H_C and H_Gamma through the nonzero map T_E. If sigma^dual also occurred in
H_C, then

    sigma^dual tensor sigma subset H_C tensor H_Gamma

would have a nonzero invariant (the identity endomorphism of sigma).
This contradicts PH3. Thus sigma^dual is absent from H_C, proving PH4.

This yields the stronger support statement

    image T_E has only types sigma with
    sigma in Supp(H_C), sigma^dual notin Supp(H_C).     (6.1)

If Supp(H_C) is dual-stable, there is no allowed image and T_E would vanish,
contradicting its source-forced nonvanishing. Equal dual multiplicities are
not required. In the self-dual case one can also apply id tensor T_E to
the inverse tensor of an invariant nondegenerate bilinear form on H_C to
construct the forbidden nonzero invariant two-form directly.

For G an elementary abelian 2-group, its commuting involutions diagonalize
with only characters taking values +/-1, all self-dual. Hence this ENTIRE
unpointed compact-isotrivial sector is excluded, with no degree bound.
For cyclic G, the condition is that the SET of holomorphic eigencharacters
is inverse-stable; again multiplicities may differ.

A separate useful exclusion is Hom_G(Jac(Gamma),Jac(C0))=0: it contradicts
the actual nonzero correspondence (3.3). A mere matching of dimensions or
character supports does not prove a nonzero abelian-variety homomorphism.
The source forces the homomorphism; a prospective synthetic passport must
still realize it.

## 7. A weighted all-finite-value budget for the actual source

Now add the polynomial hypotheses of note 01, in particular every P-c
irreducible/reduced. Let R be the set of finite c whose actual fibre has
geometric genus zero. Note 01 proves R is exactly the finite branch set of
the FAITHFUL MINIMAL cover Gamma->P1. Write h=g(Gamma)>=1, n=|G|, and retain
the infinity index m_infinity, with value one when unramified.
Riemann--Hurwitz for that Galois cover gives the exact equality

    sum_(c in R) (1-1/m_c) + (1-1/m_infinity)
           = 2+(2h-2)/n >= 2.                         (7.1)

Every base point here is complex; above c there are n/m_c points, so its
total ramification contribution is n(1-1/m_c). This explains the weights
without importing source sheet charges e_b f_b.

There must consequently be at least TWO finite rational fibres. If infinity
is unramified, there must be at least THREE. If there are exactly two, infinity
is ramified and

    1/m_1+1/m_2+1/m_infinity <= 1.                     (7.2)

Equality holds exactly when h=1. Thus a source with at most one rational
finite fibre cannot have an isotrivial compact generic curve, even though
one allows all its affine punctures and its polarization to move.

At an unramified finite base value the actual fibre has genus g; at every
ramified finite value it has genus zero. No assertion about its number of
punctures, the degree of Q on that fibre, or finite pointed monodromy is
inserted into the budget. Smoothness of the affine Keller fibres does not
turn an arbitrary rational fibre into A1.

## 8. Exact controls and why the residual branch is real

The localized family y^2=q^n+t, odd n>=5, has splitting Gamma=P1 and a constant
pole bundle E=2 infinity after splitting. Its polar correspondence T_E is zero.
There is no contradiction: y is an extra unit on its actual affine source,
so the infinite-order argument in Section 2 fails. This separates compact
isotriviality from the original-plane unit/coframe package.

The original polynomial-plane control from note 01 has

    y^2=x^n+t^2+1,  a^(2n)=t^2+1,
    C0: Y^2=X^n+1, Gamma: t^2=a^(2n)-1.

It has h=n-1, finite indices 2n,2n and infinity index n. Direct substitution
in (7.1) gives

    2(1-1/(2n))+(1-1/n)=3-2/n
      =2+(2(n-1)-2)/(2n).

For ordinary pullback by a primitive 2n-th root zeta, the descent action on
C0 is (X,Y)->(zeta^-2 X,zeta^-n Y). The complete bases

    X^j dX/Y, 0<=j<=(n-3)/2,
    a^j da/t, 0<=j<=n-2,

have characters respectively

    n-2,n-4,...,1  and  1,2,...,n-1  modulo 2n.

The first set is NOT inverse-stable. The two spaces share types, but no
pair of displayed positive exponents sums to 2n, so their tensor has no
invariant. Inverting every character for our left-action convention changes
none of these conclusions. This is an exact all-n representation check,
not a claimed CAS execution. The bases are complete by the standard
hyperelliptic regularity and pole-order calculation.

Thus rationality alone does not force the missing dual type to occur. This
control has retained affine critical points and its supplied q does not
have the Keller coframe; it is not a counterexample. The formulas explain
why the new argument excludes a large monodromy sector but not every
isotrivial polynomial pencil.

For y^2=q^n+q+t, no compact-isotrivial input is supplied by this note; its
known weighted obstruction remains a separate test. The new argument is
not a claim that a nonzero weighted class forces or refutes an unpointed
trivialization.

## 9. Remaining source gap, imports and review obligations

What is source-forced here is a NONZERO correspondence and a missing dual
Hodge type. It is not another existence criterion for the same weighted
moment. The remaining compact-isotrivial survivor must have positive-genus
minimal Gamma, at least two rational finite fibres with (7.1), and a genuinely
unpaired irreducible type supporting the actual polar correspondence.
The non-isotrivial compact-generic case is not addressed by this proof.
No universal E or JC2 conclusion is claimed.

Primary sources checked at theorem level: Stacks 44.6 (0B9R), Picard
representability and smooth proper degree components for a complex smooth
projective curve; Stacks 54.17.2 (0C5S), the common point-blowup comparison;
Stacks 53.12 (0C1B), Riemann--Hurwitz with residue degrees. Milne, Jacobian
Varieties, author version dated 12 June 2021, Proposition 2.2 p.6,
Proposition 6.1 p.19 and Corollary 6.3 p.20 were read in the primary PDF,
including visual inspection of those pages. The local quotient/form extension
and the source norm contradiction are proved above. All ingredients are
classical; novelty of this exact source synthesis remains unresolved.

Fresh Luna obligations: verify actual G-equivariance of the horizontal pole
divisor and of (3.3), including the inverse-pullback convention; prove psi
nonconstant via the SAME balanced source divisor; check (4.1) through every
collision and all multiplicities; check extension of invariant two-forms on
the cyclic quotient resolution rather than assuming it; verify (6.1) for
non-self-dual representations and unequal multiplicities; then couple note
01's ALL-value statement to (7.1). Independently reconstruct the Kummer
control and do not replace an arbitrary splitting cover by the minimal one
without checking faithfulness. No acceptance or execution is asserted here.
