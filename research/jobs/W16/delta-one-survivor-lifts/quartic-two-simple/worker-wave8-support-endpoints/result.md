# Corrected epsilon layer: support/endpoints boundary

26 September 2026. **Precise block; no full-array verdict.** This checks what
the retained `d=4,h=2,k=5,a=0,epsilon=1` prefix calculation does and does not
establish after correcting `R2`. The source pair and marked coordinate remain
unchanged.

For `F=x^2-1`, `A0=x^16 F^4`, `B0=x^40 F^10`,
`H=8/x^2+1/(x^4 F)`, and `A2=28 A0/x^4+C2`, the exact `R2` row gives

```text
B2=190 B0/x^4+(5/2)(B0/A0)C2,
```

with `deg C2<=18` sufficient for the two next literal endpoint rows
`H^P_6,H^Q_18` in this sample. The prior exact rank result is for `J2` and
`H^W_12` with 19 coefficients of `C2` and 39 coefficients of a free `G2`:
rank 38, consistent, nullity 20. It does not include the power-support row.

In the finite arrays `A(z)=sum_(i=0)^8 A_i z^i` and
`B(z)=sum_(j=0)^20 B_j z^j`, that missing row is exactly

```text
G2 = sum_(i=8)^20 B_i B_(28-i)
     - sum_(i1+...+i5=28, 0<=ir<=8) A_i1 A_i2 A_i3 A_i4 A_i5.
```

Thus `B20` couples to `B8`, and `A8` occurs in the second convolution; these
are actual finite-array endpoint coefficients, not free replacements for a
polynomial `G2`. The previous rank calculation leaves every `A3..A8` and
`B3..B20` outside its unknown vector, so its 20-dimensional family cannot be
read as a compatible lift. The same-array test must substitute this support
coefficient into `J2`, impose both literal membership rows and their bounds,
and retain the actual `A8,B20` entries.

No solution or contradiction for that coupled system was obtained in this
worker pass. In particular, the erroneous epsilon-free `B2` choice and the
retired `R21-R27` argument provide no exclusion. This leaves the corrected
sample open and makes no source-admission, integrality, or W16 claim.
