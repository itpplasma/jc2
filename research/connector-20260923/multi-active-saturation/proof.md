# Saturated local-core budget for several active branch curves

23 September 2026. **AUTHOR-PROOF; new independent review required.** Base
`6796cc43191face0a251908ff792d0bb3d7be914`. The result works in the
original finite normalizer of a plane Keller pair. It extends the reviewed
weighted local-core theorem from the complete nonproper divisor to its
ramified support, while keeping all index-one omissions in the same marked
source. No quotient is treated as a new affine plane.

## 1. Carrier and exact universal implication

Let `F:X=A2_C -> T=A2_C` have constant nonzero Jacobian and generic field
degree `mu>1`. Let `pi:Y->T` be the full finite normalizer with its marked
open original source `X`. Let `U=Et(pi)=X` together with every index-one
missing prime, and let `u` count those primes. The reviewed saturation
theorem gives `chi(U)=1+u>0`. Write the actual ramified target support as
`B=B_1 union ... union B_h`, its distinct irreducible components. Each
`B_i` has normalization `A1`, by the reviewed actual-source interface.
Let `G=pi_1(T minus B)` act transitively on the `mu` generic sheets.

For a smooth point of `B_i`, let `e_i` be the support size of its meridian
in this action, so `d_i=mu-e_i` is the number of points of `U` above it.
Every `e_i>0`. For each finite singular point `y` of the union `B`, let
`b_(i,y)` count analytic branches of `B_i` at `y`, and put

    n_y = #(U intersect pi^(-1)(y)),
    Delta_y = mu - sum_i b_(i,y)*e_i - n_y.                 (1)

Then `Delta_y>=0`, and the **saturated active-support budget** is

    sum_i e_i + sum_y Delta_y = mu - 1 - u.              (2)

For any finite set `T0` of distinct target points on `B`, allowing smooth
points, use one actual connector for each local group `K_y` and for the
labels of `U`-points above that same `y`. Let
`c_i=sum_(y in T0) b_(i,y)`, and set `Delta_y=0` at selected smooth points.
If the `K_y` jointly act transitively and

    sum_i (c_i-1)*e_i <= sum_(y not in T0) Delta_y,       (3)

then no such Keller map exists. In particular, generation is impossible if
each active component contributes exactly one analytic branch across the
selected points (`c_i=1` for all `i`). The conclusion concerns *actual
based local groups*, not their normal closures or arbitrary conjugates.

## 2. Proof of the budget and local-core obstruction

The reviewed source-preserving descent proves that every non-etale point
of `Y` lies on one omitted ramified prime, with a single selected analytic
branch of `B`. The missing primes are disjoint; the local monodromy image
therefore splits into factors supported on disjoint local sheet-orbits, one
for each analytic branch. Let `s_(y,beta)` be the support size of a branch
factor. A meridian of `beta subset B_i` has support `e_i` inside this
factor. Consequently

    s_(y,beta)>=e_i,
    n_y=mu-sum_beta s_(y,beta),
    Delta_y=sum_beta (s_(y,beta)-e_(i(beta)))>=0.        (4)

The same statement holds at a smooth point, with one cyclic factor of
support `e_i` and `Delta_y=0`. It is local and does not use global
irreducibility of `B`.

Set `S=Sing(B)`. Since each component normalization is `A1`,

    chi(B_i minus S)=1-sum_(y in S) b_(i,y),
    chi(T minus B)=1-h+sum_(y in S)(sum_i b_(i,y)-1).

The finite cover has `mu` points over `T minus B`, `d_i` points of `U`
over a smooth point of `B_i minus S`, and `n_y` points over `y in S`.
Euler additivity, substituting (1), therefore gives

    chi(U)=mu-sum_i e_i-sum_(y in S) Delta_y.

With the reviewed `chi(U)=1+u`, this is (2). This calculation counts any
index-one missing primes over `B` or over inactive components of the
complete nonproper divisor inside `U`; none is silently discarded.

For a selected point `y`, the transported labels of `U`-points form a set
`A_y` of size `n_y` fixed by `K_y`. Equation (1) gives

    sum_(y in T0) |Omega minus A_y|
      = sum_i c_i*e_i + sum_(y in T0) Delta_y.

Under (3), this is at most `sum_i e_i+sum_y Delta_y=mu-1-u`.
The union bound leaves at least `1+u` sheets in the intersection of the
`A_y`, fixed by every `K_y`. Their generated group cannot be transitive
on more than one sheet. This proves the universal implication.

## 3. Actual producer: a common pure-power coordinate for active curves

Suppose, in one polynomial target-coordinate frame, **each active** `B_i`
has a finite birational polynomial parametrization

    (p_i(t),q_i(t)),   p_i(t)=a+alpha_i*(t-b_i)^(r_i),
    alpha_i!=0,       r_i>=1,                            (5)

with a common `a`. The `q_i` are arbitrary. Inactive complete-divisor
components need not satisfy (5); they may have any degrees or finite
contacts, including at the points used below. Then `mu=1`, so the original
Keller pair is polynomially invertible.

Indeed, the active union `B` is finite over the first target coordinate,
with a reduced equation monic in the second. Above `a`, its points are the
distinct `y_z=(a,z)` for `z` among the `q_i(b_i)`. At `y_z`, each incident
active component has exactly one analytic branch and no active component
appears at a second `y_z`. For sufficiently small regular `epsilon`, all
generic vertical punctures of `B` over `a+epsilon` lie in disjoint local
disks about these `y_z`. Choose the stems from those disks in one generic
vertical complement. Affine Zariski--van Kampen for this fixed monic union
makes its generic vertical-fibre group surject onto `G`. Hence the local
groups at the `y_z`, with exactly these stems, jointly generate `G` and
its transitive sheet action. Their based `U`-point labels use the same
connectors. Taking `T0={y_z}` gives `c_i=1` for every active component,
contradicting section 2.

The geometric van Kampen step is the reviewed one in `C/287` §§4--4.1
and its Luna audit `C/288`. It is applied to the active union `B` alone:
the inactive curves are not removed from `T`, because the normalizer is
etale across them after saturation. The earlier theorem required **all**
components of the complete nonproper divisor to satisfy (5); this one
requires (5) only for the ramified support.

Finally, degree one makes `Y=T` and `X` an open subset of `T`. A divisorial
complement would give a nonconstant unit on `X=A2`; a codimension-two
complement leaves global functions unchanged by normality. Thus `X=T`,
`C[P,Q]=C[x,y]`, and all four polynomial inverse identities hold. QED.

## 4. Exact scope, controls, and consumer

This is a class-level exclusion inside R7 with arbitrary inactive
decorations, multiple active components, singular `Y`, higher residue
degrees, and noncoprime infinity. It does not claim that an arbitrary
ramified union has (5), that all actual local groups generate, or that
unrestricted JC2 is proved. It supplies a positive multi-active consumer:
find actual source-faithful local generators with condition (3), and the
same contradiction follows.

The `S3` tube-frame control in `C/285` blocks replacing the common stems
of §3 with independently rewhiskered branch factors. Here the local
groups and `U` labels are paired in one connector system. When an active
component has two normalization points over the selected fibre, it spends
two occurrences in `c_i`; §3 makes no claim in that case. The
three-dimensional normalization control has boundary surfaces, not
`A1`-normalized curves and this plane-curve van Kampen producer.

Frozen dependency SHA-256 values at the base above:

* `research/connector-20260923/source-preserving-descent/02-active-core.md`:
  `e9b661f2b42578c4602f376d1c5657614638913f49afe27c0561b7544c3d4752`;
  Luna review: `b78c292cdc550ba8e3b3eaa3179eeaf71e66d154b5f08df18fd171cc1fd3cc32`.
* `research/frontier-global-20260920/C/287-intersecting-union-source-core-budget.md`:
  `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f`;
  Luna review `C/288`: `f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7`.

No finite computation can test the universal Euler or connector argument.
The first decisive review checkpoint is the local factorization (4) for
reducible `B` in the actual normalizer, followed by the transfer of the
reviewed monic-union generation to `B` after inactive components are filled.
