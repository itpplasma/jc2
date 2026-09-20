# Independent Luna Max review — global polynomial approximate root

## Verdict

`PASS WITH SCOPE`.

The review is frozen against `main@b7abac94057e487bc637e9b34490060bad6fdb36`.
The audited inputs are:

```text
01-global-polynomial-prefix.md
  64c351aa8b245feac6bf38e5e731d507a479d1b45f1c590658adb19fe045cd4
check_global_prefix.py
  c2ecc972cd19d0954402b45896e1b68253bdd2c89c62139e36705595c3715fda
```

The exact replay returned:

```text
PASS: 660/660 exact checks
```

An independent fresh instance with `(u,v,r)=(2,5,2)` and face root `z=2`
also recomputed the root recursion: `F` is polynomial in `t`, every
coefficient below `2*Delta` is Laurent with the stated support, and the
coefficient through `Delta+1` pulls back to an explicit polynomial `H_+`.

## Passed statement

In the primitive `(1,2)`, even-`u`, maximal-span squarefree-face sector, the
centered Weierstrass factor has deviations `O(t^Delta)`. Its selected
`r`-th-root coefficients therefore have no poles at nonzero face roots below
order `2*Delta`; the perturbation `-p*t^(r*Delta)` is irrelevant in that
interval because `r>=2`. Exact endpoint convolution then gives the sharp
support interval

```text
[a + ceil(j/2), b + floor(j/2)]
```

for `j<2*Delta`, and the pullback through `j=Delta+1` is polynomial in the
original rectangle. The audit found no illegal division or repair need.

## Boundary and first unsupported bridge

The scope requires `r>=2`, primitive `(1,2)`, even `u`, maximal-span
squarefree face, and simple nonzero face roots. This proves polynomial
approximate-root data, not membership `H_+ in C[P,Q]`; subtracting `H_+^r`
is not a legal Keller-preserving descent without a separate algebraic
membership argument. Repeated face roots, other sectors, source transfer,
and JC2 remain open.
