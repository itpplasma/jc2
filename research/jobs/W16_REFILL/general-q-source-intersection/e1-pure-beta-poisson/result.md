# Source Poisson structure for the pure-beta intersection

26 September 2026. Conditional on the exact chart shape
`X=w^q`, `Y=w^(-(q+1))(c-w^q)`, with `q>=3`, put
`sigma=(-1)^q`, `Z=XY^q`, `B=X(Z-sigma)`, and
`A=C[Y,Z,B]/(Y^q B-Z(Z-sigma))`. The ring equality
`A=C[X,Y] intersect C[u,c]` is the separately reviewed sibling result.
This packet equips that ring with the bracket induced by the *source* bracket
`{X,Y}=1`. It does not put a Poisson bracket on the cover by declaring
`{u,c}=1`: `K_source=C(X,Y)` is properly contained in
`K_cover=C(w,c)`, of degree `q`.

## Generator brackets and tensor

Using `Z=XY^q` and `B=X(Z-sigma)`, Leibniz gives

```text
{Y,Z} = -Y^q,
{Y,B} = sigma-2Z,
{Z,B} = -q Y^(q-1) B.                         (2)
```

For example, `{Z,B}={Z,X}(Z-sigma)` and
`{Z,X}=-qXY^(q-1)`, so the last expression is polynomial in `A`.
The defining equation `F=Y^qB-Z(Z-sigma)` is a Casimir under these
brackets, so (2) defines a Poisson bracket on the hypersurface. In the
coordinate order `(Y,Z,B)`, its bivector matrix is

```text
       [  0       -Y^q             sigma-2Z       ]
pi  =  [  Y^q      0              -qY^(q-1)B     ].
       [  2Z-sigma qY^(q-1)B       0              ]
```

Equivalently, for polynomial representatives `f,g in C[Y,Z,B]`,

```text
{f,g} = -Y^q(f_Y g_Z-f_Z g_Y)
       +(sigma-2Z)(f_Y g_B-f_B g_Y)
       -qY^(q-1)B(f_Z g_B-f_B g_Z).             (3)
```

This descends modulo `F`, since `{F,Y}={F,Z}={F,B}=0`.

## Smoothness and all degeneracy loci

The surface is smooth: the three partials of `F` are
`qY^(q-1)B`, `- (2Z-sigma)`, and `Y^q`; their simultaneous vanishing
would force `Y=0`, `Z=sigma/2`, where `F=1/4`, not zero.

There are no degeneracy points of `pi`. If `Y!=0`, then `{Y,Z}=-Y^q`
is nonzero. If `Y=0`, the surface equation forces `Z=0` or `Z=sigma`, and
`{Y,B}=sigma` or `-sigma`, respectively, is nonzero. Thus the Poisson
tensor has rank two everywhere; its degeneracy locus is empty.

The special fibers make the checks explicit:

* On `Y=0`, the only possible `Z` values are `0,sigma`; `B` is arbitrary,
  and `{Y,B}=sigma,-sigma` on these two lines.
* On either fiber `Z=0` or `Z=sigma`, the equation is `Y^qB=0`. Its
  components are `Y=0` and `B=0`. The first has the nonzero bracket just
  listed; on the second, every point with `Y!=0` has `{Y,Z}=-Y^q != 0`,
  and its endpoint `Y=0` has `{Y,B}=+/-sigma != 0`.
* On the coefficient-zero fiber `Z=sigma/2`, the equation gives
  `Y^qB=-1/4`, so `Y,B` are nonzero and `{Y,Z}` and `{Z,B}` are nonzero.
  Vanishing of the middle entry `{Y,B}` therefore creates no degeneracy.

## Hamiltonian derivations

For `f in A`, use any polynomial representative and define
`D_f(g)={f,g}`. Its values on generators, hence the exact derivation, are

```text
D_f(Y) =  Y^q f_Z + (2Z-sigma) f_B,
D_f(Z) = -Y^q f_Y + qY^(q-1)B f_B,
D_f(B) = (sigma-2Z) f_Y - qY^(q-1)B f_Z.     (4)
```

The right sides satisfy `D_f(F)=0` and are independent of the chosen
representative of `f` modulo `F`. Formula (4) records Hamiltonians for
arbitrary elements, with no support restriction.

## q=2 B2 calibration

At `q=2`, `sigma=1`. In the calibrated B2 coordinates
`x=Y`, `v=1-Z`, `r=B`, the relation becomes `x^2 r=v(v-1)`, and (2)
becomes

```text
{x,v}=x^2,       {x,r}=2v-1,       {v,r}=2xr.
```

This matches the source-coordinate transfer in
`research/jobs/W16_REFILL/q2-even-diagonal/b2-class-entry-diagonal/result.md`.
On `x=0`, the relation forces `v=0` or `1`, and `{x,r}=-1` or `1`;
on `v=1/2`, `x^2r=-1/4`, so `{x,v}` is nonzero. These checks agree with
the empty degeneracy locus above. The coordinates `u,c` remain cover
coordinates, not a second source Darboux pair.

## Exact boundary of a bracket-one obstruction

For arbitrary `P,Q in A`, (3) is the full ring-local formula. The exact
all-degree test for which source polynomials lie in `A` can also be kept in
view: write `H=sum h_(a,j)X^aY^j`, group by `nu=qa-j`, and set
`C_nu(t)=sum_(qa-j=nu) h_(a,j)t^j`. Then `H in A` exactly when
`(t+1)^ceil(nu/q)` divides `C_nu(t)` for each `nu>0`; there is no condition
for `nu<=0`. This retains arbitrary weight cancellations. In the source
polynomial ring (3) is exactly
`{P,Q}=P_X Q_Y-P_Y Q_X`. Therefore a hypothetical
`{P,Q}=lambda in C^*` is a two-variable Keller map `(P,Q)` with constant
Jacobian `lambda`. Also `A` is proper in `C[X,Y]`: for instance
`X=Z/Y^q` is not in `A` (equivalently, `X` is not regular in the chart
`C[u,c]`). If the two-variable Jacobian conjecture holds, `(P,Q)` is an
automorphism and hence `C[P,Q]=C[X,Y]`, contradicting
`C[P,Q] subset A`. Conversely, any such pair in `A` would be a
counterexample to that conjecture. The exact residual for this capsule is
thus the restricted Keller statement: prove that no arbitrary pair satisfying
the all-degree membership criterion for `A` has constant nonzero source
Jacobian, or exhibit such a pair.

The generator tensor calculus does not close this residual. It shows the
bracket is everywhere symplectic, including every special fiber, and so
supplies no rank-drop or common-zero obstruction. Formula (3) for arbitrary
representatives is precisely the constant-Jacobian equation; solving it
inside the all-degree subring `A` is the remaining Keller-type endgame.
No fixed-layer, halfspace, or generator-only ansatz has been imposed.

No chart admission, arbitrary bracket-one exclusion, W16 conclusion, or JC2
conclusion is proved here.
