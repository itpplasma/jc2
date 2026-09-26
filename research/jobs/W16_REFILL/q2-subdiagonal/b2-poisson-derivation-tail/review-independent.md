# Independent review: B2 Poisson derivation tail

**Disposition: PASS WITH SCOPE.** Reviewed independently at base commit
`7c1b7343e39c3637c1c32b4f28975fa543085701`. The packet is a correct
conditional reformulation and exact control calculation. It does not produce
a finite-support obstruction for the requested profiles; its mixed-weight
recurrence is equivalent to the full bracket-one equation in graded form.

## Provenance and verification

- `freeze.json` records the stated base commit. The result, verifier, candidate
  patch, and all 14 declared input artifacts match their listed SHA-256 hashes.
- Ran `python3 research/jobs/W16_REFILL/q2-subdiagonal/b2-poisson-derivation-tail/verify_controls.py`
  from the repository root (completed in under one second): PASS. All eight
  tested B2 monomial brackets agree with direct source differentiation. Both
  (d=6,R=3) and (d=9,R=6) controls reproduce (U,V,Z), the stated degree,
  the constant and (Y^2) Jacobian coefficients, and the exact Jacobian
  identity.
- The working tree had unrelated pre-existing modifications and untracked
  files. This review adds only this file within the packet; no shared state or
  queue/graph/plan files were edited.

## Independent derivation checks

Under (x=Y, v=1-XY^2, w=X^2Y^2-X), direct source differentiation gives
\(\{x,v\}=x^2,\{x,w\}=2v-1,\{v,w\}=2xw\), and the relation
\(x^2w=v(v-1)\). Applying the Leibniz rule to these brackets gives the three
displayed generator formulas for (D_F=\{F,-\}\). The component formula for
\(\{x^aw^cf(v),x^Aw^Cg(v)\}\) has the correct signs and exponents; its
second term must indeed be omitted when (aC-cA=0), before negative powers
are interpreted.

The grading has \(\mathrm{wt}(x,v,w)=(-1,0,2)\), with the relation
homogeneous and the bracket of degree \(-1\). The listed (M_n\) therefore
gives one free \(\mathbb C[v]\)-generator in every weight. For a source
monomial, (X= -w/v\) and (v-1=-XY^2\) give the stated weight-to-component
map. The bracket component at weight (r) is consequently precisely the sum
over (n+m=r+1), with the constant target in weight zero. Fixed source
degree bounds the available weights on both sides, so each such system is
finite; that finiteness is a restatement of the original finite polynomial
bracket equation, not an obstruction.

For the subdiagonal calculation, substituting (U=A/a_0,V=B/b_0) into
the first two Jacobian rows yields
\(dZ'+(\rho'/\rho)Z=0\) for (Z=kU-hV\). When (R>0), a nonzero polynomial
solution would have a root/pole-order contradiction (equivalently,
\((\rho Z^d)'=0\) up to the nonzero constant factor, so a polynomial
\(\rho Z^d\) is constant; positive degree of \(\rho\) forces (Z=0\)).
When (R=0), the equation reduces to (Z'=0), leaving an arbitrary
constant. The packet explicitly retains this exception.

## Scope and limitation

No algebraic gap was found in the stated conditional derivations. The controls
are exact same-ring examples showing that selected rows and nonzero
subdiagonal data do not force the full Jacobian equation; the perturbed
examples fail at (Y^2), as stated. They are not bracket-one pairs.
Crucially, the component convolution imposes exactly \(\{P,Q\}=\kappa\)
and supplies no new implication beyond that equation. The packet's conclusion
is therefore appropriately limited: grading and endpoint commutation alone
do not establish the desired finite-support obstruction, and the coupled
interior system remains unresolved. Chart admission, unrestricted W16, and
JC2 conclusions are outside the evidence.
