# Algebraic-point collision certificate

## Scope

This is an exact rational collision for the decoded plane map induced by `φ₂`; it is not a noninvertibility claim about the native pair `(F,G)`. Its relevance to a bracket-one pair is conditional on such an admissible pair existing and the decoded map being the object under study.

## Instantiated certificate over Q

Use the native coordinates `(q,w,r)` and surface relation

`q² r = w(w−1)`.

For `D=1+x²y`, set

`φ₂(x,y)=(q,w,r)=(xD,D²,2y+x²y²)`.

The two rational points are `p=(1,0)` and `p′=(-1,-2)`. Direct evaluation gives:

| point | `D` | `q=xD` | `w=D²` | `r=2y+x²y²` |
|---|---:|---:|---:|---:|
| `p` | `1` | `1` | `1` | `0` |
| `p′` | `-1` | `1` | `1` | `0` |

Thus both map to `b=(1,1,0)`. The common value lies on the native surface since `q²r=1·0=0=w(w−1)`. The polynomial parametrization itself respects the relation: writing `s=x²y`, one has `D=1+s` and `r=y(2+s)`, so `q²r=x²D²y(2+s)=D²(D²−1)=w(w−1)`.

The source points are distinct: `x(p)−x(p′)=2`, with exact inverse witness `1/2` in `Q`. For the requested minimal-polynomial format, take `m(T)=T`, which is irreducible over `Q`, and represent every coordinate as a constant in `K=Q[T]/(T)≅Q`. This is a degree-one field presentation, not a nontrivial algebraic extension.

For every `F,G∈B₂`, evaluation at the shared point gives identical values. Hence the decoded polynomial plane map

`H(x,y)=((F∘φ₂)(x,y)/2, (G∘φ₂)(x,y))`

satisfies `H(p)=H(p′)=((F(b))/2,G(b))`. The first-coordinate division is exact over `Q` and preserves equality. Since `p≠p′`, `H` is not injective and therefore has no polynomial inverse. No degree, coefficient, or bracket condition on `F,G` is needed for this collision implication; if an admissible bracket-one pair exists, the implication applies to its decoded map as written.

## Verification boundary and nonclaims

All arithmetic above is exact over `Q`; there are no denominators or exceptional loci in the two evaluations. The collision certifies noninvertibility only for the decoded map `H`. It does not show that `(F,G)` itself is noninvertible, produce an admissible bracket-one pair, or establish that any candidate survives the package's exclusions. It also does not promote or settle any proof-graph node.

## Next distinct test

For any proposed bracket-one `F,G`, independently check native membership in `B₂`, the bracket-one condition, and the exact definition of its decoder. Then confirm that the decoded map is precisely `H` above (including the factor `1/2` and coordinate order). If so, the rational collision is an immediate exact negative witness for that decoded map; otherwise the candidate's decoder must be checked separately.
