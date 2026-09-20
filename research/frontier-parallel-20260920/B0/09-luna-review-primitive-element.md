# B0/08 independent Luna review

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** Reviewer: Luna Max
`luna_review_coprime_power_bridge`; reviewed current `origin/main` at
`64d33aaa`.

## Accepted statement

For a polynomial Keller pair and the exact Euler potential `S`, the field
`C(P,Q,S)` is all of `C(x,y)`. If an intermediate field containing
`C(P,Q)` is stable under `x partial_x`, degree-in-`x` projectors extract the
axis coefficients of `P,Q`; the literal axis Jacobian identity gives a
division-free recovery of `x,y` after the one-variable derivative-coprime
lemma. Lüroth plus the one-pole argument proves that lemma. The target
derivations preserve `C(P,Q,S)`, and the identity relating the target Euler
field to `x partial_x` then proves the primitive-element claim. The gcd
argument `C[x,y] intersect C(P,Q)=C[P,Q]` is also valid.

All rational reconstruction denominators must remain explicit; the argument
does not assert they are units or that `S` is integral.

## First unsupported implication

```text
S in C(P,Q) (equivalently finite X-orbit / target membership)
```

The primitive-element theorem is a genuine field adapter, but it permits
`[C(x,y):C(P,Q)]>1` and therefore does not close B0 or JC2.
