# Location-repair confirmation

**PASS WITH SCOPE; the prior mathematical audit still applies.**

The revised package is pinned to base `c059980ccebd4c56385a883ba0ee5628e7b0a032`. Its result, patch, and freeze hashes match the requested values: `e80158fd…70eba`, `df74be2f…48968`, and `e82d0ebb…ef39a`. The patch reconstructs the result byte for byte, and the candidate's frozen dependencies match at the pinned base.

For `D0`, with `x=s^-1+s^k t` and `y=s`, multiply the projective coordinates `[x:y:1]` by `s` to obtain `[1+s^(k+1)t:s^2:s]`. For finite generic `t`, this tends to `[1:0:0]` as `s→0`. The revised location statement is correct.

The repair replaces the former ambiguous location sentence with this projective center computation. The local adapter, RH-P identity, rational control calculations, hypotheses, and actual-source limitations are unchanged. Thus the original PASS WITH SCOPE audit remains applicable. The boundary valuation is over the projective point at the corner of the projective closures; it is not the generic point of the affine line `y=0`.

The original [audit](/home/ert/proj/jc2/research/coord-20260924/queue/ufc/finite-ramification-adapter/review-luna-max/review.md) and its freeze were preserved. This confirmation's input hashes are in [location-repair-freeze.json](/home/ert/proj/jc2/research/coord-20260924/queue/ufc/finite-ramification-adapter/review-luna-max/location-repair-freeze.json). No graph or PLAN edits were made.
