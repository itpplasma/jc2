# Independent Luna Max review: corrected both-polar leading-layer audit

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** Review base:
`e5355175736e2c4b1ea1d7725b718d6064a48369`.

Reviewed inputs:

```text
04-both-polar-leading-form-audit.md
  sha256 eddfe09d00c46ad40133562d8b5093153d9dddecad63954589191f72764fe7f5
check_both_polar_leading_form.py
  sha256 9a68f8f3b67d309135db7e4d9ae03424e741da7243f1968463f6b1b2ce3bf861
```

The corrected control and its scope are sound. For
`H=y^2-x^3-2*x`, `W=y*H^2` and the chart
`x=z^(-2), y=z^(-3)+z+z^6*w`, exact differentiation gives

```text
J(H,W)=-(3*x^2+2)*H^2,
J(H_top,W_top)=-3*x^2*(x^3-y^2)^2.
```

The highest-form Jacobian is not the zero polynomial, but it vanishes at the
actual residue direction `(1,1)`. The source substitutions have valuations
`v(H)=2`, `v(W)=1`, while the full Jacobian has valuation zero and constant
Laurent coefficient `-3`. The repaired checker now verifies the minimum
Laurent exponents rather than only selected coefficients, and the replay
passes.

The packet correctly records the degree-zero weighted boundary: a weighted
homogeneous Jacobian of degree zero is constant, so Euler vanishing at the
residue point implies its global vanishing. The earlier wording suggesting
that this inference required the full constant-Jacobian layer argument has
been repaired. The non-Keller control only falsifies the weaker local shortcut
from branchwise top cancellation to a full-Jacobian pole; it does not refute a
Keller-specific lower-layer argument and does not exclude a both-polar Keller
place.

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-tr-keller-20260920/check_both_polar_leading_form.py
```

Verdict: **PASS WITH SCOPE** after the stated wording repair. No TR-Keller or
JC2 conclusion follows.
