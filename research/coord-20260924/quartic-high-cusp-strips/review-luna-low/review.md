VERDICT: PASS WITH SCOPE

REVIEWED SCOPE: Frozen `quartic-high-cusp-strips/proof.md` at base `0df867a1`, with all five pinned proof/review dependencies, the dirty-frame control, infinity control, and the stated sole-active simple-critical quartic source contract.

FIRST BAD BRIDGE: None found within scope.

EVIDENCE:

- All frozen SHA-256 hashes match `freeze.json`; repository `HEAD` is exactly `0df867a1`.
- The pencil lemma is valid on both regular collision curves. Common base points are finite and locally controlled; `-d_m/d_n` is nonconstant.
- The opposite curve has the claimed rational parameter and infinity behavior.
- The complementary conic’s two infinity points are explicitly handled: each `d_j` has the asserted pole order and nonzero leading coefficient, so no hidden collision survives at infinity for nonzero \(\epsilon\).
- The seed’s simple-zero and complementary-collision arguments extend correctly to every \(a\ge3,k\ge1\).
- The \(y\mapsto2-y\) reflection argument correctly makes triple-image parameters finite.
- Therefore a real, indeed rational, \(\epsilon\notin E_{a,k}\) exists, yielding exactly \(A_{(2a)}+2A_2\) and only nodes for every odd \(s=2a+3+2k\).
- The coefficient-space rank, connected marked transport, original-source contact quotient, inactive-decoration handling, repeated critical-value allowance, and positive-defect contradiction correctly compose under the imported reviews.
- `check.py` reruns successfully; its finite cases are calibration only, not the universal proof.

CONDITIONAL SUFFIX THAT SURVIVES: The full-complement four-meridian frame and source exclusion under the stated original-plane branch-separation and saturated-source contracts.

NON-CLAIMS: No arbitrary quartic admission, multiple-active exclusion, row-8c result, or JC2 conclusion.

REOPENING CONDITION: Reopen only if one of the pinned source/contact contracts, coefficient-space connectedness, or compactified collision-curve analysis changes.