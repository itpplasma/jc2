# Review request: exact G44 exclusion by E1 return

Status: AUTHOR-PROOF. The new proof is frozen at commit
9db2459c74ed04750b0d069eb0131374a144ffe7; do not mark the authoritative
G44 node closed before an independent reconstruction.

The main proof is short: actual E1 poles (2,3) force the upper-edge root
to equal -b3. Then x=1/(f+lambda) and y=(f+lambda)^3*u+b3*(f+lambda)
are E1-regular. The already-reviewed reciprocal polynomial presentation
would make P and Q E1-regular as well, contradicting their poles. No
classification of polynomial bracket-x pairs is required. The new result
uses the extra original-source valuation that those pairs need not have.

Read proof.md sections 1--3 and the two pinned G44 proof/review pairs.
Most important checks: same original frame; the sign of the shear;
maximum Newton weight versus minimum valuation; beta4=0 from G3; the
integral divisorial value group; and whether polynomiality is indeed
within the reviewed input rather than its unproved later consumer.

If accepted, this removes the whole exact d22/G44 cell, including both
NQ twigs (10,1,0) at h77 and (10,34,0) at h209. The common chart then
has even d>=24, and the exact NQ carrier has h>=80. Chart/NQ admission
for arbitrary row 8c and unrestricted JC2 are not proved.

## Reproduce the diagnostics

    python3 check.py > actual-output.json

Compare parsed JSON with checks.json (which is compacted for readability).
There are 36 rational chart checks, 12 finite-support affine-linear
polynomiality-kernel checks, and 16 positive/negative/mutated controls.
The script was run successfully using SymPy 1.14.0 in this session.
Its exact SHA-256 is recorded in checks.json. Tests do not certify the
upstream GGV propagation proof or constitute independent review.

Publication is additive. The mathematical proof arrived after concurrent
R7 and bracket-x work; no existing file was overwritten. The incoming
9a819df5 bracket-x column reduction is preserved and not used as an
extra hypothesis. Commit ancestry also retains the concurrent ab7c900d
MLAT scope correction, which changes none of these inputs.
