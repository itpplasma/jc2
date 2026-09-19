# Independent review of the SC-4 source-transfer screen

19 September 2026. Luna Max independently reviewed the SC-4 negative route
screen at base `d82df1d5`.

## Verdict

**PASS WITH SCOPE.** The checker returned
`PASS_EXACT_SC4_TRANSFER_CONTROLS`; the screen is safe to promote only as a
negative route control, not as an SC-4 closure.

| input | SHA-256 |
| --- | --- |
| `149-sc4-source-transfer-screen.md` | `32009aa595c39e7b140416a8428881518b1dba94c511fe0213dfad43c0d3b9fb` |
| `check_sc4_source_transfer_controls.py` | `5bcd4c7d72d92b2b5decffebf5e09cbd121c267ee51e8ea4fb7be8b59313ecdf` |
| `sc4-source-transfer-controls.json` | `ca5e304e4756099fe4be01e19d83655e87b6e4eaf9e4664809559baaab11a63b` |

## Independent checks

The algebraic controls are correct: \(G=(x^2,y)\) has Jacobian \(2x\) and
exhibits sheet exchange over \(u\ne0\); the triangular map
\(T=(x,y+x^2)\) has Jacobian one and inverse \((u,v-u^2)\); and
\(L=(x,xy)\) is invertible over \(x\ne0\) with inverse \((u,v/u)\), but is
globally nonproper. The smooth divisor \(uv=1\) control is valid. Alexander
duality gives the nonzero complement tube class for \(\mathbb C^\times\), while
filling kills it in \(H_2(\mathbb C^2)=0\).

The conditional compactification adapter is correctly stated as a
complement-level statement, provided properness applies to a compact closed
tube and all source components and local covering multiplicities are included.
It supplies no source-plane nonbounding certificate.

## First remaining implication

The first unsupported positive-route bridge remains

\[
\text{target tube}\Longrightarrow
\text{canonical nonzero whole-source class or boundary relation}.
\]

The screen does not prove source-uniform transfer, SC-4, or JC2.
