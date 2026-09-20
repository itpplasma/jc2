# A0-19/20 integration — full primitive test and exact dual-factor boundary

20 September 2026. Scoped research handoff only. **The new mathematics remains
AUTHOR-PROOF pending fresh Luna review. A0 and unrestricted JC2 remain OPEN.**
No shared dashboard, earlier review, or other lane was edited.

Initial live main: `cefdd4148f0bad3754df1905c4257dd896d2d8c6`.
Pre-write main for this record: `f83a3a28dddbb5a5625ae6b9884b712670c58154`,
refreshed twice. All intervening comparisons and relevant arriving A0 reviews
were read. The latest comparison adds the separate frame-contraction control
and other lanes, not changes to the mathematical inputs of the two packets.

## 1. Actual remote research writes

These were GitHub contents-API commits on remote main and were fetched back
by their returned commit SHAs. They are not local-only artifacts or claims
that a local git push command ran.

| File in this directory | Remote commit | Verified blob |
|---|---|---|
| 19-complete-branch-residues-without-global-extension.md | e854fd026a57aabafc8f82229bcb47aaa4f4d79c | fb522e28a77091b3a637f8381f614a0e8bf94a99 |
| 20-mixed-dual-jet-pairing-and-maximal-integral-annihilation.md | a0bd1f76110552ea3d6270b7dfb4fd5ab41a5f9a | 8bfd90eebb08a88dac5d1ba1d8fd926970243335 |

No CAS, Lean, repository gate or independent review was executed by this
author. The mathematical controls in the notes are explicit paper calculations.
The whole repository was not checked out. API write/read verification is not
a mathematical replay receipt. No failure of a local Git command is asserted
for this turn, since no such command was needed or executed.

## 2. New universal comparison, not another M1 detector

For the actual source B, its normalizer S, H=D_A S and its height-one
saturation Hsat INSIDE B, A0-19 proves

    H^1_dR(B/Hsat)=C^s,
    H^2_dR(Hsat_0)=C^s,

where s counts INDIVIDUAL missing components, including e=1 and different
components over the same target curve. For every c in Hsat_0 it gives

    all individual residues of a polynomial primitive vanish
       iff c has an Hsat_0-valued polynomial primitive.

This is the complete restricted test. A0-15's scalar test only provided a
K0-valued primitive and could lose s-r directions. The full transfer map in
our normalized residue basis has weights e_j f_j; in A0-10's divisor-frame
basis it has weights -f_j, as required by its normalization. Its whole kernel
has dimension s-r, not merely its intersection with a displayed subspace.

The proof is an algebraic localization argument. Localize away from the union
of the target component primes; saturation makes the map on M=B/Hsat
injective. Its quotient has no generic or height-one support but need NOT
have finitely many support points. Every cyclic A-submodule has finite length,
so the entire quotient is a direct sum of point Weyl modules. Their H^0 and
H^1 vanish, giving an ISOMORPHISM on H^1, not merely an injection. The actual
tame factors then give the constants of each residue function field k_j,
which are C. Polynomial de Rham integration and a polynomial target trace
correction give the restricted primitive descent.

Therefore the full-cohomology/test conclusion no longer requires A0-07's
geometric D-module realization, IC machinery, holonomicity of B, or extension
of a generic isomorphism across exceptional points. This is the exact proposed
dependency removal, conditional on review of A0-19. It is not a new proof of
the complete geometric realization itself, and it does not force a source-
nonzero residue vector to vanish.

## 3. Direct treatment of the trace-dual factor

For each actual signed divisorial lattice I_D and trace dual I_D^vee, write
one tame branch as

    h=t^e, g=t^-n G(t), b=t^(n+1-e) B(t).

A0-20 computes the entire ordinary pole of b dg as

    rho=(1/e)[t^(e-1)] B(t)(tG'(t)-nG(t)),
    b dg modulo the local hull = rho dh/h.

No other negative ordinary power and no polar ordinary tangent coefficient
can occur. Thus jets modulo t^e determine this quantity EXACTLY. The pairing
has rank e-1 for 0<=n<e and rank e otherwise; every signed n and e=1 is kept.

If a finite polynomial sum theta=sum b dg has zero individual pairings, then

    theta - F^*Tr(theta)/mu

is an explicit Hsat_0-valued polynomial primitive for its trace-centered
curvature. This extends the integral-bracket annihilation to nonintegral
nonresonant terms and to coupled zero-pairing sums. It is not just a necessary
condition or a scalar-trace cancellation test.

However a uniform extension to ALL trace-dual factors is impossible:

    {b in S^vee : for every g in S, b dg = df + omega
       for some f in B and Hsat-valued polynomial omega} = S.

For every b in S^vee minus S, the proof supplies a witness among ANY fixed
finite A-module generating set of S. It does not replace the witness by an
unrealized formal t^r. Allowing a different polynomial exact correction for
each g does not repair the nonzero normal residue.

Finally

    I_D^vee=I_(R-D), R=sum_missing(e_j-1)E_j,
    I_(sum e_j E_j)^vee=ideal of the reduced missing boundary in S.

This identifies the integral half of the whole-missing frame as an ACTUAL
finite ideal. It does not make the other half integral or turn that ideal
into the unit ideal of S. Its extension to B being the unit ideal is already
accounted for by A0-16's complementary normalized determinant module.

## 4. What the attack did NOT accomplish

For the full missing frame the pairing is STILL (1,...,1). The complete test
therefore does not produce its restricted primitive. This agrees with all
prior nonvanishing proofs; it is not an additional independent contradiction.

The failed attempted extension was to replace the integral factor in A0-15
by an arbitrary trace-dual factor, allowing exact polynomial corrections.
Theorem MU now gives its exact maximal domain. A coupled proof for the
particular boundary curvature, or a different source-specific invariant,
is still required. One must not count the failure of the uniform extension
as evidence that an arbitrary source counterexample cannot exist.

The arriving file 20-astra-frame-contraction-index.md was read at
f83a3a28 (blob fafb7a50550dc5d6024fe8584e9fb5191f6599af). It is a SEPARATE
author derivation, not a review of our A0-20. Its determinant-index calculation
shows why contracting the polynomial sections and restoring the dual frame
introduces a reciprocal parameter sector. No target-residue comparison or
annihilation is imported from it. We did not restart that contraction under
a new name or claim the other author's control as this packet's discovery.

## 5. Source pins and reviewed versus new inputs

The needed unchanged source inputs are:

* A0-04, differential hull and actual ordinary residue sectors, with its
  scoped reviews; A0-05, open-source/localization/codifferent and the definition
  of saturation. The new proof uses no holonomicity-dependent part of A0-05.
* A0-10, finite divisorial lattices and both polynomial frame halves, with
  A0-11/A0-12 reviews and the explicit depth/finite-flat repair in A0-13.
* A0-13 for the SCALAR comparison only. A0-19's full restricted-cohomology
  calculation itself does not import the scalar trace-image theorem.
* A0-15 for the existing integral primitive and its canonical radial example.
  Its newly arriving 16-luna-review-canonical-radial-residues.md and the
  18-luna-review-trace-primitive-continuation.md were read, not rerun.

Historical novelty remains unresolved. No newly discovered external theorem
is used in the two proofs. Exploratory literature searches were not promoted
to theorem imports. The proofs include the elementary point-module, Laurent
and finite-matrix calculations needed for their new assertions.

## 6. Finite independent review contract

BR: independently prove arbitrary-support point-module lower cohomology,
saturation injection, both directions of the H^1 localization isomorphism,
the actual completed-source and tangent-field adapters, and the polynomial
restricted-primitive descent. Mutation: impose a fictitious finite support
set on the C(v)/C[v] control; the reviewer must reject it. Mutation: count f
split residues as f independent GLOBAL constants; the reviewer must reject it.

MJ: check the two exact exponent bounds, the antidiagonal rank for every signed
n, and the ordinary/tangential distinction. The lower bound 1-2e leaves ONE
negative ordinary exponent -e, not a whole unspecified Laurent tail.

MU: reconstruct the finite-global-generator witness, including the derivatives
of localized target coefficients and the codifferent correction. Test a polar
nonresonant pair as a POSITIVE annihilation example and a logarithmic pair as
a NEGATIVE one. This is a universal-factor theorem, not a claim that no
specially coupled sum can cancel.

DI: verify the dual divisor and actual reduced ideal, including unramified
missing primes and singular non-Cartier points. Preserve the distinction
between I tensor_S B and a target-base-changed finite module.

Suggested integration after review only: add the complete branchwise test and
its analytic-extension bypass as a child of the existing A0 source/tame nodes;
record the mixed-dual pairing, its explicit zero-pairing primitive and maximal
uniform domain. Do not mark A0, C0, E, or the restricted-primitive source-forcing
parent closed. The exact remaining question is an independent polynomial-
source incompatibility for the nonzero whole-missing vector.
