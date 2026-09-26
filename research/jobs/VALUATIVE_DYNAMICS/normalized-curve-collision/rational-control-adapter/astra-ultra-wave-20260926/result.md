# Exact rational-control adapter

Status: worker evidence, pending fresh independent Luna review; no promotion.
Job: `VALUATIVE_DYNAMICS/normalized-curve-collision/rational-control-adapter`.
Base inspected: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
Mode/result: FALSIFY / precise no-go for replacing the entire curve by its
dense étale open. All calculations are over Q, with geometry over C.

## Source definitions and claim being tested

The authoritative controls in `docs/proof-graph.yaml` metadata and
`research/coord-20260925/strategy-round/admission-card.md` are

    H7(x,y) = (y^5, (y^10-x-1/y)/(5y^4)),     J_H7 = 1,
    T(x,y)  = (x^10/y, y^2/x^9),             J_T  = 11.

The proposal `research/coord-20260926/replenishment/normalized-curves-proposal.md`
also specifies this T and the exact evaluation T(t,t^10)=(1,t^11).
The alternative pair (y/x^10,x^11) is not the repository's T; it is not
substituted here. Evidence hashes and the scoped input patch digest are in
`evidence-freeze.json`.

The tested weakening is: a closed curve C with Cν=A1 and an ambient
rational map étale on a dense open of C should have degree-one induced
normalization map after extension. This weakening is false. The missing
hypothesis is an étale ambient neighborhood of every point of the whole C.
For a polynomial map, étaleness everywhere on C suffices; global étaleness
away from C is not necessary. These controls do not independently prove
that sufficient statement, which is the sibling proof's review scope.

## H7: the lost finite parameter is an actual pole

The second coordinate in reduced form is

    Q = (y^11-xy-1)/(5y^5).

Its numerator is −1 modulo y. Thus H7 has maximal affine regular domain
U_H={y≠0}, and it is étale everywhere there. In particular it is not
regular at any point of the excluded affine line y=0.

Take the closed smooth curve C_H={x=y^10}, with primitive normalization

    γ_H:A1_t → C_H,              γ_H(t)=(t^10,t).

The inverse normalization coordinate is y, so no covering degree is
hidden in γ_H. The actual source curve is C_H∩U_H=γ_H(C*), and the
complete removed finite parameter set is exactly {0}. Substitution gives

    H7 γ_H(t)=(t^5,−1/(5t^5)),   t≠0.

The closed image D_H is the smooth hyperbola 5UV+1=0. Its normalization
is itself, with coordinate s=U:

    D_Hν=C*_s,  ν_D(s)=(s,−1/(5s)),  h_H:C*_t→C*_s,  s=t^5.

On rings, C[s,s⁻¹]→C[t,t⁻¹] is finite free of rank five, with basis
1,t,t²,t³,t⁴. Its function-field degree is five. The derivative 5t⁴
is a unit on C*, so this actual degree-five cover is finite étale.

The morphism from the entire source normalization A1_t to D_Hν does
not exist: the second plane coordinate has pole order five at t=0.
On smooth projective completions the cover is P1_t→P1_s, s=t^5.
It has ramification index five at t=0 and at t=∞, and no other
ramification. Both s=0 and s=∞ are omitted from the affine hyperbola;
t=0 is the extra *finite* point removed from the original A1_t.
Thus the ramification at t=0 lies over an infinity point of D_Hν,
not over a finite point of the affine hyperbola.

There are no hidden cancellation exceptions for polynomial source curves:
for γ(t)=(a(t),b(t)) with b nonzero, every root r of b is removed, and

    ord_r(P γ)=5 ord_r b,       ord_r(Q γ)=−5 ord_r b,

because b^11−ab−1 evaluates to −1 there. If b is a nonzero constant,
there are no removed finite parameters; if b≡0, the entire curve lies
outside the ambient domain. No artificial filling of the y=0 divisor
is used in the displayed degree-five control.

## Torus T: the composition extends, the ambient source does not

The reduced denominators y and x^9 show that T has maximal affine
regular domain U_T={xy≠0}; it is étale there since J_T=11. Neither
coordinate quotient has a regular extension to a neighborhood of (0,0).

Take C_T={y=x^10} with primitive normalization γ_T(t)=(t,t^10).
The actual domain is again exactly C*_t, with removed finite parameter
set {0}. The required evaluation uses both original coordinates:

    T γ_T(t)=(t^10/t^10,t^20/t^9)=(1,t^11),     t≠0.

Let D_T={U=1} be the reduced closed image. Then

    D_Tν=A1_s,  ν_D(s)=(1,s),  h_T°:C*_t→A1_s,  s=t^11.

The actual image is s≠0. The map h_T° is not finite as a map to A1_s:
its image C* is not closed. After restricting the target to C*_s, it
is finite free of rank eleven and étale. Its function-field degree is
eleven in either description.

The curve composition alone has the unique polynomial extension

    hbar_T:A1_t→A1_s,             s=t^11.

This extension is finite of degree eleven and has ramification index
eleven at precisely the removed finite parameter t=0. Its projective
completion also has ramification index eleven at ∞. The affine target
point s=0 is missing from the actual image, even though it occurs in
the closure and the extended curve map.

The curve extension cannot supply an étale ambient neighborhood at the
missing origin, even by replacing T with some other regular morphism
which agrees on this curve. Indeed γ_T′(0)=(1,0), whereas
(Tγ_T)_extended′(0)=(0,0). The chain rule would require an invertible
ambient differential to kill the nonzero vector (1,0), an impossibility.
The original rational T also has its uncancelled ambient poles along
the two coordinate axes. Cancellation after curve substitution does
not cancel these poles in the plane local ring.

More generally, for a polynomial γ=(a,b) with both coordinates nonzero
polynomials, the removed set is V(ab). At a common zero r with orders
α=ord_r a and β=ord_r b, the restricted coordinate orders are
10α−β and 2β−9α. Nonnegative orders can permit a curve extension,
but every such r remains outside the ambient domain. Here (α,β)=(1,10),
giving orders 0 and 11. This distinction is the exact source-adapter test.

## Polynomial degree-two calibration and positive control

For F₀(x,y)=(x²,y) on the whole plane and C₀={y=0}, both source and
target normalization are A1, with γ₀(t)=(t,0) and h₀(t)=t².
The map is polynomial at every source point: there are no removed
finite parameters. Its normalization degree is two, and its ramification
index at t=0 is two. The failed hypothesis is J_F₀=2x=0 at γ₀(0).
The projective cover has its other ramification point at infinity.
Removing zero yields an étale degree-two cover C*→C*, at the expense
of removing a required finite source parameter.

For a positive control, G(x,y)=(x,xy²+y) has nonconstant Jacobian
1+2xy but is étale at every point of C={x=0}. It maps γ(t)=(0,t)
to (0,t), with normalization degree one. Thus nonconstant global
Jacobian alone is not the exclusion: its vanishing on the tested curve
is what defeats F₀, while H7 and T fail regularity on the entire curve.

## Exact independent certificate

`certificate.py` computes the ambient Jacobians, reduced denominators,
curve substitutions, local orders, and the tangent obstruction. For
n=5,11,2 it verifies irreducibility of t^n−s over Q(s), and the
discriminants 3125s⁴, −285311670611s¹⁰, and 4s, respectively.
Geometrically, t^n−s is Eisenstein at s over C[s], proving degree n
over C(s) as well. The local coordinates s=t^n at zero and
1/s=(1/t)^n at infinity give all stated ramification indices directly.
The rank-n module bases also prove finiteness without a numerical oracle.

The deliberately mutated control T_bad=(x^10/y,xy) has exactly the
same composition (1,t^11) on C_T, but J_T_bad=11x^10/y is nonconstant.
The certificate rejects it as a constant-J ambient control. This detects
the specified second-coordinate substitution error; curve evaluation
alone would fail to detect it. The positive control and F₀ exercise
both sides of the along-curve étaleness condition.

Executed successfully with Python and SymPy 1.14.0; all exact assertions
passed. The reproducible output is `certificate.json`. This computation
checks mathematical behavior, not whether files match the proposed patch.

## Precise outcome and remaining boundary

First invalid bridge in the rejected weakening: identifying the
normalization of C∩U, which is C*, with the normalization of the entire
closed C, which is A1, or treating an extended curve composition as an
ambient étale extension. H7 additionally demonstrates that the target
normalization can be C* rather than A1 when the finite source point is lost.

Surviving suffix: whole-curve regularity and étaleness can still support
lemma A, with no need for ambient étaleness away from C. The rational
controls do not contradict that lemma and cannot be admitted as polynomial
Keller sources. This packet proves only the explicit control obstruction;
it supplies no actual Keller counterexample, collision producer,
conductor bound, periodicity, or ambient inverse theorem.

Next distinct test: on an actual whole-curve polynomial Keller orbit,
test whether the off-diagonal fibre product meets C_n×C_n. Repeating
these punctured controls or changing monomial degrees cannot produce
the missing same-source collision. Fresh independent Luna review is
required before controller use of this packet as decisive evidence.
