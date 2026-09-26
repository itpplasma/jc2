# Moving endpoints: exact first jet and unresolved order-six ideal

26 September 2026. **Precise block with a fixed-fiber endpoint reduction.**
For the dispatched collision control, the two first-order moving-endpoint
equations can be solved exactly for every choice of the ten coefficients
`lambda_0,...,lambda_9` in the fixed line-pair family. The all-lower-jet
order-six compatibility ideal was not classified before the bounded attempt
was stopped. No full-array or source-wide conclusion follows.

## Endpoint calculation

For

```text
p=t^4+t^3-t+31/64,
q=t^6+(3/2)t^5+(3/8)t^4-(25/16)t^3+t/16,
```
the first-jet solutions of `r*q' - p'*v = 1` have the form
`r=r0+lambda*p'`, `v=v0+lambda*q'`, with `r0,v0` as in the existing
`verify_repair.py` control and `deg(lambda)<=9`. Write
`lambda=sum_(i=0)^9 lambda_i*t^i`. Moving the collision points as
`t1=1+tau1*s+O(s^2)`, `t2=-1+tau2*s+O(s^2)`, the two differentiated
equal-value equations give

```text
E1 = 2*(10564*l0 + 5282*l1 + 10564*l2 + 5282*l3
        + 10564*l4 + 5282*l5 + 10564*l6 + 5282*l7
        + 10564*l8 + 5282*l9 + 7923*tau1 + 2641*tau2 - 6852) = 0,
E2 = 316920*l0 + 121486*l1 + 316920*l2 + 121486*l3
     + 316920*l4 + 121486*l5 + 316920*l6 + 121486*l7
     + 316920*l8 + 121486*l9 + 219203*tau1 + 97717*tau2 - 199644 = 0.
```

The velocity coefficient determinant is
`det((p'(1),q'(1)),(p'(-1),q'(-1)))=-7`. Hence this fixed line pair has
a unique endpoint velocity for every `lambda`; the `D=0` first-velocity
stratum is empty here. At `lambda=0`, `tau1=13470/18487` and
`tau2=7554/18487`. This is only the first-order endpoint system for the
fixed line pair. It does not settle higher collision-scheme rows or other
endpoint fibers.

## Remaining ideal

The next required calculation is the joint lower-row solution ideal and the
order-six left-kernel compatibility ideal, including moving-endpoint
equations on both nonsingular and determinant-zero strata for general allowed
lower jets. The bounded attempt here retained the twelve lower coefficients
`v5..v7,b5..b7,h5..h7,f5..f7` only in the fixed-`lambda=0` family; it did
not finish an ideal basis, emptiness certificate, or all-parameter rank
classification. The existing sampled augmented ranks `(27,28)` remain samples.
The higher moving-endpoint equations and complete-source degree bounds also
remain unproved. The precise falsifier for a future closure claim is a
source-admissible lower-jet solution in the residual compatibility locus,
or failure to prove source-derived degree bounds covering all admitted arrays.

## Provenance

The endpoint equations are transcribed and checked by
`endpoint.py`, derived from the dispatched collision result and fixed
`verify_repair.py` pair. The lower-ideal attempt was bounded and stopped before
a certificate was produced. This artifact records that precise block; it does
not modify the older `lower-ideal-endpoints-20260926/result.md`. The assigned
worktree base is `ed9230009c89fd517192009ba057ac9b87f4ecdd`.
