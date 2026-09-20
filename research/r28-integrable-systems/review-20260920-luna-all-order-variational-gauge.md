# Independent Luna Max review — all-order native variational gauge

## Verdict

`PASS WITH SCOPE`.

Frozen against `main@b0301d29548f79a67b6bd175eba2e915967dd3b4`.

Inputs:

- `01-all-order-variational-gauge.md` (`sha256=ba12bf0da3e9dc7f275ff0091bc27d13995d4eed4cf7907b4e9665869fb3fb28`)
- `check_all_order_variations.py` (`sha256=cc91a9b204c4c7f74fbcdef924d3264a8e6fcf8d18fb23ae0c466786f7d372f1`)

Replay:

```text
status: PASS
assertions: 492
jet dimensions: 2, 5, 9 for N=1,2,3
Jacobian determinants: 1, 1, 2 across the three maps
```

The commuting polynomial lifts satisfy `D_i(F_j)=delta_ij`. The translated
target differences are horizontal, and their degree-graded coefficient matrix
has diagonal blocks `Sym^j(dF)`. For a two-by-two matrix,
`det Sym^j(M)=det(M)^(j(j+1)/2)`, so the order-`N` gauge determinant is
`kappa^binom(N+2,3)`, a unit in `C[x,y]`. The replay checks the dimensions,
determinants and inverse matrices on the stated controls, including the
nonlinear rational-escape control.

The scope stops at finite native jet rectification after a Keller mate is
assumed. It does not imply a global single-valued complete flow, derivative
series termination, a polynomial inverse, or JC2. A separate P-only/native
obstruction remains necessary.
