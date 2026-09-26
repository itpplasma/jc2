# Rational polar sections and the source residue algebra

22 September 2026. Author: Astra Max, `next_universal_strategy_max`.
Writing base: `bcf9628d1b4e1b447a943d7a2cd02c7f06d7ccc3`.
**AUTHOR-PROOF for the residue adapter and coordinate obstruction below;
independent review required. The rational polar bound remains OPEN.**

The reader is the independent referee or next source-proof worker. The
purpose is to replace an unsupported polar-branch count by explicit
polynomials on the original plane. The [two-polar exclusion](continuation-max.md)
and its separate [source](review-source-astra/review.md) and
[conic](review-conic-astra/review.md) reviews are unchanged inputs.

## 1. The unresolved polar bound

For a plane Keller pair `(u,v)`, let `k` count the ends of a generic
`u`-fibre where `v` has a pole. The total number of punctures can exceed
`k`. The attempted implication

    genus(u)=0 and the original Keller hypotheses  =>  k<=2

has not been proved here. Together with the reviewed one- and two-polar
consumers it would settle the rational-component case. It would still
require a producer of a rational target direction to settle unrestricted
JC2.

The precise failure of the Euler shortcut is visible in
[Neumann--Norbury, math/9805093v1, p. 1](https://arxiv.org/pdf/math/9805093v1).
Their identity is

    delta-1 = sum_(c in C) (r_c-1),

where `delta` counts **all** horizontal boundary components and `r_c`
counts original source fibre components. Horizontal components on which
the mate remains finite are included. Neither replacing `delta` by `k`
nor bounding the sum on the right by one has been justified.

A second tempting shortcut uses Lê's discussion of the two
multiplicity-one components in the infinity fibre of a minimal
nontrivial rational-polynomial completion: [Publ. RIMS 44 (2008),
Proposition 2.4, p. 649](https://ems.press/content/serial-article-files/41042).
Even that statement does not count the sections attached to those
components. An additional incidence theorem would have to exclude three
mate-polar sections meeting those two components. This note supplies
neither that theorem nor an actual Keller counterexample to it.

The assertion in [Chau, 0804.3172v3, Section 5, p. 5](https://arxiv.org/pdf/0804.3172v3)
is not accompanied by a proof in that version. Its earlier erroneous
stronger versions are not inputs. The later stronger claim in
[Assi, 1807.03991](https://arxiv.org/abs/1807.03991) is explicitly withdrawn
because its main argument was incomplete. These exact locations were
read; no further literature premise is imported below.

## 2. An actual three-polar source adapter

Assume now that the actual Keller pair has rational generic `u`-fibre
and **exactly three** mate-polar ends. Normalize `A1_U x P1_V` in
`L=C(x,y)` and call the resulting surface `Z`. Write

    rho:Z -> A1_U x P1_V,     f=pr_U rho,
    X=Spec C[x,y] open in Y=Z minus D,
    D=D0 disjoint-union D1 disjoint-union Dinf.

Here `Y` is the entire actual finite normalizer of the original pair.
The exterior-cover proof in [the polar-section packet](proof.md) applies
with three instead of two ends: it gives the three disjoint sections,
smoothness near them, and local maps `(u,z)->(u,z^e)` in the coordinate
`1/V`. It does not use the genus-zero or two-section conclusion in this
step.

**Residue adapter.** There are polynomials `A,B` in the original
`S=C[x,y]` such that, with `C=B-A` and
`delta(h)=Jac_(x,y)(u,h)`,

    A != 0, B != 0, C != 0,
    (A,B)=S,
    B delta(A)-A delta(B)=A B (B-A),                    (1)
    t=B/(B-A),       C(u,t)=C(x,y).                    (2)

In addition, `du` is nowhere zero and the original polynomial mate
satisfies `delta(v)=kappa` with `kappa!=0`. The letter `C` in (1) denotes
the polynomial `B-A`; field constants are written as `C` only inside
standard expressions such as `C(x,y)`.

The adapter retains source regularity and the unit ideal. A rational
identity on a generic curve alone does not give those assertions.

### 2.1. Fibres and their marked components

The source argument in Section 2 of the two-polar continuation does not
use the number two until it counts components. Consequently `f` is flat
with connected reduced fibres of arithmetic genus zero. Every component
`T` of every finite fibre both meets `X` and contains a point of `D`.

Here are the dependencies of that extension. Finiteness of `rho` sends
`T` onto `{U=c} x P1_V`, so `T` meets the finite chart and contains a
mate pole. A component not meeting `X` would give a vertical missing
prime, contrary to the complete nonproper-support input. The submersion
`u` on `X` makes each fibre component generically reduced. Normality of
the surface gives Cohen--Macaulay local rings, so no embedded fibre
points occur. Proper flat cohomology and the generic `P1` give arithmetic
genus zero. These are the same statements and arguments already reviewed
for the two-polar source; their extension here has no conic step.

Each fibre has at most three components because the three marked points
are smooth points of the fibre. More generally, a reduced connected
proper curve of arithmetic genus zero has smooth rational normalization
components and only ordinary seminormal multiple intersections, with a
tree as its component/intersection incidence graph. This includes the
nonplanar three-branch point, not only nodes.

To see the last assertion, let `r` be the number of components, `g_i`
their normalization genera, and `delta_p` the normalization quotient
lengths. Then

    sum g_i + sum delta_p = r-1.

A point with `b_p` branches contributes at least `b_p-1` to its delta
length. Connectedness of the incidence graph gives
`sum(b_p-1)>=r-1`. Equality is therefore forced everywhere: the genera
vanish, the graph is a tree, and each local ring is the subring of its
normalization consisting of tuples with one common residue-field value.
Indeed that subring already has quotient length `b_p-1`, so equality of
lengths leaves no smaller original local ring. The complete local model
is the union of `b_p` smooth coordinate branches with their origins
identified. In particular no Gorenstein assertion is made at a
three-branch point.

### 2.2. Relative differentials with prescribed residues

Let `omega` be the relative dualizing sheaf of `Z/A1_U`. Its construction
and the required base changes do not require `Z` to be Gorenstein.
Locally on the smooth surface `T=A1_U x P1_V`, the finite module
`rho_*O_Z` is maximal Cohen--Macaulay and hence locally free over the
regular ring `O_T`. This follows from normality in dimension two and the
depth formula over a regular local ring. Thus `rho` is finite flat. One
can construct `omega` by the finite dualizing module

    rho_*omega = Hom_(O_T)(rho_*O_Z, omega_(T/A1)).

This formula commutes with each base change `U=c`, since the first
argument is locally free. It gives the ordinary dualizing sheaf of the
finite fibre curve. It also shows flatness over `C[U]`.

The divisor `D` is Cartier because its sections lie in the smooth locus.
For a fibre `Z_c`, Serre duality and the fact that `D` meets every
component give

    H1(Z_c,omega_c(D_c))=H0(Z_c,O(-D_c))^*=0,
    dim H0(Z_c,omega_c(D_c))=2.

The dimension follows also from the residue sequence, since the curve
has arithmetic genus zero and `D_c` consists of three smooth points.
Proper flat cohomology and base change therefore make
`E=f_*omega(D)` a free `C[U]`-module of rank two with those fibre spaces.
The residue map identifies it with

    E = {(r0,r1,rinf) in C[U]^3 : r0+r1+rinf=0}.        (3)

For a direct fibrewise verification, dualizing differentials on the
seminormal tree are rational differentials on its normalized components,
with at most simple poles at the intersection branches and opposite
total residue at each intersection point. The sum of the three marked
residues is zero. A differential whose marked residues all vanish is
holomorphic on the complete genus-zero curve and is zero. The residue
map is consequently an isomorphism onto the two-dimensional kernel of
the sum map on every fibre. Base change and Nakayama's lemma give (3)
over the whole base.

On the generic `P1_C(u)`, choose its unique coordinate `t` which sends
`D0,D1,Dinf` to `0,1,infinity`. The relative rational differentials

    alpha0=dt/t,             alpha1=dt/(t-1)

have residue vectors `(1,0,-1)` and `(0,1,-1)`. By (3) they extend to
global sections of `omega(D)` with exactly those constant residues.
On `X`, where `D` is absent and `u` is a submersion, they are regular
relative one-forms.

They have no common zero on `X`. Fix `p` on a component `T` of `Z_c`
which meets `X`. That component contains a marked point. Choose one
marked point on `T` and another marked point, either on `T` or on a
different component. Put residues `+1,-1` at the chosen pair. The tree
description constructs the resulting dualizing differential along the
unique path between the marks: on each component of that path it has
exactly two simple poles, and it is zero on all other components. Its
restriction to `T` is a two-simple-pole differential on `P1`, so has no
zeros away from those poles. The point `p` is neither a marked point nor
a fibre intersection, since it lies in the smooth submersion locus `X`.
This differential is a constant linear combination of `alpha0,alpha1`.
Thus they cannot both vanish at `p`.

### 2.3. The polynomial identity

Use the original nowhere-zero form `Omega=dx wedge dy`. Define `A,B` on
`X` by

    du wedge alpha0 = A Omega,
    du wedge alpha1 = B Omega.

These coefficients are polynomials, and the preceding no-common-zero
argument gives `(A,B)=S` by the Nullstellensatz. On the generic fibre,

    A=delta(t)/t,            B=delta(t)/(t-1).

Both are nonzero because `u,t` generate the source function field in
characteristic zero. Their difference is also nonzero, and division
gives `t=B/(B-A)`. Applying `delta` to that quotient gives

    delta(t)=(B delta(A)-A delta(B))/(B-A)^2.

But `delta(t)=A t=AB/(B-A)`. This is (1), and the choice of the generic
coordinate gives (2). No rational coefficient has been asserted
polynomial without its source extension argument.

## 3. A source obstruction and a decisive calibration

The polynomial identity by itself is consistent. The remaining
submersion condition already gives the following exact obstruction.

**Coordinate obstruction.** If polynomials `u,A,B` satisfy (1) and
`(A,B)=S`, and `A` is a polynomial coordinate of the original plane,
then `u` has a critical point.

Choose source coordinates `(A,s)`; their Jacobian is a nonzero constant.
Absorb that constant into `u`. It is enough to prove the assertion for
`A=x`, with the usual Jacobian convention. The unit ideal forces
`B(0,y)=b` for a constant `b!=0`, because it is a unit in `C[y]`. Write
`B=b+x H(x,y)`. Equation (1) becomes

    (-B+x B_x) u_y - x B_y u_x = x B(B-x).              (4)

Setting `x=0` gives `u_y(0,y)=0`, so
`u=c+x g(y)+O(x^2)`. Since

    -B+x B_x=-b+O(x^2),       x B_y=O(x^2),

the coefficient of `x` in (4) is `-b g'(y)=b^2`. Thus
`g(y)=-b y+d`. At `(0,d/b)`, both `u_y` and `u_x` vanish. This proves
the obstruction without degree bounds or a search cutoff.

Interchanging the marked residues produces the same obstruction when
`B` or `B-A` is a coordinate. For `B`, exchange `A,B` and retain `u`;
for `B-A`, use the pair `B-A,B` and replace `u` by `-u`.
The unit ideal is preserved in both changes, and direct substitution
in (1) verifies its sign.

A useful calibration retains the original polynomial plane, the unit
ideal, generic rationality, the birational generator, and the entire
identity:

    A=x,       B=x^2 y-1,
    u0=xy+x^2 y-x^3 y^2.

Here `xy A-B=1`. Direct differentiation verifies (1). Put
`r=B/A`. Then

    u0=1-r-x r(r-1),
    x=(1-r-u0)/(r(r-1)),       y=(x r+1)/x^2.

Thus `C(u0,r)=C(x,y)`, and also `C(u0,B/(B-A))=C(x,y)`.
Nevertheless `u0` has critical points `(0,0)`, `(1,1)`, and `(-1,0)`.
It is not a Keller source. This exact example refutes an attempted
contradiction which omits the submersion requirement; it does not refute
the proposed submersion obstruction below. The gradient and the two
rational inverse compositions were checked exactly in characteristic
zero; no finite search is used as a proof of the coordinate obstruction.

## 4. The selected producer

The one next producer is the following polynomial statement, with no
completion or source transfer left implicit:

    u,A,B in C[x,y],  (A,B)=S,  A B(B-A)!=0,
    B Jac(u,A)-A Jac(u,B)=AB(B-A),
    C(u,B/(B-A))=C(x,y)
       => u has a critical point.                    [OPEN]

The proved coordinate obstruction covers only the branch where one of
`A,B,B-A` is a coordinate. General coefficients remain open. The first
cheap falsifier is therefore an exact nonsingular `u` satisfying the
displayed polynomial identity, the unit ideal, and the birational field
condition with none of those three polynomials a coordinate. Such an
example would retire this stronger producer. It would not be a Keller
counterexample unless it also supplied the original polynomial mate.

For an actual three-polar source all displayed hypotheses are produced
by Section 2. Proving this obstruction would exclude the entire
`(genus,k)=(0,3)` case at arbitrary degree. With the separately reviewed
elliptic one-polar exclusion reported by the controller, it would remove
the last case at `R_U=mu+1`. This note does not import that separate proof
as a dependency, improve the unconditional directional bound, or claim
that every rational Keller coordinate has at most two polar ends.

For more than three polar ends, two differentials supported on a chosen
triple may vanish identically on a special fibre component carrying only
unchosen marks. The unit-ideal conclusion then fails. The full residue
module has rank `k-1`; replacing it by a chosen rank-two submodule
without controlling those components is exactly the next source gap.

The new information beyond an abstract three-section model is the
polynomial unit ideal on the original plane, coupled to the Hamiltonian
identity and a birational generator. A nonplane model with a
non-torsion canonical class does not supply that plane algebra, and no
canonical-torsion claim is used. The selected producer is narrower than
unrestricted JC2 and stronger than another puncture or Euler count.

The exact calibration was run with Python and SymPy in
`/Users/ert/code/infra/.venv/bin/python` on 22 September 2026. It checked
the two sides of (1) by polynomial differentiation, the displayed Bezout
identity, the three critical points, both rational maps composed in each
direction, and the failure of (1) after replacing `u0` by `u0+x`.
All checks passed. The heading/prose checker passed. These checks do not
review the geometric residue adapter or prove the open producer.
