# The finite-target boundary cannot be the sole proper boundary

19 September 2026. AUTHOR-PROOF; fresh review pending.
This responds to concurrent key-form scope review 128, integrated at
ba68185e14ab6697762e3fa8a678f5513eee9cf5, and to the user's polynomial-
realization criterion. The review passed a task formulation, NOT existence
of its adapter. The specific sole-boundary adapter for a missing divisor of
the affine finite normalization is in fact impossible. This note proves why.
No CAS or gate execution was performed; Luna owns those tasks.

## 1. A one-line obstruction with all source hypotheses visible

Let X=Spec B=A2, A=C[P,Q] subset S subset B the actual finite normalization,
and E a prime divisor of Y=Spec S minus X. Since P and Q are regular on Y,

    v_E(P)>=0, v_E(Q)>=0.                            (1)

More generally every a in A has nonnegative E-valuation. The generic E-image
is an affine target curve because Y->Spec A is finite; this is a FINITE-target
boundary valuation, not a divisor dominating target infinity.

**Theorem.** There is no proper normal integral complex surface Z containing
the SAME X as an open subset, with Z minus X supported on one irreducible
prime E', such that v_(E')=v_E on Frac B (up to a positive normalization).

Proof. P is regular on X and has no pole at the generic point of E' by (1).
Thus it is regular at every height-one point of Z. Normality implies it is
a global regular function on Z. Properness and integrality over C imply
Gamma(Z,O_Z)=C. This contradicts the nonconstancy of P. The same argument
could use any chosen nonconstant element of A.

The argument does not need smoothness, Q-factoriality, a projective embedding,
or a numerical intersection estimate. Extra codimension-two boundary points
do not help: normality still extends regular functions across them. Thus the
conclusion remains true if 'supported on E'' permits isolated points in the
boundary. Normalization also prevents hiding a pole at a singular point.

## 2. General valuation test for any primitive adapter

For a divisorial valuation v on C(x,y), a necessary condition for a proper
normal one-boundary compactification of the source plane is

    v(b)<0 for EVERY nonconstant b in C[x,y].        (2)

Indeed any violation gives the same global-regular-function contradiction.
A single explicit nonconstant b with v(b)>=0 is a finite obstruction to the
adapter. For the finite Keller normalization P itself supplies it.

In semidegree notation delta=-v, condition (2) says strict positivity on all
nonconstant polynomials, not merely delta(x)>0 and delta(y)>0. Checking only
the two original coordinates is inadequate: cancellations can make delta(P)
zero or negative. This explains why a tree or initial weight alone can miss
the obstruction.

A source-faithful polynomial automorphism of X does not remove it, since it
preserves the full set of nonconstant source polynomials. Target changes also
do not help when their components remain regular in A: the transformed
nonconstant target coordinate has nonnegative v_E.

## 3. Consequence for the Mondal lane and review 128

Mondal's primitive-compactification algebraicity criterion is not refuted.
Its prescribed primitive model and its key forms retain their exact scope.
What fails here is the attempt to obtain that model with a finite-target
missing E as its ONLY boundary while preserving the original function field.

Do not spend further CAS or theorem-proving time trying to produce this
particular algebraic adapter. A negative key form from an auxiliary formal
construction would not supply a new contradiction to the original map: the
required proper source-faithful model was already impossible by (1)--(2).
Do not infer a full JC2 contradiction from the nonexistence of an OPTIONAL
auxiliary model that the Keller hypotheses never promised.

Review 128 remains valid as a statement that its task required a genuine
source-preserving adapter; it did not prove the adapter existed. Its next
refinement is now a negative answer for this specific class of valuations.
The alternative polynomial-curve adapter in that review is NOT excluded by
this theorem and stays separate.

## 4. The correct algebraic model exists with multiple boundaries

There is a canonical algebraic replacement that does not assume a primitive
boundary. Let K=C(P,Q), L=C(x,y), and normalize the target P2 in L. Call this
proper normal surface Ybar. Excellence/finite normalization gives a finite map

    pibar:Ybar -> P2,
    pibar^-1(A2)=Y.

The closure of E coexists with boundary divisors over the target line at
infinity. A common algebraic resolution of Ybar and the source P2 identifies
all rational functions exactly; it is the ordinary resolution of a birational
map, not an analytic contraction presumed algebraic.

The divisor H=pibar^*(target line at infinity) is ample on Ybar because the
map is finite. On a smooth common resolution its pullback is nef, big and
semiample. Its section ring is finitely generated: the finite morphism and
an ample target line bundle give a genuine projective model. These are
classical algebraic facts and not a new source obstruction.

At least one boundary divisor different from E must carry a pole of P, by
nonconstancy on the proper model. Hence the presence of more than one relevant
boundary is not a technical inconvenience to contract away: it is forced by
the same functions that define the original Keller map.

This supplies the algebraic common-model part of a MULTI-boundary programme.
Any key-form theorem used there must actually apply to that multi-boundary
setup, or to a different pole valuation for which (2) has separately been
verified. One cannot apply the single-boundary theorem just by suppressing
the other divisors from a drawing.

## 5. Finer tasks for Luna

PB-1 REVIEW: check (1)--(2), codimension-two extension and proper regular
functions. This is a proof task, not an unbounded search.
PB-2 ROUTE UPDATE: keep review 128 as provenance. Mark sole-boundary finite-
target-E algebraization unavailable; stop its downstream key-form CAS.
PB-3 GEOMETRY: work on the common algebraic resolution Ybar with ALL pole
and finite-target boundary divisors. Specify a new coefficient-sensitive
invariant involving both types, or a separately justified polynomial curve.
PB-4 DISCOVER: for a genuinely different pole valuation, test positivity (2)
and the needed primitive model BEFORE invoking Mondal. Passing coordinate
weights alone is not that positivity theorem.
PB-5 COMPUTATION: if a supplied boundary valuation evaluates P or Q as
nonnegative, return that exact short adapter-failure certificate. Preserve
functions and fields, not just weights.

The source-normalizer existence and normality are already in reviews 124/126.
Classical extension/valuation background: Stacks Project normal-domain
height-one intersection, tag 0AVB; regular functions on a proper integral
variety form a finite field extension of the base, equal C here. A fresh
review should verify these precise standard inputs, not assume the desired
compactification exists.
https://stacks.math.columbia.edu/tag/0AVB
https://arxiv.org/html/1510.00998

Unrestricted JC2, global retained-sheet gluing and the multi-boundary
coefficient obstruction remain OPEN. The theorem above rules out a proposed
auxiliary adapter, not the hypothetical original Keller map.
