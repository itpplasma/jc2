# Independent Luna Max review: R4 residue packet bundle

**Verdict: PASS WITH SCOPE** for the six named packets and their conditional source adapters. I found no invalid bridge in their scoped calculations. They correctly leave `COVERING_R4_RESIDUAL` open. This review does not re-review or replace `e3-f2-source/review-independent-luna-low/review.md`, and it does not independently prove C3.

## Frozen inputs and integrity

All six packets name base commit `89c38626386f21f571971dd9279c9006487d414e`, which was `HEAD` at task start. Each result and candidate patch matches its freeze hash, and every listed input hash reproduces from the worktree or its pinned Git revision. The revised `r4-r6-adapter` also pins the archived CAP-SI proof and review at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`; both hashes match. The pre-existing `e3-f2-source` packet was read only as a cited dependency and was not edited.

Candidate patch SHA-256 values:

- `residue-branch`: `ccb20f02ae58b75f781bb73e8e4d6132c4347ea7f1728b5fc99f979f1b4266e4`
- `r4-terminal`: `039ae1e27cdd036884de474f17944e07b1bd1a2d9a32c0de8d9590f9e1871eca`
- `r4-r7-adapter`: `086593017b5a5f8db138a3417075953d3bf3e0337dec55481563c1954d6c17e6`
- `r4-r6-adapter` (revised): `cb495662ba4bfdf6e5b90392380a35a194b64afb9685a7ed904eabde40330b70`
- `missing-prime-split`: `aa8a0eb2994e87d1241faae9d862cc6c42ef6366ca0d53bab295118aeb586a0f`
- `higher-f`: `bc4184c2cac703956b08b12e29e43ed73f7cbf07ddccbc4bacf50125e7cd1cd3`

For convenient bundle pinning, the manifest SHA-256 is `ac097757d79da2b1c85190d480d68cc567f9373cd2fe44dff16298f5cfdd5a53`, computed by concatenating the six sorted `name\0patch-sha256\n` records above in that order and hashing the bytes. The base commit is the exact shared base for every packet.

## Mathematical audit

1. **C3 status and residue branch.** The packets consistently make the `e=3` conclusions conditional on author-proof C3 and its banked inputs. The `residue-branch` packet faithfully restates the reviewed transfer: `psi(t)=t^2`, one finite simple branch point, the compactified branch at infinity, the finite marks, and component budget at least 8. It does not turn the infinity point of the residue cover into a plane-infinity germ or a finite boundary-budget term. Its separate `mu>=11` claim is attributed to C3. C3 and the banked inputs remain pending independent mathematical review; no conclusion here certifies them.

2. **R7 one-cycle scope.** At a generic meridian, a prime with data `(e,f)` contributes `f` cycles of length `e`; hence the number of nontrivial cycles is `c=sum_{e_i>1} f_i`. The R7 reviewed slice requires one active image component and `c=1`. An `(e,f)=(3,2)` prime contributes two 3-cycles, so it cannot enter that slice. In the cited two-output carrier, the `(2,1)` prime is over a different image component, which also violates sole activity; both components are active. The adapter therefore rejects transfer to this specific R7 result only. It does not claim a general R7 exclusion or invent the missing based connector relations.

3. **R6 separated-end and CAP-SI scope.** The updated `r4-r6-adapter` accurately treats CAP-SI as a conditional marked-cap entrance requiring SP1/SP3 and the stated compactification/marked-cap inputs, not as a source exclusion. Its cited CAP-SI review expressly leaves R6(b), R6(c), and several-prime cases open. The degree-eleven carrier has two missing primes, one with residue degree two, and therefore fails the one-prime residue-one entrance. For the direct two-active separated-end theorem, `D: v^2=u^3` has unique point at infinity `[0:1:0]`. The `A1` normalization of `D'` has coordinate degrees `(4,6)`; its higher-pole `v` coordinate gives the same image point `[0:1:0]`. Thus the projective closures share an infinity point and fail the theorem's no-common-point-at-infinity hypothesis. This conclusion is conditional on the reviewed two-output ledger and is not a source realization. The revised text repeats this same infinity calculation in two adjacent paragraphs for two described R6 routes; that repetition is harmless.

4. **Multiple missing primes and general `e`.** The split packet correctly keeps retained fixed sheets and index-one missing primes in the full degree count. At each image component its generic monodromy cycle type is the product of cycles of lengths `e_i`, repeated `f_i` times; its global budget is additive over every missing prime and every finite mark. The same-image C3 aggregate is restricted to index three over that one image curve and is not assigned to other indices. The higher-residue packet correctly limits `f in {1,2}` to `e=3` under C3. For general `e`, the whole-boundary identity gives only `e f + sum_t b(t) <= mu-1` for the selected prime, hence `e f <= mu-1`; with no R4-wide bound on `mu`, this is not a uniform bound on `f`. No unsupported degree cutoff or universal `f<=2` claim appears.

## First unsupported bridge and scope

There is no bad bridge within the six packets' stated conditional deductions. The first theorem-level dependency remains C3 and its banked inputs, which these packets properly mark as author-proof pending review. Even conditional on C3, the first missing bridge to closing R4 is still a complete same-source carrier record and an R6/R7 consumer whose exact hypotheses hold on that record, or a new source theorem covering the residual cases. The conditional degree-eleven ledger is not a Keller-source witness, CAP-SI is not an exclusion, and the R7 one-cycle slice does not cover the two-active ledger.

No parent status is promoted. This review is limited to the six named packets and their cited evidence; it makes no claim that every historical R4/R6/R7 result or source class has been re-audited.
