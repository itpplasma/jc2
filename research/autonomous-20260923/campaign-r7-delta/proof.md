# Actual-source exclusion of the nodal III* Delta pair

**Status:** AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED, pending fresh Astra Low review.
**Base:** `4da77022870789282966614411f775bd970e53a6` (fetched `origin/main` agrees).
**Owner:** `/root/campaign_r7_delta`; only this research directory is owned here.
No authoritative status, graph, plan, index, or registry file was changed.

## Claim and exact scope

Let

\[
 C_1: y^2=x(x+1)^2,\qquad
 C_2: (y-e)^2=(x-b)(x+1+b/2)^2.
\]

Put `z=e^2` and define the three nodal III* Delta components

\[
 A:b^3+b^2+4z=0,\quad
 B:b^3+2b^2+8z=0,\quad
 T:(3b+4)^3+108z=0.
\]

**Theorem.** No plane Keller map of any degree \(\mu>1\) has complete ramified
nonproper support exactly \(C_1\cup C_2\) at a point of \(A\cup B\cup T\),
up to affine equivalence. Arbitrary inactive nonproper components are allowed
at the cited purity/OB/Euler scopes. The whole auxiliary line `b=-2/3` and the
order-four point `(-4/3,0)` are included through their already reviewed
exclusions. At `(0,0)`, where the two displayed cubics coincide, the support
is the single nodal cubic and is treated as such.

The plane-specific inputs are the exact affine complement group, the local
branch disjoint-support rule (OB) for a source `C^2`, and at the exceptional
local-generation points the reviewed finite-normalizer source Euler budget.
This packet proves neither unrestricted JC2 nor a dimension-free statement.

## 1. The three connected true strata

The normalizations used below are exact:

\[
\begin{array}{c|c|c}
\text{locus}&(b,e)&\text{open parameter set}\\
\hline
A&(-1-4u^2,\;u(-1-4u^2))&u(4u^2+1)(12u^2+1)(36u^2+1)\ne0\\
B&(-2-2s^2,\;-s(1+s^2))&s(1+s^2)(3s^2+2)(3s^2-1)\ne0\\
T&(-36t^2-4/3,\;108t^3)&t(54t^2+1)(81t^2+1)(27t^2-1)\ne0.
\end{array}
\]

Each open parameter set is `C` with finitely many points removed, hence
path-connected. The parametrizations are one-to-one on these opens; the
double points of the `A`/`B` normalizations map to `(b,e)=(0,0)`, and the
cusp parameter of `T` is `t=0`, all of which are removed.

For `A`, use the normalization `x=w^2, y=w^3+w` of `C1`. Substituting it
into `C2` gives the exact factorization

\[
 (w^3+w-e)^2-(w^2-b)(w^2+1+b/2)^2
 =\frac{(4u^2+1)(w^2+1)(12u^2+8uw-1)}4.
\]

The two roots `w=±i` are the two branches of the `C1` node `(-1,0)`; the
third root is finite because `u!=0`. It is distinct from `±i` because the
product of the last factor at `i` and `-i` is
`(4u^2+1)(36u^2+1)`, nonzero on the open. Thus at `(-1,0)` the two `C1`
branches and the smooth `C2` branch have pairwise distinct tangents, and the
third finite intersection is a separate smooth transverse crossing. The
`C2` node is free: its point lies on `C1` exactly when `B=0`, while
`Res_z(A,B)=-4b^3` makes `A∩B` only `(0,0)`. Also `b!=-2/3`, so `C2` is
nodal rather than cuspidal. The second `C1` tangent could coincide with a
node branch only when
`b^2(4+3b)^2+64e^2=b^3(9b+8)=0` on `A`; the two possibilities are precisely
the removed origin and the `A∩T` node-tangency point.

For `T`, the same normalization gives

\[
 (w^3+w-e)^2-(w^2-b)(w^2+1+b/2)^2
 =\frac4{27}(9tw-1)^2(81t^2-18tw-1).
\]

There is one finite intersection of multiplicity two at `w=1/(9t)` and one
simple transverse intersection at `w=(81t^2-1)/(18t)`. They are distinct
unless `27t^2=1` (`B∩T` at `b=-8/3`); the double point is a `C1` node branch
only if `81t^2+1=0` (`A∩T` at `b=-8/9`). The `C2` node meets `C1` only on
`B∩T` or the removed cusp line. The factors `54t^2+1` remove exactly the
cuspidal members `b=-2/3`. Thus on `T`-open there are two free ordinary nodes,
one smooth order-two tangency, and one separate smooth transverse crossing.

The `B` stratum is the component-swapped image of `A`. Explicitly, when
`c=1+3b/2 != 0`, choose `lambda` with `lambda^2=c^3` and set
`X=(x-b)/c`, `Y=(y-e)/lambda`. Then the old `C2` becomes the fixed `C1`,
and the old `C1` becomes a member with
`b'=-b/c`, `e'=-e/lambda`. Exact substitution gives
`A(b',e'^2)=B(b,e^2)/(2c^3)` and
`B(b',e'^2)=2A(b,e^2)/c^3`; hence `B=0` maps to `A=0`. The excluded `B`
points map to the excluded `A` points: `b=-2,e=0` to `b'=-1,e'=0`, the
origin to itself, `b=-2/3` is the `c=0` case, and `b=-8/3` to `b'=-8/9`.
The sign choice of `lambda` is absorbed by `Y\mapsto-Y`, which preserves the
fixed `C1` and the open `A` stratum.

At infinity use `u_inf=X/Y`, `v=Z/Y`; the line at infinity is `v=0` and the
unique point of either cubic there is `(0,0)`. Each component is smooth there
and has contact order three with the line. Solving the two branch equations
gives

\[
 v_1=u_{\rm inf}^3+2u_{\rm inf}^5+5u_{\rm inf}^7+O(u_{\rm inf}^8),\quad
 v_2=u_{\rm inf}^3+2u_{\rm inf}^5+2e u_{\rm inf}^6
       +\left(5-\frac{b(3b+4)}4\right)u_{\rm inf}^7+O(u_{\rm inf}^8).
\]

Thus `v2-v1=2e*u_inf^6-b(3b+4)u_inf^7/4+O(u_inf^8)`: on every open stratum
`e!=0`, so the two branches have contact exactly six. This explicitly
includes the boundary pair; it prevents losing or gaining a fibre at infinity
during transport.

These finite and infinite data give a simultaneous embedded resolution over
each parameter open. All local branches are smooth; the contact trees are
fixed (ordinary nodes/crossings, an ordinary triple point on `A`/`B`, an
order-two tangency on `T`, and the three-branch infinity germ with pairwise
contacts `3,3,6`). The points are sections: on `A`, the extra point is
`w=(1-12u^2)/(8u)`; on `T`, the tangency and transverse point are
`w=1/(9t)` and `w=(81t^2-1)/(18t)`; the nodes and the infinity point are
given by their displayed formulas. The exclusions proved above make all
these sections disjoint and keep the leading contact coefficients nonzero.
Blow up the singular sections and then the successive infinitely-near
sections dictated by the contact trees. At an ordinary node or triple point
the first blow-up separates the distinct tangent branches; at the order-two
tangency one further blow-up separates the two smooth transforms; at
infinity the contacts `3,3,6` prescribe the same finite sequence of centers
throughout the base, with the C1/C2 separation coefficient `2e` nonzero.
Thus the total transform plus exceptional divisors is relative normal
crossings after a fixed sequence of blow-ups. This is a simultaneous
embedded resolution, not an inference from constant discriminant degree or
from sampled fibres. The resolved family is proper over a compact parameter
path and its strata are submersive; Thom's first isotopy lemma gives a local
ambient isotopy, and isotopy extension descends it through the blow-downs to
`(P^2, C1 ∪ C2 ∪ L_infinity)`. Along a path these local isotopies patch.
Since
`C^2 \ (C1 ∪ C2)=P^2 \ (C1 ∪ C2 ∪ L_infinity)`, the full affine complement
group and every labeled component meridian are preserved. This is the global
transport step; the x-projection discriminant is not used to define the
strata.

In particular, the old x-projection exceptional loci `b=0,-1,-2` and the
other vertical-critical-value collisions are not automatically removed.
Whenever the projective pair above has the stated fixed local contact tree,
those parameter values stay inside the same open and inherit its group.
Only the true exceptional points listed in Section 4 are treated separately.

## 2. Exact anchor groups, with an independent oracle

The anchor for `A` is `u=-1`, `(b,e)=(-5,5)`; the anchor for `T` is
`t=1/3`, `(b,e)=(-16/3,4)`. Both are exact rational points. The copied
`zvk_gen.sage` uses Sage/Sirocco's exact affine Zariski--van Kampen routine
on the corresponding degree-four polynomials. In the x-projection the raw
presentation has generators `x0,x1,x2,x3`; the component meridian dictionary
is `C1:{x0,x2}`, `C2:{x1,x3}` at both anchors.

At `A`, the printed raw relators numbered zero-based `12,14,15` are

\[
 x_0x_2^{-1},\qquad
 x_1x_2x_1^{-1}x_2^{-1},\qquad
 x_2^{-1}x_0x_1x_0^{-1}x_2x_3^{-1}.
\]

They give `x2=x0`, `[x1,x0]=1`, `x3=x1`. At `T`, raw relators `13,17,18,2`
are

\[
 [x_0,x_2],\quad [x_1,x_2],\quad
 x_2^{-1}x_0x_1x_0^{-1}x_2x_3^{-1},\quad
 x_0x_3^{-1}x_2x_3x_0^{-2}.
\]

The first two make `x2` commute with `x0,x1`; the third gives
`x3=x0*x1*x0^-1`, which also commutes with `x2`; the last then gives
`x2=x0`. Thus again `x3=x1` and `[x0,x1]=1`. In both cases the full
presentation is generated by the two component meridians and is a quotient
of `Z^2`. Alexander duality for two distinct irreducible affine components
gives `H1(C^2-(C1∪C2);Z)=Z^2`, with these meridians as a basis. Therefore no
additional relation is possible and the full group is exactly `Z^2`.

`group_reduction.g` independently feeds just these selected exact relators
to GAP's Tietze simplifier; it returns two generators and the single
commutator relator in both cases. The distinct sheared affine projection
`X=x+y/5`, run through Sirocco, also returns a two-generator commutator
presentation at both anchors. Its extra projection meridian entry is not
used as a component meridian. Finally, `bm_own.py` is an independent
no-Sage/no-Sirocco numerical root-tracking and Hurwitz implementation; its
x and sheared presentations at both anchors reduce in GAP to the same
commutator group, with low-index profile `[1,4,8,15,21]`. This last check is
behavioral corroboration only. The proof uses the exact Sirocco presentations,
the hand Tietze reductions, and `H1=Z^2`, not numerical root tracking or
finite subgroup census.

By connectedness and the equisingular isotopy above, these exact anchor
groups give

\[
 \pi_1(C^2-(C_1\cup C_2))\cong Z^2
\]

at every point of `A-open`, `T-open`, and, by component swap, `B-open`.

## 3. Actual-source consumer on the open strata

Suppose an actual plane Keller map had complete ramified support `C1∪C2`
at a point in one of these opens. Purity gives the transitive source action
of the full complement group; inactive nonproper components do not alter
this factorization. Since the group is abelian, the two branch meridians of
either nodal component, which are conjugate in the complement, have equal
permutation images. At that node Theorem A/OB makes the supports of these
two distinct branch meridians disjoint. Equal disjoint supports force the
component meridian to be trivial on the entire source sheet set. That
contradicts that the component is ramified. This is the reviewed Lemma N
consumer (the free-node convenience condition is unnecessary because OB
also applies when the other component passes through the node).

No retained sheet is discarded in this step: equality and disjointness are
statements about the full permutation action on all `mu` source sheets.
Inactive decorations are covered by the reviewed purity/OB scope. This is
where the original plane source enters; a non-Keller topological cover of
the same complement does not receive OB.

## 4. Complete pointwise exception coverage

The exact resultants are

\[
 \operatorname{Res}_z(A,B)=-4b^3,\quad
 \operatorname{Res}_z(A,T)=4(9b+8)^2,\quad
 \operatorname{Res}_z(B,T)=4(3b+2)(3b+8)^2.
\]

On `e=0`, the three loci have respectively `b=0,-1`; `b=0,-2`; and
`b=-4/3`. Hence the only points removed from the three open normalizations
are covered as follows:

| Exception | Actual support/local type | Actual-source exclusion |
|---|---|---|
| `A`: `(-1,0)`; `B`: `(-2,0)` | Ordinary triple point: a node of one cubic plus a smooth branch of the other, giving three distinct smooth analytic branches; the critical vertical fibre has four projection strands | In this packet, exact Sirocco marked braid presentations plus GAP prove the four local strand meridians at the triple point generate the full affine complement (`b-1-generation.log`, `b-2-generation.log`; index one). The reviewed Lemma LG then excludes every transitive actual-source action using the owning-branch OB rule and the `mu-1 >= m_K` source Euler budget. |
| `(0,0)` on `A∩B` | `C1=C2`, a single irreducible nodal cubic | Its exact affine complement group is `Z` (`origin-group.log`; also van Kampen gives the half-twist equality and node commutator). The two node-branch meridians are equal and OB-disjoint, so Lemma N forces the only component unramified. |
| `A∩T`: `b=-8/9`, `e^2=-16/729` | C2 tangent to one branch at the C1 node; this includes the nonabelian A4 complement control | Reviewed Lemma LG excludes both signs. The A4 quotient is only an unmarked complement control and fails source OB at the triple point; it is not promoted to a source action. |
| `B∩T`: `b=-8/3`, `e^2=16/27` | C1 passes through the C2 node with one tangency | Reviewed Lemma LG excludes both signs. |
| `T`: `(-4/3,0)` | Isolated order-four pair | Theorem O4, independently Luna-reviewed, excludes all degrees and arbitrary inactive decorations. |
| `b=-2/3` | C2 is cuspidal; this line intersects the Delta loci | Reviewed Theorems L, M and M* cover the entire line (`e=0`, generic `e`, and `27e^2∈{-1,-2}` respectively). |

For the two fresh LG computations, the exact local marked data are:
`b=-1,e=0`: the singular point at `x=-1` has three analytic branches, while
the four vertical projection strands have labels `[C2,C1,C1,C2]`; GAP gives
the subgroup generated by their local meridians index `1`. At `b=-2,e=0`,
the singular point at `x=0` also has three analytic branches, while the four
projection strands have labels `[C1,C2,C2,C1]`, with the same exact index
`1`. The tangent lines are respectively `dy=±i dx` and `dx=0`, and
`dy=±sqrt(2)dx` and `dx=0`; thus the local branches are smooth and pairwise
transverse as required by LG. No sampled group is used at the A4 point or the
N2 tangency point.

These cases exhaust the three resultants, the `e=0` intersections, the cusp
line and the order-four parameter. In particular, b-values `0,-1,-2` that
are only x-projection meetings lie in the already treated open strata; the
two actual e=0 meetings are instead certified by LG. This fills the full
residual nodal III* Delta support after the reviewed O4 and b=-2/3 results.

## 5. Hostile controls, first gap, and reproduction

The required N1 node-tangency control is retained without overclaim: at
`b=-8/9,e=4i/27`, the exact unmarked affine complement has a nonabelian A4
quotient, so unstratified Z2 constancy is false. The source exclusion there
comes from the separately reviewed local-generation Lemma LG, not from
abelianity. The packet also keeps the complete source action and retained
fibres in the O4/LG adapters; it never identifies fixed sheets with retained
sheets.

The load-bearing bridge is the projective pair equisingularity in Section 1.
It reconstructs all finite and infinite contact trees, shows the local
blow-up centers stay disjoint sections on each connected parameter open,
and constructs a simultaneous embedded resolution before invoking isotopy.
Fresh review should focus there,
then reconstruct the raw-anchor Tietze reductions and the exception
composition. If the isotopy application fails, the exact residual is the
family-to-complement-group transport; the two exact anchors alone would
remain only scoped controls.

Reproduction, each local run bounded by 120 seconds, from this directory:

```
timeout 120 sage -python strata_oracle.py
timeout 120 sage zvk_gen.sage '-5' '5' '0' raw
timeout 120 sage zvk_gen.sage '-5' '5' '1/5'
timeout 120 sage zvk_gen.sage '-16/3' '4' '0' raw
timeout 120 sage zvk_gen.sage '-16/3' '4' '1/5'
timeout 120 sage -python bm_own.py -5 5 0 > A-own-x.g
timeout 120 sage -python bm_own.py -5 5 1/5 > A-own-shear.g
timeout 120 sage -python bm_own.py -16/3 4 0 > T-own-x.g
timeout 120 sage -python bm_own.py -16/3 4 1/5 > T-own-shear.g
timeout 120 /var/tmp/sage-10.9-current/local/bin/gap -q -m 512m < group_reduction.g
timeout 120 sage origin_group.sage
timeout 120 sage bm_marked.sage '-1' '0' '0'
timeout 120 sage bm_marked.sage '-2' '0' '0'
```

The four `A/T-own-*.g` files were separately run through GAP 4.14; the two
local-generation presentations `bm_b-1_e0_eps0.g` and
`bm_b-2_e0_eps0.g` were separately run through `gen.g` in GAP. The exact
outputs are kept beside this proof. No Slurm job or protected host was used.

**Dimension-three control.** `docs/control-normalization.md` has a smooth
three-dimensional target and a discriminant surface; it has no pair of
plane curve components, no plane complement presentation, and no
source-C2 nodal OB/Euler interface. No step here applies to that control.
