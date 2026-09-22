# Independent audit of the connected pole boundary

22 September 2026. Fresh independent Astra Low review.

VERDICT: PASS.

REVIEWED SCOPE: For an actual polynomial Keller pair on the unchanged affine
plane, on the stated common boundary resolution, the reduced union B* of
both pole fibres is connected, nonempty, SNC, boundary-supported, and
contains the strict original infinity line. Its two asserted H1 groups
vanish; its generic-fibre restriction is exactly the reduced mate-pole
marking; the displayed residue map is surjective for sufficiently general
finite fibres. Further boundary point blowups preserve these conclusions.

FIRST BAD BRIDGE: none.

## Frozen inputs

Base: `6e2009f43879cb7ca42826fbc6b2611b4dae53b5`.
Proof SHA-256: `ea3b8434b8e5efaa0cdda218053fe0d688427300aaeba63d3a2a037b95d9b2c5`.
Patch SHA-256: `f330d4c3f47cb48cd9b2cae480f405d3bccfbf3e3192b8c760cdf7f950dbe542`.

I recomputed both hashes and all four dependency hashes in freeze.json;
all matched. Applying candidate.patch in an empty temporary directory
exited zero and reconstructed proof.md byte for byte. These are provenance
checks, not behavioral mathematical tests. The candidate was not changed.
I read the current plan/frontier, relevant mathematical contract, exact
constant-field adapter and scoped review, adjoint-carrier review, and C3
control. No CAS or formal verification is claimed.

## Independent reconstruction

The imported generic-integrality argument has the required original-plane
hypotheses for each coordinate separately. A relative constant-field curve
is finite over the coordinate line and dominated by A2; a source affine
line with nonconstant coordinate restricts to a dominant map to it. Its
normalization is rational and can omit only one projective point: two
punctures would supply a nonconstant unit pulling back to A1. Thus its
coordinate ring is C[w], with w polynomial on the source by normality.
A nontrivial finite factor is u=h(w), deg h>1, impossible because a root of
h' has a nonempty polynomial w-fibre and du is nowhere zero. The same
argument holds for v. This reconstructs precisely the imported adapter,
without using the stronger directional ramification theorem.

Stein factorization therefore has trivial finite factor for either map
from Y. Both compact infinity fibres have connected support, even when
nonreduced. Properness used here is that of Y over P1, not that of the
original affine Keller map. The valuation of a polynomial of degree d
along the original infinity line is -d; point blowups do not remove its
strict transform or alter that valuation. Hence both connected supports
contain L and their union is connected. All pole components lie outside
X. A reduced subunion of the boundary SNC divisor is SNC. Resolving the
second pencil does not undo the first morphism. The identical reasoning
works after further boundary point blowups.

On the generic u-fibre, every vertical component disappears. A horizontal
boundary component meets that fibre in the point with residue field C(E),
a finite separable extension of C(u). Localization of its reduced local
equation has multiplicity one. Distinct components cannot meet on this
generic fibre because their finitely many intersections have closed base
values. Equivalently, avoiding their branch values and crossings gives
transverse reduced intersections on sufficiently general complex fibres.
Thus reduction and restriction commute here, although they need not for
arbitrary special fibres. The support of the full restricted divisor
v*(infinity) is exactly D; B_u contributes nothing. No finite-v source
puncture is accidentally marked. The Keller differential identity makes
v nonconstant on the generic u-curve, so D is nonempty.

The cohomology argument requires only H1(O_Y)=0 and a nonempty connected
reduced proper divisor. The former holds for a point blowup of P2 and is
preserved under all subsequent point blowups. On each proper irreducible
component of B*, regular functions are constant; reducedness injects a
section into its component restrictions and connectedness identifies their
constants. Thus H0(O_Y)->H0(O_B*) is the isomorphism C->C. The restriction
long exact sequence gives H1(O_Y(-B*))=0. Surface duality has the correct
sign and degree: its dual is H1(omega_Y tensor O_Y(B*)). No H1(O_B*)
vanishing is asserted or needed.

For smooth F transverse to B*, tensoring 0->O_Y(-F)->O_Y->O_F->0
by omega_Y(F+B*) yields kernel omega_Y(B*). Adjunction makes the quotient
omega_F tensor O_F(B*)=omega_F(D). The connecting homomorphism targets
the zero H1(omega_Y(B*)), establishing the asserted H0 surjection. The
local residue description also agrees: with F=(t=0), B*=(s=0), the
residue of dt wedge ds/(t s) is ds/s, allowing exactly a simple marked
pole. This applies over C(u) as well to the divisor identification; the
stated H0 surjectivity is the fixed-surface, general-complex-fibre claim.

## Primary imports and controls

I checked the full statement and displayed proof of
[Stacks Theorem 37.53.4, 03H0](https://stacks.math.columbia.edu/tag/03H0).
Its hypotheses hold because Y->P1 is proper and P1 is Noetherian; normality
and the unchanged function field make its finite normalization factor P1.
I checked Lemma 48.27.1 and the displayed duality specialization through
Remark 48.27.6 in [Stacks Section 48.27](https://stacks.math.columbia.edu/tag/0FVU).
Use the line bundle O_Y(-B*), dimension two and cohomological degree one.

For the closest marking control, finite-v omitted points remain outside D,
exactly as required by the finite adjoint carrier. Replacing B* by an
arbitrary disconnected reduced subunion would leave a cokernel C^(r-1)
in the structure-sheaf sequence for r connected components; the claimed
vanishing would fail by this very calculation. The C3 control has surface
fibres and duality in dimension three, so this proof neither supplies its
curve-adjunction consumer nor any invertibility implication.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: The complete stated boundary and residue
adapter passes. Any subsequent translation of global sections into constant
polynomial coefficients needs its own exact proof.

UNNECESSARY DEPENDENCIES: The directional ramification bound itself and
the finite adjoint carrier theorem are not premises of this boundary lemma;
only the former's constant-field adapter is used. For the vanishing alone,
SNC and rational components are stronger than necessary: connected reduced
proper support and H1(O_Y)=0 suffice. The Keller hypothesis supplies the
coordinate adapters and the nonconstant mate, not an inverse theorem.

NON-CLAIMS: No constant coefficient kernel, no parameter-independent
marked adjoint equations, no unit section, no source ideal generation,
no inverse identity, and no novelty determination. No properness of
X->A2 or X->A1 is inferred. This is not an unrestricted JC2 resolution.

REOPENING CONDITION: A changed pole marking, a rational mate with affine
poles, a change of source surface or constant-field hypothesis, or a new
claim about coefficient dependence needs fresh review.

Only this review file was written. No authoritative state, index, commit,
or push was changed.
