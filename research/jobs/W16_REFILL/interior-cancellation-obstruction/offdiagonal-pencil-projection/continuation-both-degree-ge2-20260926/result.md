# Degree-at-least-two exceptional fibres: first-row obstruction only

26 September 2026. Consumer `W16_SCOPE_ASSEMBLY`; continuation of the
offdiagonal-pencil-projection capsule. This is a scoped no-go for the proposed
first-transverse-row route, not a result about existence of a noninjective
Keller map.

Fix the unchanged actual pair `P,Q in C[c,y]`, with
`P_c Q_y-P_y Q_c=kappa != 0`, and an actual root `c0` of the leading
coefficient product. Write `P_r,Q_r` for its finite Taylor coefficients at
`c0`, as in the preceding transverse-jet ledger. The exact first row is

```text
P_1 Q_0' - P_0' Q_1 = kappa.                         (T_0)
```

When both `deg P_0,deg Q_0 >= 2`, this row implies
`gcd(P_0',Q_0')=1`, but it does not imply that the specialized parametrization
is injective. In fact, the fixed specialization

```text
P_0(y)=y^2,       Q_0(y)=y^3-y
```
has an offdiagonal collision at `s=1,t=-1` and has coprime derivatives
`2y` and `3y^2-1`. Indeed `A=-1, B=-3y/2` gives

```text
A(3y^2-1) - 2y B = 1;
```
so setting `P_1=A, Q_1=B` makes `T_0` hold with `kappa=1` despite that
collision. This is only a control for `T_0`; it is not asserted to extend to
all higher coefficient rows or to a Keller pair. Thus it specifically
prevents extracting an empty fibre from the first row and derivative
coprimality alone.

For the actual pair, every higher row remains mandatory:

```text
sum_(r+s=h+1) (r P_r Q_s' - s P_r' Q_s) = 0, h >= 1.
```
At the same time the actual collision equations and all projective endpoint
branches (including simultaneous source/target escape and common
root-of-unity leading ratios) must be retained. I found no argument that
these full rows remove finite collisions or every endpoint when both
specialized degrees are at least two. Generic immersion, a finite collision
search, and properness alone do not give a collision-free fibre; in a finite
flat nonempty collision pencil every fibre has positive length. The
constant-norm degree-drop control remains a non-Keller control and cannot
serve as the actual source.

**Exact scoped obstruction.** The established local identities give only
coprimality of the two specialized derivatives in this case; immersed
polynomial curves with both degrees at least two can still have finite nodes,
and `T_0` is compatible with such a nodal specialization. The unresolved
step is to combine the *entire* same-pair row system with the complete
saturated endpoint scheme at the actual leading-coefficient root, or to
produce a separately certified actual empty fibre. No such combination is
proved here, so this capsule does not establish properness, injectivity, or
any W16 conclusion.

**Result:** scoped no-go for a first-row-only empty-fibre producer; the
both-degree-at-least-two full-system case remains blocked at the stated
higher-row/endpoint step. No source/cover transfer, q transfer, shared state
edit, status change, or promotion is made.
