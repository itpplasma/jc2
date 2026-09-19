# Lane F: bounded reverse reconstruction at the `Y_1` boundary

Status: `EXACT-COMPUTATION-SCOPED` discovery; no counterexample is claimed.

## Claim and source geometry

The source geometry is the explicit `a=1` member of the smooth affine
surface control in
`frontier-native-fiber-trace-20260919/02-finite-normalizer-and-surface-control.md`:

\[
 q=x,\qquad w=1+xy,\qquad r=y(1+xy),\qquad
 s=y\bigl(y(1+xy)-1\bigr).
\]

Its missing boundary line is `q=w=0, r=1`, parameterized by `s`.  The
boundary-compatible regular target-coordinate candidate is

\[
 P=q=x,\qquad Q=s=xy^3+y^2-y.
\]

It has the explicit escaping path

\[
 y=T,\qquad x=-T^{-1}+T^{-2}+tT^{-3},
\]

for which `(q,w,r,s) -> (0,0,1,t)` as `T -> infinity`, and in fact `s=t`
exactly.  Thus the candidate has the intended nonproper-value line `P=0`
and the boundary normalization is not merely a formal/local object.  The
generic-fiber polynomial is
`P*y^3+y^2-y-Q`, and the exact generic-ideal certificate computes degree 3.

## First impossible coefficient extension

Keep `P=q` and ask for a target coordinate `Q` of coordinate-degree at most
2 in `QQ[q,w,r,s]`.  The 15 monomials

`1, q, w, r, s, q^2, qw, qr, qs, w^2, wr, ws, r^2, rs, s^2`

span the complete bounded ansatz after pullback to `QQ[x,y]`.  Since
`J(q,Q)=Q_y`, the Keller equation with normalization `J=1` is `Q_y=1`.
The exact derivative coefficient matrix has rank 9, while the augmented
matrix for `Q_y=1` has rank 10.  Equivalently, every derivative in this
15-dimensional span satisfies

\[
 6c_{x^2y^4}-15c_{x^2y^3}+10c_{x^2y^2}+10c_{xy^2}
 -15c_{xy}+30c_1=0,
\]

where `c_m` is the coefficient of monomial `m`; the desired derivative 1
violates this identity by 30.  This is the first obstruction: the bounded
regular-coordinate extension cannot even satisfy the constant-Jacobian
equation, before any generic-degree or inverse test.

## Full pair-certifier result

The uncorrected boundary candidate was nevertheless passed to the complete
pair consumer.  The exact run was:

```text
python3 research/r30-general-polar-rules/118-reconstruction-lane/reconstruct_y1_boundary.py
```

It independently verifies generic degree 3 and then rejects the pair with

```text
Not a polynomial Keller pair: constant nonzero Jacobian required
```

The machine-readable output is printed by the script.  The script's own
Jacobian identity is
`J(P,Q)=3*x*y^2+2*y-1`, so this rejection is exact, not a resource limit.

## Scope boundary

This is a bounded reconstruction/control only.  The candidate is not a
polynomial Keller pair and is not a JC2 counterexample.  The result does not
exclude higher coordinate-degree extensions, a different choice of boundary
coordinate, or other finite-normalization surfaces.  No rational, local, or
boundary object has been promoted to a counterexample.
