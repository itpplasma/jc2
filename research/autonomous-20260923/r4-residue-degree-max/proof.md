# The index-three residue geometry does not produce a collapsed fibre

23 September 2026. AUTHOR-PROOF, independent review pending. Owner:
`r4_residue_degree_max`. Base `15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5`.
No authority edit or Keller exclusion is claimed.

## Exact checkpoint and result

The reviewed index-three theorem leaves an actual missing component with
`e=3,f=2`: its residue polynomial is a square, its source normalizer is
smooth along that component, and its unique critical value selects a
target branch `(m,2m-1)`. Other singular target branches of types
`(m,2m+1)` and first exponent `2m-2` remain allowed.

The proposed positive adapter was:

> This residue geometry forces some polynomial target-coordinate fibre
> of the active image curve to be supported at one target point.

The following exact finite-map control disproves that implication from
the residue geometry alone. Its image has **no such fibre for any
nonconstant polynomial target function**, which also rules out arbitrary
polynomial target-coordinate changes. It is not an actual Keller source.
The original-plane adapter remains OPEN.

The prospective consumer is the Luna-reviewed collapsed-active-fibre
Theorem C. In a reducible active support that consumer additionally needs
the same collapsed target point for every active component.

## 1. A finite map with precisely the allowed residue geometry

On a smooth affine plane with coordinates `(a,b)`, put

```
F = ab,
G = -a^2/2 - ab^3 - ab^5/2 + b^6/6 + b^8/4 + b^10/10,
Q = -60G.
```

Direct differentiation gives

```
Jac(F,G) = (a-b^3-b^5)^2.
```

Thus the only critical component is the smooth affine line
`E={a=b^3+b^5}`, with normal index three. The map `(F,Q)` is finite:

```
6b^12+15b^10+10b^8-30F b^6-60F b^4+Q b^2-30F^2 = 0
```

makes `b` integral over `C[F,Q]`, and the defining equation for `Q`, whose
`a^2` coefficient is 30, then makes `a` integral. Its field degree is 12.
Indeed, over `C(F)`, substituting `a=F/b` expresses `Q` as a rational
function of `b` with coprime numerator and denominator of degrees 12 and
2. The numerator has nonzero constant term `30F^2`. The source is already
normal, so it is the full finite normalization of this extension.

On `E`, use `s=b^2`. The image is parametrized by

```
eta(s) = (p(s),q(s)),
p(s) = s^2+s^3,
q(s) = 80s^3+135s^4+54s^5.
```

The collision calculation below proves that `eta` is generically
injective, hence is the finite normalization of its image `D`. The
residue cover is exactly `b -> s=b^2`, with one critical point. Both
coordinate orders at `s=0` are respectively 2 and 3, giving the required
critical branch `(2,3)`.

The only other critical parameter of `eta` is `s=-2/3`, since

```
p' = s(2+3s),
q' = 30s^2(2+3s)(4+3s).
```

At `s=-2/3`, put `z=s+2/3` and `P=p(s)-p(-2/3)`. Then

```
P = -z^2+z^3,
q(s)-q(-2/3)+40P+45P^2 = -36z^5+45z^6.
```

So that branch is `(2,5)`, one of the expressly allowed noncritical
target branches in the reviewed C3 classification. It has two unramified
preimages on `E`. There are no other singular individual branches.

## 2. The complete normalization-fibre calculation

For different parameters `s,t`, set `U=s+t`, `V=st`. Dividing
`p(s)-p(t)` by `s-t` gives

```
V=U^2+U.
```

After this substitution, `(q(s)-q(t))/(s-t)` becomes

```
-U(3U+4)^2(6U+5).
```

The cases `U=0` and `U=-4/3` have discriminant `U^2-4V=0`, giving only
the diagonal critical parameters 0 and `-2/3`. The remaining case is

```
U=-5/6,  V=-5/36,
s,t = r_+,r_- = (-5 +/- 3sqrt(5))/12.
```

Both parameters map to `(5/216,125/432)`. They are regular parameters,
and their tangent determinant, in the order `(r_+,r_-)`, is
`-225sqrt(5)/32`, so this is one ordinary node. This calculation
exhausts all nontrivial fibres: each fibre is a singleton except this
one double fibre. In particular the two cusp images are distinct from
each other and from the node.

An independent elimination route, without the symmetric substitution,
gives the exact resultant

```
Res_t((p(s)-p(t))/(s-t), (q(s)-q(t))/(s-t))
    = s^2(3s+2)^4(36s^2+30s-5).
```

## 3. No polynomial target function has a collapsed fibre

Let `H(X,Y)` be any polynomial with nonconstant restriction
`h(s)=H(p(s),q(s))`, and let `c` be any complex number. By the chain
rule, `h'` vanishes at the two distinct parameters 0 and `-2/3`.

Suppose all zeros of `h-c` mapped to one point of `D`. The complete
normalization-fibre calculation leaves two possibilities.

* A singleton fibre: `h-c=C(s-r)^n`, for `C!=0,n>=1`. Its derivative
  cannot vanish at two distinct parameters.
* The node fibre: if both roots occur, write
  `h-c=C(s-r_+)^A(s-r_-)^B`, with `A,B>=1`. Outside these two roots its
  derivative has at most one zero, since its remaining factor is
  `A(s-r_-)+B(s-r_+)`. Neither cusp parameter is a node parameter,
  giving the same contradiction. If only one node parameter occurs,
  this reduces to the first case.

Therefore no such `H,c` exist. A polynomial target coordinate cannot
restrict constantly to `D`: otherwise the whole irreducible curve would
be a fibre of that coordinate, which is a smooth affine line, whereas
`D` has the two verified cusps. This proves the claimed failure for every
polynomial target-coordinate system, not merely the displayed projection.

The argument is the elementary derivative obstruction
`I_out(y)<=b_y-1` for a collapsed fibre: a polynomial with `b_y` distinct
roots has at most `b_y-1` critical points outside its root set, counted
with multiplicity. Here the node has two outside cusps, while every
singleton fibre leaves at least one other cusp outside it. This obstruction
is compatible with the residual HB branch gate; no novelty for that
general counting principle is claimed.

## 4. Exact source boundary and the remaining gap

The etale locus of this finite control is

```
A^2_(a,b) minus E = Spec C[b,a-b^3-b^5,(a-b^3-b^5)^(-1)],
```

which is `A1 x G_m`, with Euler characteristic zero and a nonconstant
unit. It is not the original plane. The exact component cost is
`6+2+2*2=12`, equal to the finite degree 12, rather than the original
plane's required `mu-1=11`. Thus the actual-plane budget correctly
rejects this map. Its purpose is solely to show that the C3 residue and
intrinsic branch data do not construct the missing target coordinate.

The first missing implication is an **additional original-plane
restriction** excluding such extra target cusps/collision patterns or
directly producing a collapsed polynomial target-coordinate fibre.
One critical value of the residue map does not mean one singular branch
of its image, nor one critical point of every target-coordinate
restriction. With a genuine collapsed active fibre supplied, the existing
reviewed Theorem C remains a valid contradiction. No R4, R5, R6 or R7
cell is closed here, and no finite-data result is promoted to JC2.

## Sources and exact check

The source hashes at the stated base are:

* `docs/cubic-ramification-and-residue-cover-bound.md`:
  `a35f88a044655dc693d8e5127b4dcdc28bef2e54f95b7fc598ac81756fc28a7f`.
* Its fresh Luna review `docs/audits/cubic-ramification-luna-20260923.md`:
  `fab03e23aafc0840d3d5a5d1900107b432b8980cc2264dc28f03751ed4b82818`.
* `research/connector-20260923/multi-active-fixed-core/collapsed-active-fibre.md`:
  `5685ff52ef539696a73a82f8091c32fd7df09715e6be5bfbae3e0909237a8989`.
* Its fresh Luna review `review-luna/collapsed-active-fibre.md`:
  `01aa4946c5aaf260c266eb4b3239c7e1434573edad52bf4c8c8e798171096627`.

Claude's `15837cbd` source-Bezout size work was inspected before this
handoff. It concerns row 8c and is not a premise of this calculation.

`timeout 120 python3 check.py` checks the full polynomial Jacobian,
integrality equation, normalization collisions by two elimination routes,
ordinary-node tangents, and the two cusp germs over exact characteristic
zero fields. The no-collapse conclusion is the universal derivative
argument above, not an enumeration of target coordinates. An initial
scratch diagnostic exited 1 after the node checks because it compared
a polynomial gcd with a particular scalar normalization; the persisted
check compares its monic normalization. This was a check assertion repair,
not a change to the mathematical control.
