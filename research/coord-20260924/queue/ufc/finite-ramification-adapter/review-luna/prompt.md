# Independent review request: finite-valued dicritical ramification adapter

Review only the exact frozen candidate named below. Do not edit `result.md`,
`candidate.patch`, or authoritative project files. Save an independent verdict
and proof audit to `review-luna/review.md`; keep it under 300 lines.

## Freeze

- Base commit: `c059980ccebd4c56385a883ba0ee5628e7b0a032`
- Candidate result SHA256: `e80158fd63a140ceaa4c0034f87e74dfa2abca8621a639579682d7d7b5e70eba`
- Candidate patch SHA256: `df74be2fa914636ea96d9cbe78f654eb95685ec996f39b512e1af2d9a0c48968`
- Result: `research/coord-20260924/queue/ufc/finite-ramification-adapter/result.md`

## Audit scopes

1. Independently reconstruct the local claim for one actual polynomial Keller
   pair on a smooth projective source model: for every finite-valued
   P-dicritical divisor D, check that each of the `d_P(D)` distinct points on
   the geometric generic fiber lies on one component and has
   `e_{i,b}-1 = ord_D(dx wedge dy)`. Check regularity, transversality,
   characteristic-zero, and the generic-versus-special-value qualifications.
2. Check that summing over every such D and substituting the reviewed RH-P
   identity yields equation (2), with every component genus and every polar
   restriction degree retained. Check the positive-gap lower-bound statement
   and do not infer a bound on an individual k_D.
3. Independently check the single rational family (3): birational inverse,
   exact full-J form identity, restrictions `(d_P,d_Q)=(1,3)` on D0, generic
   fiber component count, finite index, polar order and degree, coordinate
   pole orders, gradient-ideal order, field degree, pole count, RH-P equality,
   and noncriticality of P along E∞.
4. Confirm the stated limitation: this rational family is not a polynomial
   Keller source and does not realize G10b's separate strongly
   non-equisingular common dicritical. It only refutes an inference from the
   displayed local and RH data plus fixed restrictions, positive gap one,
   and a noncritical polar restriction. Do not transfer it to the actual
   polynomial-source class or repeat the old RH-P control.

Return PASS WITH SCOPE only if all claims and nonclaims are sound. If not,
identify the first bad bridge and preserve any valid conditional suffix.
