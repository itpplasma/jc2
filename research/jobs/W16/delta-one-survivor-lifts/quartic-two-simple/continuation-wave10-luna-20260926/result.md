# Corrected epsilon quartic: full-array no-go at the simple root

26 September 2026. Scoped no-go for the fixed `d=4,h=2,k=5` quartic
`[4,1,1]` source profile, conditional on its unchanged-source and actual
membership hypotheses. This does not use or revive the retired `R21-R27`
subsystem.

## Corrected same-pair rows

Keep `x=s-a`, `F=x^2-1`, `p=8`, `q=20`, `w=14`, `D=26`, and
`H=8/x^2+epsilon/(x^4 F)` with `epsilon != 0`. The same finite arrays must
satisfy

```text
A1=A0 H,                 B1=(k/h) B0 H,
G1=G0 (Z+(w/p)H),         Z=1/(2x^3),
```

and the exact corrected power coefficient

```text
B2=(k/h)(B0/A0)A2 + k(k-h)/(2h^2) B0 H^2.
```

Equivalently, for `A2=binom(p,2)A0/x^4+C2`,

```text
B2=binom(q,2)B0/x^4+(k/h)(B0/A0)C2
   +k(k-h)/(2h^2)B0(H^2-p^2/x^4).
```

In particular, at `epsilon=1`, `F=x^2-1`, the forced additive part is
`30 B0/(x^6 F)+(15/8)B0/(x^8 F^2)`. This is polynomial for
`B0=x^40 F^10`; it lies below the stated `H^Q_(q-2)` degree allowance.
The (J_2) equation is the exact row

```text
(w-2)A0'G2-pA0G2' +(w-1)A1'G1-(p-1)A1G1'
 +wA2'G0-(p-2)A2G0' = h*kappa*(h-1)B0^(h-2)B1.
```

Thus (J_2) uses the corrected nonzero-epsilon `A1,B1,G1` and cannot be
certified with the old epsilon-free `G2` sample. No arbitrary `G2` is
allowed: complete support fixes it at the `z^28` row of the same arrays,

```text
G2 = sum_(j=8)^20 B_j B_(28-j)
     - sum_(i1+...+i5=28, 0<=i_r<=8) A_i1 ... A_i5.
```

This equation includes the actual polynomial endpoint entries `A8` and
`B20`; it is not a free second-order correction. The literal next marked-
coordinate membership rows remain, with `u=1/s` and the original `s`,

```text
H^P_6 = u^18 A2(1/u)-7u^20 A1(1/u)+28u^22 A0(1/u) in C[u],
H^Q_18 = u^54 B2(1/u)-19u^56 B1(1/u)+190u^58 B0(1/u) in C[u].
```

They are imposed together with all lower membership rows and the terminal
source endpoints, not interpreted after a translation of `s`. These
constraints state the requested corrected `R2/J2`, complete power support,
and both literal membership endpoints for one unchanged polynomial pair;
the earlier prefix does not itself solve their coefficients.

## No-go bridge and scope

Suppose those rows extend to complete finite `A_0,...,A_8`,
`B_0,...,B_20`, `G_0,...,G_14` arrays for one unchanged source pair, with
the full exact power and Jacobian identities, nonzero constant Jacobian, and
all literal source membership rows/endpoints. At either simple root
`x=+1` or `x=-1`, the local source factor has order `m=2`. The leading
orders are therefore

```text
ord(A0)=2h, ord(B0)=2k, ord(G0)=2(hk-h-k)+1,
```

with nonzero leading coefficients. The same-root leading scalar ratio
satisfies `beta0^h/alpha0^k=lambda`: the common local unit cancels. The
independently reviewed simple-root Newton-support theorem accepts arbitrary
higher terms in these local units, uses the full same-array power/Jacobian
identities, and uses actual membership only through the unchanged source
polynomials `P,Q in C[s,t]`. It then forces both fibre derivatives to vanish,
contradicting the nonzero Jacobian. Hence no complete array can extend this
corrected epsilon prefix while also meeting those source and endpoint
conditions. This obstruction includes `R2`, `J2`, the support-fixed `G2`
row (and thus `A8,B20`), and both displayed literal membership rows because
they are all necessary rows of the hypothesized full same-pair system.

This is a conditional profile-level full-array exclusion, not a numerical
elimination of the particular trial `C2` or a claim that its `J2` row alone
fails. It assumes actual source membership and the stated `[4,1,1]`
leading-array profile; it proves no chart entrance, no source-to-cover
transfer, and no conclusion for other root profiles, `q>1`, or W16 as a
whole. The source pair is unchanged throughout; no new chart pair is
identified with it.
