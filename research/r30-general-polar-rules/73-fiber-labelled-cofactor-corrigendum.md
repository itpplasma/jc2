# R30 fiber-labelled cofactor corrigendum — note 44

19 September 2026. **AUTHOR-PROOF / OPEN.** This is a scoped source audit for
the displayed two-double-root chart in note 44. It does not alter the reviewed
branchwise valuation lemma or promote the fiber/delta programme.

## Exact discrepancy

Note 44 prints the final quadratic cofactor as

```text
q_print(u) = u^2 - S*(u-a) + Pi.
```

The native chart used by its matrix, checker, and review is instead

```text
q_corr(u) = (u-a)^2 - S*(u-a) + Pi.
```

Writing `R=1-S+Pi`, the corrected cofactor has

```text
q_corr(a)=Pi,             q_corr(a+1)=R,
```

whereas the printed cofactor has

```text
q_print(a)=a^2+Pi,        q_print(a+1)=a^2+2*a+R.
```

Thus the two expressions agree only on the translated slice `a=0`; for the
position-honest chart they are different polynomials. The discrepancy is a
real source-spelling error, not a harmless renaming of `u`.

## Corrected downstream scope

The exact native replay
`check_q3_two-two-one-one_g5_interpolation.py` constructs

```text
A0=(u-a)^2*(u-a-1)^2*q_corr(u),
B0=b*(u-a)*(u-a-1),
```

and verifies the matrix in note 44 with determinant
`b*(1-S)/(2*Pi*R)`. The matrix therefore remains a valid checkpoint for the
corrected source, on its stated divisor; it is not a replay of `q_print` at
nonzero `a`. The corrected chart still requires the separate factors
`b*Pi*R*(S^2-4*Pi)*(S-1)` and the residual nonzero condition. No division by
`a` or `a+1` is introduced.

This corrigendum leaves the branchwise valuation identity and the reviewed
generic native-Hermite calculation usable after replacing `q_print` by
`q_corr`. It does not close the rank-drop slice `S=1`, the remaining contact
system, the source-to-chart bridge, or unrestricted JC2. A fresh independent
review is required before changing note 44's promoted evidence or consuming
the corrected chart as a new load-bearing theorem.
