# T2: GGV corner tables extended to coordinate sum <= 40

Reviewed 14 September (GPT Luna, max effort; log `controller-uniform/reviews/t2-sonnet.md`): CONDITIONAL-PASS with the scope repairs applied at integration: the result is the exact finite enumeration for the coded domain 4 <= U < V <= U(U-1), 16 <= U+V <= 40, gcd(U,V) > 2 only (Proposition 6.7 bounds the primitive starting corner A0, not the top endpoint B1, so "every starting corner of coordinate sum at most 40" is NOT what is enumerated); gcd(U,V) is the top gcd d_top, not GGV's B, and the sentence deriving gcd(u,v) | B from a "successor-divisibility chain" of Corollary 7.9 is withdrawn (Corollary 7.9 gives gcd > 2 for the normalized endpoint and excludes B from {p, 2p}; Theorem 7.6 gives q0/qk divisibility, not gcd(u,v) | gcd(U,V)); INTERIOR rows are relaxed necessary candidates, not reachable successors or Keller pairs. Evidence class: EXACT enumeration at that domain, no universal claim.

14 September 2026. Sonnet, computational package T2 (`packet-t2-tables.md`).
Evidence status: **PROVED HERE at its own stated scope** (a finite necessary-condition
sieve, faithfully reproducing Propositions 6.4, 6.5, 6.7, 7.8 of GGV
arXiv:1401.1784v3, computed exactly for every top with coordinate sum <= 40 and
independently re-derived twice; see Controls). **No claim about realizability
of any row as an actual Keller pair, and no claim about the (2j+1,3j+1) family
beyond the negative scope observation below.**

## Working packet

```
TERMINAL CLAIM: the finite corner sieve of Propositions 6.4, 6.5, 6.7, 7.8
(as coded and audited in ggv-corner-tables-beyond-table-two.md /
check_ggv_corner_tables.py) extended, unchanged, to every candidate top
(U,V) with 4<=U<V<=U(U-1), U+V<=40, gcd(U,V)>2 -- i.e. every "starting
corner" B1=(U,V) whose own coordinate sum is at most 40, one step past
GGV's own Theorem 7.11 bound (sum<=20). Report every surviving row
(necessary face data, not realizability), keep every branch the
arithmetic leaves, and mark rows whose reduced chart (U,V)/gcd(U,V)
matches the (2j+1,3j+1) family of the H2 write-up.

ESTABLISHED: the sieve itself (corners(U,V)) and its exhaustiveness
argument are PROVED HERE and audited in ggv-corner-tables-beyond-table-two.md
(checker SHA256 0a12271edbb0cef1ef560cc20a1fda95c2c02f3b9a0d9085c3729c242002c32e,
reverified unchanged below); GGV's Theorem 7.11 (sum<=20 forces exactly
(4,12)); Remark 7.14's list is explicitly UNPROVED and is not used as an
oracle anywhere below.

FIRST GAP: none in the arithmetic itself (see "First gap" below for what
this table does not do).

FALSIFIER: a row this table calls a survivor that the independent
from-scratch validator rejects, or a row the completeness oracle finds
that the generator misses, or a row whose own (u,v) reduces to
(2j+1,3j+1) that this note fails to flag.

FORBIDDEN INFERENCES: Remark 7.14 is not exhaustiveness evidence; a
necessary corner is not a Keller pair; an interior (successor) row is
not automatically compatible with the polynomial-descent step of R3-R5;
no generic-root or saturation deletion of a zero coefficient stratum.

CHECK: exact integer/rational arithmetic (fractions.Fraction, math.gcd),
two independent code paths, SHA256 provenance check, one minute cap.
```

## Predictions (stated before running the sweep)

P1. The generator `corners(U,V)`, called verbatim on every top already
    queried by the audited note ((5,20), (6,30), (4,12), (6,18), (12,20),
    and the excluded (9,15), (5,15), (4,20), (5,25)), reproduces exactly
    the row counts already printed there (4, 8, 1, 2, 3, 0, 0, 0, 0). The
    (3,5) d=6 survivor at (18,30) has coordinate sum 48 and stays out of
    this table's <=40 scope; it is not recomputed.

P2. Two independently coded re-derivations agree with the generator on
    every one of the 49 candidate tops with sum<=40: (a) a per-row
    validator that recomputes every inequality and divisibility of
    Propositions 6.4/6.5/6.7/7.8 from a row's own fields, not by
    re-invoking the generator; (b) a direction-first generator (choosing
    (rho,h) before (u,v,f1,f2), the same reordering the audited note used
    for its own "LATTICE PASS" cross-check) reproducing the identical row
    set, partitions included.

P3. No row's own (u,v), divided by gcd(u,v), equals (2j+1,3j+1) for any
    j>=1. Reason given in advance: the H2 family's own relevant scale is
    gcd(U,V)=16 (the "gcd=16 corner" of PLAN.md H2), and even its smallest
    member (3,4) then has top sum 16*(3+4)=112, far above 40. This is a
    prediction about *this table's scope*, not a claim about the family.

All three predictions were confirmed exactly by the run below; nothing
here contradicted a prediction.

## The rule

A "top" is a pair (U,V) treated as the coordinate sum of a hypothetical
standard pair's starting-corner rectangle B1 (GGV's own notation, section
7). For every (U,V) with

    4 <= U < V <= U(U-1),   U+V >= 16,   gcd(U,V) > 2,   U+V <= 40

call `corners(U,V)` unchanged from the audited lane file (its SHA256 is
checked at the top of `check_t2_corner_tables_40.py`; a changed hash
aborts the run). The function enumerates every admissible starting corner
A0=(u,v) with u<=U, v<=V (the top itself, when u=U,v=V, or a genuine
lower "successor" corner, Corollary 7.10, when u<U or v<V), every
admissible direction (rho,-h), and every root-multiplicity partition of
L = (v-s0)/rho compatible with Propositions 6.4(7)-(8), 6.7 and 7.8(3).
Nothing in this rule differs from the audited note's own sieve; only the
domain of tops is widened from the three example charts (1,4), (1,5),
(3,5) to *every* admissible top with coordinate sum <= 40.

B := gcd(U,V). Since a row's own (u,v) always has gcd(u,v) | B (Corollary
7.9's own successor-divisibility chain [withdrawn at integration, see the review header; gcd(u,v) here is d_top], reused unchanged inside
`corners`), B is the natural grouping invariant, and it is literally the
gcd(deg P, deg Q) quantity of PLAN.md's B when (U,V) is itself the
top-degree pair of a standard pair. A row is marked **FAMILY** when its
own reduced pair (u,v)/gcd(u,v) equals (2j+1,3j+1) for an integer j>=1 --
the chart shape at the centre of the H2 uniform-family work, independent
of what B happens to be in this table.

## Result: 49 candidate tops, 22 nonempty, 108 rows, 0 family rows

Full run (`check_t2_corner_tables_40.py`, 0.06 s):

```
AUDITED FILE HASH PASS 0a12271edbb0cef1ef560cc20a1fda95c2c02f3b9a0d9085c3729c242002c32e
CANDIDATE TOPS 49
CROSS-CHECK (5,20)/(6,30)/(4,12)/(6,18)/(12,20)/(9,15)/(5,15)/(4,20)/(5,25): all PASS
ROW ORACLE (a) PASS 108 rows independently re-validated
ROW ORACLE (b) completeness mismatches: 0 PASS
NONEMPTY TOPS 22   TOTAL ROWS 108
FAMILY (2j+1,3j+1) ROWS FOUND 0
ALL CHECKS PASSED
```

Count per B (B = gcd(U,V), the same invariant as PLAN.md's B):

| B  | tops with survivors | rows |
|----|---------------------|------|
| 3  | 3  | 15 |
| 4  | 4  | 16 |
| 5  | 2  | 8  |
| 6  | 4  | 14 |
| 7  | 1  | 4  |
| 8  | 3  | 17 |
| 9  | 2  | 16 |
| 10 | 2  | 12 |
| 12 | 1  | 6  |

27 of the 49 candidate tops are excluded (0 rows): every excluded top is
labelled EXCLUDED in the table below with no further entry, exactly as
the audited note reports "(1,5): d=4,5 excluded" and "(3,5): d=3,4,5
excluded" for its own three example charts.

Every row below is **necessary face data forced by Propositions
6.4/6.5/6.7/7.8, not a construction or existence claim for a Keller
pair**. "TOP" marks A0 equal to the assumed top B1 itself; "INTERIOR"
marks a genuine lower successor corner (Corollary 7.10) reachable under
that top. Two rows under one A0 with the same (F,dir) but different
A0'/L are the two branches the arithmetic leaves at that corner; two rows
under one A0 with different (F,dir) are two independent primitive
corners at the same point.

### B=3

- top=(6,15), chart (2,5): **TOP** A0=(6,15), F=(4,10), dir=(3,-1),
  A0'=(1,0), L=5: partitions (5), (4,1).
- top=(9,21), chart (3,7): **TOP** A0=(9,21), F=(3,7), dir=(3,-1),
  A0'=(2,0), L=7: partition (7).
- top=(9,24), chart (3,8): **TOP** A0=(9,24), F=(6,16), dir=(3,-1),
  A0'=(1,0), L=8: partitions (8), (7,1), (6,2), (6,1,1), (5,3), (5,2,1),
  (5,1,1,1), (4,4), (4,3,1), (4,2,2), (4,2,1,1), (4,1,1,1,1).

### B=4

- top=(4,12), chart (1,3): **TOP** A0=(4,12), F=(3,9), dir=(4,-1),
  A0'=(1,0), L=3: partition (3) (GGV's own Theorem 7.11 corner).
- top=(8,28), chart (2,7): **TOP** A0=(8,28), F=(6,21), dir=(4,-1),
  A0'=(1,0), L=7: 11 partitions (7) down to (3,1,1,1,1) (all partitions
  of 7 with largest part >= 3, delta=5 admits up to 5 parts).
- top=(12,20), chart (3,5): **TOP** A0=(12,20), F=(3,5), dir=(2,-1),
  A0'=(2,0), L=10: partitions (10), (8,2), (6,4) -- reproduces the
  audited note's own (3,5) d=4 row exactly.
- top=(12,28), chart (3,7): **TOP** A0=(12,28), F=(3,7), dir=(3,-1),
  A0'=(3,1), L=9: partition (9).

### B=5

- top=(5,20), chart (1,4): **TOP** A0=(5,20), F=(4,16), dir=(5,-1),
  A0'=(1,0), L=4: partitions (4), (3,1), (2,2), (2,1,1) -- the audited
  note's own (1,4) d=5 table, reproduced exactly.
- top=(10,25), chart (2,5): **TOP** A0=(10,25), F=(4,10), dir=(3,-1),
  A0'=(2,1), L=8: partitions (8), (7,1), (6,2), (6,1,1).

### B=6

- top=(6,18), chart (1,3): **INTERIOR** A0=(6,15) (same data as the B=3
  top=(6,15) row: an actual pair of degree (6,18) admits the lower
  successor (6,15)).
- top=(6,24), chart (1,4): **INTERIOR** A0=(6,15), same data again.
- top=(6,30), chart (1,5): **INTERIOR** A0=(6,15) plus **TOP** A0=(6,30),
  F=(5,25), dir=(6,-1), A0'=(1,0), L=5: partitions (5), (4,1), (3,2),
  (3,1,1), (2,2,1), (2,1,1,1) -- the audited note's own (1,5) d=6 table
  (both A0=(6,15) and A0=(6,30) rows), reproduced exactly, refuting the
  uniqueness clause of the audited note's own prediction P2 in exactly
  the way that note already recorded.
- top=(12,18), chart (2,3): **TOP** A0=(12,18), F=(2,3), dir=(2,-1),
  two branches at the same direction: A0'=(4,2), L=8, partition (8); and
  A0'=(3,0), L=9, partition (9). Both branches kept.

### B=7

- top=(7,21), chart (1,3): **TOP** A0=(7,21), two independent primitive
  corners at the same point: F=(3,9), dir=(4,-1), A0'=(2,1), L=5,
  partitions (5), (4,1); and F=(5,15), dir=(7,-2), A0'=(1,0), L=3,
  partitions (3), (2,1).

### B=8

- top=(8,24), chart (1,3): **TOP** A0=(8,24), F=(3,9), dir=(4,-1),
  A0'=(2,0), L=6: partitions (6), (5,1), (4,2).
- top=(8,32), chart (1,4): **INTERIOR** A0=(4,12) (Theorem 7.11's own
  corner, reachable as a successor here) and **INTERIOR** A0=(8,28)
  (same 11 partitions as the B=4 top=(8,28) row).
- top=(16,24), chart (2,3): **TOP** A0=(16,24), F=(2,3), dir=(2,-1), two
  branches: A0'=(6,4), L=10, partition (10); and A0'=(4,0), L=12,
  partition (12). Both branches kept.

### B=9

- top=(9,18), chart (1,2): **TOP** A0=(9,18), F=(2,4), dir=(3,-1),
  A0'=(3,0), L=6: partition (6).
- top=(9,27), chart (1,3): **INTERIOR** A0=(6,15), **INTERIOR** A0=(9,21),
  **INTERIOR** A0=(9,24) (all three reproducing their B=3 data above as
  successors of the degree-(9,27) top).

### B=10

- top=(10,20), chart (1,2): **TOP** A0=(10,20), two independent primitive
  corners: F=(2,4), dir=(3,-1), A0'=(4,2), L=6, partition (6); and
  F=(3,6), dir=(5,-2), A0'=(2,0), L=4, partition (4).
- top=(10,30), chart (1,3): **INTERIOR** A0=(10,20) and A0=(10,25) (as
  above), plus **TOP** A0=(10,30) with three primitive corners: F=(2,6)
  dir=(5,-1) A0'=(4,0) L=6 partition (6); F=(3,9) dir=(4,-1) A0'=(3,2)
  L=7 partitions (7),(6,1); F=(7,21) dir=(10,-3) A0'=(1,0) L=3 partitions
  (3),(2,1).

### B=12

- top=(12,24), chart (1,2): **INTERIOR** A0=(12,18) (both branches) and
  A0=(12,20) (all three partitions), plus **TOP** A0=(12,24), F=(2,4),
  dir=(3,-1), A0'=(4,0), L=8: partition (8).

### Family marking: empty at this scope

No row above -- top-level or interior, any B from 3 to 12 -- has its own
(u,v) reducing to (2j+1,3j+1) for an integer j>=1 (checked exhaustively
over every one of the 108 rows, not just the 22 tops; see
`is_family_shape` in the checker). The closest candidates one could ask
about at this scale, the reduced pairs (3,4) and (5,7) themselves as
tops, are excluded outright: `corners(9,12)=corners(12,16)=corners(15,20)=[]`
for (3,4) at B=3,4,5, and `corners(15,21)=[]` for (5,7) at B=3 (B=4
already exceeds sum 40). This confirms prediction P3 exactly: the
family's own load-bearing scale is far outside this table.

## First gap

None in the arithmetic reported here: every row is independently
re-derived twice (per-row validator and a differently-ordered generator)
and both agree with the cited generator on all 49 candidate tops. The
gap is scope, stated explicitly and not papered over: (i) this table
proves nothing about which row corresponds to an actual polynomial pair
under the descent step of R3-R5 (an INTERIOR row, in particular, is a
necessary condition on a hypothetical successor corner, not a
constructed chart); (ii) it says nothing about tops with coordinate sum
above 40 (in particular the audited note's own (3,5) d=6 survivor at
(18,30), sum 48, and the whole H2 family scale, sum >= 112); (iii) it
does not verify, for any row, that the face R actually descends to a
polynomial pair (the audited note's own "first unresolved implication").

## Controls

- Abhyankar weight-(1,0) control (C = x^2 y (y+1)^3, D = x y (y+1)):
  not engaged. This note asserts no step of the form "a leading
  coefficient is forced to be a perfect power," makes no use of
  J = -kappa w, and draws no conclusion about top forms or gcd(m,n)=1
  beyond citing them as already-established hypotheses of the quoted
  GGV propositions. The control has no argument here to refute.
- Completion control f+alpha*w and the finite-row hostile family: not
  engaged for the same reason -- no row system or descent claim is made;
  the table stops at "necessary face data."
- The genuine hostile check this note runs is internal: the from-scratch
  per-row validator (independent oracle (a)) and the direction-first
  completeness re-derivation (independent oracle (b)) are exactly the
  kind of hostile re-computation the completion/finite-row controls
  perform for descent arguments, applied here to the sieve itself; both
  passed on every row and every candidate top, and the SHA256 check
  guards against a silently edited copy of the audited generator.
- Regression control: every top already computed in the audited note
  ((5,20), (6,30) with (6,15), (4,12), (6,18), (12,20), and the excluded
  (9,15), (5,15), (4,20), (5,25)) reproduces identically; the one
  audited top out of this table's <=40 scope, (18,30), is left alone.

Frozen inputs: audited note SHA256
`eb11f827041921d3d072f09ff20f1fa70bfd69ba28409f9d8b4b468eee2db906`
(candidate text, per its own header), checker SHA256
`0a12271edbb0cef1ef560cc20a1fda95c2c02f3b9a0d9085c3729c242002c32e`
(verified unchanged by this note's own checker at run time). JC2 remains
OPEN.
