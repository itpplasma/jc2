# Independent Luna Max review — total residual correction

## Verdict

`PASS WITH SCOPE`.

The review is frozen against `main@491156448275a192d17fb8fca05aa74622829bb8`.
The audited inputs are:

```text
06-resonance-total-class-correction.md
  f786a2cafd2ded94f6a8042e8297d3110321f80c368d900dcb2e9ed27c03e11e
check_resonance_total_class.py
  8248cf33bfe61c063a534f0c649639e9c4cd230ae459763d9e9add00cede691d
```

The exact replay returned:

```text
PASS total-residual falsifier: old=-2, increment=+2, total=0
```

## Passed statement

For a simple root `omega` of `g`, a change at row `n` that repairs
`R=E_(n-1)` changes the next reduced class by

```text
delta E_n(omega) = h(omega) * ((E_(n-1)/g)'(omega)) / n.
```

Consequently the actual next class is the total

```text
Theta_n(omega) = E_n(omega)
                 + h(omega) * ((E_(n-1)/g)'(omega)) / n,
```

not the increment alone. The reviewer re-derived the row-support fact from
the coefficient recurrence and independently recomputed the literal native
control. In that control `g=W`, `h(0)=1`, `E_3=8W^2`, `E_4=-2`, and `n=4`,
so the forced increment is `2` and `Theta_4(0)=0`. The checker also verifies
the original Jacobian, rectangle support, terminal defects, and exact row
cancellation. The nonzero-increment trap is therefore correctly refuted.

## Boundary and first unsupported bridge

This is a correction to a local consumer, not an exclusion theorem. It is
stated only at a simple root and does not treat higher `g`-adic multiplicity.
It does not prove that every leakage trajectory eventually has
`Theta_n != 0`, supply a native/source-global contradiction, or alter the
separate fixed-rectangle row-11 result whose old next residual is zero. No
JC2 conclusion follows.
