# Independent review: all seven m=9 root incidences

25 September 2026. **REVIEWED; local claim supported in its frozen scope.**
The packet correctly extends the two selected simple-root incidences to all
seven finite roots, and it keeps the unresolved global prime grouping and
fiber data open. No m=9 exclusion or JC2 conclusion follows.

## Freeze and inputs

I checked all 28 paths in `freeze.json` by hashing each blob retrieved with
`git show 286aa91d74e69f8725c4f5f8ad7f40e85d690210:<path>`. All 28 hashes
match. This includes the frozen graph and queue blobs; their current working
tree versions are later concurrent edits and were not used. The candidate
file hash is `b9c1c66aa9597be1427f20a6be0a9df7d402cb808ccd042c80544e63a7bb5458`,
and `candidate.patch` hashes to
`c2f19cbd927203c32c857fb2dabfd047e47a8a77f7a7e5a12eda4d7e15b45411`, as
recorded.

## Local calculation

The root data are consistent:

- `phi_0=(7/16)z^2(8z^2+1)` has a double root at 0 and two simple roots;
- `phi_1=phi_0+1/16` has four simple roots, disjoint from `Z_0`;
- the listed nodes of the target curves and of `Gamma_3` are not root images.

At each listed root, the branch of `Gamma_3` and `Gamma_i` is smooth, and
the normalization maps are local isomorphisms there. The chart `U_i` is
smooth, its boundary is just `M_i=(t=0)`, and the frozen data give
`g_i o pi=t^3 h` with `h` a unit at the point. In local source coordinates
`(t,u)` this follows from the exact Jacobian order two: differentiating
`v=t^3h` in the transverse direction gives determinant divided by `t^2`
whose restriction is a nonzero unit times `h(0,u)`.

Write `m=ord_alpha(phi_i)`, and let a local branch of `f_3 o pi=0` have
`I=ord_b(t)` and residue ramification `e`. Restriction to `M_i` gives the
sum of branch intersection multiplicities `sum I=m`; each component through
the point is distinct from `M_i`, hence lies generically in `X`, and has
generic coefficient one. Along each branch,

```
3 I = ord_b(g_i o pi) = e m.
```

For `m=1`, this forces exactly one branch, `(I,e)=(1,3)`. For `m=2`, each
positive `I` is even and the sum is two, so there is exactly one branch,
`(I,e)=(2,3)`. At the double root, the tangent agreement makes `u-u_0` a
parameter on `Gamma_3`; the branch orders are `(2,3)`, the stated cusp.
Thus all seven forced branches are retained actual primes. No missing divisor
or resolution-exceptional curve can substitute for them: exceptional curves
are not height-one primes over the generic point of `Gamma_3`, and the only
missing divisor in the open chart is `M_i`, which is not a component of
`f_3 o pi=0`.

The contact accounting at these points is also consistent. The full local
pullback of `g_i` is `3M_i`; its contact with the forced branch is `3m`, and
there is no other local component of this divisor since `h` is a unit. With
the packet's convention, this is `(S^ret,S^miss,S^exc)=(0,3m,0)`: the
coefficient-three component `M_i` is missing. The exceptional terms must
reappear after resolution if the cusp is resolved; the packet explicitly
retains them in that ledger.

## Global bookkeeping and first remaining gap

The seven distinct values give a partition by equality of their forced
retained primes. A block of `r` marks on one prime contributes ramification
`2r`; Riemann--Hurwitz yields `g_B+delta_B >= r+1`. This is necessary only.
The packet correctly leaves the other points in each marked fiber, all
unmarked fibers, the partition itself, and the full retained-prime genera
and degrees unclassified. It does not transfer the rationality theorem for
missing source-boundary primes to retained primes.

The category totals, complete root-fiber divisor identity, signed source
form identity for missing primes, and the distinctions among `epsilon_B`,
`delta_B`, `e_b`, and `(v_B(x),v_B(y))` are stated with the required residual
and infinity terms. The displayed RH inequalities do not bound the retained
degrees or genera, and the full contact identities are bookkeeping rather
than capacity estimates. The earlier conditional `mu>=24` argument is
correctly disclaimed because its missing marked primes cannot be the forced
branches.

There is no unsupported bridge in the asserted seven-root local theorem.
The **first remaining unsupported bridge for any stronger exclusion** is
global: determine which forced marks share an actual retained prime, and
determine that prime's complete residue map and remaining fiber/contact data
from the same source. The packet identifies this as open and does not claim
that RH or the displayed DVR identities settle it.

## Disposition and nonclaims

Accept the packet as a supported local incidence refinement under its frozen
actual-normalizer, chart, order-three, root, and missing-prime-separation
hypotheses. It establishes the local incidence type at all seven finite
root values, and only that refinement. It does not construct an actual
source, determine the global partition or any complete residue map, bound
`mu`, exclude the literal m=9 sector, promote a graph/queue node, or prove
unrestricted JC2. No authority files were changed.
