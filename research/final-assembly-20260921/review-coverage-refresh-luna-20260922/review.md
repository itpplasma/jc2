# Independent audit: coverage refresh against live main

Date: 2026-09-22. Reviewer: fresh Luna proof audit.

This review audits the author packet at commit `46eb576e538443dbf4e81f695a14f8c937c25483`:

* `research/final-assembly-20260921/06-coverage-refresh-20260922.md`
* `research/final-assembly-20260921/07-integration-proposal-20260922.yaml`

against live `main` at `e84a7adc1b21c8e68662fe5e56ae4b58afa284f0`.
The live graph includes the later
`C_20260922_SI_NINE_SHEET_FULL_COMPLEMENT_OBSTRUCTION` and
`C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION` nodes. I did not edit
`PLAN.md`, `docs/proof-graph.yaml`, the route ledger, or either authoritative
file. This report is review evidence only.

## Verdict

```text
VERDICT: REPAIR
```

The central coverage architecture is sound and the K1--K5 checks have the
following outcome:

| check | verdict | conclusion |
|---|---|---|
| K1 | PASS | The HB residue gate is explicitly reviewed at arbitrary infinity, including protected-rigid special infinity. |
| K2 | PASS WITH SCOPE | The `I<=1` composition has no remaining unreviewed cap/local-normalizer bridge once all listed graph dependencies are carried; it remains conditional on the complete actual-source interface and coprime frame. |
| K3 | PASS | The contact-unrestricted source extension is reviewed without a coprimality hypothesis, so the nonprimitive/r=1 `I=1` reduction is legitimate. Bridge-B entrance and cable recognition remain open. |
| K4 | PASS WITH BOOKKEEPING REPAIR | C/290 plus the C/265--266 reviews support multibranch canonical profiles. The draft's separate `G1` label is still `AUTH`/pending while the leaf is marked reviewed closed; reconcile that status rather than treating it as a new theorem. |
| K5 | PASS AS A GUARD | `G0` is correctly retained as open; every leaf is conditional on the root divisor/source interface. |

The repair is required for exact scope and live synchronization, not because
the R1--R7 architecture has failed. The first concrete scope error is the
generic nonprimitive leaf's unqualified use of C/145--146 for `r=1`; that
review explicitly excludes the r=1 extension. A second formal defect is that
the proposed source-data rows are claimed to be an exactly-one partition but
are written with overlapping predicates. The packet also predates two live
Bridge-B nodes and must be reconciled before integration.

## Freeze and evidence

The two author files have Git blobs

```text
06-coverage-refresh-20260922.md  86f5393c6c6949c649669cebe0a205bcbcf38f32
07-integration-proposal-20260922.yaml
                                4477d553fd3a9081803513522b30de9c5f9b8b64
```

Between the author base and live main, the coverage file and integration
proposal are unchanged. The relevant live additions are:

* `C_20260922_SI_NINE_SHEET_FULL_COMPLEMENT_OBSTRUCTION`, independently
  passed. It proves that the frozen nine-sheet end action does not extend to
  the explicit curve's full affine complement: the complement is cyclic by
  Nori's strict `92 > 2*45` margin, while the based word
  `m_0*m_1^(-4)` has trivial global image but nontrivial frozen action.
* `C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION`, independently passed
  at its bounded scope. It excludes all source-consistent covers of the
  `(4,6)` and `(4,10)` two-pair ends for `mu<=6`, and for `mu=7,8` with
  `e<=4`, under the literal smooth one-prime residue-one marked-cap
  contract. Its review retracts the solid-torus/unknot use of Proposition
  6.1; the divisibility and `F` formula survive only with a non-solid-torus
  hypothesis.

These additions do not prove a universal special-infinity theorem and do not
remove R6. They change the exact residual and the provenance that the
integration proposal must record.

## K1--K5 audit

### K1: HB gate at arbitrary infinity — PASS

`C_20260921_HB_RESIDUE_BRANCH_GATE` is independently reviewed with the
boundary “complete irreducible actual-source scope with all C/126/C/287
hypotheses.” The frozen proof explicitly treats arbitrary finite analytic
germs and arbitrary infinity, including protected-rigid special infinity.
Its identity

```text
mu - 1 = (I+1)J + k - B,       B >= 0
```

and its pointwise gate exclude `b>=3, I_out<=b-1` and `b=2, I_out=0`.
For `I=0` and a finite multibranch point, `I_out=0`, so every MB0 profile
is excluded, independently of infinity type, coprimality, or primitivity.
The equality case `b=2, I_out=1` is not accidentally used for MB0.

Therefore the rows `I.MB0` and the corresponding all-infinity claim are
within the reviewed scope. The gate remains only a filter for I>=1 and does
not itself produce H_B coverage.

### K2: coprime `I<=1` composition — PASS WITH SCOPE

The old composition review correctly identified the original missing bridge:
the filling arithmetic could not consume the marked cap merely because the
I=1 local normalizer was smooth. The separately reviewed
`C_20260921_R1_CAP_CONTRACT_ADAPTER` is the exact repair. It constructs on
the same source carrier:

1. a projective morphism compactification unchanged over the affine source;
2. one transverse `Mbar` end and the `Mbar=A1` conclusion;
3. boundary-only retained-end separation; and
4. the full reduced source boundary and the literal marked `Q/eta` torus.

The graph's `C_20260921_R1_I_LE_ONE_COMPOSITION` review then records the
contact-unrestricted I=1 multibranch suffix together with the independently
passed node-free branch and filling arithmetic. The parent source,
local-normalizer, C/126, C/201--202 and C/287 inputs remain explicit
dependencies; they are not silently supplied by the cap review, but they
are independently reviewed graph inputs. Thus no *unreviewed* cap or
local-normalizer hypothesis remains at the stated conditional scope.

The correct status is therefore:

```text
complete irreducible, A1-normalized, coprime, actual-source I<=1 sector
    => excluded, conditional on the listed source/interface dependencies.
```

It is not an unrestricted R1 theorem and does not cover higher I, multiple
primes, singular Y, reducible support or special/nonprimitive infinity. The
author table's `CLOSED [IPS] at quoted conditional source scope` is usable,
but the word “closed” should not be read as discharge of the parent source
interface.

### K3: source extension without coprimality — PASS

`C_20260921_R1_CONTACT_UNRESTRICTED_SOURCE_EXTENSION` states and reviews its
I=1 source calculation without a coprime coordinate-degree hypothesis. Its
actual conclusion is one residue-one missing prime, smooth `Y`, `M=A1`,
`mu=2e`, `d=e`, `J=e-1`, and the cusp/contact package. The proof uses
`c=sum_j f_j=1`, not a special-fibre point count, so the residue-one
conclusion is valid in the nonprimitive/r=1 branch.

This justifies reducing `I.MB1.np` to the smooth one-prime Bridge-B contract.
It does **not** justify reducing that branch to the coprime Stein filling
consumer. The draft correctly leaves the marked-cap entrance at special
infinity, cable recognition, and the surviving all-nonzero edge branch open.

### K4: multibranch canonical rigidity — PASS WITH BOOKKEEPING REPAIR

The reviewed C/290 theorem is stated for the literal canonical conductor
space at fixed coprime degrees and defines the bad profile over all finite
non-nodal singularities. Its C/265 input uses the direct sum of all
normalization branches at a non-nodal point; C/266 carries the full marked
branch profile through the directional member transfer. There is no
unibranch premise in those reviewed inputs. The G1 scope note is therefore a
valid reading of an existing reviewed theorem, not an additional universal
member theorem.

The author packet nevertheless says both:

```text
I.MB2.cop.nonrigid = CLOSED [IPS]
G1 = AUTH reading / pending coordinator confirmation
```

Those labels are inconsistent. Reconcile them in the integration packet by
either marking G1 `CLOSED-BY-REVIEWED-SCOPE` with citations to C/265--266 and
C/290, or by demoting the nonrigid leaf to conditional until that coordinator
scope note is recorded. No new mathematical RED branch is needed after the
scope reconciliation. This G1 reading still does not extend C/284--285's
same-tube producer to multibranch points.

### K5: root G0 — PASS AS A GUARD

`R19_NONPROPER_PRIMARY` remains OPEN. The candidate correctly leaves the
root S1--S2 implication as `AUTH (G0)` and makes every subsequent leaf
conditional on the complete reduced nonproper divisor with A1-normalized
components and the actual source interfaces. No leaf should be promoted to a
standalone JC2 exclusion before G0 is discharged.

## First bad bridge and exact repairs

### 1. Generic nonprimitive `r=1` scope overclaim

The leaf table row

```text
I.MB2.np.generic: nonprimitive, ordinary, birational, generic infinity
    CLOSED [IPS] by C_20260921_GENERIC_INFINITY_NONPRIMITIVE_EXCLUSION
```

is too broad as written. C/145--146 covers `m>=2` with reduced coprime
`2<=r<s`; its review explicitly says there is no r=1 extension and gives
`p=t^2, q=t^4+t^3` as a generic-infinity r=1 control against that stronger
claim. The neighboring prose mentions an r=1 wall, but the leaf predicate
does not exclude it, so coverage cannot rely on an implied reading.

Repair the row to:

```text
I.MB2.np.generic: m'>=2, 2<=r<s, ordinary birational, generic infinity
    CLOSED [IPS] by C/145--146;
I.MB2.np.r1: r=1 (including generic infinity)                  RED = R6
    unless the separate r1-wall descent receives independent review.
```

The current author packet's `r1-wall-closure.md` is AUTHOR-PROOF and cannot
be used to close that wall. The same correction should be made in section 2,
section 6 step 5, the leaf table, and R6's boundary.

### 2. The source-data cells are not literally disjoint

Section 6 claims that the rows `(1p)`, `(2p)`, `(3p)`, `(f2)`, and `(sg)`
are an exactly-one partition. As written, `(3p) hM>=3`, `(f2) some f_j>=2`,
and `(sg) Y singular or some M_j not A1` overlap. For example, a source
with `hM=3` and a residue-degree-two prime satisfies both `(3p)` and `(f2)`;
a source with `hM=3` and singular Y satisfies `(3p)` and `(sg)`.
The union is exhaustive, but the claimed “exactly one leaf” statement is
false without an ordering convention.

Use the following disjoint priority partition:

```text
3p: hM>=3;
f2: hM<=2 and some f_j>=2;
sg: hM<=2, all f_j=1, and (Y singular or some M_j not A1);
1p: hM=1, all f_j=1, Y smooth, every M_j=A1;
2p: hM=2, all f_j=1, Y smooth, every M_j=A1.
```

Then 1p/2p are the two conditional Stein cells, 3p/f2/sg are R3/R4/R5,
and every rigid coprime source is in exactly one row. Alternatively retain
the current display but state explicitly that rows are tested in the order
3p, f2, sg, 1p, 2p. The red union of the rows is unchanged.

### 3. Live Bridge-B reconciliation

The live full-complement node changes the interpretation of the nine-sheet
control. It is no longer a surviving full-complement action counterexample:
the explicit end action is killed by the global relation
`m_0*m_1^(-4)=1` in the actual curve complement. It remains a valid
end-only control showing that peripheral/end/cap data alone do not force a
strict inequality, but section 1.2, R6(b), and the proposed node should say
that this particular action fails the full-complement extension test.

The live bounded node adds a scoped exclusion that must be listed in the
coverage refresh and YAML provenance:

```text
closed under the literal cap contract:
  (4,6),(4,10), mu<=6, all 2<=e<mu;
  mu in {7,8}, e<=4.
```

It does not close the R6 leaf. In particular, it leaves the cap entrance,
general cable recognition, `mu>=9` and the omitted `mu=7,8,e>=5` ranges, and
the solid-torus/unknot slope branch open. Its review rejects the use of
Seifert-fibration uniqueness in that solid-torus case; `|B| | e` and
`n=F+sign(B)e/|B|` must not be silently consumed there.

Consequently the unqualified “smallest undecided `(4,6)` instance” should be
replaced by “the `(4,6)` family beyond the bounded e<=4 range, or the source
entrance itself”; the bounded levels are already excluded conditionally.

The proposed `FA_20260922_COVERAGE_REFRESH` dependency list should add:

```text
C_20260922_SI_NINE_SHEET_FULL_COMPLEMENT_OBSTRUCTION
C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION
```

and `C_20260922_SI_ALL_NONZERO_EDGE_SOURCE_CONSTRAINT` should name both as
controls, while preserving its OPEN status.

## Corrected leaf and RED set

After the repairs above, the authoritative interpretation should be:

### CLOSED at reviewed scope

* Root source/counting prerequisites S3--S4 and `e>=2`, conditional on G0's
  root S1--S2 interface.
* G2 abelian-complement consumer.
* Irreducible all-finite-unibranch I.U, any infinity type.
* Irreducible immersed multibranch I.MB0, any infinity type, by K1.
* Coprime irreducible I<=1, at the complete actual-source/local-normalizer
  and marked-cap dependency scope, by K2.
* Coprime canonical nonrigid I>=2 after the K4 scope reconciliation.
* The exact reviewed ordinary/first-E6/trigonal/collapsed-fibre/local-
  saturation/literal-member families listed in the author packet.
* Nonprimitive ordinary birational generic-infinity sources with
  `m'>=2, 2<=r<s` only.
* Protected non-shear sources under the explicit `W not-subset C[p]`
  hypothesis.
* Pairwise-disjoint reducible support and graph-dual/first-E6 union scopes,
  exactly as their graph boundaries state.
* The bounded Bridge-B end-cover ranges above, as a control under the
  literal cap contract; this is not a universal source leaf.

### COND / RED

* **G0:** root actual nonproper-divisor/A1-normalization interface remains
  open (`R19_NONPROPER_PRIMARY`).
* **R1:** one-prime smooth residue-one coprime I>=2 cap entrance.
* **R2:** simultaneous two-prime cap/source-boundary entrance.
* **R3:** three or more missing primes over irreducible support.
* **R4:** residue degree at least two.
* **R5:** singular finite normalization or a missing prime not isomorphic to
  A1.
* **R6:** special/nonprimitive infinity, including r=1. Its bounded
  subranges and the explicit nine-sheet action are now controlled, but the
  source entrance, arbitrary all-nonzero edge source constraint, omitted
  degree ranges and solid-torus slope branch remain open.
* **R7:** arbitrary intersecting nongraph reducible unions, including cycles,
  intrinsic multibranch cores and unproved based joint generation.
* The degree-one four-identity consumer remains conditional on `mu=1`.

No additional red leaf is required for K1--K5 after the explicit G1 status
reconciliation. If the coordinator declines that reconciliation, add a
temporary review guard `G1` and mark the nonrigid canonical leaf conditional;
do not call it unconditionally closed.

## Exhaustiveness conclusion

After restricting the r=1 generic row and making the source-data priority
partition explicit, the tree is exhaustive **conditional on G0**:

```text
irreducible / reducible
  irreducible: MB or not MB; I=0,1,>=2;
    coprime / nonprimitive / r=1;
    canonical nonrigid / rigid where applicable;
    rigid source partition 3p / f2 / sg / 1p / 2p;
    generic / protected-nonshear / protected-rigid at nonprimitive infinity;
  reducible: pairwise disjoint / reviewed graph-dual-first-E6 / other
    intersecting nongraph.
```

The tree itself does not assert that any cap predicate is automatic: CAP,
CAP2, and CAP-SI remain explicitly conditional/open leaves. The live bounded
Bridge-B and full-complement nodes add controls inside R6, not an implicit
source adapter. Therefore R1--R7 plus G0 is an exhaustive *obligation list*
after these repairs, not a proof of unrestricted JC2.

## Required audit record

```text
VERDICT: REPAIR
REVIEWED SCOPE: author coverage refresh 46eb576e and integration proposal 07,
  reconciled with proof graph/PLAN at e84a7adc, K1--K5, all leaf boundaries,
  and the two later Bridge-B nodes.
FIRST BAD BRIDGE: unqualified application of C/145--146 to the generic
  nonprimitive r=1 leaf; the review's explicit boundary excludes r=1.
EVIDENCE: C/146 scope and r=1 control; C/265--266/C/290 multibranch scope;
  C/HB arbitrary-infinity review; C/I<=1 cap-adapter and composition reviews;
  full-complement and bounded Bridge-B reviews at live main.
REPLACEMENT ARGUMENT: restrict the generic row to 2<=r<s, place r=1 in R6;
  impose a disjoint source-data priority partition; reconcile G1 and add the
  two live Bridge-B dependencies/provenance.
CONDITIONAL SUFFIX THAT SURVIVES: the author leaf tree and R1--R7+G0
  obligation set, with the corrected scopes, remain valid.
UNNECESSARY DEPENDENCIES: no new topology, finite enumeration or cap theorem
  is needed for this audit; no node-by-node union generation is implied.
NON-CLAIMS: no G0 discharge, no universal H_B/R6 closure, no source entrance
  from the bounded Bridge-B computations, and no JC2 proof.
REOPENING CONDITION: reopen K1--K4 if any cited graph node changes scope or
  if a consumer drops its actual-source/frame hypotheses; reopen R6 if the
  bounded ranges are used outside their literal cap contract.
```
