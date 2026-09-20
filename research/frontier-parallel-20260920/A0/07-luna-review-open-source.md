# A0/05 independent Luna review

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.** Reviewer: Luna Max
`luna_review_astra_polar_residual`; reviewed against current `origin/main`
after `64d33aaa`.

## Accepted scope

For an actual polynomial Keller pair, `Cbar` (the finite normalization) lies
in `B`; etaleness of `A -> B`, Zariski Main and normality identify
`Spec(B)` as an open subspace of `Spec(Cbar)`. After localizing at a target
height-one prime, semilocal Dedekind approximation gives an element `a` with
the missing-prime valuations and

```text
T = B tensor_A A_(h) = (Cbar tensor_A A_(h))[1/a].
```

Completion therefore has integral DVR factors on retained branches and full
fraction fields on missing branches, including ramified and nontrivial-residue
cases. The codifferent inclusion in `B` is valid under the Keller hypothesis:
all source height-one divisors are retained and their local extensions are
finite etale. The local differential-hull inclusion and height-one
saturation statements are also valid at the stated scope.

## Mandatory limitation

Holonomicity is an external dependency for the finite-point support and
uniqueness assertions; it is not an internal consequence of the displayed
short exact de Rham sequence. More importantly, the nonzero normal M1 residue
class is not globally annihilated. The localized control

```text
N=(C[h,h^{-1}]/C[h]) tensor C[v]
```

has a nonzero normal residue quotient but vanishing total top de Rham class,
because tangential differentiation is surjective.

## First unsupported implication

```text
nonzero normal M1 residue => a global contradiction for the polynomial plane.
```

The adapter and local residue calculation are reviewed structural inputs; A0
remains open.
