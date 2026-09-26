# Arbitrary R2 lifts reduce E2 to a rational exactness test

## Result and scope

For the fixed profile `r=s^3(s-1)`, `A_0=r^2`, `B_0=r^3`,
`(h,k)=(2,3)`, I parameterize every polynomial lift of the arbitrary
first-layer power row and rewrite its next Jacobian equation exactly. This
gives a family-wide E2 solvability criterion, while leaving its compatibility
with both content endpoints and all later rows unresolved. It does not decide
whether a full `Pi!=1` array exists. The `Pi=1` boundary remains separate.

## All polynomial R2 lifts

Put `A_1=f`; the first power row is `B_1=3rf/2`. The second power row is

```text
2r B_2-3r^2 A_2=3f^2/4.
```

Therefore every polynomial solution, and only such a solution, has the form

```text
f=s^2(s-1)g,            g in C[s],
A_2 arbitrary in C[s],
B_2=3r A_2/2+3f^2/(8r).
```

Indeed polynomiality of `B_2` is equivalent to `r | f^2`. Since
`r=s^3(s-1)`, this is exactly `s^2(s-1) | f`; after that condition,
the displayed expression is polynomial. Thus R2 leaves two unrestricted
polynomial parameters `g,A_2` before E2, and its endpoint zero conditions
are automatically compatible with a P endpoint at zero or a Q endpoint at
one.

## First literal H rows on the full R2 family

The first nontrivial top rows of literal membership impose a coupled global
constraint on `f`, even before choosing `A_2`. With `A_0=r^2`, `B_0=r^3`,
`A_1=f`, and `B_1=3rf/2`, the rows `H^P_3,H^Q_5` are equivalent to

```text
U=s^2*f-4*r^2,       deg(U)<=11,
(3/2)*r*U=s^2*B_1-6*r^3,   deg((3/2)*r*U)<=13.
```

Since `deg(r)=4`, the second bound sharpens the first to `deg(U)<=9` (or
`U=0`). Conversely these two top rows are exactly satisfied when that bound
holds; the lower H rows remain additional equations involving `A_2,B_2` and
later coefficients. The R2 divisibility `f=s^2(s-1)g` remains in force.

At a P endpoint `s=0`, the fibre requires `f(0)=f'(0)=0`; at a Q endpoint
`s=1`, it requires `f(1)=0`. These conditions are compatible with the
membership/R2 family: for instance `f=4r^2/s^2` gives `U=0` and vanishes to
order four at zero and order two at one. Thus the first literal rows sharpen
the free first layer, but do not eliminate either endpoint.

## Exact E2 criterion for this family

For any such lift, the exact next Jacobian row is

```text
2(r^2)'G_2-4r^2G_2'
 +3(f'G_1-fG_1')+4A_2'G_0-2A_2G_0'=2kappa B_1.
```

Using `G_0=c_0r^2` and
`2(r^2)'G_2-4r^2G_2'=-4r^3(G_2/r)'`, this is equivalent in
`C(s)` to

```text
(G_2/r)' = T(s)/(4r^3),
T=3(f'G_1-fG_1')+4c_0(A_2'r^2-A_2(r^2)')-2kappa B_1.
```

Consequently an arbitrary R2 lift extends through E2 with polynomial `G_2`
if and only if the rational differential
`T(s) ds/(4r^3)` has a rational primitive `H` for which `rH` is polynomial;
the additive constant in `H` is immaterial because it contributes a
polynomial multiple of `r`. This is an exact criterion, including the
possible poles at both roots of `r`; checking only endpoint values of E2
would miss those principal parts. It does not by itself impose the other
power rows, later Jacobian rows, or literal `H` membership.

For a P-content endpoint `a`, the full fibre conditions require
`f(a)=f'(a)=0`; for a Q-content endpoint `b`, they require `f(b)=0`.
These follow from the R2 divisibility at `a=0` and `b=1`, respectively.
The E2 exactness criterion still depends on the E1-determined `G_1` and the
free `A_2`, so it neither excludes those endpoints nor constructs an
E2-compatible family with them. The fixed-representative E2 exclusion in
`../result.md` is not extended by this calculation.

## First unresolved implication

The next decisive step is to combine the E1 restrictions on `G_1` with the
principal-part conditions for `T ds/(4r^3)` while imposing both endpoint
specializations and every literal membership row on the same arrays. No
family-wide residue obstruction or polynomial primitive satisfying these
conditions is established here. In particular, no full same-pair extension
with `kappa!=0` is exhibited, and no such extension is ruled out. Keep
`Pi=1` explicit: it has no endpoint rows, and this E2 criterion remains only
a coefficient equation there.
