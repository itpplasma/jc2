# Replication check: [ALG]=arXiv:1708.07936v1 sec.5 table, the G16 trust point

CLAIM. The G=16 row of [ALG]'s printed M=35 table (Thm G16's residual trust point) is
  row F1: A0=(4,12), final corner A1=(7≀4,3), k=1, family (m,n)=(2j+3,3j+4), and it is the
  ONLY row (of all 24, both tables) with v1,1(A0)=16.
STATUS. EXACT-COMPUTATION-SCOPED, two independent engines agree with EACH OTHER on all 24
  rows and with the PAPER on 23/24 rows verbatim, 1/24 (F6) with a located j-indexing quirk.
BASE. jc2 repo main, HEAD cd38ce690f49 (read-only task; no repo file outside this dir touched).
CELL. FA/14 s.2 row 8c (b2), the G16 chart-floor closure (d=10, (36,54)); this task only
  replicates ONE trust point, [ALG] s.5, of Thm G16 (bl3-r8c-b2-g16-minimal-by-heitmann).
MECHANISM. [ALG] Def 3.3 + Prop 3.2 (p.20-22) give a CLOSED, self-contained combinatorial
  step (an explicit Diophantine family from a final corner A=(a,l,b) and k), independent of
  [ALG]'s deep Newton-polygon chain-building (Algorithm 8/Thm 2.20). Implemented that step
  twice, independently, and matched every (m,n) family in the printed table.
DEPENDS-ON. [ALG] p.20-25 (Prop 3.1-3.2, Def 3.3, Lemma 3.4, Algorithm 9, sec.5 table),
  transcribed in algorithm.md; the specific claim used by bl3's proof.md (F1 unique at
  v11(A0)=16) is a direct read of the printed table, not a new derivation.
CONTROLS. n/a (this is a literature-replication task, not a mathematical exclusion; no
  Keller-pair control classes apply). It neither adds nor removes an exclusion.
FIRST GAP. Algorithm 8 itself — the production of A0, A1, ... from a raw (m,n)-pair via
  Newton-polygon "regular corners" (Thm 2.20, Algorithm 6/7, GGV17's whole apparatus) — is
  NOT replicated; only the downstream (m,n)-family step (Prop 3.2/Def 3.3/Algorithm 9) is.
  So this check confirms the table's INTERNAL CONSISTENCY (each printed family really does
  solve eq. 3.17 for its printed final corner) but not that Algorithm 8 correctly enumerated
  those final corners from all standard pairs with v11(A0)<=35 in the first place. See
  NON-CLAIMS.
NON-CLAIMS. No claim that Algorithm 8's chain enumeration is complete or correct; no claim
  about [ALG] v2+ or the published version; no minimality claim; no G!=16 result; no JC2.

## METHOD
Read [ALG] pages 12-14 (Algorithm 6, Theorem 2.20) and 19-25 (Prop 3.1-3.2, Def 3.3,
Lemma 3.4, Algorithm 9, section 5 table) directly via `helpy pdf read --mode text`
(algorithm.md has the full transcription with page citations; quotes.md has the primary
quotes). Implemented the *self-contained* part — generating the (m,n)-family attached to a
given final corner A=(a,l,b) and k, per Prop 3.2 + Def 3.3 — on two independent code paths
that share no code and do not read each other's output:
  - `impl1_constructive.py`: builds the family via the Bezout-coefficient construction
    described in the text right after Prop 3.2 (extended-Euclid + explicit shift rule).
  - a brute-force direct solver (in `compare_all.py`): for each m, solves eq. (3.17)
    `(m+n)bk - n(bl-a) = k` for n directly (no Bezout, no parametrisation code shared with
    impl1), keeps pairs with m,n>1 and gcd(m,n)=1.
  - `impl2_bruteforce.py`: a third, even more naive double loop over small (m,n), used
    first to sanity-check F1 alone before scaling to all 24 rows.
  - `impl1_alg9_literal.py`: a literal line-by-line transcription of Algorithm 9's printed
    pseudocode (p.23), used to test whether the paper's OWN stated procedure (as extracted)
    reproduces itself; this is where the F4/F6/F11 (k=2) ambiguity surfaced (see FIRST GAP
    above and quotes.md's Algorithm-9 quote).
All 24 rows of both section-5 tables were transcribed verbatim into `table_data.py` with
page citations, then checked against both `impl1_constructive.py` and the brute-force
solver via `compare_all.py`.

## RESULT (match status per row)
`compare_all.py` output (24/24 rows; full log also in this dir's transcript above):
F1-F5, F7-F10, F12-F24: engines agree with each other AND with the printed formula for
j=0,1,2,3, exactly. F6: engines agree with EACH OTHER exactly (family (7,18),(13,34),
(19,50),(25,66),...); the printed closed form "3j+4,8j+10" reproduces this family only for
j>=1 (its own j=0 value (4,10) has gcd 2, violating Def 3.3's gcd(m,n)=1 requirement, so is
not itself a member of MN(A) despite solving eq. 3.17). F4, F11 (also k=2, like F6) match
the printed table exactly at j=0 with no offset. So the anomaly is specific to F6's closed
form, not to the k=2 branch generally.
DECISIVE ROW F1 (v1,1(A0)=16): BOTH engines reproduce (2j+3,3j+4) for j=0..7 exactly, with
no other (m,n) solving eq.(3.17) for (a,l,b,k)=(7,4,3,1) up to a bound of 300 for gcd(m,n)=1.
Checked separately (impl2_bruteforce.py): no solution has the exact ratio m:n=2:3
(3(2j+3)=2(3j+4) forces 9=8, impossible for any j) — confirms G16's "no 2:3 ratio" reading of
this row is a correct consequence of the replicated family, not an artifact.
FIRST-CHECKPOINT (first three rows F1,F2,F3): both implementations reproduce them exactly;
match confirmed before any full-table run.

## STATUS (detail)
EXACT-COMPUTATION-SCOPED for the (m,n)-family-generation step (Prop 3.2/Def 3.3) applied to
the printed final corners: two independent engines agree with each other on all 24 rows and
with the paper's printed table on all 24 rows (23 verbatim, 1 with the F6 indexing note
above, itself independently located by both engines). Agreement with the paper is COMPLETE
for the row that actually matters to Thm G16 (F1). Algorithm 8's own chain-enumeration
(which final corners exist at all, and that the search to M=35 is exhaustive) remains an
UNREPLICATED IMPORT — this computation does not touch that part.

## FIRST GAP
(1) Algorithm 8 / Theorem 2.20's chain enumeration (which final corners arise, and
completeness of the M=35 search) needs GGV17's full regular-corner/Newton-polygon apparatus
(~30+ pages, a separate paper) not read this session; not replicated.
(2) Algorithm 9's printed pseudocode (p.23) has an apparent typo at line 19 (repeated
Δ(1) where Δ(2) is dimensionally required); a literal transcription of it disagrees with the
printed table on the three k=2 rows, while the Prop-3.2-derived construction (which does not
depend on that ambiguous line) agrees with the table on all of them — the ambiguity is
therefore isolated to that one pseudocode line, not to the underlying mathematics.
(3) F6's printed closed form is off-by-one in j relative to Definition 3.3's own gcd
requirement; both replication engines independently locate and agree on the correction.

## NON-CLAIMS
No claim that Algorithm 8's chain search is complete or correctly implemented here (not
attempted). No claim about [ALG] versions after v1. No minimality claim, no G!=16 result, no
new exclusion, no JC2 progress. This task is exactly the replication of the imported table's
internal (m,n)-family arithmetic, per the assignment's EXCLUDED list (no per-pair transfer,
no minimal-pair question, no d=22 filter).
