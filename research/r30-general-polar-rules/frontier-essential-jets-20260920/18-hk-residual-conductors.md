# Exact residual conductors in the six-generator HK presentation

**Status: EXACT-COMPUTATION-SCOPED; independent Luna review required.**

The six-generator presentation has two residual curves after the HK boundary
is separated. The `K=0` curve is

```text
C_C = C[H,W]/(W^2-H*(1+H^2)^2),
```

and its normalization is `C[z]` with
`H=z^2`, `W=z*(1+z^4)`. Put `d=1+H^2`. Every polynomial in `C[z]` has a
unique form `a(H)+z*b(H)`, while the displayed subring is exactly

```text
C[H] + z*d*C[H].
```

Therefore `q=a+z*b` belongs to `C_C` iff `d` divides `b`. If
`q*C[z]` is contained in `C_C`, applying this to `q` and `z*q` forces both
`d|b` and `d|a`. Conversely every multiple of `d` has the form
`d*a(H)+W*b(H)` and multiplies `C[z]` into `C_C`. Hence the conductor in
the normalization is exactly `d*C[z]`, and its contraction to `C_C` is

```text
cond(C_C,C[z]) = (1+H^2, W).
```

The other residual curve is

```text
C_H = C[L,U]/(U^2-L^3-2L),  with H=V=W=0 and K=-1.
```

Its two partial derivatives have no common zero on the curve, so `C_H` is
smooth and has no conductor defect. It is disjoint from `E` because `K=-1`
there, whereas `E` has `K=0`. The `K=0` curve meets `E` only at
`H=K=V=W=L=U=0`.

This identifies the residual conductor support exactly, but it does not
construct the global `C[V]` coefficient adapter or prove boundary constancy
for a Keller pair. In particular, the residual conductor is supported at
`H^2+1=0`, not at the HK collision point `V=W=0`.

Replay:

```text
python3 research/r30-general-polar-rules/frontier-essential-jets-20260920/check_hk_residual_conductors.py
```
