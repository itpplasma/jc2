# Actual node moves preserve the retained decoration, not just meridians

21 September 2026. **AUTHOR-PROOF; fresh independent review pending.**
A narrowly scoped transport lemma for the complex-wiring producer. It does
not restore the withdrawn unrestricted complex-trigonal claim.

## Exact lemma

Let a,b be permutations of a finite set Omega. Let R subset Fix(a) and
S subset Fix(b) be the ACTUAL transported branch-retained tests at a node,
with R union S = Omega. Then

\[
 ab=ba,\qquad b(R)=R,\qquad a(S)=S.                     \tag{1}
\]

Indeed Supp(a) is contained in Omega minus R and Supp(b) in Omega minus S.
The two complements are disjoint, so the permutations have disjoint moved
supports and commute. Also b fixes Omega minus R pointwise, because that
set is contained in S. It therefore preserves R; similarly a preserves S.

Under either consistent Hurwitz convention, the elementary interchange of
these two decorated meridians is just the interchange of the two whole
objects (a,R) and (b,S): its conjugating action is trivial on both the other
meridian and its retained test. For example, with a left-action convention,

\[
 ((a,R),(b,S))\longmapsto
 ((b,S),(b^{-1}ab,b^{-1}R))=((b,S),(a,R)).               \tag{2}
\]

Its square is the identity on the decorated tuple. The half interchange
itself is NOT the identity: the two strand labels are exchanged.
The reverse convention gives the same conclusion with the inverse
conjugators. A simultaneous change of frame conjugates the permutations
and transports BOTH retained sets; the lemma is covariant under that change.

## Correct and incorrect uses

A certified sequence of actual node interchanges can be simplified by
tracking only the induced strand permutations, PROVIDED the union condition
is certified in the current frame at every interchange. This removes a
real retained-label ambiguity from that specific path modification.

An arbitrary crossing in a projected wiring diagram is not automatically
an actual node, and an arbitrary path braid need not be a sequence of the
certified interchanges. Therefore (2) does not produce a disk-adapted basis,
a common retained path between two singularities, or global subgroup
generation from an unbased diagram.

Commutation alone is insufficient. On four sheets take

\[
 a=(12),\qquad b=(34),\qquad R=\{3\},\qquad S=\{1\}.
\]

The meridians commute, R subset Fix(a), and S subset Fix(b), but b(R)={4}
is not R. The missing hypothesis is R union S=Omega. This is an abstract
label control, not an actual Keller node.

The script exhaustively checks all admissible degree-four decorated pairs
and checks that this weakened-hypothesis mutation really fails.

Suggested evidence ID: `C_20260921_DECORATED_NODE_HURWITZ`.
Status AUTHOR-PROOF, review pending. No unrestricted complex-wiring or
source-realization assertion is made.
