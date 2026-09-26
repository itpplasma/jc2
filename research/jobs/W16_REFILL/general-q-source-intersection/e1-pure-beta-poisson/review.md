# Independent review: PASS WITH SCOPE

Reviewed against freeze base `5279953d1c9be48579ffd6098ef8a9e6c5ee6d49`.
The packet is an exact conditional Poisson calculation for the stated ring
presentation and source bracket. It proves no chart admission or source
restriction for a hypothetical Keller pair.

## Recomputed algebra

For every integer `q>=3`, put `sigma=(-1)^q`, `Z=XY^q`, and
`B=X(Z-sigma)` in `C[X,Y]` with `{X,Y}=1`. Leibniz gives

```text
{Y,Z}=-Y^q,
{Y,B}=-(Z-sigma)-XY^q=sigma-2Z,
{Z,B}=-qXY^(q-1)(Z-sigma)=-qY^(q-1)B.
```

The generators satisfy `F=Y^qB-Z(Z-sigma)=0`. Substitution of the three
brackets shows `{F,Y}={F,Z}={F,B}=0`; thus the bracket descends to the
quotient. The displayed polynomial bracket is a biderivation induced from
the source symplectic bracket, so it also satisfies Jacobi. For any
representative `f`, the values of `D_f={f,-}` on `(Y,Z,B)` are exactly

```text
Y^q f_Z+(2Z-sigma)f_B,
-Y^q f_Y+qY^(q-1)B f_B,
(sigma-2Z)f_Y-qY^(q-1)Bf_Z.
```

Because `F` is Casimir, replacing `f` by `f+FH` does not change the
derivation. These checks cover arbitrary ring elements, with no degree or
support restriction.

## Smoothness and degeneracy fibers

For `F=Y^qB-Z(Z-sigma)`, the partial derivatives are
`qY^(q-1)B`, `-(2Z-sigma)`, and `Y^q`. A common zero would have
`Y=0`, `Z=sigma/2`, where `F=1/4`; hence the hypersurface is smooth.
The 3-by-3 skew matrix has rank zero exactly when all three generator
brackets vanish, otherwise rank two. If `Y!=0`, `{Y,Z}=-Y^q` excludes
rank zero. If `Y=0`, the relation imposes `Z=0` or `Z=sigma`, with `B`
arbitrary, and `{Y,B}=sigma` or `-sigma`, respectively. Thus the
degeneracy locus is empty, including all special fibers.

More explicitly, on `Z=0` or `Z=sigma`, the equation reduces to
`Y^qB=0`. On the `Y=0` component the preceding `{Y,B}` values are
nonzero; on the `B=0` component with `Y!=0`, `{Y,Z}` is nonzero, and at
its `Y=0` endpoint `{Y,B}` is nonzero. At `Z=sigma/2`, the relation
forces `Y^qB=-1/4`; `Y` is nonzero, so `{Y,Z}` is nonzero even though
`{Y,B}=0` there. No vanishing of an individual bracket entry was mistaken
for tensor degeneracy.

## q=2 calibration and residual

At `q=2`, `sigma=1`; the reviewed B2 chart uses `x=Y`, `v=1-Z`,
`r=B`. It gives `x^2r=v(v-1)` and the transferred brackets
`{x,v}=x^2`, `{x,r}=2v-1`, `{v,r}=2xr`, matching
`q2-even-diagonal/b2-class-entry-diagonal/result.md`. Its `x=0` and
`v=1/2` checks agree as well.

The remaining statement is exactly unresolved for arbitrary `P,Q` in the
intersection ring: exclude or exhibit `{P,Q}=kappa` for `kappa!=0`, with
membership in the all-degree subring as specified by the pure-beta ring
result. In source coordinates this is the constant-Jacobian equation
`P_X Q_Y-P_Y Q_X=kappa`. The smooth, everywhere nondegenerate tensor gives
no bracket-one obstruction. The chart remains conditional; there is no
source/chart admission, bracket-one exclusion, W16 closure, or JC2 result.

## Verification record

Freeze hashes match `freeze.json`: candidate patch
`f943ee5e4b32ae284c8bc78b1afeaac1a7b49e4345cd8bc311b197741be7a01c`,
result `9f13235f23bac6d2339ef08c6474eb744ba5284e5d4f873edc46eb473c8b79ee`,
pure-beta ring input
`002b528d9f4aae3bcb4f51235881e76633f4171ad5f443bf7e6e0c39113807a3`,
and B2 calibration input
`509eb368fcf150846b02e48d0c5b5136dd14bad7c2110d207850e3a7f5a9deba`.
The packet contains no verification script; this review is a hand derivation
of its identities and fiber cases. No queue, PLAN, graph, or commit changes.
