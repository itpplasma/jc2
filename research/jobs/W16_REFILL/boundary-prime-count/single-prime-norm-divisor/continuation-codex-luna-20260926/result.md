# Dispatch continuation: singleton norm-divisor

Consumer: `W16_SCOPE_ASSEMBLY`. Outcome: precise block; no source-global infinity input was found.

## Round finding

The candidate bound `d <= q*f*deg(Gamma)+mu` cannot be the missing implication. The reviewed target-infinity calculation gives

```text
d = q*f*deg(Gamma) + sum_j F_j*m_j,
sum_j E_j*F_j=mu,  m_j>=E_j+1,
```

so `sum F_j*m_j >= mu+sum F_j >= mu+1` for an actual source with nonempty missing boundary. The proposed upper bound would contradict this established inequality. The actual-source singleton instance needed for numerical reconstruction is still unavailable; the finite-normalization singleton control is not the polynomial plane source.

## Missing implication and next falsifier

The unresolved term is a source-global relation coupling the complete target-infinity contribution `sum F_j*m_j` to the affine missing divisor or retained endpoint. Falsify a proposed relation against the triangular automorphism (`r=0`) and the finite-normalization singleton control, then test it on one unchanged polynomial Keller pair with complete chart membership, endpoints, and exact constant Jacobian. Do not revive the contradictory upper bound.

## Inputs checked

- `luna-singleton-audit-20260926/result.md`, SHA-256 `69513ffb61ea5eedf298af31958678e89f87b29455ab7a3446115ab50d37daa3`.
- `research/coord-20260926/proof-paths/w16-assembly.md`, SHA-256 `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`.

## Continuation: source-derived infinity control checked against controls

The exact identity (1) is the available source-derived control:

```text
I_inf := sum_j F_j*m_j = d - q*f*deg(Gamma).
```

Combining it with the actual-source inequality `m_j>=E_j+1` and
`sum E_jF_j=mu` gives `I_inf>=mu+sum F_j>=mu+1`. Thus the tempting
comparison `I_inf<=mu` (equivalently the proof-path candidate
`d<=q*f*deg(Gamma)+mu`) is not a weakened form of this calculation: it is
incompatible with it for every nonempty target-infinity fibre. The same
calculation permits arbitrarily large `I_inf-mu` as the positive residue
degrees or excess pole orders grow, so the norm/different ledger alone does
not yield an upper control of the term.

The stipulated controls identify the missing premise. The triangular
automorphism has no affine missing prime and is outside the `r=1` hypothesis;
it falsifies any attempt to infer the comparison from constant Jacobian,
degree and extension degree alone. The finite-normalization singleton has
the desired local counts but not the retained polynomial-plane source and
actual source endpoint. It shows that local singleton chart data do not
supply that endpoint bridge. Neither control gives a contradictory value
for (1), and neither is an actual `r=1` Keller source.

No stronger relation between `I_inf` and the retained endpoint follows from
the checked data. The exact missing implication is a whole-source statement
bounding `d` above by the affine missing-image contribution plus `mu`, while
using a source-specific condition absent from the finite-normalization
control. A falsifier must first derive that condition from the unchanged
Keller pair and then evaluate its full norm divisor; another divisor-class,
principality, or trace identity cannot close this gap. The actual singleton
profile quantities `d,q,f,deg(Gamma),mu` still cannot be jointly instantiated
from the available source evidence.
