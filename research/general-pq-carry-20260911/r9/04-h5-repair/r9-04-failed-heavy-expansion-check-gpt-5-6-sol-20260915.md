# R9-04 failed checker attempt: full high-degree SymPy expansion

Status: computational attempt FAILED by the worker time cap; no mathematical claim is inferred.

After registering predictions, I attempted an independent original-plane replay by literally expanding the selected `ell3` row basis

`u^q (u-1)^(v+r)`

for several A/B sample pairs and several row indices, then expanding the corresponding polar and finite polynomials with SymPy. The selected rows have large exponents (`v+r` already tens to hundreds), and the first call exceeded the 60-second worker cap during symbolic expansion.

No assertion completed, no output is retained as evidence, and no prediction was marked passed or failed.

This is a performance failure, not a falsifier of the row dictionary.

## Pivot

PIVOT TO AN EQUIVALENT CHECKER. Reconstruct the same original-plane map coefficientwise using exact binomial coefficients:

`u^q (u-1)^(v+r)=sum_k (-1)^(v+r-k) binom(v+r,k) u^(q+k)`.

Then compare coefficient dictionaries directly, without asking SymPy to expand the high-degree target. This preserves the original-monomial provenance while keeping each finite check well below the cap. The low-degree source/resonance algebra (`d_j=1,3,4`) can still be checked symbolically.

The mathematical route remains FOLLOW THROUGH: the failed operation supplied no counterexample and changed no proof hypothesis.
