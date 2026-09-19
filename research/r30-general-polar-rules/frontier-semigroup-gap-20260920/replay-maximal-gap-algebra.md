# Supplemental replay for the maximal-gap pencil packet

20 September 2026. **EXACT-COMPUTATION-SCOPED; not independent proof review.**

The following command was executed in the author working container:

    python /mnt/data/jc2_gap_research/check_maximal_gap_pencil_algebra.py \
      --output /mnt/data/jc2_gap_research/maximal-gap-algebra-verification.json

Observed output, with exit status zero:

    PASS_SCOPED_ALGEBRA_ONLY 302 checks

Python: 3.13.5. SymPy: 1.14.0.

The final executed checker has SHA-256

    ccd70a9cf3f3efb2fb9bdb9ee283ce582924595bee25407c20282d7e277c1462

and Git blob SHA-1

    53e8a4ad94ab6596a762178a10e6a7d65e447269.

That Git blob was read back from main after commit
`1586e761be6b4d32b5531268f03f601cf9f2d6b0` and matches the executed local
file byte-for-byte. The earlier exploratory version was cleaned before
this final replay; the recorded hash is for the final rerun.

From this directory the reproducible invocation is

    python3 check_maximal_gap_pencil_algebra.py --output /tmp/maximal-gap-algebra.json

The optional JSON contains all 302 check names and the exact matrices'
principal minors. Without --output the script writes no repository files.

## What was actually checked

For coprime 2<=r<=10 and r<s<=15, the script checks the finite numerical
semigroup gap count, complementary-gap rule, conductor window and the
bracket stopping equality. These are calibrations of written all-parameter
proofs, not replacements for those proofs.

It also checks the two-by-two monodromy block, the nonsemisimple sigma=2
case, symbolic source-line normalization and derivative identities, the
E6 control's exact critical equations/values/Hessian reductions modulo its
parameter relations, and marked-resultant exclusion/survival controls.

Exact Sylvester principal-minor checks give:

| (r,s) | Matrix size | Positive definite? | Leading principal minors |
| --- | --- | --- | --- |
| (2,3) | 2 | yes | 2,3 |
| (2,5) | 4 | yes | 2,3,4,5 |
| (2,9) | 8 | yes | 2,3,4,5,6,7,8,9 |
| (3,4) | 6 | yes | 2,3,4,5,4,3 |
| (3,5) | 8 | yes | 2,3,4,5,6,4,2,1 |
| (3,7) | 12 | no | 2,3,4,5,6,7,8,4,0,-1,0,1 |
| (4,5) | 12 | no | 2,3,4,5,6,4,2,1,0,-1,2,5 |

The all-integer reciprocal-weight theorem is the written spectral proof,
not an extrapolation from this finite table.

## What was NOT checked or claimed

No independent mathematical reviewer ran here. This execution did not
validate the original-source to target-pencil adapter, branch completeness,
finite cancellation proof, Milnor-tube stability, distinguished-basis
construction, Seifert product import, or the full source-extension problem.
No whole-repository gate, live dependency audit or Lean build was run.
The five mathematical notes retain AUTHOR-PROOF CANDIDATE status.
No terminal JC2 node or frozen-check registry entry is promoted by this
supplemental replay. No unrestricted proof or polynomial Keller
counterexample is claimed.
