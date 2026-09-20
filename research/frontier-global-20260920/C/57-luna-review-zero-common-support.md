# Independent Luna review: zero common moved support

VERDICT: PASS

REVIEWED SCOPE:

- Frozen packet `/tmp/astra-zero-common-moved.md`, SHA-256
  `d0773ce812662e2c40e171fd0ce8bd95891a79fcf1e73525b5c9c6a133f66562`.
- The finite permutation theorem: empty common support, four equal nonempty
  blocks, the induced standard S4 action, and the P4 nontransitivity result.
- The pair-support lemma, support cardinalities, block images, and the order-six
  twelve-sheet control. The singleton-common-support companion and all source
  label claims are outside this review.

FIRST BAD BRIDGE: none in the reviewed finite permutation theorem. The source-
to-small-common-support bridge remains an explicit external gap, as the packet
states; no source-level conclusion is certified here.

EVIDENCE:

1. Pair-support lemma. For a braid-related pair u,v and
   `x in Supp(u)\Supp(v)`, put y=u(x). Since u is injective and x is moved,
   y is also moved by u. If y were fixed by v, then v fixes both x and y and
   `uvu=vuv` evaluated at x gives `u^2(x)=u(x)`, hence u(x)=x, contradiction.
   Therefore `u(Supp(u)\Supp(v))` lies in `Supp(u) intersect Supp(v)`.
   This uses no involutivity or cardinality assumption.

2. Distant-support step. Commutation ac=ca makes Supp(c) invariant under a
   (and Supp(a) is invariant under a), so Supp(a) intersect Supp(c) is
   a-invariant. If x lies there, both x and a(x) lie outside Supp(b) by the
   empty common-support hypothesis. The braid relation for a,b then gives the
   same contradiction `a^2(x)=a(x)`. Thus the distant supports are disjoint.

3. Cardinalities. The conjugacies `(ab)a(ab)^(-1)=b` and
   `(bc)b(bc)^(-1)=c` give equal support sizes s. Transitivity on more than
   one point makes all three generators nonidentity, so s>0. Applying the
   pair-support lemma to (a,b) and (c,b), then injectivity, gives
   `|S intersect T| >= s/2` and `|U intersect T| >= s/2`. Since these subsets
   of T are disjoint by `S intersect U=empty`, equality holds: s is even and
   T is their disjoint union.

4. Four blocks. A point outside S union T union U would be fixed by every
   generator and form a singleton orbit, impossible under nontrivial
   transitivity. Since T is already contained in S union U, Omega=S disjoint
   union U. The sets
   `X=S\T`, `Y=S intersect T`, `W=U intersect T`, `V=U\T`
   therefore partition Omega and all have size s/2>0. The support lemma and
   equal cardinalities give a(X)=Y and c(V)=W; support preservation gives the
   reverse maps and pointwise fixing off the relevant supports. Applying the
   lemma to (b,a) gives b(W)=Y and b(Y)=W, while b fixes X,V. Hence the block
   action is exactly a=(X Y), b=(Y W), c=(W V), with no claim that the
   within-block actions are trivial.

5. Pure braid consequence. The induced block action is the standard
   epimorphism B4 -> S4. Every element of P4 is identity on the block set and
   hence preserves each of four nonempty blocks, so its image cannot be
   transitive on Omega. This implication does not use individual meridian
   involutivity.

6. Order-six control. The displayed 12-sheet permutations have the four
   stated blocks, each meridian has order six, and the block action is the
   standard adjacent-transposition action. Thus replacing the conclusion by
   a^2=b^2=c^2=1 would be invalid, but the four-block/P4 conclusion remains
   correct.

INDEPENDENT ORACLE:

- Replayed `gap -q /tmp/astra-zero-common-moved-control.g`; exit status 0.
  GAP reported the relations, transitivity, empty common supports, block
  actions, order-six meridians, and pure orbit sizes [3,3,3,3] for the lift.
  The supplied control SHA-256 is
  `641f490b4cde297d7ad10803f9fa5f44d6c4d54a813e2b1f0180aa4e7bc236c7`.
- Independently enumerated all triples in S_n for n=2,3,4 with a separate
  Python composition/orbit implementation. The theorem had 0, 0, and 24
  transitive empty-common-support cases respectively; every n=4 case had four
  equal blocks and the exact induced adjacent-transposition action.

REPLACEMENT ARGUMENT: none; no repair required.

CONDITIONAL SUFFIX THAT SURVIVES:

Any actual marked B4 source action whose three meridians have empty common
support is excluded from transitive pure-braid image by this four-block
argument. The missing bridge from source geometry/retained labels to that
support condition is not part of this theorem.

UNNECESSARY DEPENDENCIES:

No classification theorem, source Euler formula, retained-label transport,
involutivity, singleton-common-support result, or numerical control is needed
for the finite permutation proof itself; the control is only a falsification
and sharpness check.

NON-CLAIMS:

No assertion about the number of common moved sheets in an arbitrary actual
source, no full-retention result, no universal quartic incompatibility, and no
JC2 conclusion follows.

REOPENING CONDITION:

Reopen if a finite transitive braid action satisfying the stated relations and
empty common support fails the four-block conclusion, or if a source-level
argument is proposed that needs more than the explicitly stated support
hypothesis. Neither issue arose in this audit.

