# Independent Luna Max review — native degenerate-cusp control

## Verdict

`PASS WITH SCOPE`.

Frozen against `main@540acc02c9fba7dc689a3ed8c65890ce83b9fea3`.

Inputs:

- `04-native-degenerate-cusp-control.md` (`sha256=a767bf6b61e7de9aeb955bbd26d87013f3406afcab6af73f8e259eabc9925d52`)
- `check_native_degenerate_cusp_control.py` (`sha256=bd7087e88131912e325fb0c27a8f6c1fdfac896df265b4e5448aeb0700222e4b`)

Replay:

```text
PASS native degenerate-cusp leakage control
J(P,Q)|15c^3=1 = x**2*y*(3*x**2*y - 2)
first terminal mismatch before x^7 correction: 4*W at row k=6
after +(2/7)x^7: J-1 = -(x**2*y - 1)**2*(12*x**6*y**3 + 4*x**4*y**2 + 4*x**2*y + 1)
first terminal mismatch after correction: -21*W^2 at row k=10
```

The literal rectangles/corners, `A=W^2`, `B=W^5+W^4`, `g=W`, nonzero
`h_1=c`, Wronskian degeneracy, displayed rows, and the exact global defect all
replay. This is a deliberately non-Keller control: it refutes support and
finite-prefix leakage closures only. It is not a Keller pair, a universal
row-10 obstruction, or a JC2 counterexample.
