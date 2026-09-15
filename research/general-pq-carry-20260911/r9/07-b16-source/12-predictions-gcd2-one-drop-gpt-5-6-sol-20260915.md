# R9-07 predictions before the one-active-drop gcd-two high-reconstruction probe

Status: PREDICTIONS ONLY. The computation described here has not yet been run in this checkpoint.

Consider the surviving gcd-two boundary family

    d=2n+1>=5,
    q=y^d+u*y^(d-2)+m,
    u!=0, m!=0.                                            (1)

The exact descending high reconstruction is the registered scalar recursion of `r3-resj-uniform-gpt-6-astra-pro-A-20260914.md`, Theorem 2. The bounded probe will set `u=1` only after using weighted homogeneity; this loses no nonzero one-drop orbit because `u` is the only even-drop coordinate.

## Predictions made before computation

1. The reconstructed source jets have the monomial forms

       b = B_d(theta) * m * u^n,
       eta=[y^2]A = C_d(theta) * u^(2n),                   (2)

   for each leading branch `theta^2=d/3`. This is forced by weights/parity and should be reproduced exactly by the recursion.

2. `B_d(theta)` and `C_d(theta)` are nonzero on both legal leading branches for every sampled odd `d>=5`; otherwise that sample lies outside the actual-source open and is not a source counterexample.

3. The actual-source equation `eta=-3b` fixes

       m/u^n = -C_d/(3B_d).                               (3)

4. After substituting (3), every remaining residual row becomes a scalar times the unique monomial of its weight in `u`. I predict the top residual `S_(2d)` is already nonzero at both roots for the sampled odd degrees `d=5,7,9,11`.

5. If prediction 4 succeeds, normalize the scalar by the known nonzero pivots and factor it in the quadratic root field. The hoped-for output is a low-degree rational expression in `theta` whose numerator has a sign-independent/nonvanishing proof for `|theta|>1`. A complicated degree-dependent sequence will be treated only as data, not as a uniform theorem.

6. If `S_(2d)` vanishes in any legal sample after (3), that is a FALSIFIER of the proposed one-row route, not of B16. The next residual row will be inspected only after checkpointing the failure.

## Computation contract

- exact polynomial recursion from the original corrected square;
- no Groebner basis, resultant campaign, or numerical root inference;
- odd `d` samples only and both exact leading roots;
- hard stop well below 60 seconds;
- finite samples are identity discovery only.

## PERSISTENCE DECISION

FOLLOW THROUGH. Next executable step: run this bounded one-mode recursion, checkpoint the exact formulas/data and every prediction failure before attempting an all-degree derivation.
