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
