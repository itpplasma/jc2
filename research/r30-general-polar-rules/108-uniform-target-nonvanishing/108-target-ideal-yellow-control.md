# 108 — bounded target-ideal control and source-transport boundary

19 September 2026. **EXACT-COMPUTATION-SCOPED / YELLOW CONTROL.** This packet
is a bounded independent replay of the target-specific native obstruction. It
does not review the complete source-pencil theorem and does not assert any
uniform nonvanishing result.

## Frontier packet

**CLAIM.** For a full-column-rank polynomial pencil
`A(z):R^n -> R^m`, `R=C[z]`, and target `e`, the cyclic ideal

```text
I(A,e) = { h in R : h e in A R^n }
```

has exactly three outcomes: `I=(0)` when `e` is outside the `C(z)` column
space; `I=(h)` for the monic least common denominator of the unique rational
solution when `e` is in that column space; and `h=1` precisely when the target
is already in the polynomial image. For the reviewed native construction, the
same computation is a fixed-source certificate for the distinguished class
`[e0]`.

**ESTABLISHED INPUTS.** The PID calculation is elementary. The native source
interface is the AUTHOR-PROOF candidate in
`native-mate-pencil-and-source-bridge-20260919.md`; its full source constant
field, cutoff, and descent proof remain independently unreviewed. The existing
R28 polar-torsion theorem applies only after a rational time exists and under
its nonsingular primitive/constant-field hypotheses.

**FIRST OPEN IMPLICATION.** There is no source-level implication from RNS
minimality, noncoordinate status, or a positive full cokernel rank to
`I_P != (1)`. If `I_P=(0)`, the pencil has a rational incompatibility; if
`I_P` is a nonconstant ideal, it has a vertical torsion obstruction. The only
remaining case `I_P=(1)` is exactly a polynomial solution of the full native
system and therefore a polynomial Keller mate once source completeness is
proved. Excluding it uniformly is the red JC2 step, not a consequence of the
matrix dimensions.

**FALSIFIER FOR THIS CONTROL.** An exact full-rank matrix for which the
denominator lcm or determinantal-divisor ratio disagrees with the target ideal,
or a native source transport that changes the claimed ideal without the stated
coordinate/affine change.

## Exact target algebra

Let `a` be the unique solution of `A a=e` over `C(z)`, when it exists. If `h`
is the monic lcm of the reduced denominators of the entries of `a`, then

```text
I(A,e) = (h),       v=h a in R^n,       A v=h e.
```

The gcd condition `gcd(h,v_1,...,v_n)=1` checks minimality. If `e` is not in
the field column space, a denominator-cleared left-null row `ell` has
`ell A=0` and `ell e != 0`, proving `I=(0)`.

For `rank A=n`, a root-free check is

```text
h = Delta_n(A) / Delta_n([A,e]),
```

when `rank[A,e]=n`, with `Delta_n` the monic gcd of all maximal minors. This
is a cyclic PID lattice calculation; it is not a statement about the whole
cokernel or a generic determinant.

The independent checker
`check_108_target_ideal_control.py` uses exact field rank/solve and a small
direct maximal-minor gcd, without importing the target-certificate solver.
It checks four synthetic matrices, three native sources, and two transports:

* `P=x+y^2`: `I=(1)` and an actual polynomial mate;
* `P=x+x^2 y`: `I=(z)`, a rational-only primitive;
* `P=x+x^2 y^2`: `I=(0)`, no rational primitive;
* the determinant-one source shear `P(x+y,y)` preserves `I=(z)`;
* `P+1` transports `I=(z)` to `I=(z-1)`.

The source tests are controls for the finite interface. They are not claims
that any of these examples is an admissible minimal RNS source.

## Relation to the native and torsion invariants

For an actual submersion source satisfying the source-pencil theorem, the
distinguished target class obeys

```text
I_P=(1)  <=>  [e0]=0 in coker_R(C_P)
       <=>  there is Q in C[x,y] with J(P,Q)=1.
```

If the generic-fibre time form is not exact, then the class has a free
obstruction and `I_P=(0)`. If it is exact, the R28 componentwise principal
parts identify the annihilator with

```text
product_c (z-c)^(m_c),
```

where `m_c` is the largest non-diagonal polar order of a supplied rational
time on the fibre `P=c`. This is a useful reduction to a P-only invariant,
but it does not construct such a time for arbitrary RNS sources and does not
force any `m_c` to be positive. In particular, nonzero torsion somewhere in
`C[x,y]/J(P,-)` does not imply that the distinguished class `[1]` is nonzero.

The transport checked here is deliberately narrow. A determinant-one source
automorphism preserves the derivation up to pullback, while `P -> aP+b`
affinely transports the variable `z`. Neither check supplies a passport-to-
chart map, preserves an RNS degree-minimality normalization under arbitrary
target operations, or covers the displayed superelliptic family outside its
ansatz.

## Result and handoff

`check_108_target_ideal_control.py` returned
`PASS_EXACT_YELLOW_CONTROL` (4 matrix cases, 3 native sources, 2 transport
controls). The exact script hash and the imported native-constructor hash are
printed in its JSON receipt. No repository gate, graph promotion, or Astra
escalation is justified by this bounded control.

The first missing bridge is unchanged and exact:

```text
admissible minimal original RNS source
    -> a source-level nonzero/free target certificate,
       or a legal descent from every I_P=(1) case.
```

The checker gives no evidence for that bridge. It only prevents three invalid
shortcuts: replacing target-specific annihilation by cokernel dimension,
specializing a pivot as if full rank had dropped, and applying a solved source
family as though it covered all RNS sources.
