# Independent review: corrected square-resonance J2 prefix

25 September 2026. **PASS WITH SCOPE** for the corrected coefficient formula
and the explicit aligned finite prefixes only. The full same-pair array remains
unresolved.

## Freeze and verdict

Base commit: `6e35546e9a7f8ddf790db44a454f2db52398d515`.

- Corrected result SHA256: `352799ad3140c3868e95c5698e3579bdd44722070ae95365dfe19cb871eb2f6a`.
- Verifier SHA256: `67cbafa1b4aa15fe28fc496d3fc26a7091b442c6431d2bc2a93fc8824bdfbf21`.
- Scoped patch SHA256: `50b7ff5eb62b40936c47043af7295a3d3a1d9b91bca122faed00f464d297f15d`.

The hashes match the supplied freeze. I ran `python3 reproduce.py`; it reports
PASS for `e=2` and `e=3` for `R_0..R_2`, `J_0..J_2` and the top three literal
P/Q membership expressions, and confirms the old `J2` weights fail on both
samples. Its LIMIT is material: this does not check later rows, either endpoint,
or complete arrays.

## Independent J2 derivation

In the full identity

```text
A_s*(w*G-z*G_z) - (p*A-z*A_z)*G_s = h*kappa*z*B^(h-1),
```

the coefficient of `z^2` on the first product is
`sum_(i+j=2) (w-j) A_i' G_j`; on the second it is
`-sum_(i+j=2) (p-i) A_i G_j'`. Therefore the derivative weights on
`A0'G2,A1'G1,A2'G0` are `(w-2,w-1,w)`, while those on
`A0G2',A1G1',A2G0'` are `p,p-1,p-2`. The right side is
`h*kappa*[z^1]B^(h-1) = h*(h-1)*kappa*B0^(h-2)*B1`. This yields exactly
the corrected displayed `J2`.

The old parent and full-array continuation displays instead used weights
`(w,w-1,w-2)` on the three derivative terms. Those endpoint weights were
reversed. Direct extraction on the corrected samples verifies that the old
expression is nonzero, so this is a substantive coefficient defect, not a
cosmetic reindexing.

For `R2`, `D=d(h+k)-2 >= 10`, so the `z^2` coefficient of `B^h-lambda*A^k`
must vanish. The stated binomial expansion is correct. The sample assignments
use the degree-two truncations of `(1+z/s^2)^p` and `(1+z/s^2)^q`; with
`hq=kp`, these give `R_0..R_2=0`. The script checks `J_0..J_2` from the full
identity itself for both stated profiles. In the e=3 sample the printed `G2`
has no `T*s^9` term; this is the verifier's stated specialization `T=0`, not
a discrepancy. The arbitrary-`C` claim is explicit and checked symbolically.

## Erratum dependency and affected claims

The same wrong endpoint weights appear in the frozen parent result and the
full-array continuation result. They also appear in the constant-profile child
substitution and the quartic/sextic child displays, as well as their candidate
patch sources. Accordingly, both prior review reports' specific statements
that the displayed `J2` agrees with the system, and any PASS disposition that
depends on that audit, are invalidated. This includes the square-resonance
parent review (`8f3d8001a02927d5b232112c61e0ba85681d93dba9161bfd3c757e573f48853a`)
and full-array continuation review
(`8978f687c608eb2d4b36132c9785afaf3c37abc9155eda2e9b8c17ec9213a8ce`).
This review does not endorse any J2-dependent universal claim from either old
review.

The correction is localized to the `m=2` coefficient display. Retained valid
suffix: the full Jacobian identity and general `J_m` coefficient extraction;
the `m=1`/first-layer ODE and assignments; the `R2` expansion; the `p-2/q-2`
membership row formulas; and the low/high endpoint index formulas. These
retained formulas do not make the unresolved later equations automatic.

The queue/graph statements that first-layer assignments are not full arrays
and that `R2/J2`, later membership and endpoints remain to be solved are still
accurately scoped. Their old review pointers are stale for the `J2` audit.

## First remaining bridge and scope

No bad bridge remains in the corrected finite prefix. The next unresolved
bridge is extending these same arrays through the still-active common-power
rows `z^3..z^12`, all later `J_m`, every literal membership row, and the actual
low and high Jacobian endpoints. The samples are only `(d,h,k)=(3,2,3)`,
aligned `e=2,3`, marked root `s=0`, with `kappa != 0` and arbitrary `C`.
They establish neither a complete polynomial pair nor a result for arbitrary
`d>=3`. No universal J2-valid result, full-array survivor or exclusion, source
admission, W16 closure, or JC2 conclusion follows.
