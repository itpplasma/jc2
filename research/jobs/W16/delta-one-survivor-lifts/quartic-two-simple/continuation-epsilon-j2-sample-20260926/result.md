# Nonzero-epsilon sample: exact J2/member-row dimension

26 September 2026. **Narrowing only; support row remains open.** This packet
continues the nonzero-epsilon repair in
`continuation-epsilon-r2-j2-20260926/result.md` at the retained sample
`d=4,h=2,k=5`, with `a=0`, `delta=sigma=1`, `zeta=1/2`, `lambda=1`, and
`kappa=-2`. The source pair and marked coordinate `s=x` stay unchanged.

Set `p=8,q=20,w=14`,
`A0=x^16(x^2-1)^4`, `B0=x^40(x^2-1)^10`, and
`G0=x^28(x^2-1)^7`. Take `epsilon=1` and

```text
H=8/x^2 + 1/(x^4(x^2-1)), A1=A0 H, B1=(5/2)B0 H,
G1=G0*(1/(2x^3)+(7/4)H),
A2=28 A0/x^4 + C2(x), deg C2<=18.
```

The corrected `R2` solution is
`B2=190 B0/x^4+(5/2)(B0/A0)C2`; since `B0/A0=x^24(x^2-1)^6`, every
polynomial `C2` of degree at most 18 makes both literal rows
`H^P_6,H^Q_18` polynomial with their required degree bounds.

I then imposed the exact `J2` row and the literal `W` membership row
`H^W_12`. The latter is

```text
u^36 G2(1/u) - 13 u^38 G1(1/u) + 91 u^40 G0(1/u) in C[u].
```

Using a general polynomial `G2` of degree at most 38, exact rational linear
algebra gives coefficient-matrix rank 38, augmented rank 38, and 58 unknown
coefficients (`C2` and `G2`). Thus these rows have a 20-dimensional affine
solution space; they do not rule out the epsilon sample or determine a unique
`C2`. The verifier reconstructs the rows from the fixed formulas and checks
these exact ranks. This is a same-array necessary-row calculation, not a full
pair: the coefficients `A3..A8,B3..B20` have not been coupled to it.

The decisive next equation is still the actual support identity
`G2=[z^28](B(z)^2-A(z)^5)`, with the same finite arrays and actual endpoints
`A8,B20`. No conclusion about that equation, the remaining `R/J/H` rows,
source admission, integrality, W16, or JC2 follows here. The next falsifier is
to eliminate this 20-dimensional prefix family against that support equation
and the endpoint rows in this fixed sample.
