# Independent review 133: node normal form and cusp boundary

19 September 2026. Review of
`frontier-survivor-gluing-20260919/02-node-normal-form-and-cusp-obstruction-boundary.md`
at current `main` commit
`f89ed356a9dffd053dde38307a305582271547e6`.

Frozen digests:

```text
54a4877d2dd7150fcbf1ecf0b2c063646c74175d5de7f0bc66cbac3f411b09b6  frontier-survivor-gluing-20260919/02-node-normal-form-and-cusp-obstruction-boundary.md
54a292126be86bd6c8a9c747c9d20ba9581517048f005c543937a71124b9b985  frontier-survivor-gluing-20260919/01-retained-ideal-localization.md
9be4bb5c7ae4ca21f6e3393fe90703929c33ba1a7d9de59147c46c14d4e6952e  124-retained-sheet-review/124-retained-sheet-review.md
```

Unrelated controller edits in `PLAN.md`, the graph, route ledger, frozen
checks, and neighboring review/checker files were present in the worktree;
none was used as a premise or edited here.

## Verdict

**PASS WITH SCOPE.** The ordinary-node cyclic normal form and the cubic cusp
control are correct at their stated local finite-cover/source-control scope.
The local orbit adapter follows from finite properness, normality, and
uniqueness of normalization. The exact sentence `J_k=(t^k)` in section 4 is
valid only after the retained-ideal localization from companion packet 01 is
accepted; it is not a consequence of an abstract cyclic germ alone.

The first route-level open bridge after the local calculation is global:
forcing a relevant node/cusp and transporting its local data through the
actual source/gluing. If the control ideal is consumed as an actual global
ideal without independently promoting packet 01, that use needs repair by
the retained-prime computation.

## Reviewed scope

1. The finite analytic-cover orbit decomposition over a node and the
   implication from retained index-one divisors to fixed meridian sheets.
2. The `Z^2` orbit calculation and extension to
   `U=s^e,V=t` or `U=s,V=t^e`, including `e=1`.
3. The exact polynomial identities, source isomorphism, etaleness, and
   non-`A^2` status of
   `pi(u,v)=(u,v^3+uv)` with `E={u+3v^2=0}` removed.
4. The packet's ordinary-node/cusp boundary and nonclaims.

## Ordinary-node normal form

Take a small target bidisc `T` around `p`, with
`T^*=(Delta^*)^2` after `D={UV=0}`. Finite properness separates the
finitely many points over `p`: after shrinking `T`, its inverse image is a
disjoint union of neighborhoods of those points. Away from `D`, the open
source is all of the finite normalization and the Keller map is finite
etale, so the restriction over `T^*` is a finite etale cover.

For a point `q`, the normal local ring is a domain. Localizing its analytic
germ by the nonzero equation `UV` remains a domain, and the complement of a
divisor in an irreducible normal surface germ is connected. Thus the
punctured piece at `q` gives one local monodromy orbit; conversely, the
separated neighborhoods give one central point for each orbit. Nilpotent
thickness in the Artin fiber does not create extra topological orbits.

If a retained prime through `q` maps generically to `U=0`, its source generic
point lies in the Keller open, so the transverse target DVR has ramification
index one. The corresponding `U`-meridian fixes a sheet. The same holds for
`V=0`. This is only the forward implication: an unramified missing end can
also give a fixed sheet, so fixedness does not certify retainedness.

On one local orbit `O`, let `sigma,tau` be the two meridians. They commute,
and their generated group is transitive on `O`. If `sigma(o)=o`, then for
any `z=sigma^a tau^b(o)`,

```text
sigma(z)=sigma^(a+1)tau^b(o)
         =sigma^a tau^b sigma(o)=z.
```

Thus `sigma` is the identity on the whole orbit; likewise for `tau`.
Retained-sheet coverage supplies a fixed sheet for at least one meridian on
each orbit, so at least one of `sigma,tau` is the identity on each orbit.
The other, if nontrivial, is transitive and hence a single `e`-cycle. The
supports are therefore disjoint:

```text
supp(sigma) intersect supp(tau) = empty.
```

If `tau` is the identity and `sigma` is an `e`-cycle, the connected cover of
`T^*` corresponds to `e Z x Z` in `pi_1(T^*)=Z^2`. It is the standard cover
`(s,t)->(s^e,t)` over `T^*`. The finite normal extension is the normalization
of the target germ in this cover's function field, whose integral closure is
`C{ s,t }`; hence `U=s^e,V=t`. The other case is symmetric, and `e=1` is
the identity germ. Smoothness follows rather than being assumed.

This is a local assertion for the finite normalization, not a statement that
the corresponding central point lies in the affine source `X`.

## Cyclic retained/missing control

For `U=s^e,V=t` with `e>1`, `s=0` has generic ramification index `e` and
cannot be retained in the Keller open. Retained-sheet coverage therefore
forces `t=0` to be retained. The compatible codifferent calculation is

```text
S^vee=(e*s^(e-1))^(-1) S,
t^k in (s^(e*k),t^k) S^vee,
v(t) >= min(e*v(s),v(t)).
```

The symmetric factor is identical after exchanging coordinates. For `e=1`,
both axes are unramified, but retained-sheet coverage forces at least one
axis to be retained; neither axis may be declared retained merely from
unramifiedness. These controls agree with the bounded exact TD-3 receipt.

The phrase “the exact retained ideal ... is `J_k=(t^k)`” is valid when the
global retained-prime definition is localized as in companion packet 01:
include every retained prime through the smooth point with its actual
multiplicity, and no missing prime. The local analytic normal form by itself
does not identify the global intersection `S intersect d^k B`; packet 01's
RL review remains the required consumer interface.

## Cubic cusp control replay

For

```text
pi(u,v)=(U,V)=(u,v^3+uv),
E=u+3v^2,
C=4u+3v^2,
```

direct exact expansion gives

```text
det(d(U,V)/d(u,v)) = u+3v^2 = E,
4U^3+27V^2 = (u+3v^2)^2(4u+3v^2) = E^2 C.
```

Both `E` and `C` are smooth. Substitution of `u=-3v^2` into `C` gives
`-9v^2`, so their intersection multiplicity at the origin is two. Removing
`E` is exactly the coordinate change

```text
e=u+3v^2,
(u,v)=(e-3v^2,v),
X'=Spec C[e,v,e^(-1)] ~= A^1 x G_m.
```

The restricted map is etale because its determinant is the unit `e` on
`X'`. It is not an `A^2` source: `e` is a nonconstant unit and
`pi_1(X')` is nontrivial. The curve `C` is the retained companion away from
the removed intersection point.

The fiber equation is the cubic

```text
v^3+u v-V=0,
disc_v = -(4u^3+27V^2).
```

The standard two braid generators of the cusp complement act on the three
roots by `(12)` and `(23)`. They satisfy the braid relation, are transitive
together, and each fixes one sheet while having no common fixed sheet. This
is the control showing why the node's commuting fixed-sheet argument does
not extend to a unibranch cusp.

The control is a finite polynomial map with an etale open source, not a
polynomial Keller map from `A^2`; its determinant and source units make that
boundary explicit.

## First open bridge and surviving suffix

There is no first bad bridge in the ordinary-node normal-form calculation or
in the cusp identities. The first route-level open implication is global:
the packet does not produce a node/cusp with a required source-gluing or
transport property, and it supplies no all-singularity or infinity argument.
The cusp control shows only that local periods/monodromy can survive on a
non-`A^2` source; it does not prove that an actual Keller source realizes the
same cusp behavior.

The exact `J_k=(t^k)` control remains conditional on packet 01's retained
height-one intersection/localization proof. If a later argument uses this
identity for an actual global source without that input, that is the first
unsupported application and needs repair.

## Nonclaims

This review does not claim that every nonproper divisor has an ordinary node,
that every cusp is compatible with an `A^2` Keller source, or that the local
node supports yield a global monodromy contradiction. It does not classify
unibranch/higher-branch/infinity configurations, prove a source-gluing
theorem, or advance unrestricted JC2. The finite cyclic and cubic examples
are controls, not counterexamples or source-uniform conclusions.

## Reopening condition

Reopen the local conclusion if the finite-map cover is not etale over the
punctured node complement, if retained coverage is unavailable, or if a
proposed global use of `J_k=(t^k)` lacks the exact retained/missing prime
localization. Reopen the cusp boundary if a source-faithful `A^2` realization
or a global transport invariant is supplied; the present control does not
settle that question.
