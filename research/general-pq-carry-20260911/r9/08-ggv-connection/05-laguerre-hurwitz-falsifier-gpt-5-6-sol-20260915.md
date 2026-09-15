# R9-08 falsifier: coefficient positivity does not give Hurwitz stability

Status: FINITE FALSIFICATION of Prediction L1 only. This is not a proof about the all-k coprimality target.

Under the negative real embedding `theta=-sqrt(k-1/3)` in the v=0 next-band Laguerre system, both

`A=L_s^(theta-s-1)`, `B=L_s^(theta-s)`, `s=2k-2`,

have strictly positive coefficients, as proved in the preceding prediction checkpoint.

A direct high-precision root falsification gives the maximal real part among the roots of B:

- k=2: about -1.291;
- k=3: about -0.878;
- k=4: about -0.036;
- k=5: about +1.016.

Thus B is already not Hurwitz stable at k=5. The analogous A roots cross later but likewise do not support a uniform left-half-plane theorem.

The check is used only to refute the proposed analytic route. No numerical root output is used to prove emptiness, coprimality, or a degree-independent statement.

## Consequence

Positive coefficients under the negative embedding still exclude positive REAL roots, but arbitrary complex delta remains possible. Therefore coefficient positivity alone cannot close `C0(delta)=O0(delta)=0`.

## Persistence decision

**PIVOT TO THE RECURRENCE/RESULTANT FALLBACK.** Next executable step: exploit the special parameter relation

`B=L_s^(theta-s)`, `A=L_s^(theta-s-1)`,

so `s+parameter` is the fixed scalar theta (respectively theta-1), and compute exact Euclidean remainders of the compatibility pair modulo the Laguerre recurrence for symbolic k/theta. The target is a uniform Bezout/nonzero-norm identity, not further root plotting.
