# Independent audit of the Kaliman connection restart

22 September 2026. Fresh Astra Low audit using proof-audit; reviewer is
independent of the external author.

VERDICT: PASS.

REVIEWED SCOPE: Existential target-coordinate reselection for any actual
plane Keller pair; torsion-freeness of the newly built Hamiltonian cokernel;
the nonzero positive compact-cohomology orbit under hypothetical
noninvertibility; and equivalence of its finite generation with uniform
finite-base pole-order bounds. The latter bounds remain OPEN.

FIRST BAD BRIDGE: none in the asserted reduction. No bound is established.

## Frozen packet and reused imports

Reviewed commit: 8a19d0510736ece7e495411902871ebab507396b.
Proof SHA-256: 6a7271b0fc0de39b5c861eaa69b6a0b7b9d840aa2d7cf525f7ff767523d62349.
The worktree proof matches the exact committed bytes. The companion
freeze.json pins the proof and reused scoped dependencies. The author's
older mathematical base and the advanced shared HEAD do not alter this
reproducible incoming commit.

I read the repaired w16-kaliman adapter and its independent review, not
merely the adapter's title or W16 claim. Its preservation proof first
normalizes Jac(P,Q) to one and imports an actual polynomial target
automorphism. That step precedes any partial-normalizer or W16 hypotheses.
The review explicitly checked the constructive primary statement on p.45,
the shear on p.49 and final coordinate selection on p.50 of Kaliman,
[On the Jacobian conjecture](https://www.ams.org/journals/proc/1993-117-01/S0002-9939-1993-1106179-7/).
Its prescribed scalar repair is present in the current adapter and in the
new proof.

This audit reuses that unchanged scoped primary import. The recorded PDF
SHA-256 is 1b04d6b922f801976cbbcd093a6b89a94390bc749a5476be12ba0ba57aa979af.
The cited cached file is absent in this checkout; fresh publisher access
failed, including a 403 for the PDF. I therefore do not claim a fresh
primary-paper read or a new reconstruction of Kaliman's proof. This is
not an unsupported replacement of the constructive statement by the weaker
logical equivalence of conjectures. The existing review records exactly
the constructive statement needed here. Friedland's ancestry citation is
not load-bearing for any inference below and is not newly audited.

I reused the unchanged marked-constancy, constant-residue, generic
exact-image-avoidance, all-genus module, connection-orbit, directional
rank-zero exclusion, and finite-connection-consumer scoped reviews. These
retain their own source and literature boundaries. PLAN changes and the
frontier were refreshed; old geometric proofs were not promoted anew.

## Same source, rebuilt direction

Include the initial scalar normalization and final second-output scaling
in a single target automorphism A. The supplied first coordinate u has
irreducible affine fibres; the latter scaling changes none of them and
restores Jac(u,v)=1. The polynomial inverse of A proves both inclusions
C[u,v]=C[P,Q] inside the unchanged S=C[x,y]. Thus the source, generated
subring, fraction extension and integral closure are literally unchanged.
There is no need for an old chart, old degree pair or old genus to survive.

In contrast, C[u], the generic curve, the marking, the two derivations,
the quotient H and its connection are rebuilt. The candidate consistently
reapplies results quantified over actual Keller pairs; it does not assert
an identification with the former direction's modules. Given an inverse
G' to A composed with F, composing G' with A gives both inverse identities
for F by associativity and A inverse. This verifies the original endpoint,
including both compositions, rather than only a generated-field assertion.

## Torsion and nonzero positive orbit

Every new affine fibre is both smooth and irreducible. Its induced delta
is nonzero and tangent everywhere; the constants of its function field
are C by the finite-separable-extension argument. If delta(b)=(u-c)a,
the residue of b on that fibre is therefore a constant b0. The fibre is
reduced, so this equality means exactly b-b0 in (u-c)S. Writing it as
(u-c)b1 and cancelling gives a=delta(b1). Thus multiplication by every
u-c is injective on H, and factorization over C proves absence of all
B-torsion. Localization H->H_K is injective without assuming H finite.
Connectedness of proper completions plays no role in this argument.

One scope point matters for rebuilding the input: source-unit-ideal
generation of the logarithmic module is a positive-rank theorem. It is
not available for an automorphism direction with (g,k)=(0,1). Under the
candidate's hypothetical noninvertibility assumption, the already reviewed
all-direction theorem excludes this rank-zero case. Apply that result
first, then the positive-rank module theorem and constant descent to obtain
a nonzero new U_D. The candidate explicitly cites this rank-zero exclusion;
its subsequent unit-ideal sentence is sound in that established context,
not an independent substitute for excluding rank zero.

Generic exact-image avoidance makes the classes of nonzero U_D nonzero
in H_K. Constant residues imply that every positive iterate has zero
residues at every omitted generic point, including zero residues at
unmarked punctures. The reviewed curve-cohomology comparison bounds the
positive generic span by 2g. N_plus is stable because differentiating a
polynomial coefficient adds a lower iterate still indexed at least one.
If N_plus were zero, nabla would kill every initial class; the polynomial
Poincare kernel lemma would kill those classes themselves, contradicting
generic nonvanishing. Since H injects into H_K, its nonzero positive orbit
also has nonzero generic span. Hence g>0 for a surviving rebuilt direction.
This says nothing about preserving the genus of an earlier direction.

## Exact remaining denominator obligation

V=K N_plus is finite-dimensional and connection-stable: extend by the
Leibniz rule to rational coefficients. Choose a K-basis and a finite
complex basis of U_D. The connection matrix and first derivatives of
that initial basis have rational coordinates. The ring obtained by
inverting their finitely many denominator factors is preserved by ordinary
d/du and multiplication by the matrix. Induction therefore gives one
finite support Sigma for all possible poles of all iterates.

Finite B-generators imply a common denominator in any fixed K-basis.
Conversely a bound for every coordinate valuation at every c in Sigma
clears all finite poles simultaneously; a rational function with no
finite poles is a polynomial. All B-linear combinations remain in this
same lattice. Its submodule is finite because B is Noetherian. Crucially,
injectivity of H->H_K identifies this generic image with the literal
N_plus. Thus no localization kernel remains hidden in this equivalence.
No bound on polynomial degree or growth at infinity is needed.

The rank-one example with exponent -1/2 correctly distinguishes fixed
pole support from bounded pole order: its falling factorial never vanishes,
and the pole order grows at every differentiation. It is not offered as
an actual plane Keller counterexample. Regular singularity alone therefore
does not supply the missing bounds. The algebraic argument needs no CAS
or build; none is reported.

REPLACEMENT ARGUMENT: none required. The positive-rank ordering above
makes explicit an existing cited dependency rather than adding a hypothesis.

CONDITIONAL SUFFIX THAT SURVIVES: Uniform bounds for the new positive
orbit, for a suitably selected all-irreducible-fibre pair attached to every
hypothetical counterexample, imply a nonzero finite stable submodule.
The reviewed finite-connection consumer excludes it. Inverse identities
then return to the original pair through A. The uniform bounds are not
proved by this review or candidate.

UNNECESSARY DEPENDENCIES: W16 admission, partial normalizers, old degrees,
Friedland's whole-module finiteness criterion and source-unit-ideal
generation after nonzero U_D is established are not used in the new
torsion or denominator-equivalence argument. The direct cancellation
proof avoids invoking the whole fibre-torsion dictionary.

NON-CLAIMS: No all-directions torsion theorem, transport of old adjoints,
old-genus preservation, uniform pole-order bound, finite-orbit producer,
new rational-fibre theorem, formal verification, or unrestricted JC2 proof.
This is a sufficient existential route. The dimension-specific dependencies
remain relative-curve cohomology and the plane polynomial Poincare/coframe
argument; the higher-dimensional normalization control is not excluded.

REOPENING CONDITION: A changed constructive target-change premise or
geometric input needs review. Progress on this route requires a new
actual-plane argument for finite-base pole-order bounds, not another
proof of fixed pole support or complete-fibre connectedness.

Only this review and its freeze.json were written. Existing reviews,
author files, authoritative state, index, commits and pushes were untouched.
