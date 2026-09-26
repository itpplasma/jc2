# Independent Luna review: mixed determinant calibration

**Verdict: PASS WITH SCOPE.** Frozen base: `8c391c12f9221bfdaf265e1c7f85dc0159f0a2a4`. Result SHA-256: `ec7d6b7cd0007f961931ea35a07363a0e9994d500a933d740cbe0f35e1f53add`. Oracle SHA-256: `543f03dcceec490facf513174f0e814e21834b509662d29f034542a1cf8d5152`.

For `P=x`, `Q=y+x^n`, direct differentiation gives `J=1`. The same graph equations give mixed determinant `1`, equal to the exact-J expression. The pullback is a monic quadratic in `y` with discriminant `4x(x+1)^2`, nonsquare at `x=0`; Gauss's lemma proves irreducibility, so the full cofactor is `1`. The degree-19 sparse oracle passed, including both chain-rule gradient rows. The formula persists for the displayed arbitrary-degree family.

No invalid bridge was found within this control. It closes only the direct mixed-determinant mechanism; it does not establish m=9 chart admission, the required joint obstruction, or global route closure.
