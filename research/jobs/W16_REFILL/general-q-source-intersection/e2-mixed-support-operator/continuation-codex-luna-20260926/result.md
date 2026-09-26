# Dispatch continuation: e=2 mixed-support operator

Consumer: `W16_SCOPE_ASSEMBLY`. Outcome: first-row narrowing confirmed; no incompatibility established.

## Round finding

Residue-separated tails are simultaneous constraints on the same source coefficient arrays; distinct beta residues alone do not conflict. For admitted pullbacks `A=sum_i A_i(u)c^i`, `B=sum_j B_j(u)c^j`, exact Jacobian supplies the full tower

```text
sum_{i+j=t+1}(j A_i' B_j - i A_i B_j')=0  (t>=1),
A_0' B_1 - A_1 B_0' = -q*kappa*u^(e-1)  (t=0).
```

This must be combined with membership rows for the same unchanged `P,Q`; the initial row is only necessary.

## Missing implication and next falsifier

Jointly eliminate every `H_{ell,F}` membership row against the complete Wronskian tower, including both endpoint rows, on the same two source arrays for admitted full beta support. Derive a contradiction or a complete compatible pair. A first-row residue calculation or independent arrays by residue is not a discriminator. Do not import q=1 recurrences.

## Inputs checked

- Capsule `result.md`, SHA-256 `00f865bd5ea00fc114de26d7f599eca287a65c99f27870aa561eb0eed896b358`.
- `research/coord-20260926/proof-paths/w16-assembly.md`, SHA-256 `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`.
