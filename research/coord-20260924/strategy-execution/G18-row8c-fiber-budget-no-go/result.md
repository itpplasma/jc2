# G18: the full generic fibre is a too-expensive based frame

24 September 2026. **AUTHOR-PROOF; fresh independent review pending.**
This is a route no-go on an actual-source carrier, not an exclusion of row 8c.
No authoritative document was edited. Frozen inputs and hashes are in
`source-manifest.json` and `freeze.json`.

## Claim and exact carrier

Let `F=(P,Q):A^2 -> A^2` be a hypothetical actual plane Keller source in the
reviewed split first-free carrier: `t=xy`, `B=x^3 y^2=1+ts`, the exact
`(2,3)` pole pair and leading `P` coefficient `[s(s-1)]^2`, and the complete
active support has `P`-projection degree at least two in these same output
coordinates. Let `pi:Y -> A^2` be its actual finite normalizer, `D` its
complete reduced nonproper divisor, and `B_act` the union of all distinct
active image components. Keep every actual missing prime over every component.
Write `mu>1` for the source degree and `u` for the number of all
index-one missing primes in this same normalizer.

For `B_i` a distinct active component, put

```text
r_i = deg(P|B_i) >= 2,
w_i = support size of a positive generic meridian of B_i,
Delta_y = the reviewed nonnegative branch defect at each finite singular
          point y of B_act.
```

The reviewed saturated source identity is

```text
sum_i w_i + sum_y Delta_y = mu - 1 - u.                 (1)
```

The **complete** target-complement meridian frame in Section 1 below generates
the transitive action in one basepoint frame. If `T0` is the set of its
generic-fibre punctures on `B_act`, then `c_i=r_i` in the reviewed
multi-active local-core bound. In fact transitivity forces the strict reverse
inequality

```text
sum_i (r_i-1) w_i >= u + sum_y Delta_y + K,              (2)
```

where `K` is the total number of nontrivial permutation cycles in the images
of the active generic-fibre meridians. In particular `K>=2`. For distinct
split-prime images, the reviewed third-active-component application gives
`K>=6`; for coincident images, the two distinct `(e,f)=(3,1)` primes lie over
one active component and give `K>=4`.

Thus the full generic-fibre family can never satisfy the reviewed sufficient
condition

```text
sum_i (c_i-1) w_i <= sum_(y notin T0) Delta_y,          (3)
```

that would make the matched local groups leave a common fixed source sheet.
This retires the direct route “take every generic-fibre meridian and feed it
to the affordable multi-active-core criterion.” It does not retire a smaller
selected set with a proved connector correction, and it does not exclude an
actual row-8c source.

## 1. Complete based meridians for the full divisor

Use target coordinates `X=P`, `Y=Q`. Split the actual reduced divisor as

```text
D = D_fin union V,
V = union_(a in A) {X=a},
```

where `D_fin` is the union of its nonvertical irreducible components.

The actual-source interface gives each missing source-prime normalization
`A1` and a finite map onto its image component of `D`. For any component
`C` of `D`, nonproperness at its generic point supplies at least one such
prime over it. Factor that prime's finite map through the normalization
`C^nu`. The resulting finite surjection `A1 -> C^nu` forces `C^nu=A1`: by
Luroth its smooth completion is `P1`, and the finite extension `P1 -> Cbar`
has preimage of `Cbar minus C^nu` contained in the single source point at
infinity. Since the target complement is nonempty, it consists of one
point. Thus every component of the complete `D`, active or inactive, has
normalization `A1`. Each component of `D_fin` is finite over the `X`-line:
its normalization is `A^1` and its nonconstant polynomial restriction of
`P` is a finite map `A^1 -> A^1`. Its reduced equation is monic in `Y`
after constant scaling. The product equation of `D_fin` is therefore monic.
The vertical components in `V` are entire lines, not proper subcurves of a
line.

Choose `x0` outside the vertical values, the finite discriminant set of
the product equation, and all singular/intersection values. Choose `y0`
outside its roots and a noncrossing geometric arc system in the fibre
`X=x0` from `b=(x0,y0)` to one small positive circle at each point of
`D_fin intersect {X=x0}`. Choose it compatibly so that, after filling
inactive punctures, the active subfamily is still a geometric meridian
basis. For the `j`th point write the based
meridian

```text
gamma_j = alpha_j * m_j * alpha_j^(-1).                 (4)
```

There is one `gamma_j` for every generic puncture of every nonvertical
component, active or inactive. This includes all `r_i` punctures of each
active `B_i`, not one representative per component.

For each vertical line `{X=a}`, choose a small disk containing no other
vertical value and a large `Y=R` avoiding every nonvertical root over its
closure. Pick a path `delta_a` in `A^2 minus D` from `b` to `(a+epsilon,R)`
for a small `epsilon` in that disk. Let `m_a` be the loop
`(X,Y)=(a+epsilon*exp(2*pi*i*t),R)`, `0<=t<=1`, and set
`lambda_a=delta_a*m_a*delta_a^(-1)`. This records the based connector and
the positive lasso explicitly. Then

```text
{ gamma_j : j a nonvertical-divisor puncture } union
{ lambda_a : a in A }
```

generates `pi_1(A^2 minus D)`. To see this, remove the finite branch-value
set of the monic equation and the vertical values from the `X`-line. Over
that punctured line the complement is a bundle with punctured-line fibre,
so its group is generated by the chosen fibre meridians and lifts of base
lassos. A base lasso about a nonvertical branch value dies after restoring
that fibre: monicity bounds all roots on a compact disk, and a sufficiently
large constant `Y=R` gives a section over the disk. A lasso about a vertical
value cannot be filled and is represented by `lambda_a`. Van Kampen gives
the stated generating set. This is a generation statement, not a splitting
of the group.

The split projection gate makes every vertical component inactive. Its
generic meridian has only index-one local sheets and hence acts as the
identity on `Omega`. Every nonvertical inactive component likewise has only
index-one local sheets, so each of its `gamma_j` images is identity. This
does not remove those generators from the **full** complement: a vertical
inactive line can contribute a base-lasso generator, as the elementary
control `D=V(Y^2-X^3) union V(X)` shows. It only says these generators vanish
after applying the actual source monodromy representation.

The actual restriction over `A^2 minus D` is a connected finite etale cover
of degree `mu`, so its monodromy action is transitive. In the full-complement
generating set above, every `gamma_j` over an inactive nonvertical component
and every vertical-line lasso `lambda_a` acts as the identity: these
components have only index-one local branches, so their complete local
meridian action fixes every source-sheet label. Consequently the active
`gamma_j` alone generate the same transitive monodromy image. This argument
uses the full complement and does not fill a puncture or substitute a Q54
piece.

## 2. Pointwise action and both split-image cases

At a generic smooth point of `B_i`, each missing prime `M` above it with
normal index `e_M` and residue degree `f_M` supplies `f_M` disjoint
`e_M`-cycles to its positive meridian. Distinct actual primes are disjoint
source divisors, so their local cycle clusters are disjoint. All remaining
labels, including every index-one omitted prime and every point of the
saturated etale open over that point, are fixed pointwise. Thus

```text
w_i = sum_(M -> B_i, e_M>1) e_M f_M.
```

For (4), the local `e_M`-cycle clusters are transported to the common
basepoint by the specified arc `alpha_j`; `rho(gamma_j)` is exactly their
product and fixes the complement of those transported clusters pointwise.
This statement is per meridian and its own connector. It does not identify
the transported clusters at different generic punctures of the same curve.

The two forced split primes `M,N` remain distinct throughout:

- If their image components are distinct, each of the two corresponding
  active meridians contains at least one length-three cycle. By the reviewed
  distinct-image result, at least one third active component is also
  present. All three components have `r_i>=2`, so their generic-fibre
  meridians contribute at least six nontrivial cycles to `K`.
- If their image component is the same, its one generic meridian contains
  the two distinct length-three cycles supplied by `M,N`. Since `r_i>=2`,
  that component alone contributes at least four nontrivial cycles to `K`.

Every other active component appears in the same list and adds its actual
`r_i`, full `w_i`, and cycle count. Each index-one missing prime contributes
only fixed local sheet labels (with `f_M` one-cycles if its residue degree is
`f_M`) and remains counted once in `u` in (1). The
four-local-orbit nodal statement in G16 is not used here; that packet and its
source-global suffix remain conditional.

If `alpha_j` is compared with a separate component-tube connector `tau_j`
to the same local meridian, their exact based correction is the loop
`c_j=alpha_j*tau_j^(-1)` and

```text
gamma_j = c_j * (tau_j*m_j*tau_j^(-1)) * c_j^(-1).      (5)
```

Equation (5) is the actual connector correction, but the current row-8c
data do not give its word in a source-derived presentation or its action on
the independently transported tube cluster. To make a correction fix a
chosen cluster `S`, every factor `a b^epsilon a^(-1)` in its word must have
`rho(b)` fixing `rho(a)^(-1)(S)` pointwise. The reviewed six-sheet control
shows why normal generation and linking data do not establish that test.

## 3. Proof of the reverse multi-active cost

For a permutation `g`, let

```text
ind(g) = mu - number_of_cycles(g),
kappa(g) = number_of_nontrivial_cycles(g).
```

Fixed points are included in `number_of_cycles`. If `s(g)` is its support
size, then the exact cycle identity is

```text
s(g) = ind(g) + kappa(g).                              (6)
```

The images of all active `gamma_j` generate a transitive group. Decomposing
each cycle into transpositions gives the orbit-merging bound

```text
sum_(active j) ind(rho(gamma_j)) >= mu-1.               (7)
```

For `B_i`, the generic meridian has support `w_i` at each of its `r_i`
punctures, so its `r_i` fiber generators contribute total support `r_i w_i`.
Set

```text
K = sum_(active j) kappa(rho(gamma_j)).
```

Summing (6) and using (7) yields

```text
sum_i r_i w_i >= mu - 1 + K.
```

Subtract `sum_i w_i` and substitute (1):

```text
sum_i (r_i-1) w_i
  >= (mu-1+K) - sum_i w_i
  = u + sum_y Delta_y + K,
```

which is (2). At selected generic fibre points the local defect is zero,
so the right side of the reviewed affordable-generator condition (3) is
exactly `sum_y Delta_y`. Since `u>=0` and `K>=2`, condition (3) fails with
gap at least two, or at least four/six in the two split-image cases above.

This is the first impossible bridge for the generic-fibre route. It is not a
countermodel to the actual source hypotheses: it is a necessary inequality
for every actual source in the carrier. It shows that completing the list
of all fibre meridians and feeding that same list to the reviewed bound
cannot yield a contradiction. To use fewer local groups, one must prove
that the omitted fibre meridians lie in the selected based subgroup, or
prove their correction words pointwise trivial on every transported cluster.
Neither follows from normal generation, linking vectors, or the Q54
Q-side witness.

## 4. Control boundary and scope

The reviewed split-face application supplies both distinct actual primes
and, under the stated complete active-projection gate, their `(e,f)=(3,1)`
data. The reviewed distinct-image composition requires a third active
component in that case. The coincident-image branch is retained with both
primes in one generic meridian; G16's nodal local four-orbit package is
treated as conditional and is not used to promote it.

The reviewed same-prime nodal transport identifies the component-knot fibre
action on its transported cluster, not an arbitrary full-link or Q54 fibre.
The split weighted-loop control, under its additional nodality hypotheses,
rules out direct conjugacy of that common loop with either component fibre
when the two images are distinct. The
correction-word control refutes the inference from normal generation to
pointwise cluster triviality. The reviewed Q54 cable cover admits the
pinned `(23,15)` transport but does not supply complementary marked pieces
or an embedding in this actual source's full complement. None of those
controls supplies the missing smaller-set connector certificate.

**Exact route retired:** using the entire generic `P`-fibre meridian system
as `T0` in the reviewed multi-active affordable-core criterion.

**Still open:** a smaller `T0` with a source-derived generating presentation
and pointwise correction certificates; an actual source-to-Q54 marked map;
general row 8c; unrestricted JC2.

No finite computation or literature import is used. The proof is conditional
on the reviewed actual-source interface and split-face source hypotheses;
it does not construct a Keller pair or change any authoritative status.
