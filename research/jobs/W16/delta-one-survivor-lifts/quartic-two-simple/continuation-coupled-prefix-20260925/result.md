# Quartic two-simple-root profile: exact prefix through `J2` and next membership

25 September 2026. This is one normalized finite-prefix witness in the
selected `q_chart=1,n=3,beta=s` carrier. It keeps the marked coordinate `s`,
nonzero Jacobian, and the same coefficient arrays through the displayed
rows. It is not a full pair or a profile-uniform result.

## Fixed sample

Take `d=4`, `h=2`, `k=5`, so `p=8`, `q=20`, `L=3`, `w=14`, `D=26`.
Normalize `alpha=beta=gamma=sigma=delta=eta=1`, hence `lambda=1` and
`kappa=-2`. For either `a=0` or `a=2`, keep `x=s-a` and

```text
A0=x^16*(x^2-1)^4,       B0=x^40*(x^2-1)^10,
G0=x^28*(x^2-1)^7,
A1=8*A0/x^2,             B1=20*B0/x^2,
G1=G0*(1/(2*x^3)+14/x^2).
```

Thus the quartic root is `s=a`, the simple roots are `s=a±1`, and `s` in
the membership rows remains unchanged. Choose

```text
A2=binom(8,2)*A0/x^4,     B2=binom(20,2)*B0/x^4,
G2=(13/2)*x^23*(x^2-1)^6*(14*x^3+x^2+84*x-1).
```

The R2 coefficient vanishes exactly. This choice uses the corrected general
R2 solution from
`correction-r2-solved-formula-20260925/result.md`; its scalar correction is
invisible here because `lambda=1`.

The exact `J1` row gives `kappa=-2`. The correctly indexed `J2` row is

```text
12 A0'G2 - 8 A0G2' + 13 A1'G1 - 7 A1G1'
+ 14 A2'G0 - 6 A2G0' = -4 B1,
```

and the displayed polynomial `G2` satisfies it identically for both marked
cases. The next literal membership rows, evaluated with `u=1/s`, are

```text
H^P_6 = u^18*A2(1/u) - 7*u^20*A1(1/u) + 28*u^22*A0(1/u),
H^Q_18 = u^54*B2(1/u) - 19*u^56*B1(1/u) + 190*u^58*B0(1/u).
```

At `a=0` both expressions vanish. At `a=2` both are polynomials, of degrees
`22` and `58`. Exact verification is in `verify_coupled_prefix.py`.

## First remaining gap

This finite prefix stops before `R_(D+2)=R_28`, which links `G2` to higher
entries of the same finite `A` and `B` arrays. The endpoint coefficients
`A8` and `B20`, the remaining `R/J` rows, and all other membership rows are
not solved. Thus the sample establishes only compatibility through `R2`,
`J2`, `H^P_6`, and `H^Q_18` for these two normalized marked-root positions;
it gives no full-array existence or exclusion, no result for other scales or
degrees, and no source-admission or W16 conclusion. Fresh independent review
is pending.
