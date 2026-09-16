# R9-08: normalized v=2 defect cubic and generic residue branches

Status: AUTHOR DERIVATION / pre-computation branch analysis. No v=2 exclusion is claimed yet. All reductions are at the unique ramified place above 3, with zero/nonunit strata retained explicitly.

Assume the next-band setup of checkpoint 20 and specialize

`v=deg V=2`,
`theta^2=k+1/3=(3k+1)/3`.                                  (1)

Let the valuation at the prime above 3 be normalized by

`v(3)=2`, `v(theta)=-1`, `pi=theta^-1`.                     (2)

Write

`delta=theta z`, `gamma=theta x`.                           (3)

No integrality of z or x is assumed until explicitly stated.

## 1. Exact normalized cubic

The residual cubic from checkpoint 20 is

`K(y)=theta(2theta-1)y^3`
` +(2delta theta+2gamma theta-3gamma-4k theta-2theta^2+2theta)y^2`
` +(2delta gamma-4gamma k-2gamma theta+6gamma+4k theta-theta)y`
` +gamma(4k-3)`.                                           (4)

Divide by `theta^2`. Direct substitution of (3), without replacing the 3-adically integral integer k by a cancellation-prone expression in theta, gives

`Kbar(y):=theta^-2 K(y)`
` =(2-pi)y^3`
` +[2z+2x-2+pi(-3x-4k+2)]y^2`
` +[2x(z-1)+pi(-4kx+6x+4k-1)]y`
` +x(4k-3)pi`.                                             (5)

Therefore, whenever z and x are integral,

`Kbar(y)=2y(y+x)(y+z-1)  (mod pi)`.                        (6)

This proves, rather than assumes, the predicted cubic initial form.

## 2. Laguerre source relation on the integral noncollision chart

Let

`Atilde(z)=s!theta^-s A(theta z)`,
`Btilde(z)=s!theta^-s B(theta z)`, `s=2k-2`.               (7)

The same finite coefficient products as checkpoint 15 give

`Atilde(z)=Btilde(z)=(1-z)^s  (mod pi)`.                   (8)

The exact source relation

`gamma+theta=delta B/A`

becomes

`x+1=z Btilde/Atilde`.                                     (9)

Hence on an integral branch with

`z not=1 (mod pi)`,                                        (10)

both Atilde and Btilde are units and

`x=z-1  (mod pi)`.                                         (11)

Substitution into (6) gives the forced double-factor form

`Kbar(y)=2y(y+z-1)^2  (mod pi)`.                           (12)

No statement is made here about the collision disc `z=1 mod pi`; there Atilde and Btilde both vanish modulo pi and (11) is invalid.

## 3. Cleared contact equation modulo pi

Checkpoint 20 gives the safe contact equation

`2delta V1 B'`
` +[2delta(3k-2)V1+2delta V'(1)+(theta-2k+4)V1]B=0`.       (13)

After scaling delta=theta z and B by (7), then dividing the whole identity by theta, the derivative term contains an extra factor pi. On an integral branch satisfying (10), Btilde is a unit, so reduction modulo pi gives

`2z[(3k-2)V1+V'(1)]+V1=0  (mod pi)`.                      (14)

Since `3k-2=1` in the residue field,

`z(V1+V'(1))=2 V1  (mod pi)`.                             (15)

If V1 is a unit this is equivalently

`z(1+g)=1`, `g=V'(1)/V1`,                                (16)

because `2=-1` in characteristic 3. Equation (15), not (16), is retained on V1-nonunit branches.

## 4. Generic V0,V1-unit branch

Assume in addition to (10) that the monic quadratic V has integral coefficients and

`V0=V(0)`, `V1=V(1)` are both units.                        (17)

The v=2 defect catalogue says the squarefree-regular case has `V|K`. Reducing a monic quadratic divisor of (12), condition V0 unit excludes the factor y and condition V1 unit excludes a factor vanishing at y=1. Therefore necessarily

`Vbar(y)=(y+z-1)^2`.                                       (18)

Its logarithmic derivative at 1 is

`g=2/z  (mod pi)`.                                         (19)

Substitution in (16) gives

`z+2=1`, hence

`z=2  (mod pi)`.                                           (20)

Then (11) gives

`x=1  (mod pi)`,                                           (21)

and

`Vbar(y)=(y+1)^2`, `V0=V1=1  (mod pi)`.                   (22)

Thus the fully unit generic branch has a unique residue class. This does NOT yet prove that it lifts or that it satisfies the origin equation.

## 5. Boundary reductions that must remain separate

The other quadratic divisors of (12) correspond to genuine p-adic boundary strata even though the complex numbers V0,V1 are nonzero.

### V0 nonunit, V1 unit

A reduced divisor containing y has the form

`Vbar=y(y+z-1)`.

Then `V1=z`; V1-unit forces z nonzero. Reducing (15) gives

`z(1-z)=1`,

which has no solution compatible with this divisor and (10) in the residue field. Equivalently direct substitution gives the contradiction `z=0` while V1 was assumed a unit. Hence this particular boundary branch is absent.

### V0 unit, V1 nonunit

The double factor `(y+z-1)^2` has V1 reduction `z^2`; V1 nonunit forces

`z=0`,                                                     (23)

while V0 remains a unit. Equation (15) becomes identically zero at leading order, so the contact equation must be lifted one order further. This branch is NOT excluded here.

### V0 and V1 both nonunits

At z=0, (12) becomes `2y(y-1)^2`. A monic quadratic divisor may reduce to

`y(y-1)`

or to `(y-1)^2`, depending on the defect placement. Both source endpoint valuations must be retained. No division by V0 or V1 is legal.

### Collision disc z=1 mod pi

Equation (11) and the generic cubic (12) are unavailable because Atilde and Btilde both vanish modulo pi. This is a separate Laguerre collision branch, not a zero measure exception.

### Nonintegral z

The reduction (6) may not be taken if `v(z)<0`; a separate dominant-balance argument is required.

## 6. Degree-three defect strata

When the distinct-root count drops, the full residual requires a degree-three defect divisor equal to the cubic K up to its leading scalar. The possibilities include

- `V=(y-r)^2` at a double new regular root, with `K` a cubic power `(y-r)^3` after normalization;
- one V-root repeated at an S-root and one new root, giving the square-linear cubic defect.

Their reductions are more rigid than the generic `V|K` case, but they must be analyzed before any v=2 theorem is stated. In particular, a reduction of K to `2y(y+z-1)^2` may merge the three defect roots even when the characteristic-zero roots are distinct.

## Prediction before lifting any branch

For the generic unit branch (20)-(22), the derivative contact equation should force `v(B'/B)>0`; the Laguerre derivative recurrence would then imply `v(B)<0` exactly as in checkpoint 19. The value equation (23) of checkpoint 20 has V0,V1 units there and is predicted to require `v(B)>=0`, giving a sign contradiction.

This prediction is falsifiable: if the next coefficient of V contributes a unit to `B'/B`, the derivative-ratio mechanism fails and the branch must be lifted explicitly rather than declared empty.

## Persistence decision

**FOLLOW THROUGH, branch by branch.** Next executable step: prove the generic unit branch contradiction without a finite probe. Then lift the `z=0,V1`-nonunit branch and the collision `z=1` branch. In parallel classify the degree-three defect reductions. No v=2 closure will be claimed until the nonintegral-z branch and every boundary stratum are either excluded or shown to map to an already-excluded configuration.
