# W16 actual multi-prime overlap: normalizer-level no-go and exact source patch

25 September 2026. Scoped conditional result for one hypothetical source with at
least two distinct actual missing primes. It identifies the common open of the
reviewed partial normalizers, locates the boundary points they omit, and states
exactly when a chart transition can be written. It does not assert existence of
a noninvertible Keller source or a W16 exclusion.

## Actual common open in the finite normalizer

Fix one hypothetical Keller source `X=Spec(S)=A2`, `S=C[x,y]`, with finite
normalizer `Y=Spec(A)` in `K_source=Frac(S)`. Let its distinct actual boundary
primes be `M_1,...,M_r`, and use the reviewed one-prime opens
`V_i=X union M_i` from BGV Corollary 11.4. Each `V_i` is open in `Y`.

For distinct `i,j`, the curves `M_i,M_j` are disjoint. Indeed, if `p` belonged
to both, the generic point of the irreducible curve `M_j` lies outside `V_i`,
whereas `p` belongs to `V_i`. The complement `Y\\V_i` would then contain the
dense subset `M_j\\M_i` but omit its closure point `p`, contradicting that
`V_i` is open. Therefore the actual common open is exactly

```text
V_i intersect V_j = X.
```

This gives a genuine common open in `Y`, not a parameter-space guess. Its local
rings are the original smooth source local rings
`O_(Y,p)=S_p` for `p in X`. A boundary point `p in M_i` is omitted from every
`V_j` with `j != i`; in particular it is not in this common open. The actual
normalizer local ring there is `O_(Y,p)=A_p`. If `p` is singular, the reviewed
singular adapter says it is the unique quotient point on `V_i`, of type
`1/g_i(1,-e_i)`; equivalently its completed local ring is the invariant ring
`C[[u_i,c_i]]^{mu_(g_i)}` for the action
`(u_i,c_i) -> (epsilon*u_i, epsilon^(-e_i)*c_i)`. Here
`g_i | q_i`, `gcd(g_i,e_i)=1`, and the point is represented upstairs by
`(u_i,c_i)=(0,0)`. Every other point of `M_i` is smooth on `Y`, so its
completed local ring is `C[[r,s]]`. These omitted boundary local rings belong
to the actual `Y`; they are not recovered by restricting the common open `X`.

The single affine chart `A2_(c_i,u_i)` still omits the retained-source divisor
`s_i=0`. Its companion `w_i`-patch is needed to cover all of `X` in the
Kummer construction. Thus even the common normalizer open `X` is not the
intersection of the two displayed affine chart patches.

## Actual source-frame transition when both q values are one

For `q_i=q_j=1`, both chart fields are `K_source`. Because the frames are
actual polynomial coordinate systems on the same source, there is a unique
source automorphism

```text
s_j = X_ij(s_i,t_i),     t_j = Y_ij(s_i,t_i),
(X_ij,Y_ij) in Aut_C(A2).
```

This automorphism is required data; chart parameters `(e_i,beta_i)` and
`(e_j,beta_j)` do not determine it. On chart `i`,

```text
s_i = 1/u_i,
t_i = u_i^(n_i)*(c_i-beta_i(1/u_i)),
X_i = X_ij(1/u_i, u_i^(n_i)*(c_i-beta_i(1/u_i))),
Y_i = Y_ij(1/u_i, u_i^(n_i)*(c_i-beta_i(1/u_i))),
u_j = 1/X_i,
c_j = X_i^(n_j)*Y_i + beta_j(X_i).
```

These are the actual rational chart-frame transition and its denominators,
not a transition selected from equal-looking chart parameters. On the chart
patch intersection, which is only `D_X(s_i*s_j)`, it gives

```text
C[u_i,u_i^(-1),c_i,X_i^(-1)]
 = S[s_i^(-1), X_ij(s_i,t_i)^(-1)].
```
The inverse is obtained by substituting the inverse source automorphism
`(X_ij,Y_ij)^(-1)`. The companion patches extend this identification over
`s_i=0` or `s_j=0`; the extension is the identity on the common source `X`,
written in the two actual coordinate frames. The transition says nothing about
boundary points in `M_i` or `M_j`, since these are outside `X` and the two
partial normalizers have no common boundary points.

## Unequal q: compatible Kummer fields, but no normalizer chart gluing

For each actual frame let `w_a^(q_a)=s_a` and `u_a=w_a^(-1)`. In a fixed
algebraic closure `Omega` of `K_source`, choose roots `w_i,w_j`; this gives
compatible `K_source`-embeddings

```text
K_i=K_source(w_i) -> Omega,
K_j=K_source(w_j) -> Omega,
E=K_source(w_i,w_j) subset Omega.
```
On `X^o=D_X(s_i*s_j)`, these define the joint finite etale Kummer cover
obtained by normalizing in `E`. Its monodromy is the image of

```text
pi_1(X^o) -> mu_(q_i) x mu_(q_j),
 gamma |-> (monodromy of s_i^(1/q_i) along gamma,
           monodromy of s_j^(1/q_j) along gamma).
```
The image, rather than a presumed product, retains any relation between the
two actual source divisors. This supplies compatible field embeddings and the
right monodromy datum for a possible comparison of the auxiliary covers.

It does **not** supply an open chart transition in `Y` if either `q_i>1` or
`q_j>1`. Every nonempty open subset of the integral normalizer `Y` has function
field `K_source`; a q-chart with `q>1` has function field
`K_source(w_a)` of degree `q_a` over `K_source`. Hence that chart cannot be an
open subset of `Y`, and the compositum `E` cannot be the function field of a
common open of `Y` either. This is a field-degree obstruction, independent of
whether `q_i=q_j` or `q_i != q_j`. In particular, choosing roots in `Omega`
prevents an invalid same-field identification but does not identify local rings
at the omitted boundary points or turn either cover into the finite normalizer.
A genuine cover-to-cover gluing would additionally require the actual
normalization of the fiber product over `X^o`, its chosen component, the
pullbacks of both chart transition denominators, and local maps at the quotient
points. None is specified by per-prime admission.

## Exact scope and first missing datum

For any actual pair of distinct missing primes, the partial-normalizer common
open is `X`, with source local rings; the singular or smooth local rings on the
omitted boundary are those of `A_p` described above. If both q values are one,
the transition on the displayed chart patches is explicit once the actual
source automorphism `(X_ij,Y_ij)` is supplied. If a q exceeds one, Kummer
embeddings and monodromy can be chosen as above, but there is no same-field
transition making those covers open subsets of `Y`.

What remains unavailable from the reviewed per-prime admission is the actual
polynomial automorphism between any selected pair of admitted frames (and, for
cover gluing, the actual fiber-product component and its local maps). Therefore
there is no unconditional explicit pairwise formula in the frame coefficients,
and no chart-derived regularity test at omitted points. The exact first gap is
this missing cross-prime map, not existence of a common open: the latter is
already `X` by the one-prime open theorem.

## Inputs and scope provenance

This argument uses the reviewed source-chart partition, the singular-point
accounting, and the q=1 overlap criterion listed in `freeze.json`. The local
ring description uses only the cyclic quotient type in the reviewed singular
adapter. No new external theorem, computation, or source transfer is claimed.
