# Independent review: W16 general-beta marked orbit

25 September 2026. **PASS WITH SCOPE.** The beta action and normalization
obstruction are correct in the stated fibration-preserving source/chart
category. The field distinction for `q>1` is handled correctly. The literal
target-ring condition is a pair-dependent stabilizer and restricts the orbit;
the stated tail-removal sufficiency is for the full marked group unless that
chosen normalization automorphism also lies in the stabilizer.

## Freeze and provenance check

The pinned base `638e6689db33b17fec5a14e9947e5e32feec6b5d` resolves in Git.
The candidate result and patch SHA-256 values, and each of the five listed
input hashes, recompute exactly as recorded in `freeze.json`. Review used
those frozen result/input files. Existing unrelated staged and untracked
worktree changes were preserved.

## Source and chart action

An automorphism of `C[x,y]` preserving the subring `C[x]` restricts to an
automorphism of `C[x]`, hence `x -> ax+b0`, and has `y -> by+h(x)` with
`a,b != 0`. If `b0 != 0`, the inverse of the new Kummer coordinate is
`1/(a w^q+b0)=u^q/(a+b0 u^q)`, not a polynomial in `u`; for `q=1` it is
`u/(a+b0u)`. Thus preserving the chosen polynomial chart boundary forces
`b0=0`.

For `a=alpha^q`, lift the source map to `W=alpha w`, `U=alpha^(-1)u`. A
polynomial automorphism of `T=C[u,c]` preserving `C[u]` has
`u -> lambda u+mu`, `c -> gamma c+g(u)`. The source relation and fixed
boundary give `mu=0`, `lambda=alpha^(-1)`. Substituting
`Y=by+h(x)` in `C=W^nY+beta_new(W)`, and comparing with an automorphism of
`T`, the residual term must be polynomial both in `W` and in `u=1/W`; it is
therefore constant. The zero-constant-term convention for both beta
polynomials makes it zero. The coefficient of `c` is forced to be
`alpha^n b`, giving exactly

```text
beta_new(W) = alpha^n b beta(W/alpha) - W^n h(W^q/a).
```

Conversely arbitrary `alpha,b != 0` and `h in C[x]` realize the displayed
action with `a=alpha^q`. Thus the full marked orbit is scaling plus
`W^n C[W^q]`. In particular, for `q>1` the allowed source-shear exponents
are `n+qk`, not every exponent at least `n`; this follows from `h(x)` being
in the source ring. When `q=1`, all exponents at least `n` occur.

For `q>1`, `w` is a Kummer element in the extension
`K_source(w)/K_source`, of degree `q` in the generic setup, and need not lie
in `K_source=C(x,y)`. For `q=1`, `w=x` and the fields agree. The argument
uses only the extension relation and never identifies `q` with residue
degree `f`.

## Normalization and target-ring scope

For every `j<n`, the transformed coefficient is
`b_j b alpha^(n-j)`. Its zero/nonzero status is invariant. Therefore
normalization to `beta=w` requires exactly `b_1 != 0` and `b_j=0` for
`2<=j<n`. In the full marked group this low-degree condition, together with
the tail lying in `W^n C[W^q]`, is sufficient: select the nonzero scale to
make the linear coefficient one and use `h` to cancel the allowed tail.
For `q=1` every tail is allowed; for `q>1` tails with other exponents are
additional obstructions. For `n>=3`, `beta=w+w^2` has two invariant
nonzero coefficients below `n`, so it cannot normalize to `w`.

Imposing literal `phi(R)=R` takes the intersection with the stabilizer for
the specified embedded pair `(P,Q)`. The result correctly says that this
intersection depends on that pair and that target-generator changes add no
beta action. The obstruction remains valid in the subgroup. However, the
sufficiency statement for tail removal is not automatically a sufficiency
claim in that smaller subgroup: it holds there only when a realizing
normalization also satisfies `phi(R)=R` (and any separately imposed chart
pullback stabilizer). No such pair-specific membership is asserted or
proved, appropriately, since the actual `P,Q` are not specified here.

**First invalid bridge:** None inside the marked source/chart calculation.
It would be invalid to extend its sufficiency/classification to arbitrary
unmarked automorphisms of `(S,R)`, or to infer sufficiency after imposing the
literal target-ring stabilizer without checking the chosen `P,Q`. The result
explicitly leaves both questions open. No chart admission, W16 closure, or
JC2 conclusion follows.
