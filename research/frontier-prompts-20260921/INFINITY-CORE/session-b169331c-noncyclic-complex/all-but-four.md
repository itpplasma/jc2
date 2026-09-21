# All-but-four extension by complex corridor isotopy

21 September 2026. **AUTHOR-PROOF; fresh independent review required.**
This strengthens the scoped family in `proof.md`. It does not close the
universal special-infinity producer or unrestricted JC2.

## EXACT TARGET

Keep the fixed six-sheet family

```text
P(s)     = s^4 - s^6
Q0(s)    = s^9 - (3/2)s^7 + (3/8)s^5 + (19/64)s^3 - (3/32)s
R(s)     = s^3 - 2s
Q_delta  = Q0 + delta R.
```

Define the four exceptional parameters

```text
E = {
  5/64,
  31/1728,
  -25/1728 + i sqrt(2)/54,
  -25/1728 - i sqrt(2)/54
}.
```

**Theorem AB4 (author).** For every complex `delta not in E`, the finite
birational image `C_delta` cannot be the complete reduced nonproper divisor
of an actual polynomial Keller map of field degree `mu > 1`.

No sign, reality, smallness or degree-bound hypothesis on `delta` remains.
The proof uses a complex base path and isotopy extension of finite puncture
configurations, not a straight strip. The four excluded parameters are exactly
the values where one of the three selected target points ceases to have a
single normalization preimage.

## 1. Finite birationality for every delta

Finiteness is immediate from the monic degree-six equation for the first
coordinate.

Suppose the function-field degree of the parametrization were `k > 1`.
The normalization of the image is an affine line and the finite map from the
parameter line to that normalization is a polynomial right factor `g(s)).
Thus `k` divides both coordinate degrees 6 and 9, so `k = 3`, and

```text
P = A o g,   deg(A)=2, deg(g)=3.
```

This is impossible. The critical divisor is

```text
P'(s) = -2 s^3 (3 s^2 - 2).
```

At `s=0`, `P` has local degree four. In a quadratic-after-cubic
composition this forces both maps to ramify there: `g` has local degree two
and `A` has local degree two at `g(0)`. After subtracting the critical
value, the cubic therefore has the form

```text
g(s) - g(0) = c s^2 (s-r),   c != 0, r != 0.
```

The other preimage `r` of the critical point of `A` is a simple critical
point of `P`. The other critical point of `g` is `2r/3`, also a simple
critical point of `P`. Hence the two nonzero critical points of `P` would
have ratio `2/3`. In reality they are `+sqrt(2/3)` and
`-sqrt(2/3)`, whose ratio is `-1`. Contradiction.

Therefore the parametrization is finite birational for every complex
`delta`.

## 2. The three selected local points and the exact exceptional set

Put

```text
a = sqrt(2/3),   c = 4/27.
```

The projection fibres at the two critical values are

```text
P(s)=0:
  s=0 with multiplicity 4, and s=+1,-1;

P(s)=c:
  P(s)-c = -(3s^2-2)^2 (3s^2+1) / 27,
  so s=+a,-a have multiplicity 2 and s=+i/sqrt(3),-i/sqrt(3) are simple.
```

At `P=0`,

```text
Q_delta(0)  = 0,
Q_delta(1)  =  5/64 - delta,
Q_delta(-1) = -5/64 + delta.
```

Thus the central point

```text
y0 = (0,0)
```

has exactly one normalization preimage iff

```text
delta != 5/64.                                         (2.1)
```

At `P=c`, exact reduction gives

```text
Q_delta(s) = s [31/1296 - (4/3)delta]       modulo 3s^2-2,
Q_delta(s) = s [-431/5184 - (7/3)delta]     modulo 3s^2+1.
```

Hence the four ordinate values are

```text
Y_cusp+  =  sqrt(6) (31 - 1728 delta) / 3888
Y_cusp-  = -Y_cusp+

Y_other+ =  i sqrt(3) (-12096 delta - 431) / 15552
Y_other- = -Y_other+.
```

Pairwise equality involving at least one selected cusp occurs exactly at

```text
delta = 31/1728,
delta = -25/1728 + i sqrt(2)/54,
delta = -25/1728 - i sqrt(2)/54.                       (2.2)
```

The equality `Y_other+ = Y_other-` occurs at
`delta=-431/12096`; it is harmless because it involves only the two
central nonselected endpoint sheets and is separated from both cusp images.

Therefore, for `delta not in E`, the three target points

```text
y0, y+, y-
```

corresponding to `s=0,+a,-a` are distinct unibranch values, each with one
normalization preimage. Their analytic type is irrelevant. In particular the
central wall `delta=-3/64` and any higher endpoint cusp degeneration are
allowed.

## 3. A topological disk-transport lemma

Let `z_1(t),...,z_n(t)` be a continuous ordered family of distinct points in
the complex plane for `t in [0,1]`. Let `I` be a fixed subset of the
labels. If a closed embedded disk `D_0` contains exactly the points with
labels in `I`, then there is a continuous family of embedded disks `D_t`
containing exactly those same labels.

Proof. Choose disjoint moving small disks around the points and local vector
fields carrying each centre with its prescribed velocity. A partition of
unity gives a compactly supported time-dependent vector field on the plane;
its flow is an ambient isotopy carrying the entire ordered configuration.
Apply the flow to `D_0`. Piecewise-smooth paths are handled by subdivision.

The same construction, by compactness, extends over a sufficiently thin
simply connected neighborhood of the parameter path. Its disk boundaries
stay disjoint from the curve.

A useful endpoint refinement is also elementary. Two simple closed curves in
a punctured plane which enclose exactly the same labelled subset are isotopic
relative to all punctures. Consequently the final disk can be adjusted,
without changing its enclosed labels, to meet prescribed pair-disks in
one-puncture overlap disks.

## 4. The four-sheet hub corridor for arbitrary nonexceptional delta

For real `0 < x < c`, the six roots of `P(s)=x` can be labelled

```text
-u(x), +u(x), -v(x), +v(x), -i b(x), +i b(x)
```

with

```text
0 < u(x) < a < v(x) < 1,   b(x) > 0.
```

Call

```text
central labels = {-u,+u,-ib,+ib}
outer labels   = {-v,+v}.
```

Near `x=0`, the four central ordinates tend to `Q_delta(0)=0`, whereas the
outer ordinates tend to `+/- (5/64-delta)`. By (2.1), a small vertical disk
contains exactly the four central punctures.

The affine curve has finitely many singular points. Choose a path
`gamma` in the complex x-plane from a small positive `x0` to a point
`x1<c` very close to `c`, obtained from the real interval by small
detours around the finitely many x-coordinates of intervening singular
points. The detours avoid `0` and `c`.

Along `gamma` the projection polynomial `P` is unramified and all six
curve punctures are distinct. A small detour around a curve singular value
does not permute the roots of `P(s)=x`, because that value is not a
critical value of `P`. Thus the central labels arriving near `c` are
still

```text
-u,+u,-ib,+ib,
```

and the outer labels are `-v,+v`.

Apply the disk-transport lemma to the ordered six punctures
`Q_delta(s_j(x))`. Glue the transported corridor to the small local
four-sheet region at `x=0`. A thin simply connected neighborhood `W` of
this path carries a vertical disk bundle `D_x` whose curve intersection is
proper of degree four. At `x=0` all four local sheets belong to the single
unibranch point `y0`.

The group-valued hub lemma from `proof.md` therefore gives

```text
image pi_1(E - C_delta) = K0,                           (4.1)
```

where `K0` is the actual local group at `y0`, with the connector used by
the source retained-set consumer. No cyclicity is assumed.

## 5. The two endpoint caps

For `delta not in E`, Section 2 says that the target points `y+` and
`y-` at `x=c` are isolated from every other point of that projection
fibre and from each other. Choose disjoint local balls about them.

For `x1` sufficiently close to `c`, their vertical slices are disjoint
two-puncture disks containing respectively

```text
(+u,+v) and (-u,-v).
```

Modify the final central disk, by the relative-puncture isotopy in Section 3,
so that each endpoint disk overlaps it in one disk containing only the
corresponding inner puncture `+u` or `-u`. The endpoint disks are otherwise
disjoint and

```text
D union E+ union E-
```

is a disk containing all six punctures.

Choose the endpoint stems through these overlap disks. Choose the actual
source connectors by following the central normalization branches inside the
hub corridor to the two endpoint balls, with the small detours already built
into `gamma`. Both connectors lie in the same actual normal tube.

The comparison between a fibre stem and its source-tube connector is a loop
inside `E-C_delta`. By (4.1) it lies in `K0`. Therefore the subgroup
identity proved in `proof.md` applies:

```text
< K0, K+, K- > is unchanged by these connector replacements.  (5.1)
```

Van Kampen on the three punctured disks shows that their image contains the
whole six-puncture fibre group. The monic fixed-polynomial affine
fibre-surjection then gives

```text
pi_1(C^2 - C_delta) = < K0, K+, K- >.                   (5.2)
```

This is ordinary subgroup generation, not normal generation.

## 6. Original-source contradiction

Use the same actual normal-tube connectors in the original Keller sheet
carrier. Let `R` be the common retained set, `|R|=d`. For any finite set
of selected unibranch values, the reviewed C31/C126 inequality and original
source Euler identity, together with the reviewed tube transport, give

```text
sum_i | R intersect Fix(K_i) | >= (k-1)d + 1.
```

For `k=3`, the elementary union bound yields

```text
| R intersect Fix(K0) intersect Fix(K+) intersect Fix(K-) | >= 1.  (6.1)
```

All other finite singularities contribute only nonpositive brackets to the
Euler identity, so no node-only or ordinary-profile assumption is used here.

Equation (5.2) says these same three local groups generate the global
complement action. Equation (6.1) gives a sheet fixed by that generated
action. The actual complement cover is connected and hence transitive.
For `mu>1` this is impossible.

This proves Theorem AB4.

## 7. Why the four parameters are a genuine boundary of this proof

At `delta=5/64`, the central image `y0` also has normalization preimages
`s=+1,-1`; the four-sheet hub is not an isolated local point.

At `delta=31/1728`, the two selected endpoint branches `s=+a,-a` have the
same target image.

At

```text
delta = -25/1728 +/- i sqrt(2)/54
```

each selected endpoint cusp shares its image with one of the two remaining
`P=c` branches.

Thus the failure at all four values is not a bad choice of real strip or
base path. One of the selected points is intrinsically multibranch, so the
unibranch source consumer used in Section 6 no longer applies literally.
A different local-core/source-budget argument is required there.

The collision `delta=-431/12096` between the two nonselected endpoint
branches is **not** exceptional for the theorem: it may be placed outside the
two endpoint balls and does not alter any selected unibranch value.

## 8. Evidence boundary and residual

The companion exact checker verifies the critical fibres, all pairwise
endpoint collision parameters, the harmless nonselected collision and the
degree-three decomposition obstruction. It does not certify the ambient
isotopy, the disk-bundle extension, van Kampen, the imported source
interfaces or universal JC2.

After this theorem, this entire one-complex-parameter six-sheet family is
removed except the four explicit multibranch parameters in `E`.

The **universal** special-infinity residual remains much larger: arbitrary
`N=m'r`, arbitrary coefficient spaces, torsion/48 heavy finite-singularity
cases and the `nu_1=0` tail residual are not reduced to this family.
