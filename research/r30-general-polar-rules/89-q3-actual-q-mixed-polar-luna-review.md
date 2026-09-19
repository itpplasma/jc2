# Luna Max review — q=3 actual-Q mixed-polar obstruction

19 September 2026. **PASS WITH SCOPE.** This is an independent audit of
`86-q3-actual-q-mixed-polar-obstruction.md` and the checker that is now
present at `check_q3_actual_q_mixed_polar.py`. It does not edit `PLAN.md`,
`docs/proof-graph.yaml`, or any authoritative status.

## Frozen packet

The reviewed main is

```text
4f6770b4f605224bf9ef6facf8b37e2a12c52e30
```

The exact uncommitted review inputs are

```text
861fcdf3a5709b9c85989ce50c2505a93d4cff087264c284c2f1a45d07b92730  86-q3-actual-q-mixed-polar-obstruction.md
48d7ee58a10088499b0fcdb705e7a418eeb7ca56b7a6db580868d760df2ecfd8  check_q3_actual_q_mixed_polar.py
```

The checker was not missing in the frozen worktree; its presence and exact
path were checked before replay.

## Replay

```text
python3 research/r30-general-polar-rules/check_q3_actual_q_mixed_polar.py
PASS: exact finite-algebra mixed-polar obstruction and sparse opposite control
  Res_X(F,G) = 8*sigma**27*(27*sigma**9 - 32)
  m=1 forced equation = 72*kappa*sigma**4
  m=2 h2 = 3*q_2_3_0*sigma**7 + 3*q_2_3_1*sigma**6 + 3*q_2_3_2*sigma**5 + 3*q_2_3_3*sigma**4 + 3*q_2_3_4*sigma**3 + 3*q_2_3_5*sigma**2 + 3*q_2_3_6*sigma
  Res_u(H,B) = -64*sigma**15*(128*sigma**9 - 729)
  primary/opposite/affine orders = 27 45 9
```

I also independently substituted a degree-10 sparse `P` and a declared
degree-5 test `Q` into the chart definitions. The exact symbolic check gives

```text
F*G_Q - G*F_Q = sigma**(10+5-2)*J(P,Q)
F = sigma**9*P_x,  G = sigma**9*P_y
```

after the chart substitution. This confirms the sign and exponent in the
mixed-polar identity rather than relying only on the supplied checker.

## Primary finite-algebra audit

For

```text
P=x^4*y^6-2*x^2*y^5+y^4+x,
Phi=X^4-2*X^2*sigma^3+sigma^6+X*sigma^9,
F=4*X^3-4*X*sigma^3+sigma^9,
G=6*X^4-10*X^2*sigma^3+4*sigma^6,
```

the leading coefficient of `F` is the unit `4`. Thus the quotient by the
monic normalization `F/4` is finite free of rank three over
`Q[[sigma]]`; there is no hidden primary degree drop. The replay verifies the
displayed inverse of `G`,

```text
G^(-1) = -24/(sigma^6*Delta) + 64*X/(sigma^12*Delta)
          + 72*X^2/(sigma^9*Delta),
Delta=27*sigma^9-32,
```

modulo `F`, and verifies
`Res_X(F,G)=8*sigma^27*Delta` and
`det(m_G)=sigma^27*Delta/32` in the monic quotient. Since `Delta` is a
unit at `sigma=0`, the inverse is legitimate over the fraction-field finite
algebra used in the note.

For a declared native rectangle degree `d_0=5m`, direct differentiation of
the homogenized `Q` gives

```text
F*G_Q-G*F_Q = kappa*sigma^(5m+8)
```

when `J(P,Q)=kappa`. Reduction modulo `F` therefore gives
`G*[F_Q]=-kappa*sigma^(5m+8)`. Taking the `X^2` coordinate after the exact
inverse yields precisely

```text
Delta*h_2 + 72*kappa*sigma^(5m-1) = 0.
```

No coefficient of `Q` is divided out in this step.

## Native-image obstruction

At `m=1`, the native rectangle has `i<=2`, so `F_Q` has `X`-degree at
most one and `h_2=0`. The forced equation is then
`72*kappa*sigma^4=0`, excluding every `kappa != 0` specialization,
including zero leading corners and degree drops.

At `m=2`, only the `x^3*y^j` terms of `Q` contribute to the `X^2` row:

```text
h_2 = 3*sum_(j=0)^6 q_(3,j)*sigma^(7-j).
```

The `x^4` derivative terms reduce through
`X^3=X*sigma^3-sigma^9/4` and contribute no `X^2` term. Hence `h_2` has
only sigma exponents `1,...,7`; multiplying by `Delta` contributes exponents
`1,...,7` and `10,...,16`, never `9`. The second term in the forced equation
has coefficient `72*kappa` at sigma exponent `9`, so the equation is
impossible for every native `m=2` coefficient specialization. This is a
coefficient-linear support statement, not a generic-rank argument.

The checker’s formal-symbol support assertion is therefore enough for the
specialized conclusion: setting any of the displayed `q_(3,j)` to zero can
only remove terms and cannot create the missing sigma-9 term.

## Opposite-face and scope audit

The exact opposite chart gives

```text
Res_u(H,B)=-64*sigma^15*(128*sigma^9-729),
```

so the stated extra order `15`, opposite polar order `45`, primary order
`27`, and residual P-only capacity `81-27-45=9` are arithmetically correct.
The leading coupling row also vanishes identically for
`A_0=u^6`, `H_0=u^(3m)` for every `m`; the supplied control does not silently
exclude the m=1 or m=2 strata. This is only a sparse P-only capacity control:
the note correctly does not turn it into a universal opposite-face bound or
apply a Keller identity to the non-Keller sparse control.

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: primary chart and finite-freeness; mixed-polar homogenization;
  exact inverse/resultant; actual native-Q image at m=1,2; and the stated
  sparse opposite-face capacity calculation.
FIRST BAD BRIDGE: none inside the fixed sparse P and literal native-Q
  rectangle calculation. The next unsupported implication is from this
  finite restricted-image obstruction to arbitrary retained-prefix P's,
  arbitrary native Q scales m>=3, or arbitrary RNS/source Keller data.
CONDITIONAL SUFFIX: the m=1,2 exclusion is a valid necessary-condition
  obstruction for the displayed fixed P and declared rectangles only.
NON-CLAIMS: no all-m obstruction, no source-to-chart or source-to-sparse-P
  implication, no retained-prefix theorem, no universal B_extra bound, and
  no JC2 conclusion.
```

No mathematical repair was required. The missing-checker concern is resolved
for this frozen packet, but the finite checker remains evidence for the stated
restricted calculation only.
