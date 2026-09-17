# R25 local finite-flat node saturation: fiber length alone is not a producer

17 September 2026. **AUTHOR-PROOF CONTROL.** Terminal verdict **OPEN**.

Note 12 refuted the target-only projective attempt to forbid another component
through the terminal node. The revised plan then proposed using the finite
locally free normalization and comparing local fiber lengths at the common
node with the global rank `mu`. This note isolates the exact scope of that
idea before spending another round on it.

At the level of completed local finite-flat algebras, **any finite collection
of smooth target branches with arbitrary positive ramification indices is
realized by a normal semilocal cyclic model whose fiber length is exactly the
sum of those indices and whose companion intersections reproduce the target
branch-intersection multiplicities.** In particular, the two branches of the
R25 node with ramification index `e=delta-1` cost exactly `2e` units of rank and
create no local contradiction.

Therefore a fiber-length comparison can advance JC2 only if it adds genuinely
global SAME-MAP information: an independent upper bound on `mu`, or a
constraint coupling the distinct completed local factors because their points
lie on the same global boundary component. Local flatness, ramification and
companion intersection lengths by themselves are saturated.

This is a local/semilocal control, not a Keller map and not a counterexample.

## 1. Universal cyclic branch model

Let

```text
R=C[[r,s]]
```

be the completed local ring of the smooth target at a point `p`. Let

```text
L_a={ell_a(r,s)=0},        a=1,...,m,
```

be distinct smooth branch germs through `p`, so `ell_a` is a regular parameter.
Choose arbitrary integers `e_a>=1` and define

```text
B_a=R[t_a]/(t_a^e_a-ell_a).                            (1)
```

Because `ell_a` is a regular parameter, complete it to coordinates
`(ell_a,q_a)` on the target. Then

```text
B_a ~= C[[t_a,q_a]],                                    (2)
```

so `B_a` is a regular normal local ring. It is finite free of rank `e_a` over
`R`, with basis

```text
1,t_a,...,t_a^(e_a-1).                                 (3)
```

Let

```text
E_a={t_a=0} subset Spec(B_a).
```

The restriction `E_a -> L_a` is an isomorphism. Its tangential local degree is
`k_a=1`, and the divisorial ramification index is exactly `e_a`.

The closed fiber at `p` has length

```text
length B_a/(r,s)B_a=e_a.                               (4)
```

Thus this is the zero-sheet-correction cyclic germ `ell=e_a`, `b=0` from ZC.

## 2. Other target branches give exactly their intersection multiplicities

Fix `b!=a`. The pullback of `L_b` to `Spec(B_a)` is cut out by `ell_b`.
Restrict it to `E_a`. Since

```text
B_a/(t_a) ~= R/(ell_a),                                (5)
```

the scheme-theoretic contact at the origin is

```text
length C[[r,s]]/(ell_a,ell_b)
 = I_p(L_a,L_b).                                        (6)
```

Hence the retained companion contact in this cyclic source summand is
**exactly the target branch-intersection multiplicity**. It does not increase
the local fiber length (4). This is the same mechanism as the earlier cyclic
fold control in `docs/conductor-companion-intersection.md`, now organized for
all branches at one target point.

For a reduced local target equation

```text
d=product_b ell_b,
```

its pullback in the `a`-th summand is

```text
d=t_a^e_a * product_(b!=a) ell_b.                      (7)
```

Thus the boundary factor has multiplicity `e_a`, while all other target
branches appear as companion factors with exactly the contacts (6).

## 3. Semilocal finite-flat saturation

Take the product

```text
B=product_(a=1)^m B_a.                                 (8)
```

Then `B` is a normal semilocal finite free `R`-algebra of rank

```text
rank_R B=sum_a e_a.                                    (9)
```

Its closed fiber has the same total length:

```text
length B/(r,s)B=sum_a e_a.                             (10)
```

Every selected branch `L_a` has a distinct source point with ramification
`e_a`, local degree one, zero sheet correction and exactly the pairwise
companion contacts dictated by the target intersection matrix.

This product is precisely the algebraic shape that occurs after completing a
finite normalization at a target point and splitting it into the local
summands belonging to the finitely many points of the fiber. The control does
**not** assert that the product (8) globally comes from one integral affine
surface, much less from the normalization of a polynomial Keller map. Its
purpose is narrower: no contradiction that is visible separately in those
completed local summands can come from flat rank, ramification index and
companion contact alone.

## 4. Apply it to the R25 self-node

An ordinary node is analytically

```text
D_i={r*s=0}.
```

The two normalization points `W=+omega,-omega` correspond to the smooth local
branches

```text
L_+={r=0},       L_-={s=0}.
```

Put

```text
e=delta-1.
```

The two cyclic summands are

```text
B_+=R[u]/(u^e-r) ~= C[[u,s]],
B_-=R[v]/(v^e-s) ~= C[[r,v]].                           (11)
```

Each source point has fiber length `e`. In the first summand

```text
r*s=u^e*s,
```

so the other nodal branch is a companion `{s=0}` meeting the boundary
`{u=0}` once. The second summand is symmetric. Thus

```text
rank_R(B_+ x B_-)=2e,
length fiber at p=2e,                                  (12)
```

while the intrinsic nodal conductor contributes one companion contact at each
normalization branch, exactly as required by the R25 conductor calculation.
There is no local surplus.

For the actual Keller normalization, the general conservation identity

```text
ell_z=e_j*k_z+b_z,        b_z>=0
```

still applies. Therefore the two selected points imply only the lower bound

```text
mu >= ell_+ + ell_- >= 2(delta-1),                      (13)
```

before accounting for any other points of the same fiber. Equality at the two
selected summands is locally compatible with all intrinsic nodal companion
data by (11)--(12).

Equation (13) is not a contradiction: no independent R25 theorem currently
bounds the generic field degree `mu` below `2(delta-1)`.

## 5. Extra components do not change the local conclusion

If another nonproper component passes through the same target point and has a
smooth local branch `L_c`, add

```text
B_c=R[w]/(w^e_c-ell_c).
```

It contributes exactly `e_c` to the fiber rank and exactly
`I_p(L_c,L_a)` to its companion contact with each existing branch. Repeating
this for every smooth local branch realizes the complete local branch
intersection matrix with rank equal to the sum of assigned ramification
indices.

Thus equations (C18)--(C19) and the finite-flat fiber length are not, by
themselves, competing budgets. They are simultaneously realized by the cyclic
semilocal model.

## 6. What remains genuinely Keller-specific

The control deliberately forgets three global facts of the actual problem:

1. the two node points `+omega` and `-omega` lie on the **same global boundary
   line** `E_j=A^1`, and its map to `D_i^nu` has degree one;
2. the finite normalization algebra is a **domain globally**, although its
   completed fiber algebra splits into local factors;
3. the normalization contains the fixed open `U=A^2` on which the map is
   etale, and its generic field degree `mu` is shared by every target fiber.

A successful meeting-branch producer must use at least one of these facts in a
way not reproduced by (1)--(12). The most concrete next mechanism is global
monodromy/linkage: the two local inertia cycles of length `e=delta-1` belong to
two distinct fiber points but are carried by one irreducible boundary
component, so they are conjugate through continuation along `D_i^nu`. Determine
whether the one-point-at-infinity compactification and the original `A^2`
cover force an impossible permutation relation. A second admissible mechanism
would be an independent upper bound on `mu` strong enough to conflict with
(13).

If neither global linkage nor such a rank bound can be produced, local fiber
counting should be retired rather than repeated. The isolated-node higher-jet
branch remains independent of this control.

No polynomial inverse and no polynomial Keller counterexample is obtained.
