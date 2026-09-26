# Order-six compatibility over the bounded lower-jet family

**Disposition: scoped narrowing; the all-parameter fiber and full collision array remain unresolved.** For the fixed line pair and the verifier's twelve-parameter, degree-bounded lower-jet ansatz, the *coefficient matrix* of the order-six repair system is independent of those twelve parameters. Its exact rank is 27. The augmented rank is parameter-dependent; it is 28 at the zero point and at the tested coordinate and mixed points. These data do not classify the locus where the repair equations become consistent.

## What the rank system says

Keep the exact `p,q,c,I`, endpoints at `t=±1` on `s=0`, and `kappa=1` from the capsule result. In `verify_repair.py`, the order-six unknowns are the 12 coefficients of `G` and 18 coefficients of `H`. The 36 rows consist of the next Jacobian row and the forbidden power coefficients `t^9..t^23`.

For fixed `p,q`, the coefficients of `G,H` in these equations arise only from the linear terms in the Jacobian row and in `2qH-3p^2G`. Thus the 36-by-30 coefficient matrix is fixed as the twelve earlier free coefficients vary. Its rank is 27 (also verified at the zero parameter point). Equivalently, consistency requires the right-hand side to annihilate the nine-dimensional left kernel of this matrix. This gives at most nine scalar compatibility conditions on the lower-jet parameters; their common zero locus has not been computed. Rank 27 alone does not rule out a repair on that locus.

The existing exact samples give augmented rank 28 at the zero point, at each of the twelve coordinate unit points, and at one mixed point. A local rerun of `verify_lower_jet_variants.py` reproduced these first fourteen cases before I stopped its final expansion; it does not add an exhaustive result. The baseline `verify_repair.py` completed successfully with exact rational arithmetic. No claim here rests on an incomplete sample run.

## Residual parameter locus and endpoint gap

The parameter locus that still needs classification is the subset of the verifier's bounded twelve-dimensional affine family on which (i) all sequential lower Jacobian and forbidden-power rows hold and (ii) the order-six right-hand side satisfies the nine left-kernel compatibility equations. Even deciding whether this subset is empty is open here. The script chooses particular solutions at successive orders with three free coefficients each; it is not a proof that every source-admissible lower jet lies in these degree bounds.

Moreover, the verifier imposes the endpoint collision only at `s=0`. For a full collision array, endpoint parameters must be allowed to move with `s`. Their first derivatives satisfy the two equal-value equations recorded in `collision-scheme-motion/result.md`; solving them by division is valid only on its `D!=0` stratum. The `D=0` ramified or singular stratum must retain the undivided collision equations. Neither stratum has been coupled here to all power, Jacobian, and literal-membership rows.

The next decisive step is to compute the lower-row solution ideal and the order-six left-kernel compatibility ideal together, then add the moving-endpoint equations on both `D!=0` and `D=0`. A nonempty order-six fiber would still require all later rows and polynomial termination; emptiness in this bounded ansatz would still require source-derived degree bounds before it could exclude the actual resonant branch. No complete array or uniform obstruction follows from this narrowing.

## Verification

`python research/jobs/W16_REFILL/resonant-line-thickenings/collision-full-support-control/verify_repair.py` passes under the local Python 3.14 / SymPy 1.14 environment. The baseline exact ranks are `(27,28)`. The finite lower-jet probe was stopped during its final symbolic expansion after outputting the first fourteen rank checks; it is not treated as complete evidence in this result.
