# Dispatch continuation: e=1 nonzero-tail family

Consumer: `W16_SCOPE_ASSEMBLY`. Outcome: conditional family exclusion independently checked; no universal chart-admission result.

## Round finding

For `q>=3`, `beta=w^q a(w^q)`, `a(0)=1`, and `m=deg(a)>=1`, the exact membership calculation is

```text
I_beta=C[F] only when (q,m)=(3,1); otherwise I_beta=C,
F=Y^q-(-1)^q*(a(X)^q-1)/X.
```

The degree discriminator `nu=(q-1)m-2` is nonnegative and vanishes only at `(3,1)`. In that exception all members are functionally dependent; otherwise they are constants, so this conditional family admits no pair with nonzero constant source Jacobian. The degree and residue-class cancellation argument checks out.

## Missing implication and next falsifier

This excludes only the specified conditional family. Test the remaining cases using their own embeddings: `q=2,m=1` has `nu=-1`, while `m=0` lacks the positive-degree premise and is the separate pure-beta case. The exact falsifier for any extension is a full admitted source pair in one of those omitted classes satisfying all membership and exact-J rows; do not transfer this formula to them.

## Inputs checked

- Capsule `result.md`, SHA-256 `8ef34c6e5f5c4d33326a2f91db5e2a00991de170acf279eb577b390c17b74fff`.
- `research/coord-20260926/proof-paths/w16-assembly.md`, SHA-256 `9830e9b197dcf5cbac48eb528e576ad84e85ef0c443e53da2156f7658e8a5d10`.
