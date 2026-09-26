# R4 at vertical degree four: the marked triad divisor and a surviving eleven-sheet passport

23 September 2026. Owner: `sol_r4_r4_triad_bridge`. **AUTHOR-PROOF** for the
generic-fibre divisor calculation and the exact passport control below;
independent review required. No R4 or JC2 exclusion is claimed. Writing base:
`7a64bc9b6f2e787069f13407053c52b011b05fa5`. Only this directory is owned.

## Exact carrier and conclusion

Use the reviewed actual plane Keller carrier of
`C_20260923_R4_MU11_R3_GLOBAL_SOURCE_EXCLUSION`: field degree `mu=11`,
complete missing support `E(3,2)` over the target cusp `D={x²=y³}` and
`E'(2,1)` over an A¹-normalized target curve `D'`, with no other missing
primes. Let `r=deg(y|D'^nu)=4`, `u=y∘F`, and `v=x∘F`. Reviewed directional
Riemann--Hurwitz gives `R_y=8+r=12=mu+1`. The reviewed elliptic one-polar
exclusion leaves `(g,k)=(0,3)`. The reviewed three-polar residue adapter
therefore gives, on the **original** source `S=C[a,b]`, polynomials `A,B`,
`W=B-A` and `t=B/W` with

```text
(A,B)=S,   C(u,t)=C(a,b),   du nowhere zero,
B Jac(u,A)-A Jac(u,B)=ABW,   Jac(u,v)=kappa in C*.
```

The new exact mark is that each of `A,B,W`, as a rational function on the
actual finite normalizer `Y`, has divisorial pole order **two on E and one
on E'**. There are no other finite-normalizer pole divisors, because
`Y\X=E union E'`. In particular all three polynomials are nonconstant and
all three marked zero fibres have source components. On a generic compact
`u`-fibre, each has the same pole divisor

```text
2(P_1+P_2+P_3+P_4) + (Q_1+Q_2+Q_3+Q_4),             (1)
```

where `P_i` are the four E omissions and `Q_j` the four E' omissions.
The three `v`-polar points are separate and are not included in (1).

**The divisor, the C3 rank-zero `6+2` central-fibre type, the prescribed
meridian cycle types, transitivity, and Riemann--Hurwitz do not contradict
one another at the fibre/passport level.** The central component is `C*`,
so the reviewed unit obstruction cannot reject it from its unit group
alone; the specified primitive-unit condition is not tested by a passport.
The explicit tuple below has generic pole orders `(5,4,2)` and a central
`9+2` rational split matching the C3 local `6+2` axes. It is an anonymous
Hurwitz passport and a nodal central finite-cover control, **not** a
representation of the complete `D union D'` complement, a global family,
a polynomial triad on `A²`, or a Keller source.

## 1. Derivation of the common marked pole divisor

On the generic completed `u`-fibre the reviewed adapter makes `t` a
degree-one coordinate of `P¹`. Its three `v`-poles are exactly
`t=0,1,infinity`. Put `delta=Jac(u,-)`. Since
`A=(t-1)W` and `B=tW`, the triad identity gives

```text
delta(t)=t(t-1)W,             v_t=kappa/[t(t-1)W].    (2)
```

For a generic value of `u`, E meets the fibre at four distinct points:
the cusp normalization has `deg(y)=2` and its residue map has degree two.
E' meets it at four distinct points by `r=4,f'=1`. At each E point the
finite `v`-map on the smooth normalizer fibre has ramification index
three; at each E' point it has index two. None is a `v`-pole, so its
`t`-value is finite and different from `0,1`. Because `t` is the
coordinate of this `P¹`, `v_t` has zero order respectively two and one.
Equation (2) gives `ord(W)=-2` and `-1`. Multiplication by `t` and `t-1`
does not change these orders, so `A,B` have the same poles. At generic
points of the corresponding prime divisors on Y these are the claimed
orders. A nonconstant polynomial on `X=A²` has a nonempty zero divisor,
so each marked fibre `A=0`, `B=0`, `W=0` is present.

Write the pole orders of `v` at `t=0,1,infinity` as positive integers
`n_0,n_1,n_infinity`, with sum eleven. Equation (2) gives this complete
generic-fibre table:

| point | `ord A` | `ord B` | `ord W` |
|---|---:|---:|---:|
| `t=0` | `n_0` | `n_0+1` | `n_0` |
| `t=1` | `n_1+1` | `n_1` | `n_1` |
| `t=infinity` | `n_infinity` | `n_infinity` | `n_infinity+1` |
| each of four E points | `-2` | `-2` | `-2` |
| each of four E' points | `-1` | `-1` | `-1` |

Both columns have degree zero as required for principal divisors on
`P¹`; the total finite pole order is `4·2+4·1=12`.
If `G(u,t)` and `H(u,t)` are the monic degree-four equations in `t` of
the E and E' points over `C(u)`, then divisor uniqueness on `P¹` gives

```text
W = c(u) t^n_0 (t-1)^n_1 / [G(u,t)^2 H(u,t)],
v_t = kappa G(u,t)^2 H(u,t)
      / [c(u) t^(n_0+1) (t-1)^(n_1+1)],              (3)
```

for `c(u) in C(u)*`. This is a **function-field** expression, not a
polynomial formula in the original source variables. The existence of a
rational primitive `v` imposes residue equations on (3); the passport
below shows that these equations can be met on one generic fibre.

## 2. Exact eleven-letter passport

Use right-to-left composition. On letters `1,...,11`, set

```text
a=(1 2 3)(4 5 6),       b=(2 7 5)(3 4 8),
tau_1=(6 10), tau_2=(9 10), tau_3=(1 6), tau_4=(2 11).
```

Both cusp permutations have type `3² 1⁵`, fix the same three outside
letters `9,10,11`, and satisfy `aba=bab`. The subgroup `<a,b>` is
transitive on `1,...,8`; the four transpositions connect `9,10,11`, so
the full group is transitive on eleven letters. Direct multiplication
gives

```text
ab=(1 2 7 6 4 8)(3 5),
a b tau_1 tau_2 tau_3 tau_4
  =(1 10 9 4 8)(2 11 7 6)(3 5).                    (4)
```

The inverse of the last product is the infinity permutation; it has
three cycles of lengths `(5,4,2)`. The generic finite ramification is
`4+4+1+1+1+1=12`; infinity contributes `11-3=8`. Thus
`2g-2=-22+12+8=-2`, so the connected cover has genus zero. By the
classical Riemann existence correspondence for transitive permutation
factorizations, six distinct chosen finite branch values with these
cycles yield an eleven-sheet rational map `P¹_t -> P¹_v`. This is the
standard branch-cycle equivalence used, for example, in
[Goulden--Guay-Paquet--Novak](https://arxiv.org/abs/1204.2618).
It can be labelled with the two cusp values and four D' values on
one generic `u`-fibre; no algebraic motion in `u` is asserted.

Choose its three pole points as `t=0,1,infinity` and define on this
single `P¹`

```text
delta=(kappa/v_t) d/dt,
W=kappa/[t(t-1)v_t],   A=(t-1)W,   B=tW.
```

Then `delta(v)=kappa` and direct cancellation gives
`B delta(A)-A delta(B)=W² delta(t)=ABW`. Its divisor is exactly the
table in Section 1, including four double E poles and four simple E'
poles. This is a rational, fibrewise solution of the marked identity;
it does not make `A,B,W` polynomials on one original source plane or
establish their unit ideal there.

At cusp collision, replace `a,b` by `ab`. The central subgroup
`<ab,tau_1,...,tau_4>` has exactly two orbits:

```text
O_9={1,2,4,6,7,8,9,10,11},       O_2={3,5}.         (5)
```

The 6-cycle of `ab` and all four partner transpositions act on `O_9`;
its infinity cycles have lengths five and four. The 2-cycle of `ab`
acts on `O_2`, no partner transposition acts there, and its infinity
cycle has length two. Orbitwise Riemann--Hurwitz is exact:

```text
O_9: -18 + (5+4) + (9-2) = -2  => genus 0,
O_2:  -4 + 1     + (2-1) = -2  => genus 0.           (6)
```

Take these two rational central covers and identify their respective
ramified points above the collided cusp value. The result is a connected
nodal arithmetic-genus-zero curve finite of total degree eleven over
the `v`-line. Its local map on the two branches has degrees six and two.
This agrees with an available reviewed C3 rank-zero local form at its
sharp `m=2` point. In the explicit Section 7 control, with local source
coordinates `(h,j)`, one has `u=h j` and
`v=h²-2h j³-j⁶/3`; thus `u=0` consists of two axes on which `v` has
orders two and six. Its critical prime `h=-j³` has `u=-j⁴`, exactly the
four-point residue collision. This is compatibility of local degrees
and node structure, without claiming that every R4 target coordinate
has this exact analytic normal form;
the passport has **not** been glued into that two-dimensional finite map.

The central degree-two source component, after deleting its one E-node
branch and one pole, is `C*`; its `v`-map has degree two. The degree-nine
component loses one E-node branch, four E' points, and two poles, hence
is `P¹` minus seven points. Here the four E' points are taken distinct
over the central `u` value and away from the cusp, an allowed control
subcase. Their Euler characteristics are `0` and
`-5`. The generic source fibre is `P¹` minus eleven points, of Euler
characteristic `-9`. Thus this central fibre contributes the allowed
Suzuki jump `4`; it does not violate the source Euler ledger. A `C*`
component also has the nonconstant unit required by the reviewed triad
unit theorem. The theorem additionally demands a *specified primitive*
unit when this component is contracted by `t`; this passport does not
supply that contraction map.

For the tuple `(5,4,2)`, the table in Section 1 specializes to zero
orders `(5,4,3)` for `W`, `(5,5,2)` for `A`, and `(6,4,2)` for `B`
at the three poles, balancing exactly the four double and four simple
finite poles. Therefore the new R4 pole divisor does not itself reject
this configuration.

## 3. First remaining bridge and scope of the no-go

The explicit tuple retires only the proposed **local** implication
"R4's `2E+E'` pole divisor, C3 rank-zero `6+2` collision, eleven-sheet
transitivity, and three-polar Riemann--Hurwitz are inconsistent." They
are consistent at the exact fibre/passport level. It does not retire an
original-source obstruction.

The smallest source-specific next test for this configuration is the
central `9+2` split under the **actual** birational morphism
`(u,[B:W]):A² -> A¹ x P¹`. At least one of its two source components
must be contracted: two distinct divisorial valuations of the same
field `C(u,t)` cannot both dominate the generic DVR of the target
divisor `u=0`; a noncontracted component would give precisely that
valuation. The triad identity puts every contracted
component in `A=0`, `B=0`, or `W=0`; the passport does not decide which
component is contracted. If it is the degree-two `C*` component, its
leading quotient `R=(tau/u^m)|C*` must generate `C(C*)`. The Keller mate
there has only the deleted node and pole as branch values, so with a
unit parameter `z` one has `v=v_0+c z²`. At the curve level this is
compatible even with `R=z`: the induced derivation would be
`delta=(kappa/(2cz)) d/dz`, regular and nowhere zero on `C*`.
If instead the degree-nine component is contracted, its `P¹` minus
seven points must carry the specified primitive unit. Exclude **both**
placements using the polynomial identity on the original `C[a,b]`,
the degree-nine companion, E/E' missing divisors, and all three marked
fibres, or exhibit an exact control satisfying them. The generic
passport determines neither leading quotient nor either polynomial
embedding, so the reviewed whole-hyperbola exclusion cannot be applied
without that adapter.

Alternatively, an actual based relation in the complete target
complement `pi_1(A²\(D union D'))`, with the four D' meridians and both
cusp meridians in one frame, could exclude (4). The braid relation alone
does not. Such a relation depends on the actual `D'` and its contacts;
none is manufactured from the abstract tuple.

This control does not touch the three-dimensional Keller normalization
control: it uses curve covers and a plane rank-zero cusp germ. No
unrestricted result, R4 exclusion, actual algebraic family, polynomial
Keller mate, or complete-complement representation is asserted.

## Verification and pinned inputs

`check.py` passed under `timeout 120`. It uses SymPy's independent
permutation/group implementation to check the braid, cycles, full and
central orbits, both Riemann--Hurwitz calculations, and a mutated
meridian that destroys the central split. The calculations in (4)--(6)
and the divisor proof above are written independently of that script.

- `research/autonomous-20260923/r4-mu11-r3-global-source-low/proof.md`
  and `review-luna/review.md`: exact R4 source carrier and directional
  adapter.
- `research/autonomous-20260922/universal-two-map-geometry-max/01-directional-ramification-bound.md`
  and its scoped review; `research/autonomous-20260922/elliptic-one-polar/proof.md`
  and its scoped review.
- `research/autonomous-20260922/two-polar-source-sections/rational-residue-triad-max.md`
  and `review-triad-astra/review.md`: original-plane residue triad.
- `research/autonomous-20260922/darboux-triad/contraction-countercontrol-max.md`
  and `review-contraction-astra/review.md`; `research/autonomous-20260922/three-contracted-fibres/max-proof.md`
  and `review-astra/review.md`: unit and primitive-unit scope.
- `docs/cubic-ramification-and-residue-cover-bound.md` Sections 4, 7 and
  `docs/audits/cubic-ramification-luna-20260923.md`: local rank-zero
  `6+2` model. The sharp finite control is not Keller.

No authoritative file, staging area, commit, branch, or remote was changed.
