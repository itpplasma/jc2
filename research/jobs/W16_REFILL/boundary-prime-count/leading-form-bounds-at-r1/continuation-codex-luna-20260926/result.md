# Dispatch continuation: leading-form bounds at r=1

Consumer: `W16_SCOPE_ASSEMBLY`. Outcome: scalar narrowing only; no full-source contraction.

## Round finding

The `q=3,e=1`, support `{2,3,5}` bounds leave scalar terminal profiles consistent (for example `B_beta=2,d=15,R=3,h=2,k=3` satisfies `9R<=B_beta*d`). The beta-free first-lower-row subtraction adds no force beyond the existing top bound and exact-J recurrence. It does not prove a singleton exclusion.

## Missing implication and next falsifier

The open discriminator is a beta-bearing same-array consequence. Jointly eliminate endpoint residue terms from the `ell=D-1` and `ell=D-2` membership rows, retaining one common set of `f_j(x)` for each unchanged source polynomial, all lower rows, the complete `{2,3,5}` support, both literal endpoints, and `J(P,Q)=kappa!=0`. A scalar contradiction must follow; otherwise the beta-bearing full system remains the block. No q=1 recurrence or source/cover substitution is admissible.

## Inputs checked

- `luna-finite-support-20260926/result.md`, SHA-256 `be3128d07fcdbdcceb97ac7f798caf0fe52c6c33188d2261e88c5e4d8f2844b3`.
- `research/coord-20260926/proof-paths/w16-assembly.md`, SHA-256 `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`.
