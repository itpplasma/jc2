# R25 — exact target control for the selected infinite-cyclic kernel

17 September 2026. **EXACT TARGET-TOPOLOGY CONTROL.** Terminal verdict **OPEN**.

Note 16 proves a same-map requirement: for an actual noninvertible Keller
survivor, the selected-linking kernel

```text
K=ker[pi_1(A^2-Delta) -> pi_1(A^2-D_0)=Z]
```

must have a **transitive nonabelian** image in the `mu`-sheet monodromy.

This note attacks the tempting next shortcut: perhaps the one-place-at-infinity
geometry of the selected `(2,3)` nodal cubic and another allowed component
forces that kernel itself to be abelian, small, or otherwise incapable of such
an image.

It does not. The affine-disjoint control from note 14 is exactly the pair of
singular fibers of a polynomial elliptic fibration. Its selected-linking kernel
contains a free group of rank two and surjects onto a free group of countably
infinite rank. Thus **target topology alone cannot make the cyclic kernel
abelian**. Any terminal use of note 16 must constrain the *actual sheet
representation* using the same source-boundary data.

This is not a Keller map or a finite Keller normalization.

## 1. The two nodal cubics are the two critical fibers of one polynomial

Put

```text
f(x,y)=y^2-x(x-1)^2.                                   (1.1)
```

The selected target control is

```text
D_0=f^(-1)(0),                                          (1.2)
```

and note 14's affine-disjoint second cubic is

```text
D_*=f^(-1)(-4/27).                                      (1.3)
```

Indeed the affine critical equations are

```text
f_y=2y=0,
f_x=-(x-1)(3x-1)=0.                                   (1.4)
```

Hence the two critical points are

```text
(1,0),      f=0,
(1/3,0),    f=-4/27,                                   (1.5)
```

and there are no other affine critical values.

Both critical fibers are precisely the rational nodal `(2,3)` cubics already
checked in note 14.

## 2. There are no singularities at infinity in the family

Compactify the fiber `f=t` in `P^2_[X:Y:Z]`:

```text
F_t=Y^2 Z-X(X-Z)^2-t Z^3=0.                            (2.1)
```

At infinity `Z=0`, equation (2.1) gives `X=0`, so every fiber meets the line at
infinity in the single point

```text
p_inf=[0:1:0].                                          (2.2)
```

But

```text
partial_Z F_t
 =Y^2+2X(X-Z)-3tZ^2,                                   (2.3)
```

and therefore

```text
partial_Z F_t(p_inf)=1.                                 (2.4)
```

Thus the projective fiber is smooth at infinity for every `t`. For

```text
B=C-{0,-4/27},                                          (2.5)
```

the affine calculation (1.4) and (2.4) show that every projective fiber is a
smooth cubic. Consequently

```text
p: Cbar_B -> B                                          (2.6)
```

with `Cbar_B` the hypersurface (2.1) in `P^2 x B`, is a proper smooth
submersion. Its fibers are elliptic curves.

The point `p_inf` gives a section

```text
s:B -> Cbar_B.                                          (2.7)
```

By Ehresmann's theorem, with a horizontal distribution chosen tangent to this
section, the pair `(Cbar_B,s(B))` is locally topologically trivial over `B`.
Removing the section therefore gives a locally trivial fibration

```text
f:E -> B,
E=C^2-(D_0 union D_*),                                 (2.8)
```

whose fiber is a smooth elliptic curve minus one point, i.e. a once-punctured
torus.

Hence

```text
pi_1(fiber)=F_2.                                        (2.9)
```

This is an exact feature of the already banked target control; no Keller
hypothesis is being inserted.

## 3. The complement group is an extension of one free group by another

The base `B=C-{0,-4/27}` has

```text
pi_1(B)=F_2,
pi_2(B)=0.                                              (3.1)
```

The homotopy exact sequence of (2.8) therefore gives

```text
1 -> F_2 -> pi_1(E) -> F_2 -> 1.                       (3.2)
```

Let the two free generators of the base be small positive loops

```text
u_0 around 0,
nu_* around -4/27.                                     (3.3)
```

They are the images of generic meridians of `D_0` and `D_*`, respectively.

Thus even before passing to the selected cyclic cover, the target union has a
large nonabelian complement group: it contains the punctured-torus fiber group
and surjects onto the free group on the two component meridians.

## 4. Compute the selected-linking kernel exactly enough

Note 14 proves

```text
pi_1(C^2-D_0)=Z.                                        (4.1)
```

The polynomial `f:C^2-D_0 -> C*` sends a generic meridian of `D_0` to a
positive loop around `0`. Since that meridian generates (4.1),

```text
f_*:pi_1(C^2-D_0) -> pi_1(C*)=Z                        (4.2)
```

is an isomorphism.

Restricting (4.2) to `E`, the selected-linking map

```text
q:pi_1(E) -> Z                                          (4.3)
```

is the composition of (3.2) with

```text
F_2=<nu_0,nu_*> -> Z,
nu_0 |-> 1,
nu_* |-> 0.                                             (4.4)
```

Let

```text
K_target=ker q.                                         (4.5)
```

Two consequences are immediate.

First, the punctured-torus fiber group lies in the kernel:

```text
F_2 = pi_1(fiber) <= K_target.                          (4.6)
```

Therefore `K_target` is nonabelian.

Second, from (3.2)--(4.4), `K_target` surjects onto

```text
ker[F_2=<nu_0,nu_*> -> Z].                              (4.7)
```

By the elementary Reidemeister--Schreier calculation this latter group is free
on

```text
nu_0^k nu_* nu_0^(-k),   k in Z,                       (4.8)
```

so it is the free group `F_infty` of countably infinite rank. Hence

```text
boxed:
K_target contains F_2 and surjects F_infty.             (4.9)
```

This is exactly the same conjugate-meridian pattern that note 16 identifies as
the correct group-theoretic arena.

## 5. What this control kills

The pair `D_0 union D_*` simultaneously has:

```text
- two polynomially parameterized rational nodal (2,3) components,
- one common point and branch at infinity,
- no affine intersection between the components,
- the selected complement pi_1(C^2-D_0)=Z,
- and a selected-linking infinite-cyclic kernel with large free nonabelian
  topology.
```

Therefore the following proposed shortcut is false at target-only scope:

> common one-place-at-infinity `(2,3)` geometry forces the selected cyclic
> kernel to be abelian (or finitely generated in a way excluding nonabelian
> monodromy).

It does not. In this exact target control the kernel already contains `F_2` and
surjects `F_infty`.

This does **not** contradict note 16, because the control is not a Keller
normalization and no `mu`-sheet representation satisfying the entire-boundary
identity has been supplied.

## 6. Revised live interface

The terminal producer must now distinguish the actual Keller representation
from this target fibration control. Computing only the abstract cyclic-cover
fundamental group is insufficient.

The remaining usable data are the genuinely same-map ones:

```text
rho:pi_1(A^2-Delta) -> S_mu from the actual finite normalization,
N_other=rho(ker q) transitive and nonabelian,
selected ramification e=delta-1,
sum_D w_D <= M <= mu-1,
mu=1+M+B,
polynomial boundary maps E_j=A^1 -> D_j^nu=A^1,
and their exact conductor/residue/infinity constraints.
```

So the next braid/Reidemeister--Schreier calculation must constrain the
**permutations assigned to the conjugates (4.8)** using the source-boundary
maps. A theorem about the target kernel group alone is now controlled.

Terminal verdict: **OPEN**.
