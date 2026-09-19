# Independent review of the SC-3 target-tube period certificate

19 September 2026. Luna Max reviewed the tube-period checkpoint at base
`e3177b15`.

## Verdict

**PASS WITH SCOPE.** The checker returned
`PASS_EXACT_TUBE_PERIOD_CERTIFICATE`, and no repair is required.

| input | SHA-256 |
| --- | --- |
| `10-sc3-target-tube-period.md` | `1566283a0d7c30413c8d22a5c5480712dd5860975f284bc85434b1da1978e75e` |
| `check_sc3_target_tube_period.py` | `430b0d58d1d277a737ad25d8991d2f96381b008bc53290d4071e3954ceae0114` |
| `sc3-target-tube-period.json` | `4c9eb713cd4e2c47dd17e935dce670b8c9704e8a5d9f8fb92f800897df6626ce` |

## Independent checks

The reviewer independently checked that \(E\) is squarefree, its roots are
uncancelled poles, and the pulled-back gradients are nonzero near every
puncture. In particular,
\(\gcd(E,2t^3-6t^2+6t-5)=1\), so the \(\Delta_V\)-residue chart is valid on
sufficiently small end loops.

The normalization inverse is locally valid because

\[
2U(3U-L)=\frac{6t^2(t-1)^2}{E(t)^2}\ne0
\]

near every root of \(E\). Thus a suitably small parameter circle embeds in the
smooth affine divisor. The local identity
\(\omega=\rho\wedge d\Delta/\Delta\) gives the tube period, up to orientation,
as

\[
(2\pi i)^2\left(-\frac{9\alpha^{i-1}}{E'(\alpha)}\right),
\]

which is nonzero for every root \(\alpha\) and \(i=1,2,3\). Analytic/algebraic
de Rham nonvanishing is therefore valid at the displayed target-complement
instance scope.

## First remaining implication

The result supplies no source-fiber chart over \(4U+2V-1=0\), no
source-labelled cycle transfer, no source-uniform trace-survival theorem, and
no unrestricted JC2 conclusion.
