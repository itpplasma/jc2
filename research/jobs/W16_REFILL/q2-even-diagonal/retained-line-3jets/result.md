# The actual source-line three-jet image is unrestricted

25 September 2026. This packet treats the conditional pure `q=2,e=1,beta=w^2`
even diagonal, and only the actual source line `L0`. It computes the coefficient
maps through `Y^2`, gives a same-element three-jet countermodel for a proposed
line-jet incompatibility, and records what the injectivity test does not prove.
It does not construct a full Keller pair or admit a chart.

## Local ring and restriction maps

Use the exact intersection presentation and source embedding

```text
I=C[Y,Z,B]/(Y^2 B-Z(Z-1)),  Z=XY^2,  B=X(Z-1).
```

The source line `Y=0` maps to `L0=(Y,Z)` with `B=-X`. The other component
`L1=(Y,Z-1)` is normalizer-only: `Z=XY^2` makes `Z=0` at every source point
with `Y=0`.

Complete `I` along the line ideal `(Y,Z)`. The equation has a unique
formal solution on this branch,

```text
Z=z0(Y,B)=(1-sqrt(1+4Y^2 B))/2 = -B Y^2+B^2Y^4-2B^3Y^6+... .
```

Thus this completed ring is `C[B][[Y]]`. For `r=1,2,3`, the restriction
map to order `r-1` is

```text
rho_r: widehat(I)_(Y,Z) -> C[B][Y]/(Y^r),  F -> F(Y,z0(Y,B),B) mod Y^r.
```

Every map is surjective: `f0(B)+Y f1(B)+...+Y^(r-1) f_(r-1)(B)` is already
an element of `I` and maps to the arbitrary prescribed jet. In particular,
writing the coefficients as `(c0,c1,c2)`, the three-map image is exactly
`C[B]^3`. In ambient representative notation its terms through order two are
`F(Y,z0,B)=F(0,0,B)+Y F_Y(0,0,B)+Y^2(F_YY(0,0,B)/2-B F_Z(0,0,B)) mod Y^3`;
the apparent relation on the third coefficient imposes no restriction because
`F` can include an arbitrary `Y^2 g(B)` summand.

This is a local statement at `L0`, not a simultaneous prescription on `L1`.
The full source and cover fields remain `C(X,Y)=C(w^2,Y)` and `C(w,Y)`,
respectively, with the former a proper subfield of the latter.

## Couple the same three-jets to the diagonal and `J_source=kappa`

Take even `d>=4`, coprime `h,k>=2`, and set `m=dh/2`, `n=dk/2`.
Choose `tau` transcendental over `Q`, and put

```text
f(T)=m T^(m-1)+1,       g(T)=n T^(n-1)+tau.
```
These are coprime: roots of `f` are algebraic over `Q`, whereas `g` cannot
vanish at such a root. Choose Bezout polynomials `U,V` with
`U g-f V=1` and `deg U<=m-2`, `deg V<=n-2`.

For any nonzero prescribed `kappa`, define the *same two elements* of `I`

```text
P=B^m+B+kappa Y(1-2Z)U(B),
Q=B^n+tau B+kappa Y(1-2Z)V(B).
```
Under the source substitution, `B=X^2Y^2-X`; the displayed `B^m,B^n`
terms have unique highest source `Y` terms `X^(2m)Y^(2m)` and
`X^(2n)Y^(2n)`. The other terms have strictly smaller `Y`-degree (at most
`2m-1`, respectively `2n-1`). Hence the diagonal terminal data are
`p=dh`, `s=dk`, `rho=X^d`, `R=d`, `G=d>=4`, with leading constants one.

At `L0`, the local expansion `Z=-BY^2+O(Y^4)` gives the actual three-jets
(modulo `Y^3`)

```text
P = (B^m+B) + kappa Y U(B) + 0*Y^2,
Q = (B^n+tau B) + kappa Y V(B) + 0*Y^2.
```
They come from these same elements of `I`; no independent boundary data are
being glued. Since `B=-X` along `Y=0`, differentiating in source coordinates
(or using `{Y,B}=1-2Z`) gives

```text
J_source(P,Q)|_(Y=0)
 = kappa*(U(B)g(B)-f(B)V(B)) = kappa.
```
Thus the three restriction maps and the nonzero source-line Jacobian condition
are compatible for every requested diagonal arithmetic profile. This directly
falsifies a third-order incompatibility based only on those three restrictions
and `J_source|L0=kappa`.

For comparison, the same elements also have compatible first jets on `L1`:
there `Z=1`, the transverse factors become `-1`, and `{Y,B}=-1`, so the two
signs cancel. `L1` is used only for this normalizer-boundary check; it is not a
source line and is not part of the `rho_r` calculation.

## Injectivity criterion and first unresolved order

The actual line restrictions are the explicit polynomials
`B^m+B` and `B^n+tau B`. Their derivatives have no common zero, by the Bezout
identity above; equivalently the parametrized line image is immersed. This
local differential fact does not establish global injectivity of the map
`B -> (B^m+B,B^n+tau B)`. Therefore the injective-line theorem for a *global*
Keller map cannot be invoked from these jets. Even if injectivity were supplied,
that theorem's full-Keller hypothesis is absent from this jet control.

The first unresolved data are the off-line Jacobian coefficients beginning at
`Y^1` (and then the higher same-array rows), together with all-row q=2
membership/source conditions. The present pair is a jet countermodel only;
no assertion is made that `{P,Q}=kappa` away from `L0`, that it satisfies the
remaining exact-J rows, or that it is an actual Keller pair or an admitted
source chart. No W16/JC2 conclusion follows.
