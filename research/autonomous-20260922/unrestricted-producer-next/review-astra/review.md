# Independent audit of the all-genus logarithmic module

22 September 2026. Fresh Astra Low review; no escalation required.

VERDICT: PASS WITH SCOPE.

REVIEWED SCOPE: The arbitrary-genus source-family extension, the coefficient
module theorem for r=g+k-1>0, its pole-order consumer, and the abstract
all-rank countercontrol in Sections 1–5 of the frozen candidate. Singular
and non-Gorenstein fibres are included. This is not a novelty audit.

FIRST BAD BRIDGE: none in these claims. The geometric unit-section producer
(P) remains OPEN, explicitly outside the proved implication.

## Frozen inputs and provenance

Base and observed HEAD: `c0543bc10febd93180a422ae7bdc968cfc4346c0`.
Candidate `../proof.md` SHA-256:
`e9907bf6f9b11879eb5dd3bd9142f74433e5284fbe0a79865b430daaa631517f`.
Added-file patch `../candidate.patch` SHA-256:
`b0374f869f85266af164d57ef45d477579454f93cfde85080898542ca9eea47e`.
The final freeze differs from the reviewed form only by removal of one trailing newline; adding it recovers the original proof hash exactly, and applying the final patch in a temporary directory reproduces the final proof bytes.
Both were independently recomputed, as were all seven dependency hashes
in candidate Section 6; all match. The candidate remains unmodified.

Read PLAN, compact frontier, the carrier contract, the exact source-family,
polar-section and finite-duality slices, their existing scoped reviews,
and the C3 control. Unchanged complete-support and generic-integrality
premises are reused at their reviewed scope. The linked primary Stacks
statements and proofs were read. No computational experiment or formal
verification is asserted. Only this review file was written.

## Reconstruction

The exterior-cover construction uses the complete nonproper support,
finite over the chosen target coordinate. Filling each cyclic annulus
cover gives a smooth section over a disc. This construction neither uses
genus zero nor limits the number of ends. Globally the finite étale
marked divisor over the complex affine line splits into k sections.
Normalization localization retains the same original X in the finite chart.

For every special-fibre component, finiteness onto the vertical P1 forces
a mark, and complete-support nonverticality forces a dense retained open.
The original submersion makes its multiplicity one. Normal surface local
rings are Cohen–Macaulay, so the fibre quotient has no embedded points;
it is reduced. Generic geometric integrality gives generic constant field
C(u), so Stein factorization gives connected fibres. Proper flat Euler
characteristic gives arithmetic genus g, without rationality. Thus the
extension uses no genus-zero classification or hidden smooth-fibre claim.

Finite flatness of rho follows because target parameters are a regular
sequence in each finite Cohen–Macaulay source local ring. Its pushforward
is locally free over the regular surface. Finite duality therefore gives
the displayed Hom module, with base change and base flatness. D is Cartier
and lies in the smooth locus. No invertibility of omega away from D is
needed. On a reduced connected proper curve, H0(O)=C; a section vanishing
at the marks is zero. Twisted curve duality consequently gives H1(omega(D))=0.
The length-k quotient along D gives h0=g+k-1. These statements apply to
Cohen–Macaulay dualizing modules, including non-Gorenstein curves.
See [Stacks 53.4](https://stacks.math.columbia.edu/tag/0E31).

The hypotheses of [Stacks 30.22.1](https://stacks.math.columbia.edu/tag/07VK)
are met by the coherent base-flat omega(D) on the proper family. Locally,
cancelling unit entries in its perfect cohomology complex leaves a minimal
complex. Its residue-field cohomology is only r-dimensional in degree
zero, so that complex has only a rank-r term. This proves the asserted
base change and local freeness; over C[u] the module is free.

The decisive new basepoint argument is valid. At a smooth unmarked point
p, vanishing of H1(omega(D-p)), dual to H0(O(p-D)), gives evaluation
surjectivity. In the reducible case, a candidate function is zero on all
components other than the one T containing p: it is regular there and
vanishes at a mark on each. Connectedness gives an intersection of T with
another component. Its value there is zero in the common residue field,
so its pullback to a branch of the normalization of T vanishes. This zero
and T's marked zero are distinct, since marks are smooth. They contradict
the sole allowed simple pole at p. This reasoning remains valid for
nonseminormal intersections and singular T.

For an irreducible fibre, a nonzero candidate function is regular away
from the smooth point p and cannot be constant, because of its marked
zero. It defines a morphism to P1 by using its reciprocal near p. On the
normalization its pole divisor has degree one; hence the map has degree
one and is finite birational. An integral finite birational curve over
normal P1 equals P1. The marked zeros then force k=1, and the resulting
fibre has g=0, contradicting r>0. In particular a singular rational fibre
of positive arithmetic genus is not an exception.

On the retained smooth family the relative dualizing sheaf is the
cotangent line; open-local compatibility is supported by the construction
in [Stacks 48.28.5](https://stacks.math.columbia.edu/tag/0E2X). Wedge with du
identifies it with O_X. Thus the global sections give actual polynomials,
and evaluation surjectivity gives their unit ideal in C[x,y].
A curve dualizing module is Cohen–Macaulay, so it has no submodule supported
at finitely many points. Density of X in every component therefore gives
fibrewise restriction injectivity. Combined with base change, this is (ii).
The same argument globally embeds E into S. If (u-c)s lies in M, fibrewise
injectivity puts that member in (u-c)M; cancellation in S gives s in M.
Factoring arbitrary base polynomials proves saturation.

On the generic curve, (1) and the Keller identity give eta=(h/kappa)dv
whenever its coefficient is h in C(u). At any mate pole of order m>0,
dv has pole order m+1 in characteristic zero. A nonzero base scalar has
valuation zero there. This contradicts the allowed simple pole and proves
M intersect C(u)=0. A section nowhere zero on the affine plane has a
constant nonzero coefficient, so (P) indeed gives a contradiction.

## Independent countercontrol and scope

For every integer r>=2, compare coefficients in
sum_{i=1}^{r-1} a_i(x)y^i+b(x)(xy^r-1). Over C(x), its degree-r coefficient
is xb, so any base-valued combination has b=0 and then every a_i=0.
This proves independence and avoidance of base functions. At x=c the
constant coefficient of the last displayed generator is -1, so it is
independent of the lower monomials even at c=0. Hence every specialization
is injective and the module is saturated. The identity
(x*y^(r-1))*y-(xy^r-1)=1 proves the unit ideal. This is an exact symbolic
argument for arbitrary r, not a finite-degree computational test.
It disproves the upgrade from (i)–(iii) to a unit section. It does not
realize a Keller logarithmic module and does not refute geometric (P).
Also partial_y(y)=1 is outside the module, so these algebraic properties
do not imply differential stability.

REPLACEMENT ARGUMENT: none required; the expanded arguments above justify
the candidate's existing steps.

CONDITIONAL SUFFIX THAT SURVIVES: A producer of (P) on the same original
source in some target direction contradicts the mate in every genus.
Rank one is impossible by unit-ideal generation and base avoidance;
these are precisely the already excluded (0,2) and (1,1) cases.

UNNECESSARY DEPENDENCIES: Conic classification, seminormality of fibres,
Gorensteinness of Z, canonical torsion, and literal source integrality
are not used. The module countercontrol needs no geometry.

NON-CLAIMS: No new genus exclusion, novelty, unit-section producer,
unrestricted inverse identity, or Keller counterexample. The C3 control
has surface fibres. The curve duality, one-simple-pole argument, and
rank g+k-1 construction do not transfer; smooth finite normalization
alone supplies none of these decisive steps. The control remains intact.

REOPENING CONDITION: A changed complete-support or original-source premise,
a changed decisive module map, or a concrete defect in this reconstruction.
Advancing (P) requires geometric information beyond the three established
module properties; their conjunction is already defeated in every rank>=2.
