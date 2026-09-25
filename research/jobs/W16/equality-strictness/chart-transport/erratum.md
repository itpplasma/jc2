# Erratum: W16 chart-transport chain rule

The first authored `result.md` revision had SHA-256
`db534d543742ac10fcdf346e52ea203a0bd26268f244d8081e74a125d71296d7`.
Its conversion from the chart derivative to the `z` derivative used
`dz/dc` instead of its reciprocal. The correct chain rule is

```text
z_c=-u^3*z^2,        A_z=A_c/z_c=-u^(-3)*z^(-2)*A_c.
```
Consequently the corrected transition is

```text
Omega=-u^(-3)*t^(2-p-q)*H=-u^(-3)*t^(1-N)*H,
Xi=-u^(-3)*t^(-epsilon)*H=-u^(-3-2*epsilon)*v^(-epsilon)*H.
```
The corrected affine divisor coefficient at `u=0` is `-(3+2*epsilon)`;
the generic `u=0` pole order is
`max(0,3+2*epsilon-ord_u(H))`. The `v=0` coefficient, `c=infinity`
order, chart Jacobian, and content mapping statements are unchanged.
The corrected result hash and patch hash are recorded in `freeze.json`, which
also records the superseded result hash above. This is a correction to the
coordinate transport only; the scoped nonclaims in `result.md` remain.

For provenance, the superseded displayed step was

```text
Omega (incorrect) = -u^3*z^2*(k*A_c*B-h*A*B_c)
Xi (incorrect) = -u^3*t^(-epsilon)*H.
```
That step applied the derivative of `z` as though it converted `A_c` to
`A_z`. The corrected result retains the earlier setup and the valid
normalization cancellation `k*A_c*B-h*A*B_c=t^(-(p+q))*H`; only this
chain-rule conversion and the resulting `u=0` valuation are replaced.
