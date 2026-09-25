# Independent review: W16 chart overlap criterion

25 September 2026. Fresh reconstruction of the frozen `chart-overlaps`
packet. Review output only; author files and shared mathematical state were
not edited.

## Frozen provenance

The worktree `HEAD` equals the packet base
`638e6689db33b17fec5a14e9947e5e32feec6b5d`. I independently recomputed the
SHA-256 of the result, candidate patch, and every listed input; all match
`freeze.json`. Digests and paths are recorded in `provenance.json`.
`proof_context.py job W16` could not load the live proof graph because the
pre-existing `docs/proof-graph.yaml` has a YAML scanner error at line 1171;
the immutable frozen packet and referenced files were therefore checked
directly. This did not affect hash verification or the algebraic audit.

## Verdict

**PASS WITH SCOPE.** The conditional q=1 common-source transition and
localization are correct for two actually admitted charts of the same
hypothetical source, once their actual polynomial frame automorphism is
specified. The text is appropriately explicit that the common-source open
is not the whole normalizer overlap. It does not establish a pairwise
boundary intersection, extend across points omitted from either partial
open, or transfer the argument to q>1.

## Reconstruction of q=1 transition

For chart `a`, the inverse change of variables is
`s_a=u_a^(-1)` and
`t_a=u_a^(n_a)(c_a-beta_a(1/u_a))`. Thus `T_a=C[u_a,c_a]` and the source
ring `S=C[s_i,t_i]` embed in their common field. Given the source polynomial
automorphism `(X_ij,Y_ij)`, substitution gives

```text
X_i=X_ij(1/u_i,u_i^n_i(c_i-beta_i(1/u_i)))
Y_i=Y_ij(1/u_i,u_i^n_i(c_i-beta_i(1/u_i)))
u_j=1/X_i
c_j=X_i^n_j*Y_i+beta_j(X_i).
```

These are rational expressions, and `X_i,Y_i` lie in
`C[u_i,u_i^(-1),c_i]`. Localizing chart i at `u_i` first gives
`T_i[u_i^(-1)]=S[s_i^(-1)]`: both are the source ring with `s_i` inverted.
The pullback of `s_j` is `X_i`; inverting it gives exactly

```text
T_i[u_i^(-1),X_i^(-1)]
 = S[s_i^(-1),X_ij(s_i,t_i)^(-1)]
 = O(D_S(s_i*s_j)).
```

Applying the inverse polynomial automorphism and the inverse chart coordinate
formulas yields the reverse identification. The two inversions are essential:
they remove each chart's retained source divisor. This proves an isomorphism
over the indicated principal open in the common source. It does not identify
the full intersection of the two opens in `Y`.

The equality tests for `A_i,B_i` and `A_j,B_j` are valid after this
substitution. The stated additional requirement that the common functions
lie in literal `S` ensures they are restrictions of source polynomials. It
is redundant as a separate hypothesis once the equalities hold in the
localized ring and either chart function lies in `T_a`: `S` embeds in each
`T_a` under the actual chart map, so source-ring membership itself gives
elements of both chart rings. This is harmless and clarifies the intended
source-polynomial gluing criterion.

## Scope boundaries and first missing adapter

The packet correctly does not infer that its common-source open is the whole
`U_i intersect U_j` in the normalizer. The one-prime admission results give
individual partial opens; they do not give their simultaneous boundary
intersection, a chosen pair's actual frame automorphism, or local-ring
regularity at boundary points. A point omitted from one partial open cannot
be restored by the dense source transition. Thus the actual-overlap and
omitted-singular-point qualifications are accurate.

For q>1, only `u_a^q_a=1/s_a` is in the source field in general. The packet
correctly requires embeddings into a common extension (or a chosen
fiber-product component), with Kummer monodromy and denominator pullbacks
retained. No same-field transition is proved or implied. The literal
integrality observation is also sound: if `u_a` were integral over
`R=C[P,Q]`, transitivity makes `u_a^q_a=1/s_a` integral over `R`; its monic
equation is over `S`, so normality of `S` would put `1/s_a` in `S`,
impossible. The argument is conditional on an actual chart and does not
produce that chart or an integrality theorem.

**First missing adapter:** to claim gluing on actual normalizer overlaps,
one needs a specified pair of admitted boundary primes for one source, the
actual source-frame automorphism between their chart frames, and a description
of the common open in `Y` including its omitted singular points and local
rings. For q>1, compatible Kummer embeddings and monodromy data are an
additional prerequisite. The packet states these missing data and makes no
unsupported global-gluing claim.
