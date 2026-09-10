# Two-line coefficient follow-through

10 September 2026. JC2 remains open. These are scoped paper arguments with
independent reviews; no unrestricted nilpotence producer is established.

The completed fixed degree-(6,9) prototype is recorded in
[its statement and replay packet](degree-6-9-certificate/statement.md). The
standalone replay reconstructs the original Jacobian equations independently,
retains every branch of factored equations, and reaches an exact unit identity.
The frozen packet was independently reviewed both for algebraic operations
and for the geometric/orbit adapter. The review reports remain attached.

The reusable consequence is [outer-face elimination](outer-face-elimination.md):
for arbitrary positive aligned two-line multiplicities, the full supports lie
inside their corner rectangles. [The zero-weight argument](zero-weight-boundary.md)
aligns their boundary rows under its additional coprimality hypotheses. Both
frozen arguments passed scoped independent review; review-input hashes identify
the exact texts. Historical author-status headers are preserved, with current
review status given here and in PLAN.md.

These eliminate exterior and some boundary data, not the strictly interior
coefficients. The latter must be controlled using the entire constant-Jacobian
identity. The prototype was a discovery experiment for that propagation, not
a substitute for the arbitrary-degree proof.

## Structural explanation of the prototype

The [quadratic-in-one-variable theorem](quadratic-variable/proof.md) gives a
shorter paper explanation, with no x-degree bound. Every Keller pair with
one component of y-degree two has an explicit polynomial inverse. The proof
retains all constants in a finite fractional-power expansion and proves
regularity of the rational shift using polynomiality of the whole mate.
It does not simply prohibit individual negative Laurent terms.

The frozen universal calculation and inverse transport passed independent
review; supporting checkers passed 67 identity checks and five inverse checks.
These tests supplement the all-degree paper argument. At integration the two
checkers were made read-only and their proof path relative to the script; the
mathematical assertions and frozen proof are unchanged, and both checks were
rerun to produce the committed evidence. Combined with rectangle
containment, the theorem excludes every aligned two-line sector with
min(ap,bp,aq,bq)=2: its displayed normal form makes the quadratic component's ordinary top a power of one linear form, contradicting two distinct positive-multiplicity factors. In particular the prototype has y-degrees (2,3), which its
stronger odd-degree exclusion directly forbids. The exact computational packet
is retained as reproducible evidence for the original coefficient experiment;
it is no longer a required dependency of this shorter exclusion proof.

The next question is whether the pole-regularity mechanism survives a
higher-degree depressed polynomial, where several rational coefficient
functions can cancel. Nothing here proves that universal assertion.

## Uniform coprime pole algebra and the remaining resonance

The [universal initial-algebra theorem](universal-pole-initial.md) has passed
independent all-degree review, including its actual-Keller-pair adapter.
For coprime vertical degrees n,m, the fixed highest compatibility algebra is
finite with top weight (n-1)(m-1). It supplies terminating rational coefficient
certificates for powers of every normalization variable. These certificates
are in this explicit initial ideal, not the unrestricted inverse ideal I_d.
The [filtered-algebra lemma](weighted-pole-descent/finite-algebra-descent.md)
then gives finiteness over arbitrary coefficient algebras without discarding
nilpotents, and descent over normal domains. All Magnus constants are retained.

[Four explicit certificates](pole-certificate-compiler/certificates.json)
were compiled by rational homogeneous linear algebra and independently replayed
using a separate binomial construction. The pairs (2,3), (3,4), (3,5), (4,5)
give k^3, k^7, k^9, k^13 respectively. The compiler and replay are available;
the replay accepts either one compiled object or the four-case list. The
[degree-(3,4) derivation](weighted-pole-descent/proof.md), also reviewed,
records the discovery of the weighted-pole mechanism and its exact identity;
it is not a separate dependency of the uniform theorem.

For g=gcd(n,m)>1, the same initial algebra is **not finite over the scalar
base**. Its reduction is an affine resonance space of dimension g-1, and
[the full nonreduced algebra is finite over those parameters](noncoprime-resonance-algebra.md).
This argument passed independent review. An explicit polynomial bracket-zero
control retains poles in the parameters, even with unbalanced two-line tops.
It does not contradict JC2; it shows exactly why the nonzero scalar Jacobian
row must supply a further constraint.

[The scalar-row lemma](terminal-scalar-row.md), independently reviewed,
concentrates all finite normalization poles at one point when the normalization
factor h is polynomial. General noncoprime normalization may instead require
an algebraic h on a ramified coefficient curve; that adapter and parameter
regularity remain unresolved. Even after regularity, remaining polynomial
compatibility must be handled. These are the next producer obligations.

Replay from the repository root:

    sage -python research/two-line-compatibility-20260910/pole-certificate-compiler/replay.py
    sage -python research/two-line-compatibility-20260910/weighted-pole-descent/check.py

The second checker was made read-only with a repository-relative proof path;
its five mathematical assertions are unchanged and were rerun after integration.

## Provenance

The new calculations were derived in this research session. The external
context remains the classical Newton-polygon and approximate-root programme;
no priority claim is made. The primary text inspected on 10 September 2026 was
S. S. Abhyankar, *Lectures on Expansion Techniques in Algebraic Geometry*,
notes by Balwant Singh, TIFR 57 (1977), Part Two, especially Section 20,
printed pp. 138–141, on polynomial Newton–Puiseux expansion and the full
Jacobian derivation:
[official TIFR PDF](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr57.pdf).
This is prior-art context, not an unverified invocation of a theorem proving
the present interior cancellation. The actual dependencies used here are the
repository's reviewed positive-weight proof and the explicit calculations.
