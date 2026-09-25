# q=2 source intersection and B2 bridge

25 September 2026. Conditional chart adapter for the exact reviewed profile
`X=w^2`, `Y=w^-3(c-w^2)`, `u=w^-1`. This computes the source intersection
inside the cover chart and identifies its abstract surface ring. It does not
construct an admitted source chart or exclude arbitrary bracket-one pairs.

## Exact intersection

Let `S=C[X,Y]` and `T=C[u,c]` inside `C(w,Y)`, with `X=w^2`,
`c=w^2+w^3Y`, and `u=w^-1`. Define

```text
Z=XY^2,       B=X^2Y^2-X=X(Z-1).
```

Then

```text
S intersect T = C[Y,Z,B]
              ~= C[y,z,b]/(y^2 b-z(z-1)).
```

Proof: give `X,Y` weights `2,-1`. The reviewed exact all-row condition says
that each positive weight part `C_n(z)` is divisible by
`(z+1)^ceil(n/2)`. Its parity `C_n(-z)=(-1)^n C_n(z)` then gives the same
multiplicity at `+1`. Write a polynomial as the sum of its weight parts;
weights separate in every `c` row, so each part must satisfy this divisibility
independently.

For weight `-j<=0`, every monomial is `Y^j Z^a`, hence the part is in
`C[Y,Z]`. Weight zero is included. At weight `2k>0`, every monomial is
`X^k Z^a`, so the part is `X^k f(Z)`. The exact divisibility requires
`(Z-1)^k | f`; therefore it is `B^k h(Z)`. At weight `2k+1>0`, the part
has form `X^(k+1)Y f(Z)` and divisibility requires
`(Z-1)^(k+1)|f`, giving `Y B^(k+1)h(Z)`. This proves containment in
`C[Y,Z,B]` for every row, including arbitrary sums of rows.

Conversely the substitutions give

```text
Y=u^3c-u,     Z=(u^2c-1)^2,     B=u^2c^2-2c,
```
so each generator belongs to `T`; they plainly belong to `S`. Directly,
`Y^2B=Z(Z-1)`. This is the only relation: the image has transcendence degree
two, while the displayed irreducible relation defines a two-dimensional
hypersurface. Thus the induced hypersurface map has zero prime kernel beyond
that relation.

No source/cover field identification is used: `C(X,Y)=C(w^2,Y)` remains a
proper subfield of `C(w,Y)`. The proof uses the reviewed all-row membership
criterion directly, not stabilizer invariance.

## Exact B2 identification and brackets

With source bracket `{X,Y}=1`, set old Danielewski coordinates

```text
x=Y,       v=1-Z,       w=B,       a=1.
```
Then `x^2w=v(v-a)`, and direct source-bracket calculation gives

```text
{x,v}=x^2,       {x,w}=2v-a,       {v,w}=2xw.
```
For example `{Y,Z}=-Y^2`, `{Y,B}=1-2Z`, and
`{Z,B}=2XY(1-Z)`, which yield the displayed signs after `v=1-Z`.
Thus this is an exact Poisson isomorphism to the old `a=1` Danielewski ring,
with volume form `dx wedge dv/x^2` in the established convention. The B2
crosswalk scales the fibre coordinates between nonzero `a` parameters, so
this is abstractly the same B2 surface as its `a=-4/27` presentation; bracket
constants scale as specified in that crosswalk.

## Transfer scope

This adapter allows ring-theoretic and Poisson statements proved for the old
B2 surface to be transported through this isomorphism, with the explicit
coordinate and constant rescaling above. In particular, the existing scoped
exclusions for named first-coordinate classes (fixed `f(q)`, one closed
weight halfspace, its listed Poisson shears, constant-coefficient affine-r,
the named two/three-layer classes, and the named reflection constructor)
apply only when the transformed coordinate lies in one of those classes.

The old two-chart result also supplies its scoped `delta>=4` bound for a
hypothetical bracket-one pair, and its affine-extension construction remains
a control against the stated fibration/canonical-divisor shortcut. Neither
result excludes existence of a bracket-one pair. The adapter does not show
that arbitrary source intersection generators would be an arbitrary
bracket-one pair on B2, and does not exclude arbitrary bracket-one pairs or
prove admission of the q=2 chart. A ring identification alone adds no source
exclusion.

## Freeze

Base: `117ed60745402fe6964669866bd2287c9da192d9`.

Exact input SHA-256:

```text
q2-weight-degree-family result       1ce4a975161b08eb80bb2569e1c3866236609b20357930b5b9d2f019cea4d297
q2-weight-degree-family review       fd32d58f3a68f01486d99a39a6ae7dc27f133e7ced3cb98ff95d7f8738dd2a8d
q2-exact-all-rows result             edacaacb6ede5f3c98411825a2b0579794eff5c9371cc2721e3a8cbe6db277c2
q2-exact-all-rows review             205e4437c2532196200f5068d7179512f46c22329954a2f9be952852ce986026
Danielewski proof                    37dd1f0410374a4a835d6bc1a53d1ffa80babf733675253d550825605c2a99f7
Danielewski review                   c3b18180ec098e4d5894d3c3bc9208a983278e4b8b20a324c413775f597307f4
unorthodox-ideas.md                  365f4040950f7d27c3f4b90614a23b3c158f378e01950d66146d8cf8a3e57d6e
surface-scope-crosswalk README       61ac761f2e27a520838b038aaee1f5cbc03a333f5905ea17e520e8ccb74d798e
```

MODE / RESULT: REPAIR / exact source-intersection equality proved for this
conditional chart. FIRST GAP: none in the intersection or ring identification;
actual admission remains separate. NEXT ACTION: controller decides whether
the scoped B2 adapter changes strategy. No state promotion is made here.
