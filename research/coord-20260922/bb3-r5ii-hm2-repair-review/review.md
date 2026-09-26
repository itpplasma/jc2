# Review: independent re-check of the review-opus repair to bb2-r5ii-hm2-survivors

- CLAIM (verified). The reviewer's repaired Sigma bound at hM=2, mu >= n_z + 2(e1+e2) tested at
  n_z=0 as the correct necessary survival test, applied over EVERY admissible (r,s) pair per
  (class,(r,s)) rather than only the generator's rs[0], leaves 1519 of the 1587 arithmetic base
  survivors; 68 classes fail at every admissible pair; smallest surviving mu is 20, at
  (t,a1,a2,g,L0,e1,e2,r,s) = (0,5,4,4,9,7,2,4,5) and its mirror (0,7,2,4,9,5,4,4,5).
- EVIDENCE STATUS: EXACT-COMPUTATION-SCOPED (this file), independently reproducing
  review-opus's own numbers. CONDITIONAL upstream, unchanged: the repair itself inherits H2/Lemma
  S (COND on row 8c), B3, Sigma (AP), NODE_FREE (IPWS, applied at singular Y as in w9r2 AP).
- BASE: 3a495f80 (HEAD at write time).
- CELL: FA/09 s.3 R5(ii) hM>=2 (still a checkpoint; no cell closes here).
- MECHANISM CHECKED: for each class (t,cones,a1,a2,g,L0,e1,e2), enumerate ALL admissible
  (r,s) (coprime, 2<=r<s=L0-r, every cone order divides r or s), compute mu from the base
  relation mu*L0/(r*s) = e1+e2-t+sum(1/A_i), keep only integral mu, and mark the class a survivor
  iff at least one pair has mu >= 2*(e1+e2). This matches review.md's stated repair exactly
  (Delta_z>=0 with b_z>=2 away from both missing curves, M=e1+e2, n_z>=0 dropped as the weakest,
  hence correctly necessary, bound).
- DEPENDS ON: `bb1-r5ii-multiprime-singular/enum_hm2.py` (generator contract, read for its header
  comment and loop structure only), `bb2-r5ii-hm2-survivors/proof.md` s.1-2 (base relation),
  `bb2-r5ii-hm2-survivors/review-opus/review.md` s.2-5 (the repair statement being checked).
- CONTROLS (cell-inherited, unchanged; not re-tested here since this task is arithmetic-only):
  punctured-plane C*xC, Danielewski A^2->Y_(l+1), the fold cusp W=(z^3+wz,w), Briancon, the 3D
  control docs/control-normalization.md, RK maps -- all fail/are vacuous exactly as recorded in
  `bb1-r5ii-multiprime-singular/proof.md`'s controls section; this review changes none of that.
- FIRST GAP (unchanged from review-opus): the generalization M=e1+e2 to hM=2 itself, and the
  oriented lens matching / cable-handle lattice obstruction, remain outside this checkpoint's and
  this review's scope. This review only checks the ARITHMETIC of the already-stated repair.

## 1. What was re-implemented

A from-scratch script, `verify.py` in this directory, independently reproduces:
1. The 1587-class base generator of `bb1-r5ii-multiprime-singular/enum_hm2.py` (Seifert bound
   t+[a1>1]+[a2>1]<=2, base relation (4.4''), framing integrality, B3 g<=e1-1), but keeps the
   FULL list of admissible (r,s) pairs per class instead of only `rs[0]`.
2. Per pair, mu from the base relation `mu*L0/(r*s) = e1+e2-t+sum(1/A_i)` (proof.md s.2),
   discarding non-integral mu.
3. The repaired Sigma test `mu >= 2*(e1+e2)` (n_z=0 case of `mu >= n_z + 2(e1+e2)`), applied
   per pair; a class survives iff any of its admissible pairs survives.

This is an independent implementation: it was written from the generator's own header comment
and `proof.md` s.1-2's stated relations, not by reading `reduce_a.py` or `reduce_b.py`'s source
before writing; their reported counts were used only afterward, as a cross-check (see s.3 below).
It differs from both in loop order and in keeping every `(r,s)` pair rather than committing to
one loop-order-determined pair per class.

## 2. Result

```
base classes (arithmetic, B3 + Seifert<=2 already applied): 1587
(class,(r,s)) pairs total / integral-mu / surviving mu>=2(e1+e2): 11994 11994 11668
classes surviving (>=1 admissible pair passes): 1519
classes failing at every admissible pair: 68
```

Smallest 5 surviving classes by mu (t,cones,a1,a2,g,L0,e1,e2,r,s,mu):
```
(0, (), 5, 4, 4, 9, 7, 2, 4, 5, 20)
(0, (), 7, 2, 4, 9, 5, 4, 4, 5, 20)
(0, (), 7, 3, 5, 10, 7, 3, 3, 7, 21)
(0, (), 6, 5, 5, 11, 9, 2, 3, 8, 24)
(0, (), 9, 2, 5, 11, 6, 5, 3, 8, 24)
```

The flagship tuple `(t=0,a1=1,a2=4,g=2,L0=5,e1=9,e2=1)` (bb2 proof.md's own example) is confirmed
present in the base 1587 and confirmed EXCLUDED: its only admissible pair is `(r,s)=(2,3)`,
`mu=12 < 2*(9+1)=20`.

All four headline numbers -- 11994 pairs, 11668 surviving pairs, 1519 surviving classes, 68
failing classes, smallest mu=20 at `(0,5,4,4,9,7,2,4,5)` (and its mirror
`(0,7,2,4,9,5,4,4,5)`) -- match `bb2-r5ii-hm2-survivors/review-opus/review.md` s.1/s.3/s.5
exactly, and the run finished in under 5 seconds (well inside `timeout 120`).

## 3. Independence notes

- This script was written before reading `reduce_a.py`/`reduce_b.py` line by line (only their
  file names and the counts quoted in review-opus's card were known in advance); its loop order
  (single pass building classes with a full `rs` list, then a second pass scoring pairs) differs
  from `reduce_a.py`'s single fused loop and from the review's own `pairs_check.py`
  (a1-solved-from-a2 order, per the review's s.3).
- Two independent numeric quantities were checked beyond the headline counts: the pair count
  (11994) and the flagship exclusion, both of which the review states but does not tabulate in
  full; both match.
- I did not have access to `pairs_check.py`'s or `oracle.py`'s source (they live in the
  reviewer's own scratch area, not committed here), so this is a genuinely independent second
  implementation of the repaired filter, not a rerun of the reviewer's script.

## 4. Verdict

CONFIRMED. The repaired hM=2 Sigma filter -- mu >= n_z + 2(e1+e2) checked at every admissible
(r,s) pair, n_z taken as its minimum 0 -- leaves exactly 1519 of the 1587 arithmetic base
survivors, with 68 classes excluded at every admissible pair and smallest surviving mu = 20 at
`(t,a1,a2,g,L0,e1,e2,r,s) = (0,5,4,4,9,7,2,4,5)` (mirror `(0,7,2,4,9,5,4,4,5)`). No cell closes:
this is an arithmetic-only recheck of an already-COND-flagged repair (row 8c gate, H2/Lemma S,
NODE_FREE-at-singular-Y all still open dependencies), and the oriented lens matching / cable-
handle obstruction gap that review-opus s.4/s.5 flags as the actual next step is untouched here.
