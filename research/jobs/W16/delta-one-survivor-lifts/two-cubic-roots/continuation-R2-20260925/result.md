# Two cubic roots: the second power row also passes

25 September 2026. Scoped coefficient narrowing only. The frozen first-row
witness is reproduced by the parent packet's exact verifier; its hash-bound
source result and verifier were left unchanged. For that same concrete profile
`d=4,h=2,k=5,a=2,b=5`, the next zero-support power row `R_2` has an explicit
polynomial solution. Thus the first correction plus `R_2` do not exclude this
same leading profile. No claim is made about `J_2`, the next membership row, any
later row, or a full array.

Write `R=(s-2)^3(s-5)^3`, `Q_A=floor(R^4/s^2)`, and use the frozen
normalization `A_0=R^4`, `B_0=R^10`, `A_1=8Q_A`, `B_1=20R^6Q_A`.
Set

```text
A_2=0,                 B_2=120 R^2 Q_A^2.
```

Since `D=26`, the coefficient of `z^2` on the right of
`B^2-A^5=z^26G` is zero. Its left side is exactly

```text
2 B_0 B_2 + B_1^2 - 5 A_0^4 A_2 - 10 A_0^3 A_1^2
= 240 R^12 Q_A^2 + 400 R^12 Q_A^2 - 640 R^12 Q_A^2
= 0.
```
So `R_2` holds identically as a polynomial identity in the marked coordinate
`s`, and `B_2` is polynomial. The calculation retains `a,b` and the marked
coordinate `s=0`; it is not a root translation. It does not use the zero-J
control.

**First remaining gap:** the coupled `J_2` equation uses `A_2,G_2` and the
already-fixed `A_1,G_1`; the same coefficients must also satisfy the
`j=p-2,q-2` literal membership rows. No compatibility or obstruction for
that coupled layer is established. All later power/Jacobian rows, bottom
membership rows, and endpoint equations remain open.

## Provenance

Base commit: `4be11e71dc62b745ac4cbd9ecc73cadc80a9d408`. Parent first-row result
SHA-256: `a16f942efbb3c418d0c7b99a70a4578ce8acc2c4220297b269d9ef881b62766a`.
Parent verifier SHA-256: `1e91c780dedc6c21a8f342a7a4a086521c7b30fc9766c246634d86a3e1db0365`.
The R2 identity above was checked both from the displayed coefficient formula
and by direct exact coefficient extraction in the truncated `B^2-A^5` at the
frozen sample; this is an arithmetic check, not an independent proof review.
