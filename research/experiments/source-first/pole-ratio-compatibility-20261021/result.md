# Round 0: compatibility has no supplied mixed-source cancellation target

VERIFIED verdict: **VACUOUS-OR-IMPRECISE**, stopping under task step 1.
Author reconstruction and exact checks only; no independent review or promotion.

BEFORE: hypothetical noninvertible polynomial Keller pairs on the literal plane,
including the surviving positive-sum unequal mixed cofactor profiles.
AFTER: **unchanged**. No such profile is excluded; no full-Keller implication is
refuted. The predicted failure of the non-Keller controls is not established.

## Frozen question and first obstruction

HYPOTHESIS tested in the task: the same global constant Jacobian forces locally
specified leading cancellations to be realized by one polynomial automorphism
of the source, simultaneously at all specified missing and infinity places.

VERIFIED specification obstruction: the intake, lines 35–37, specifies a
constant linear cancellation for equal pole orders. Lines 52–57 propose its
extension without identifying what must be canceled in the mixed case. The
weighted-descent result, section 6, explicitly makes its source frame depend
on the prime and does not assert a simultaneous frame. The cofactor result,
section 4, explicitly supplies no automorphism reducing its surviving rows.
Thus neither gives the local coordinate changes whose compatibility we could
compare. Ratios computed in different frames are not parameters of one common
source automorphism.

## The precise elementary test that is available

VERIFIED definition and proof: fix ONE polynomial coordinate system (X,Y) of
S and a specified finite collection D of divisorial valuations of L. At a
missing prime these are the DVRs of the actual full normalization A of
R=C[P,Q] in L. To include target infinity, one possible explicit choice is
the prime divisors above the line at infinity in the normalization of the
standard target P2 in L; this is additional model specification, not a
missing-prime marking on Spec A.

For an integer d>=1, the allowed transformation is

    X'=X-c Y^d, Y'=Y,        X=X'+c (Y')^d, Y=Y', c in C.

For each selected place requiring cancellation, impose

    v_E(X)=d v_E(Y)<0,
    in_E(X)/in_E(Y)^d = c in C.

Here in_E means the leading class in the valuation graded field. The quotient
has degree zero and lies in k(E); equality to a constant is intrinsic and
independent of a uniformizer. Exactly these conditions give
v_E(X-cY^d)>v_E(X). One common c cancels at every selected place exactly when
all ratios equal that constant. Lower terms of a general F(Y) have higher
valuation when v_E(Y)<0, so this also tests the highest term of a fixed
triangular shear. The outputs are transported by substituting the displayed
inverse into BOTH P and Q. No target combination or rational source change
is silently substituted.

VERIFIED applicability failure: in a mixed frame v_E(X)=-M<0<a=v_E(Y),
v_E(F(Y))>=0 for every F in C[Y]. Hence

    v_E(X-F(Y))=-M

for every degree and coefficient choice. Swapping X,Y does not create two
negative valuations. The elementary pole ratio therefore has no cancellation
parameter on the stated mixed configurations. This is a valuation proof for
all degrees, not a finite search. It is not a refutation of some different
condition on higher mixed polynomials.

HYPOTHESIS / first unproved bridge: suitable canceling combinations of mixed
monomials can be chosen as polynomial coordinates of the SAME S, with a
polynomial inverse, and with a specified simultaneous reduction objective at
all selected places. Cofactor rows and their rational initial forms do not
supply that bridge. Allowing arbitrary source automorphisms with an explicit
objective would define a different, meaningful existential problem; no claim
is made that every such problem is undefinable or undecidable. We have not
chosen an arbitrary objective and reported it as the proposed test.

VERIFIED warning about a stronger interpretation: requiring both new source
coordinates to be regular at an actual missing E is impossible for ANY source
automorphism. If both are in its DVR, their polynomial inverse puts x,y in
that DVR too, contrary to E being missing. This uses only the source ring,
not J. Likewise clearing all coordinate poles at target infinity fails even
for automorphisms. Thus total pole removal cannot repair the specification.

## Supplied controls and actual scope

VERIFIED control (a): polar-unit-realizability/result.md lines 110–138 gives
the full normalization as the two-chart smooth surface

    y S^2+S V-g V^2=0,
    source chart: g=s+s^2 y;
    missing chart: y=t^2 g-t, s=1/t.

The projection to (g,y) is proper and quasi-finite, hence finite (the middle
coefficient is 1). The new H extends to this surface and y satisfies its
monic degree-eight relation over C[g,H]. Transitivity of integrality and
normality identify the SAME surface as the full normalization for (G,H).
The complement of the entire source chart is exactly t=0, one irreducible
line. There is exactly ONE affine missing prime, not two. Its actual orders
in X=s+y^2,Y=y are (-1,+1): balanced, outside the unequal positive-sum profile.
The chart substitution and degree-eight relation were recomputed exactly.
Its cross-distinct-missing-prime test is vacuous; no assertion about an
unspecified set of target-infinity frames is inferred from this.

VERIFIED control (b) data mismatch: balanced-missing-prime-exclusion/frontier.md
lines 29–33 explicitly says the row is NOT a pair, normalizer or missing prime.
The script supplies h=X(X^2Y-1), T=XY(1-X^2Y/2)/(X^2Y-1), not two polynomial
outputs P,Q. Recalculation verifies H_h(T)=h and the uncanceled denominator.
It is a negative-sum row with weights (1,-2), not an actual-source control
in the positive-sum surviving class. Its missing places are **undefined**,
not known to be zero or one. Constructing an unrelated plane map would not
supply its missing adapter.

VERIFIED positive controls: for arbitrary m,k>=2,

    P=x+y^m, Q=y+P^k;
    y=s-r^k, x=r-(s-r^k)^m

give J=1 and all four inverse compositions by direct substitution. Therefore
R=S=A and there are no affine missing primes. Exact checks instantiate
(m,k)=(2,3),(3,4), of output degrees 6 and 12. Passing any missing-prime-only
condition is vacuous; this is not evidence about the missing-prime premise.

VERIFIED elementary detector calibration: rational DVR data with ratio 2 at
two places admit the common shear c=2; mutating the second ratio to 3 rejects
it. These are explicitly DVR controls, not synthetic polynomial sources.
A mutated negative-sum row also fails its differential identity. They test
the available computations, not the unformulated global mixed condition.

## Execution, stopping point and provenance

VERIFIED: check.py and checks.json record exact arithmetic over Q and Q(z).
The initial system-python run failed at check.py:3 because SymPy is absent
from /usr/local/bin/python3. Re-running with the existing repository .venv
succeeded; no dependency installation or shared-file write was used.
A zsh glob in an exploratory rg command failed before searching because no
matching directory existed; subsequent searches used literal directories.
Neither tool symptom is treated as a mathematical outcome.

VERIFIED retrieval: proof_context.py ideas with the full compatibility phrase
returned no matches; mixed-sign and simultaneous searches returned historical
evidence, not an accepted global-coordinate producer. The nearest substantive
failures are weighted-pole-descent section 7 (infinite mixed cofactor space)
and the specified negative-sum frontier (resonant rational pole). The named
dc2 obstruction O-2026-10-21-G was not found by local Markdown search; no
contents beyond the task's quotation are assumed.

VERIFIED scope of completion: task step 1 explicitly says to stop if the
condition cannot be made precise without an unproved bridge. Consequently
no replacement two-missing-place pair was constructed and no discrimination
verdict was assigned to an invented condition. Further controls cannot fix
an unspecified mixed-coordinate cancellation objective. No long proof was
attempted. Every write is confined to this owned directory.

HYPOTHESIS / recommended reopening input: specify the local initial forms to
cancel in a common source frame, the allowed automorphisms and precise strict
reduction objective, plus the finite infinity-place model. Then the first
Keller implication to test is existence of a globally polynomial coordinate
pair realizing those prescribed local cancellations. The constant Jacobian
must enter that producer beyond its local volume identity. No theorem that
this bridge is impossible, and no general rejection of compatibility methods,
follows from this allocation.
