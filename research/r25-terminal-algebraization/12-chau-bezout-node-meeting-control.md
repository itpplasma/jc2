# R25 exact target-side control for the node-meeting producer

17 September 2026. **EXACT CONTROL.** Terminal verdict **OPEN**.

This note attacks the current proposal to exclude an additional nonproper
component through the quadratic-cubic terminal node using only Chau's
polynomial parametrization/common point at infinity, projective Bezout, and the
full target-conductor intersection count. The proposal fails at that scope.
There is an explicit one-parameter pair of distinct rational nodal cubics with
exactly the required `(2,3)` parametrization shape, the same point at infinity,
a simultaneous meeting at both normalization branches of the selected node,
and a projective intersection budget that closes exactly. The same family also
saturates the conductor formula (C11).

This is a **target-side falsifier**, not a Keller map and not a polynomial JC2
counterexample. Its role is to force the next argument to use information that
couples the curves through the SAME original map.

## 1. Selected nodal cubic and a second component

It is enough to use the concrete normalization `beta=1`, `b=-1`. Put

```text
d_0(X,Y)=Y^2-X(X-1)^2,
phi_0(W)=(W^2, W(W^2-1)).                              (1)
```

Thus `d_0(phi_0(W))=0`. The node is

```text
p=(1,0),
```

with normalization preimages `W=+1,-1`. The intrinsic conductor generator is

```text
g(W)=W^2-1.                                             (2)
```

For a constant `c` define

```text
d_c(X,Y)=(Y+c(X-1))^2-X(X-1)^2,
phi_c(S)=(S^2,(S^2-1)(S-c)).                            (3)
```

The affine linear target shear

```text
(X,Y) |-> (X,Y+c(X-1))
```

carries `d_c=0` to `d_0=0`. Hence for `c!=0` the two displayed equations define
irreducible rational nodal cubics, and

```text
d_c(phi_c(S))=0.
```

Their parametrization coordinate degrees are `(2,3)` with the same leading
coefficients. The projective shear fixes `[0:1:0]`, so both curves have the
same unique point at infinity. Thus this family has exactly the target-side
features supplied by the Chau input that are relevant to the current frontier.

For `c!=0`, `D_c` is distinct from `D_0`, but it still contains the same node:

```text
d_c(1,0)=0,
phi_c(+1)=phi_c(-1)=(1,0).                              (4)
```

So an additional component can meet both normalization branches of the selected
node without violating those target-side conditions.

## 2. Exact affine intersection multiplicities

The difference factors as

```text
d_c-d_0=c(X-1)(cX+2Y-c).                               (5)
```

More decisively, restriction to the selected normalization gives

```text
d_c(phi_0(W))
 =c(W^2-1)^2(2W+c).                                    (6)
```

Symmetrically,

```text
d_0(phi_c(S))
 =c(S^2-1)^2(c-2S).                                    (7)
```

Take from now on

```text
c != 0,+2,-2.                                           (8)
```

Then on `D_0^nu` the intersection divisor with `D_c` consists of

```text
2[W=+1] + 2[W=-1] + [W=-c/2].                          (9)
```

Thus the common target node contributes **two on each selected normalization
branch**, for total node contribution four, and there is one further transverse
affine intersection. Therefore

```text
I_aff(D_0,D_c)=5.                                      (10)
```

This is stronger than merely constructing two curves through the same point:
it realizes the simultaneous two-branch contribution demanded by the exact
`K(+omega)=K(-omega)` theorem.

## 3. Projective Bezout budget closes exactly

Homogenize

```text
d_c^h=Z(Y+c(X-Z))^2-X(X-Z)^2.                          (11)
```

A projective parametrization of `D_0` is

```text
[S:T] |-> [S^2 T : S(S^2-T^2) : T^3].                 (12)
```

Direct substitution gives

```text
d_c^h(phi_0^h(S,T))
 =c T^4(S-T)^2(S+T)^2(2S+cT).                          (13)
```

Consequently the intersection multiplicity at the common point at infinity is
exactly

```text
I_infty(D_0,D_c)=4.                                    (14)
```

The two distinct cubics therefore satisfy Bezout with no deficit:

```text
3*3 = I_aff + I_infty = 5+4 = 9.                       (15)
```

So the proposed projective-intersection budget does **not** exclude a second
component through the terminal node. The four affine units forced at the two
node branches are paid for by an infinity contribution that is completely
compatible with the common Chau point at infinity.

## 4. Full target conductor budget also closes exactly

For the reduced union `D_0 union D_c`, the other-component factor restricted to
`D_0^nu` is exactly

```text
K_0(W)=d_c(phi_0(W))=c g(W)^2(2W+c).                   (16)
```

The intrinsic conductor of the nodal `D_0` is `g(W)`. Hence the full conductor
generator on the selected normalization is, up to a unit,

```text
H_0(W)=g(W)K_0(W)=c g(W)^3(2W+c),                      (17)
```

with

```text
deg H_0=7.                                             (18)
```

This is exactly formula (C11) from `docs/conductor-companion-intersection.md`:

```text
2*delta(D_0)+I_aff(D_0,D_c)=2*1+5=7.                   (19)
```

Locally, each selected nodal branch receives intrinsic conductor exponent one
plus intersection exponent two from the other component, hence exponent three;
the extra affine intersection contributes the remaining one. Thus even the
**complete affine conductor divisor**, not merely Bezout's total degree, is
compatible with the meeting.

The same computation holds with the two curves exchanged.

## 5. What is refuted and what remains live

The following inference is now refuted:

```text
Chau (2,3) polynomial parametrizations
+ common point at infinity
+ the simultaneous two-branch node meeting
+ projective Bezout
+ target conductor formula (C11)
=> an additional component through the node is impossible.
```

All premises on the left are realized by (1)--(19), while the second component
exists. Therefore another target-only projective intersection calculation of
this type cannot close the meeting branch.

The actual Keller problem still has substantially more structure: all
nonproper components and their source boundary/retained-companion curves arise
from one finite locally free normalization

```text
pi:X=Spec(A) -> A^2,
```

of one original Keller map. That SAME-MAP coupling is absent from this control
and is now the first admissible place to seek a contradiction.

The highest-value next calculation in the meeting branch is therefore local on
that finite normalization: compute the exact fiber lengths and companion
intersection lengths over the common target node for the selected boundary
points `W=+/-omega` together with boundary points representing the second
component, and compare their sum with the rank-`mu` finite-flat fiber. Equations
(C18)--(C19), the selected ramification index `e_j=delta-1`, and the terminal
collision class must all be retained. If that calculation reduces again to the
target conductor identity, this route is tautological and should be stopped.

In the isolated-node branch the live alternative remains a genuinely
scaling-invariant higher collision/companion jet. No polynomial inverse and no
polynomial Keller counterexample is obtained here.
