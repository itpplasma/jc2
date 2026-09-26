# Conductor and delta cost of the resonant line control

**Disposition:** exact curve-invariant calculation, with a scoped no-go for
using it alone as a transverse exact-J obstruction. The explicit resonant line
control has five affine nodes and one unibranch point at infinity. Its total
delta is 10; the normalization conductor has order 1 at each of the ten
finite preimages of the nodes and order 10 at infinity. The full source
equations still require off-line rows.

## Parametrized image and its normalization

Use the exact line parametrization from the resonant-line control, over the
same source coordinate `t`:

```text
p(t)=t^4+t^3-t+31/64,
q(t)=t^6+(3/2)t^5+(3/8)t^4-(25/16)t^3+t/16.
```

The projective map is `[t0:t1] -> [P6:Q6:t1^6]`, where
`P6=t0^4*t1^2+t0^3*t1^3-t0*t1^5+(31/64)t1^6` and
`Q6=t0^6+(3/2)t0^5*t1+(3/8)t0^4*t1^2-(25/16)t0^3*t1^3+(1/16)t0*t1^5`.
There are no base points. Exact elimination gives an irreducible implicit
sextic (the resultant of `X-p(t)` and `Y-q(t)`); hence the image has degree 6
and the parametrization has generic degree 1. Thus `P1` is the normalization.
The arithmetic genus of the sextic is 10.

## Finite collisions

For distinct parameters `t,u`, the collision equations are
`A=(p(t)-p(u))/(t-u)=0`, `B=(q(t)-q(u))/(t-u)=0`. Their exact lexicographic
Groebner basis, in `u,t` order, is equivalent to

```text
2873039*u = 1339072*t^7 - 4444704*t^6 - 10445544*t^5
             - 256376*t^4 + 15724593*t^3 + 2036048*t^2
             - 9491160*t + 2665032,
(t-1)(t+1) O(t) = 0,
O(t)=3904*t^8+9760*t^7+7528*t^6-7880*t^5-7537*t^4
     +3992*t^3+6872*t^2-5872*t+335.
```

`O` is squarefree and coprime to the numerator of `u(t)-t`. The involution
of the collision equations pairs the ten distinct roots into five unordered
parameter pairs. One pair is `{1,-1}`; the other four are the roots of `O`.
The known pair maps to `(95/64,11/8)`. Each pair contributes at least one
finite delta. Since the normalization is `P1` and the arithmetic genus is 10,
the total delta budget is 10.

To distinguish five separate double points from a higher multiple fibre, use
three parameters `t,u,v` and impose equality of both image coordinates for
each of the three pairs. After dividing each difference by its parameter
difference, saturate by `(t-u)(t-v)(u-v)` by adjoining
`w*(t-u)*(t-v)*(u-v)-1`. Exact rational Groebner elimination gives the unit
ideal, so no three pairwise-distinct parameters share one affine image. The
reproducible calculation is `check_no_triple_fibre.py`. Therefore the five
collision pairs give five distinct two-branch singularities; the finite delta
budget is exactly 5, so each has delta 1 and the two branches meet
transversely. They are ordinary nodes.

## Infinity and exact invariant totals

The only parameter over infinity is `u=1/t=0`, mapping to `[0:1:0]`. In local
coordinates `x=X/Y=p(1/u)/q(1/u)` and `z=Z/Y=1/q(1/u)`, exact expansions give

```text
x = u^2 - u^3/2 + 3*u^4/8 + O(u^5),
z - x^3 = -(61/64)u^11 + (631/256)u^12 + O(u^13).
```

This is a plane branch with characteristic pair `(2,11)`, semigroup
`<2,11>`, delta `((2-1)(11-1))/2=5`, and conductor exponent 10. The genus
formula leaves total finite delta 5. The five distinct finite collision pairs
already use at least that much, so there are exactly five finite singular
points, each an ordinary node (`delta=1`), with no further finite singularity.
At each node the normalization conductor has order 1 on each of its two
branches. Therefore the projective normalization conductor divisor is

```text
sum over the 10 node preimages (order 1) + 10*[infinity],
degree 20 = 2*10 = 2*total_delta.
```

This explicitly separates image singularities from parametrization
nonprimitivity: the map is birational, so the five nodes are genuine
self-intersections of distinct source parameters, not repeated covering of a
smoother image. Also `gcd(p',q')=1`, and the line control even has a polynomial
Bezout normal jet.

## What exact-J learns from these numbers

For the same pair on the actual source chart, the first transverse Jacobian
row on `s=0` is

```text
r*q' - p'*v = 1,
r=-4*(876*t^2+1713*t+1052)/2641,
v=-3*(7008*t^4+17208*t^3+14392*t^2-571*t-3872)/10564.
```

Thus a curve image with delta 10, five self-intersections, and the stated
conductor is compatible with the exact nonzero first transverse Jacobian row.
The line power identity and literal source membership also hold in the
recorded extension. A correction audit of the earlier off-line prefix found
that its displayed second jets satisfy `J1` but leave the `s^2*t^9` and
`s^2*t^10` power rows nonzero; the earlier claim that this extension passes
those power rows is withdrawn. The new fixed-prefix control in
`../collision-full-support-control/result.md` supplies corrected second jets,
passes the power support rows through `s^5` and Jacobian rows through `s^4`,
then proves an order-six repair obstruction. These are failures or
compatibilities of full rows, not consequences of the line conductor.

Consequently these local invariants record the singularity cost of this
particular line image and confirm why the line map is noninjective. They do
not by themselves produce a new transverse equation or a source-wide bound:
the missing implication would have to transfer the normalization conductor
into a restriction on the same full polynomial arrays `P,Q` satisfying every
off-line `R/J/H` row. No such adapter is established here. The existing
same-source full-array problem remains open; this calculation neither rules
out nor realizes a full resonant pair.

Inputs: `resonant-line-nogo-20260925/result.md` and
`resonant-offline-compat-20260925/result.md`.
