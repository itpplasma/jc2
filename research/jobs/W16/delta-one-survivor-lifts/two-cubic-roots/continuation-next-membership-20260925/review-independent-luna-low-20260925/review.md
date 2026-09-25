# Independent review: two cubic roots, next membership rows

**Disposition: PASS WITH SCOPE.** For the frozen choice `A2=0`, `B2=120 R^2 Q_A^2` at `d=4,h=2,k=5,a=2,b=5`, both displayed membership expressions have nonzero negative Laurent terms in the unchanged coordinate `s`. This rules out literal polynomial membership for this coefficient choice. It does not rule out a different `A2`, its coupled `J2` choice, another profile, or a full coefficient array.

## Independent reconstruction

I used integer coefficient arrays in ascending powers of `s`, with direct convolution, rather than the packet's stated SymPy method. The calculation took under one second. It gives

```text
R = 1000 - 2100s + 1770s^2 - 763s^3 + 177s^4 - 21s^5 + s^6
R^4 = s^2 Q_A + (1000000000000 - 8400000000000s)
deg(Q_A)=22
```

Thus `Q_A` is exactly the quotient `floor(R^4/s^2)` in `Q[s]`. To extract the Laurent coefficient of `u^n` from `u^e F(1/u)`, I used `[s^(e-n)]F`; this keeps the original marked coordinate and involves no root translation.

For `H^P_6`, the three terms are `u^18 A2 - 7u^20 A1(1/u) + 28u^22 A0(1/u)`, where the notation in each term means evaluation at `1/u`. For `H^Q_18`, they are `u^54 B2 - 19u^56 B1(1/u) + 190u^58 B0(1/u)`. Substitution of the stated coefficients and exact convolution yields the complete negative parts

```text
H^P_6: {-2: -28, -1: 2352}
H^Q_18: {-2: -70, -1: 14700}
```

There are no other negative powers. Since each has a nonzero principal part, neither expression belongs to `C[u]`. This verifies the claimed failure of the two required membership rows for this particular R2 choice.

## Scope and first unresolved point

The result correctly treats `A2=0` as the tested choice. Allowing another polynomial `A2` changes the `R2`-linked `B2`; these calculations do not show whether that alternative can cancel the principal parts while also satisfying `J2` and the linked higher power row. No conclusion follows for other root profiles, other parameter values, later rows, full-array existence or exclusion, chart admission, source transfer, or JC2.

The base, candidate result, parent R2 result, and reproducible candidate patch digest are recorded in `provenance.json`.
